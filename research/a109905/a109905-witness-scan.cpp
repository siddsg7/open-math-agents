#include <algorithm>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>

int main() {
    for (const uint64_t bound : {10000ULL, 100000ULL, 1000000ULL}) {
        const unsigned width = std::floor(std::pow(std::log(bound), 2));
        const uint64_t limit = 2 * width * bound;
        std::vector<bool> composite(limit + 1);
        composite[0] = composite[1] = true;
        for (uint64_t prime = 2; prime * prime <= limit; ++prime) {
            if (composite[prime]) continue;
            for (uint64_t multiple = prime * prime; multiple <= limit; multiple += prime) {
                composite[multiple] = true;
            }
        }
        std::vector<uint64_t> counts(width + 2);
        for (uint64_t n = bound / 2 + 1; n <= bound; ++n) {
            unsigned witnesses = 0;
            for (uint64_t k = width; k <= 2 * width; ++k) {
                witnesses += !composite[k * (n - k) + 1];
            }
            ++counts[witnesses];
        }
        uint64_t sum = 0;
        uint64_t sum_squared = 0;
        for (uint64_t i = 1; i < counts.size(); ++i) {
            sum += i * counts[i];
            sum_squared += i * i * counts[i];
        }
        std::cout << "X=" << bound << " K=" << width << " trials=" << bound / 2
                  << " without_window_witness=" << counts.front()
                  << " sum=" << sum << " sum_squared=" << sum_squared << '\n';
    }
}
