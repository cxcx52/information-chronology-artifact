#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstring>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <string>
#include <tuple>
#include <vector>

#ifdef _OPENMP
#include <omp.h>
#endif

using u64 = std::uint64_t;
using u128 = unsigned __int128;

namespace {

constexpr int ORDER = 256;
constexpr int EMBEDDINGS = 64;
constexpr int BRANCHES = 3;
constexpr int DEPTHS = 3;
constexpr int MAX_LOCAL_DEFICIT = 190;
constexpr u64 SCALE = u64{1} << 40;
constexpr std::size_t TRIPLE_COUNT = 2'763'520;

struct LocalProfile {
  std::int16_t deficit[BRANCHES];
  std::uint8_t nonzero_mask;
  std::uint8_t padding;
  // depth index 0,1,2 corresponds p=1/2,1/4,1/8.
  u64 coefficient[DEPTHS][BRANCHES];
};

std::array<std::array<u64, ORDER>, EMBEDDINGS> sine_lower{};
std::array<std::array<u64, ORDER>, EMBEDDINGS> cosine_upper{};

u64 ceil_div(u128 numerator, u128 denominator) {
  if (denominator == 0) throw std::runtime_error("zero denominator");
  u128 value = (numerator + denominator - 1) / denominator;
  if (value > std::numeric_limits<u64>::max())
    throw std::overflow_error("ceil_div overflow");
  return static_cast<u64>(value);
}

u64 ceil_mul_fixed(u64 left, u64 right) {
  u128 product = static_cast<u128>(left) * right;
  return ceil_div(product, SCALE);
}

u64 floor_sqrt_u128(u128 value) {
  if (value == 0) return 0;
  // The floating result is only a starting guess.  The returned value is
  // certified by the exact u128 correction loops.
  u64 root = static_cast<u64>(std::sqrt(static_cast<long double>(value)));
  while (static_cast<u128>(root) * root > value) --root;
  while (root != std::numeric_limits<u64>::max() &&
         static_cast<u128>(root + 1) * (root + 1) <= value)
    ++root;
  return root;
}

u64 ceil_sqrt_u128(u128 value) {
  u64 root = floor_sqrt_u128(value);
  return static_cast<u128>(root) * root == value ? root : root + 1;
}

u64 ceil_sqrt_fixed(u64 value) {
  return ceil_sqrt_u128(static_cast<u128>(value) * SCALE);
}

int lowbit(int residue) {
  residue &= 255;
  if (!residue) throw std::runtime_error("lowbit(0)");
  return residue & -residue;
}

void load_trig(const std::string &path) {
  std::ifstream input(path, std::ios::binary);
  if (!input) throw std::runtime_error("cannot open trig table: " + path);
  char magic[8];
  input.read(magic, 8);
  if (!input || std::memcmp(magic, "B23Q40V1", 8) != 0)
    throw std::runtime_error("bad trig-table magic");
  input.read(reinterpret_cast<char *>(sine_lower.data()),
             sizeof(sine_lower));
  input.read(reinterpret_cast<char *>(cosine_upper.data()),
             sizeof(cosine_upper));
  if (!input) throw std::runtime_error("truncated trig table");
  char extra;
  if (input.read(&extra, 1)) throw std::runtime_error("trailing trig bytes");
}

LocalProfile make_profile(int a0, int a1, int a2) {
  const int challenge[3] = {a0, a1, a2};
  LocalProfile profile{};
  for (int branch = 0; branch < 3; ++branch) {
    int other[2], cursor = 0;
    for (int index = 0; index < 3; ++index)
      if (index != branch) other[cursor++] = index;
    int j = challenge[branch];
    int k = challenge[other[0]];
    int ell = challenge[other[1]];
    int numerator_test = (k + ell + 128) & 255;
    if (numerator_test == 0) {
      profile.deficit[branch] = 0;
      continue;
    }
    profile.nonzero_mask |= std::uint8_t{1} << branch;
    int first_residue = (j - k) & 255;
    int second_residue = (j - ell) & 255;
    int sum_residue = (k + ell) & 255;
    profile.deficit[branch] = static_cast<std::int16_t>(
        lowbit(first_residue) + lowbit(second_residue) -
        lowbit(numerator_test));
    // For the conductor-256 signed-monomial family every nonzero local
    // deficit is even.  The DP stores exact deficits in units of two, so make
    // this algebraic property an executable precondition instead of relying
    // on truncating integer division in the lookup routines.
    if (profile.deficit[branch] % 2 != 0)
      throw std::runtime_error("odd local deficit");

    u128 sum_square = 0;
    u128 sum_first = 0;
    u128 sum_half = 0;
    for (int embedding = 0; embedding < EMBEDDINGS; ++embedding) {
      u64 numerator = cosine_upper[embedding][sum_residue];
      u64 first = sine_lower[embedding][first_residue];
      u64 second = sine_lower[embedding][second_residue];
      if (!first || !second)
        throw std::runtime_error("nonzero difference has zero sine lower bound");
      // lambda <= numerator/S / ((first/S)(second/S)); return Q40 upper.
      u64 lambda = ceil_div(
          static_cast<u128>(numerator) * SCALE * SCALE,
          static_cast<u128>(first) * second);
      u64 lambda_square = ceil_mul_fixed(lambda, lambda);
      u64 lambda_half = ceil_sqrt_fixed(lambda);
      sum_square += lambda_square;
      sum_first += lambda;
      sum_half += lambda_half;
    }
    u64 mean_square = ceil_div(sum_square, EMBEDDINGS);
    u64 mean_first = ceil_div(sum_first, EMBEDDINGS);
    u64 mean_half = ceil_div(sum_half, EMBEDDINGS);
    profile.coefficient[0][branch] = ceil_sqrt_fixed(mean_square);
    profile.coefficient[1][branch] = ceil_sqrt_fixed(mean_first);
    profile.coefficient[2][branch] = ceil_sqrt_fixed(mean_half);
  }
  // Every admissible triple has a positive nonzero-branch maximum.  Hence no
  // negative intermediate signed state is silently folded into the e=0
  // bucket in the depth recursion.
  int local_maximum = std::numeric_limits<int>::min();
  for (int branch = 0; branch < 3; ++branch)
    if (profile.nonzero_mask & (std::uint8_t{1} << branch))
      local_maximum = std::max(local_maximum,
                               static_cast<int>(profile.deficit[branch]));
  if (local_maximum < 2)
    throw std::runtime_error("nonpositive local signed maximum");
  return profile;
}

std::vector<LocalProfile> build_profiles() {
  std::array<std::size_t, 255> offset{};
  for (int a = 0; a < 254; ++a) {
    std::size_t values = static_cast<std::size_t>(255 - a);
    offset[a + 1] = offset[a] + values * (values - 1) / 2;
  }
  if (offset[254] != TRIPLE_COUNT)
    throw std::runtime_error("wrong offset triple count");
  std::vector<LocalProfile> profiles(TRIPLE_COUNT);
#pragma omp parallel for schedule(dynamic, 1)
  for (int a = 0; a < 254; ++a) {
    std::size_t cursor = offset[a];
    for (int b = a + 1; b < 255; ++b)
      for (int c = b + 1; c < 256; ++c)
        profiles[cursor++] = make_profile(a, b, c);
    if (cursor != offset[a + 1]) std::abort();
  }
  if (profiles.size() != TRIPLE_COUNT)
    throw std::runtime_error("wrong triple count");
  return profiles;
}

struct States {
  std::vector<u64> exact;
  std::vector<u64> threshold;
};

u64 exact_lookup(const std::vector<u64> &values, int argument, bool &valid) {
  int maximum = 2 * static_cast<int>(values.size() - 1);
  valid = argument >= 0 && argument <= maximum && values[argument / 2] != 0;
  return valid ? values[argument / 2] : 0;
}

u64 threshold_lookup(const std::vector<u64> &values, int argument, bool &valid) {
  int maximum = 2 * static_cast<int>(values.size() - 1);
  valid = argument >= 0;
  if (!valid) return 0;
  int index = std::min(argument, maximum) / 2;
  valid = values[index] != 0;
  return valid ? values[index] : 0;
}

States next_depth(const States &previous,
                  const std::vector<LocalProfile> &profiles, int depth) {
  int state_count = MAX_LOCAL_DEFICIT * depth / 2 + 1;
  States output;
  output.exact.assign(state_count, 0);
  output.threshold.assign(state_count, 0);
  const int coefficient_depth = depth - 1;

#pragma omp parallel for schedule(dynamic, 1)
  for (int state = 0; state < state_count; ++state) {
    int target = 2 * state;
    u64 best = 0;
    for (const auto &profile : profiles) {
      u64 exact_term[3] = {0, 0, 0};
      u64 threshold_term[3] = {0, 0, 0};
      bool exact_valid[3] = {false, false, false};
      bool threshold_valid[3] = {true, true, true};
      bool all_threshold_valid = true;
      for (int branch = 0; branch < 3; ++branch) {
        if (!(profile.nonzero_mask & (std::uint8_t{1} << branch))) continue;
        int argument = target - profile.deficit[branch];
        bool ev = false, tv = false;
        u64 exact_child = exact_lookup(previous.exact, argument, ev);
        u64 threshold_child =
            threshold_lookup(previous.threshold, argument, tv);
        exact_valid[branch] = ev;
        threshold_valid[branch] = tv;
        all_threshold_valid &= tv;
        if (ev)
          exact_term[branch] = ceil_mul_fixed(
              profile.coefficient[coefficient_depth][branch],
              ceil_sqrt_fixed(exact_child));
        if (tv)
          threshold_term[branch] = ceil_mul_fixed(
              profile.coefficient[coefficient_depth][branch],
              ceil_sqrt_fixed(threshold_child));
      }
      if (!all_threshold_valid) continue;
      for (int active = 0; active < 3; ++active) {
        if (!(profile.nonzero_mask & (std::uint8_t{1} << active)) ||
            !exact_valid[active])
          continue;
        u128 candidate = exact_term[active];
        for (int branch = 0; branch < 3; ++branch)
          if (branch != active) candidate += threshold_term[branch];
        if (candidate > std::numeric_limits<u64>::max())
          throw std::overflow_error("DP state overflow");
        best = std::max(best, static_cast<u64>(candidate));
      }
    }
    output.exact[state] = best;
  }
  u64 running = 0;
  for (int state = 0; state < state_count; ++state) {
    running = std::max(running, output.exact[state]);
    output.threshold[state] = running;
  }
  return output;
}

void write_states(const std::string &path, const States &states) {
  std::ofstream output(path);
  if (!output) throw std::runtime_error("cannot write state file");
  output << "# BCS23_RHO13_Q40_V1\n";
  output << "# scale_bits=40\n";
  output << "exponent\tmoment_upper_fixed\n";
  for (std::size_t index = 0; index < states.exact.size(); ++index)
    if (states.exact[index]) output << 2 * index << '\t' << states.exact[index] << '\n';
}

bool profile_less(const LocalProfile &left, const LocalProfile &right) {
  if (left.nonzero_mask != right.nonzero_mask)
    return left.nonzero_mask < right.nonzero_mask;
  for (int branch = 0; branch < BRANCHES; ++branch)
    if (left.deficit[branch] != right.deficit[branch])
      return left.deficit[branch] < right.deficit[branch];
  for (int depth = 0; depth < DEPTHS; ++depth)
    for (int branch = 0; branch < BRANCHES; ++branch)
      if (left.coefficient[depth][branch] !=
          right.coefficient[depth][branch])
        return left.coefficient[depth][branch] <
               right.coefficient[depth][branch];
  return false;
}

bool profile_equal(const LocalProfile &left, const LocalProfile &right) {
  return !profile_less(left, right) && !profile_less(right, left);
}

void write_unique_profiles(const std::string &path,
                           std::vector<LocalProfile> profiles) {
  std::sort(profiles.begin(), profiles.end(), profile_less);
  profiles.erase(std::unique(profiles.begin(), profiles.end(), profile_equal),
                 profiles.end());
  std::ofstream output(path);
  if (!output) throw std::runtime_error("cannot write local profile file");
  output << "# BCS23_LOCAL_Q40_V1\n";
  output << "# scale_bits=40\n";
  output << "# all_triples=2763520\n";
  output << "mask\td0\td1\td2";
  for (int depth = 0; depth < DEPTHS; ++depth)
    for (int branch = 0; branch < BRANCHES; ++branch)
      output << "\tc" << depth + 1 << branch;
  output << '\n';
  for (const auto &profile : profiles) {
    output << static_cast<int>(profile.nonzero_mask);
    for (int branch = 0; branch < BRANCHES; ++branch)
      output << '\t' << profile.deficit[branch];
    for (int depth = 0; depth < DEPTHS; ++depth)
      for (int branch = 0; branch < BRANCHES; ++branch)
        output << '\t' << profile.coefficient[depth][branch];
    output << '\n';
  }
  std::cout << "unique_local_profiles=" << profiles.size() << '\n';
  std::cout << "local_profile_output=" << path << '\n';
}

}  // namespace

int main(int argc, char **argv) {
  try {
    if (argc != 3 && argc != 4) {
      std::cerr << "usage: bcs23_rho13_fixedpoint_dp TRIG.bin OUTPUT.tsv "
                   "[LOCAL_PROFILES.tsv]\n";
      return 2;
    }
    load_trig(argv[1]);
    auto profiles = build_profiles();
    std::cout << "local_triples=" << profiles.size() << '\n';
    std::cout << "profile_bytes=" << profiles.size() * sizeof(LocalProfile) << '\n';
    if (argc == 4) write_unique_profiles(argv[3], profiles);
    States states{{SCALE}, {SCALE}};
    for (int depth = 1; depth <= 3; ++depth) {
      states = next_depth(states, profiles, depth);
      std::size_t finite = std::count_if(
          states.exact.begin(), states.exact.end(), [](u64 value) { return value != 0; });
      std::cout << "depth_" << depth << "_finite_exact=" << finite << '\n';
    }
    write_states(argv[2], states);
    std::cout << "output=" << argv[2] << '\n';
    std::cout << "arithmetic=EXACT_UNSIGNED_FIXED_POINT_UPPER\n";
    std::cout << "classification=NUMERICAL_RECURRENCE_CERTIFICATE\n";
  } catch (const std::exception &error) {
    std::cerr << "error: " << error.what() << '\n';
    return 1;
  }
}
