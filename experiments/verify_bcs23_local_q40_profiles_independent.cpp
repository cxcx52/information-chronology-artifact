#include <array>
#include <cstdint>
#include <cstring>
#include <fstream>
#include <iostream>
#include <limits>
#include <sstream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>

using u64 = std::uint64_t;
using u128 = unsigned __int128;

namespace {

constexpr int kOrder = 256;
constexpr int kEmbeddings = 64;
constexpr u64 kScale = u64{1} << 40;
constexpr std::size_t kTriples = 2'763'520;

struct Profile {
  std::uint8_t mask{};
  std::array<std::int16_t, 3> deficit{};
  std::array<u64, 9> coefficient{};

  bool operator==(const Profile &other) const {
    return mask == other.mask && deficit == other.deficit &&
           coefficient == other.coefficient;
  }
};

struct ProfileHash {
  std::size_t operator()(const Profile &profile) const {
    std::size_t value = 0xcbf29ce484222325ULL;
    auto mix = [&](u64 word) {
      for (int byte = 0; byte < 8; ++byte) {
        value ^= static_cast<unsigned char>(word >> (8 * byte));
        value *= 0x100000001b3ULL;
      }
    };
    mix(profile.mask);
    for (auto item : profile.deficit) mix(static_cast<std::uint16_t>(item));
    for (auto item : profile.coefficient) mix(item);
    return value;
  }
};

std::array<std::array<u64, kOrder>, kEmbeddings> sine_lower{};
std::array<std::array<u64, kOrder>, kEmbeddings> cosine_upper{};

u64 divide_up(u128 numerator, u128 denominator) {
  if (!denominator) throw std::runtime_error("zero denominator");
  const u128 quotient = (numerator + denominator - 1) / denominator;
  if (quotient > std::numeric_limits<u64>::max())
    throw std::overflow_error("division overflow");
  return static_cast<u64>(quotient);
}

u64 root_down(u128 value) {
  u64 low = 0;
  u64 high = u64{1} << 63;
  while (low + 1 < high) {
    const u64 middle = low + (high - low) / 2;
    if (static_cast<u128>(middle) * middle <= value)
      low = middle;
    else
      high = middle;
  }
  return low;
}

u64 root_fixed_up(u64 value) {
  const u128 scaled = static_cast<u128>(value) * kScale;
  const u64 lower = root_down(scaled);
  return static_cast<u128>(lower) * lower == scaled ? lower : lower + 1;
}

u64 multiply_fixed_up(u64 left, u64 right) {
  return divide_up(static_cast<u128>(left) * right, kScale);
}

int valuation_weight(int residue) {
  residue &= 255;
  if (!residue) throw std::runtime_error("valuation of zero residue");
  int weight = 1;
  while ((residue & weight) == 0) weight <<= 1;
  return weight;
}

void read_trig(const std::string &path) {
  std::ifstream input(path, std::ios::binary);
  if (!input) throw std::runtime_error("cannot open trig table");
  std::array<char, 8> magic{};
  input.read(magic.data(), magic.size());
  if (std::memcmp(magic.data(), "B23Q40V1", 8) != 0)
    throw std::runtime_error("bad trig magic");
  input.read(reinterpret_cast<char *>(sine_lower.data()), sizeof(sine_lower));
  input.read(reinterpret_cast<char *>(cosine_upper.data()), sizeof(cosine_upper));
  char trailing;
  if (!input || input.read(&trailing, 1))
    throw std::runtime_error("truncated/trailing trig table");
}

std::unordered_map<Profile, std::size_t, ProfileHash> read_profiles(
    const std::string &path) {
  std::ifstream input(path);
  if (!input) throw std::runtime_error("cannot open local certificate");
  std::unordered_map<Profile, std::size_t, ProfileHash> output;
  std::string line;
  while (std::getline(input, line)) {
    if (line.empty() || line[0] == '#' || line.rfind("mask\t", 0) == 0)
      continue;
    std::istringstream row(line);
    int mask;
    Profile profile;
    if (!(row >> mask)) throw std::runtime_error("bad profile row");
    profile.mask = static_cast<std::uint8_t>(mask);
    for (auto &item : profile.deficit)
      if (!(row >> item)) throw std::runtime_error("bad deficit");
    for (auto &item : profile.coefficient)
      if (!(row >> item)) throw std::runtime_error("bad coefficient");
    std::string extra;
    if (row >> extra) throw std::runtime_error("extra profile field");
    if (!output.emplace(profile, 0).second)
      throw std::runtime_error("duplicate profile row");
  }
  return output;
}

Profile reconstruct(int a, int gap_one, int gap_two) {
  const int challenge[3] = {a, a + gap_one, a + gap_one + gap_two};
  Profile profile;
  for (int branch = 0; branch < 3; ++branch) {
    const int left = (branch + 1) % 3;
    const int right = (branch + 2) % 3;
    const int j = challenge[branch];
    const int k = challenge[left];
    const int ell = challenge[right];
    const int numerator_test = (k + ell + 128) & 255;
    if (!numerator_test) continue;
    profile.mask |= static_cast<std::uint8_t>(1u << branch);
    const int first_residue = (j - k) & 255;
    const int second_residue = (j - ell) & 255;
    const int sum_residue = (k + ell) & 255;
    profile.deficit[branch] = static_cast<std::int16_t>(
        valuation_weight(first_residue) + valuation_weight(second_residue) -
        valuation_weight(numerator_test));

    u128 aggregate_square = 0;
    u128 aggregate_first = 0;
    u128 aggregate_half = 0;
    for (int embedding = 0; embedding < kEmbeddings; ++embedding) {
      const u64 numerator = cosine_upper[embedding][sum_residue];
      const u64 first = sine_lower[embedding][first_residue];
      const u64 second = sine_lower[embedding][second_residue];
      if (!first || !second) throw std::runtime_error("zero sine divisor");
      const u64 magnitude = divide_up(
          static_cast<u128>(numerator) * kScale * kScale,
          static_cast<u128>(first) * second);
      aggregate_square += multiply_fixed_up(magnitude, magnitude);
      aggregate_first += magnitude;
      aggregate_half += root_fixed_up(magnitude);
    }
    profile.coefficient[0 * 3 + branch] =
        root_fixed_up(divide_up(aggregate_square, kEmbeddings));
    profile.coefficient[1 * 3 + branch] =
        root_fixed_up(divide_up(aggregate_first, kEmbeddings));
    profile.coefficient[2 * 3 + branch] =
        root_fixed_up(divide_up(aggregate_half, kEmbeddings));
  }
  return profile;
}

}  // namespace

int main(int argc, char **argv) {
  try {
    if (argc != 3) {
      std::cerr << "usage: verify_local TRIG.bin LOCAL_PROFILES.tsv\n";
      return 2;
    }
    read_trig(argv[1]);
    auto certificate = read_profiles(argv[2]);
    std::size_t triples = 0;
    int maximum_local_deficit = std::numeric_limits<int>::min();
    std::array<int, 3> attaining_triple{0, 0, 0};
    int attaining_branch = -1;
    // Enumerate by the two positive gaps, unlike the source generator's
    // first-coordinate/vectorized layout.
    for (int gap_one = 1; gap_one < 255; ++gap_one) {
      for (int gap_two = 1; gap_one + gap_two < 256; ++gap_two) {
        for (int a = 0; a + gap_one + gap_two < 256; ++a) {
          const Profile profile = reconstruct(a, gap_one, gap_two);
          for (int branch = 0; branch < 3; ++branch) {
            if (!(profile.mask & (1u << branch))) continue;
            if (profile.deficit[branch] > maximum_local_deficit) {
              maximum_local_deficit = profile.deficit[branch];
              attaining_triple = {a, a + gap_one, a + gap_one + gap_two};
              attaining_branch = branch;
            }
          }
          auto found = certificate.find(profile);
          if (found == certificate.end())
            throw std::runtime_error("reconstructed profile absent from certificate");
          ++found->second;
          ++triples;
        }
      }
    }
    if (triples != kTriples) throw std::runtime_error("wrong triple count");
    if (maximum_local_deficit != 190)
      throw std::runtime_error("wrong maximum local deficit");
    std::size_t seen = 0;
    std::size_t minimum_multiplicity = std::numeric_limits<std::size_t>::max();
    std::size_t maximum_multiplicity = 0;
    for (const auto &[profile, count] : certificate) {
      if (!count) throw std::runtime_error("unattained certificate profile");
      ++seen;
      minimum_multiplicity = std::min(minimum_multiplicity, count);
      maximum_multiplicity = std::max(maximum_multiplicity, count);
    }
    std::cout << "all_triples_reconstructed=" << triples << '\n';
    std::cout << "unique_profiles_verified=" << seen << '\n';
    std::cout << "minimum_profile_multiplicity=" << minimum_multiplicity << '\n';
    std::cout << "maximum_profile_multiplicity=" << maximum_multiplicity << '\n';
    std::cout << "maximum_local_deficit=" << maximum_local_deficit << '\n';
    std::cout << "first_attaining_triple=" << attaining_triple[0] << ','
              << attaining_triple[1] << ',' << attaining_triple[2] << '\n';
    std::cout << "first_attaining_branch=" << attaining_branch << '\n';
    std::cout << "every_triple_maps_to_certificate=PROVED\n";
    std::cout << "every_certificate_profile_is_attained=PROVED\n";
    std::cout << "local_q40_moment_profiles=PROVED_BY_INDEPENDENT_DATAFLOW\n";
  } catch (const std::exception &error) {
    std::cerr << "error: " << error.what() << '\n';
    return 1;
  }
}
