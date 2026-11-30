#include <algorithm>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string_view>
#include <vector>

namespace {
uint64_t multiply_mod(uint64_t a, uint64_t b, uint64_t n) {
    return static_cast<__uint128_t>(a) * b % n;
}

uint64_t power_mod(uint64_t a, uint64_t exponent, uint64_t n) {
    uint64_t product = 1;
    for (; exponent > 0; exponent >>= 1) {
        if (exponent & 1) product = multiply_mod(product, a, n);
        a = multiply_mod(a, a, n);
    }
    return product;
}

bool is_prime(uint64_t n) {
    if (n % 2 == 0) return n == 2;
    if (n < 3) return false;
    for (unsigned prime : {3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37}) {
        if (n % prime == 0) return n == prime;
    }
    uint64_t odd = n - 1;
    unsigned twos = 0;
    while (odd % 2 == 0) {
        odd /= 2;
        ++twos;
    }
    for (uint64_t base : {2ULL, 325ULL, 9375ULL, 28178ULL, 450775ULL, 9780504ULL, 1795265022ULL}) {
        if (base % n == 0) continue;
        uint64_t power = power_mod(base % n, odd, n);
        if (power == 1 || power == n - 1) continue;
        bool passed = false;
        for (unsigned i = 1; i < twos; ++i) {
            power = multiply_mod(power, power, n);
            if (power == n - 1) {
                passed = true;
                break;
            }
        }
        if (!passed) return false;
    }
    return true;
}

uint64_t integer_sqrt(uint64_t n) {
    uint64_t root = std::sqrt(static_cast<long double>(n));
    while ((root + 1) <= n / (root + 1)) ++root;
    while (root > 0 && root > n / root) --root;
    return root;
}

std::vector<uint32_t> base_primes(uint64_t limit) {
    std::vector<bool> composite(limit / 2 + 1);
    for (uint64_t prime = 3; prime * prime <= limit; prime += 2) {
        if (composite[prime / 2]) continue;
        for (uint64_t n = prime * prime; n <= limit; n += 2 * prime) composite[n / 2] = true;
    }
    std::vector<uint32_t> primes;
    for (uint64_t prime = 3; prime <= limit; prime += 2) {
        if (!composite[prime / 2]) primes.push_back(prime);
    }
    return primes;
}

void window(uint64_t lower, uint64_t upper, const std::vector<uint32_t>& base, bool verify_all,
            std::ostream* prime_output = nullptr) {
    const uint64_t start = lower | 1;
    std::vector<bool> composite((upper - start) / 2 + 1);
    for (uint64_t prime : base) {
        if (prime * prime > upper) break;
        uint64_t n = std::max(prime * prime, ((start + prime - 1) / prime) * prime);
        if (n % 2 == 0) n += prime;
        for (; n <= upper; n += 2 * prime) composite[(n - start) / 2] = true;
    }
    auto verify = [&](uint64_t from, uint64_t until) {
        for (uint64_t n = from; n <= until; n += 2) {
            if (is_prime(n) == composite[(n - start) / 2]) {
                throw std::runtime_error("segmented sieve disagrees with Miller–Rabin");
            }
        }
    };
    if (verify_all) {
        verify(start, upper);
    } else {
        for (uint64_t sample : {uint64_t{0}, (upper - start) / 2, upper - start - 9999}) {
            sample += sample % 2;
            verify(start + sample, std::min(upper, start + sample + 9998));
        }
    }

    struct Counts {
        uint64_t positive = 0, negative = 0, tie = 0, greater_gap = 0, smaller_gap = 0;
    } counts[4];
    uint64_t position = 0;
    uint64_t last[3] = {};
    for (uint64_t n = start; n <= upper; n += 2) {
        if (composite[(n - start) / 2]) continue;
        if (prime_output) prime_output->write(reinterpret_cast<const char*>(&n), sizeof(n));
        if (position >= 3) {
            auto& phase = counts[(position - 3) % 4];
            const auto left = static_cast<__uint128_t>(last[0]) * n;
            const auto right = static_cast<__uint128_t>(last[1]) * last[2];
            if (left == right) throw std::runtime_error("zero determinant");
            if (left > right) ++phase.positive;
            else ++phase.negative;
            const uint64_t first_gap = last[1] - last[0];
            const uint64_t last_gap = n - last[2];
            if (last_gap == first_gap) ++phase.tie;
            else if (last_gap > first_gap) ++phase.greater_gap;
            else ++phase.smaller_gap;
        }
        last[0] = last[1];
        last[1] = last[2];
        last[2] = n;
        ++position;
    }
    for (size_t phase = 0; phase < 4; ++phase) {
        const auto& c = counts[phase];
        std::cout << lower << ',' << upper << ',' << position << ',' << phase << ','
                  << c.positive << ',' << c.negative << ',' << c.tie << ','
                  << c.greater_gap << ',' << c.smaller_gap << '\n';
    }
}
}  // namespace

int main(int argc, char** argv) {
    const bool verify_largest = (argc == 2 || argc == 3) &&
                                std::string_view(argv[1]) == "--verify-largest-window";
    const bool verify_export = argc == 4 && std::string_view(argv[1]) == "--verify-largest-primes";
    const bool export_primes = verify_export || (argc == 4 && std::string_view(argv[1]) == "--largest-primes");
    if (argc != 1 && !verify_largest && !export_primes) {
        std::cerr << "Usage: windows [--verify-largest-window [prime-file] | "
                     "--largest-primes prime-file windows | --verify-largest-primes prime-file windows]\n";
        return 2;
    }
    constexpr uint64_t width = 100000000;
    const std::vector<uint64_t> starts = {1000000000ULL, 1000000000000ULL, 1000000000000000ULL,
                                         10000000000000000ULL, 100000000000000000ULL,
                                         1000000000000000000ULL};
    const uint64_t window_count = export_primes ? std::stoull(argv[3]) : 1;
    if (window_count < 1 || window_count > 100) throw std::runtime_error("expected 1 to 100 windows");
    const auto base = base_primes(integer_sqrt(starts.back() + width * window_count - 1));
    std::cout << "lower,upper,primes,phase,positive,negative,outer_tie,outer_increase,outer_decrease\n";
    if (verify_largest || export_primes) {
        std::ofstream prime_output;
        if (argc >= 3) {
            prime_output.exceptions(std::ios::failbit | std::ios::badbit);
            prime_output.open(argv[2], std::ios::binary);
        }
        for (uint64_t i = 0; i < window_count; ++i) {
            const uint64_t start = starts.back() + width * i;
            window(start, start + width - 1, base, verify_largest || verify_export,
                   argc >= 3 ? &prime_output : nullptr);
        }
        if (prime_output.is_open()) prime_output.close();
    } else {
        for (const auto start : starts) window(start, start + width - 1, base, false);
    }
}
