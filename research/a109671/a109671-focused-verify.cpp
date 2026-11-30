#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>

int main(int argc, char** argv) {
    const auto exponent = argc > 1 ? std::stoul(argv[1]) : 31;
    if (exponent < 3 || exponent > 32) throw std::invalid_argument("use a limit exponent in [3,32]");
    const uint64_t limit = uint64_t{1} << exponent;
    std::vector<uint32_t> odd(limit / 4);
    odd[0] = 1;
    std::vector<uint64_t> first(200001);
    first[1] = 1;
    std::map<uint32_t, uint64_t> centers;
    std::map<uint32_t, uint64_t> powers{{1, 1}};
    std::array<uint32_t, 3> window{0, 0, 1};
    bool possible_start = false;
    uint64_t debt = 0;
    uint64_t sum = 1;
    uint32_t largest = 1;
    uint64_t largest_at = 1;
    for (uint64_t index = 2; index < limit; ++index) {
        uint64_t core = index / 2;
        while ((core % 2) == 0) core /= 2;
        const uint32_t center = odd[core / 2];
        uint32_t value = center;
        if (index % 2) {
            const uint32_t previous = window[1];
            const uint64_t next =
                previous > center ? previous - center : uint64_t{previous} + center;
            if (next > std::numeric_limits<uint32_t>::max()) {
                throw std::overflow_error("recurrence exceeds 32 bits");
            }
            value = static_cast<uint32_t>(next);
            if (index / 2 < odd.size()) odd[index / 2] = value;
            if ((value & (value - 1)) == 0) powers.try_emplace(value, index);
        }
        if (value < first.size() && !first[value]) first[value] = index;
        if (value > largest) { largest = value; largest_at = index; }
        if (index % 6 == 3 && possible_start && window[0] + 1 == window[1] &&
            window[1] == window[2] && value == uint64_t{2} * window[1]) {
            centers.try_emplace(window[1], index - 3);
        }
        if (index % 6 == 0) possible_start = debt == 0;
        const uint64_t carried = debt > value ? debt - value : 0;
        debt = std::max(carried, uint64_t{2} * value - 2);
        sum += value;
        window = {window[1], window[2], value};
    }
    const auto first_missing = std::find(first.begin() + 1, first.end(), 0) - first.begin();
    std::cout << "first_missing " << first_missing << " maximum " << largest << " at "
              << largest_at << " checksum " << sum << '\n';
    for (auto [p, n] : powers) std::cout << "power " << p << ' ' << n << '\n';
    for (auto [p, n] : centers) std::cout << "focusing " << p << ' ' << n << '\n';
}
