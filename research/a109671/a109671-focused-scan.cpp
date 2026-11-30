#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <map>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>

class OddValues {
    static constexpr uint16_t overflow = std::numeric_limits<uint16_t>::max();
    std::vector<uint16_t> small;
    std::unordered_map<uint32_t, uint32_t> large;
public:
    explicit OddValues(uint32_t count) : small(count) { small[0] = 1; }

    uint32_t at(uint32_t index) const {
        const auto value = small[index];
        return value == overflow ? large.at(index) : value;
    }

    void append_if_needed(uint32_t index, uint32_t value) {
        if (index >= small.size()) return;
        if (value >= overflow) {
            small[index] = overflow;
            large.emplace(index, value);
        } else {
            small[index] = uint16_t(value);
        }
    }

    unsigned long exceptional_count() const { return large.size(); }
};

struct Power {
    uint64_t first = 0;
    uint64_t left_unit = 0;
    uint64_t right_unit = 0;
    uint64_t equal = 0;
};

uint32_t calculate(uint32_t previous, uint32_t center) {
    if (previous > center) return previous - center;
    if (center > std::numeric_limits<uint32_t>::max() - previous) {
        throw std::overflow_error("recurrence exceeds 32 bits");
    }
    return previous + center;
}

int main(int argc, char** argv) {
    const auto power = argc > 1 ? std::stoul(argv[1]) : 31;
    if (power < 3 || power > 32) throw std::invalid_argument("use a limit exponent in [3,32]");
    const uint64_t limit = uint64_t{1} << power;
    const auto end = uint32_t((limit - 2) / 2);
    OddValues values(uint32_t(limit / 4 + 1));
    std::array<Power, 32> powers{};
    powers[0].first = 1;
    std::vector<uint64_t> first(200001);
    first[1] = 1;
    uint32_t maximal = 1;
    uint64_t maximal_at = 1;
    std::array<uint32_t, 3> max_residue{0, 1, 0};
    uint64_t prefix_sum = 1;
    uint64_t focusing_max = 3;
    uint32_t prior_odd = 1;
    uint32_t pending_multiplier = 0;
    std::map<uint32_t, uint64_t> focusing_centers;
    auto consume = [&](uint32_t value) {
        prefix_sum += value;
        focusing_max = std::max(focusing_max, prefix_sum + uint64_t{2} * value);
    };
    for (uint32_t k = 1; k <= end; ++k) {
        const uint64_t index = uint64_t{2} * k + 1;
        const uint32_t center = values.at(k >> (std::countr_zero(k) + 1));
        const uint32_t next = calculate(prior_odd, center);
        if (pending_multiplier && center == pending_multiplier && next == uint64_t{2} * pending_multiplier) {
            focusing_centers.try_emplace(pending_multiplier, index - 3);
        }
        pending_multiplier =
            k % 3 == 0 && center > 1 && focusing_max <= prefix_sum + 2 && next == center + 1
            ? next : 0;
        consume(center);
        consume(next);
        values.append_if_needed(k, next);
        if (next < first.size() && !first[next]) first[next] = index;
        if (std::has_single_bit(next)) {
            Power& hit = powers[std::countr_zero(next)];
            if (!hit.first) hit.first = index;
            if (prior_odd == 1 && center + 1 == next && !hit.left_unit) hit.left_unit = index;
            if (center == 1 && prior_odd == next + 1 && !hit.right_unit) hit.right_unit = index;
            if (center == prior_odd && !hit.equal) hit.equal = index;
        }
        prior_odd = next;
        if (next > maximal) { maximal = next; maximal_at = index; }
        max_residue[index % 3] = std::max(max_residue[index % 3], next);
        if (std::has_single_bit(index + 1)) {
            const auto first_missing = std::find(first.begin() + 1, first.end(), 0) - first.begin();
            std::cout << "prefix " << index << " first_missing " << first_missing
                      << " max " << maximal << " at " << maximal_at
                      << " max_odd_index_residues " << max_residue[0] << ' ' << max_residue[1]
                      << ' ' << max_residue[2] << '\n' << std::flush;
        }
    }
    for (int exponent = 0; exponent < int(powers.size()); ++exponent) {
        const Power& hit = powers[exponent];
        if (!hit.first) continue;
        std::cout << "power " << exponent << ' ' << hit.first << ' ' << hit.left_unit << ' '
                  << hit.right_unit << ' ' << hit.equal << '\n';
    }
    for (auto [multiplier, center] : focusing_centers) {
        std::cout << "focusing " << multiplier << ' ' << center << '\n';
    }
    std::cout << "large_stored " << values.exceptional_count() << ' ' << "checksum " << prefix_sum << '\n';
}
