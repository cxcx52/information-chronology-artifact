#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <map>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

using u64 = std::uint64_t;
using u128 = unsigned __int128;

namespace {

constexpr u64 kScale = u64{1} << 40;
constexpr int kMaxLocalDeficit = 190;

struct Profile {
  std::uint8_t mask{};
  std::array<int, 3> deficit{};
  std::array<std::array<u64, 3>, 3> coefficient{};
};

u64 quotient_ceiling(u128 numerator, u128 denominator) {
  const u128 result = (numerator + denominator - 1) / denominator;
  if (result > std::numeric_limits<u64>::max())
    throw std::overflow_error("quotient overflow");
  return static_cast<u64>(result);
}

u64 square_root_ceiling_fixed(u64 value) {
  const u128 target = static_cast<u128>(value) * kScale;
  u64 low = 0;
  u64 high = u64{1} << 63;
  while (low + 1 < high) {
    const u64 middle = low + (high - low) / 2;
    if (static_cast<u128>(middle) * middle < target)
      low = middle;
    else
      high = middle;
  }
  if (static_cast<u128>(low) * low == target) return low;
  return high;
}

u64 product_ceiling_fixed(u64 left, u64 right) {
  return quotient_ceiling(static_cast<u128>(left) * right, kScale);
}

std::vector<Profile> read_profiles(const std::string &path) {
  std::ifstream input(path);
  if (!input) throw std::runtime_error("cannot open local certificate");
  std::vector<Profile> profiles;
  std::string line;
  while (std::getline(input, line)) {
    if (line.empty() || line[0] == '#' || line.rfind("mask\t", 0) == 0)
      continue;
    std::istringstream row(line);
    int mask;
    Profile profile;
    if (!(row >> mask)) throw std::runtime_error("bad mask");
    profile.mask = static_cast<std::uint8_t>(mask);
    for (int &item : profile.deficit)
      if (!(row >> item)) throw std::runtime_error("bad deficit");
    for (auto &depth : profile.coefficient)
      for (u64 &item : depth)
        if (!(row >> item)) throw std::runtime_error("bad coefficient");
    std::string extra;
    if (row >> extra) throw std::runtime_error("extra profile field");
    profiles.push_back(profile);
  }
  return profiles;
}

std::map<int, u64> inverse_transition(const std::map<int, u64> &previous,
                                      const std::vector<Profile> &profiles,
                                      int depth) {
  const int previous_maximum = kMaxLocalDeficit * (depth - 1);
  std::vector<u64> threshold(previous_maximum / 2 + 1, 0);
  u64 running = 0;
  for (int deficit = 0; deficit <= previous_maximum; deficit += 2) {
    auto found = previous.find(deficit);
    if (found != previous.end()) running = std::max(running, found->second);
    threshold[deficit / 2] = running;
  }

  auto threshold_value = [&](int bound, bool &valid) -> u64 {
    if (bound < 0) {
      valid = false;
      return 0;
    }
    const int capped = std::min(bound, previous_maximum);
    const u64 value = threshold[capped / 2];
    valid = value != 0;
    return value;
  };

  std::map<int, u64> output;
  const int coefficient_depth = depth - 1;
  // Scatter from a branch that witnesses the exact maximum. This is the
  // inverse data flow of the source DP, whose outer loop fixes the target.
  for (const Profile &profile : profiles) {
    for (int witness = 0; witness < 3; ++witness) {
      if (!(profile.mask & (1u << witness))) continue;
      for (const auto &[child_deficit, child_value] : previous) {
        const int target = profile.deficit[witness] + child_deficit;
        if (target < 0 || target > kMaxLocalDeficit * depth || target % 2)
          continue;
        u128 candidate = product_ceiling_fixed(
            profile.coefficient[coefficient_depth][witness],
            square_root_ceiling_fixed(child_value));
        bool valid = true;
        for (int branch = 0; branch < 3; ++branch) {
          if (branch == witness || !(profile.mask & (1u << branch))) continue;
          bool branch_valid = false;
          const u64 allowed = threshold_value(
              target - profile.deficit[branch], branch_valid);
          if (!branch_valid) {
            valid = false;
            break;
          }
          candidate += product_ceiling_fixed(
              profile.coefficient[coefficient_depth][branch],
              square_root_ceiling_fixed(allowed));
        }
        if (!valid) continue;
        if (candidate > std::numeric_limits<u64>::max())
          throw std::overflow_error("state overflow");
        u64 &slot = output[target];
        slot = std::max(slot, static_cast<u64>(candidate));
      }
    }
  }
  return output;
}

void write_states(const std::string &path, const std::map<int, u64> &states) {
  std::ofstream output(path);
  if (!output) throw std::runtime_error("cannot write state output");
  output << "# BCS23_RHO13_Q40_V1\n";
  output << "# scale_bits=40\n";
  output << "exponent\tmoment_upper_fixed\n";
  for (const auto &[exponent, value] : states)
    output << exponent << '\t' << value << '\n';
}

}  // namespace

int main(int argc, char **argv) {
  try {
    if (argc != 3) {
      std::cerr << "usage: verify_inverse LOCAL_PROFILES.tsv OUTPUT.tsv\n";
      return 2;
    }
    const auto profiles = read_profiles(argv[1]);
    std::map<int, u64> states{{0, kScale}};
    for (int depth = 1; depth <= 3; ++depth) {
      states = inverse_transition(states, profiles, depth);
      std::cout << "depth_" << depth << "_finite_exact=" << states.size()
                << '\n';
    }
    write_states(argv[2], states);
    std::cout << "unique_local_profiles_read=" << profiles.size() << '\n';
    std::cout << "output=" << argv[2] << '\n';
    std::cout << "dp_dataflow=INVERSE_WITNESS_BRANCH_SCATTER\n";
    std::cout << "arithmetic=EXACT_UNSIGNED_FIXED_POINT_UPPER\n";
  } catch (const std::exception &error) {
    std::cerr << "error: " << error.what() << '\n';
    return 1;
  }
}
