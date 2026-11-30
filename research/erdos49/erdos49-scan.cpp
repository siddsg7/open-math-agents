#include <algorithm>
#include <bit>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

class TailSet {
    static constexpr uint64_t absent = UINT64_MAX;
    std::vector<std::vector<uint64_t>> levels;

    uint64_t successor(unsigned level, uint64_t key) const {
        const auto& words = levels[level];
        uint64_t index = key / 64;
        if (index >= words.size()) return absent;
        const uint64_t masked = words[index] & (UINT64_MAX << (key % 64));
        if (masked) return 64 * index + std::countr_zero(masked);
        if (level + 1 >= levels.size()) return absent;
        index = successor(level + 1, index + 1);
        return index == absent ? absent : 64 * index + std::countr_zero(words[index]);
    }

    void set_bit(uint64_t key, bool present) {
        for (auto& words : levels) {
            const uint64_t index = key / 64;
            auto& word = words[index];
            const bool nonempty = word != 0;
            const uint64_t bit = uint64_t{1} << (key % 64);
            if (present) word |= bit;
            else word &= ~bit;
            if (nonempty == (word != 0)) return;
            key = index;
        }
    }

public:
    uint64_t size = 0;
    uint64_t last = 0;

    explicit TailSet(uint64_t max_key) {
        uint64_t words = max_key / 64 + 1;
        for (;;) {
            levels.emplace_back(words);
            if (words == 1) break;
            words = (words + 63) / 64;
        }
    }

    void push(uint64_t key) {
        if (!size || key > last) {
            set_bit(key, true);
            ++size;
            last = key;
            return;
        }
        const uint64_t found = successor(0, key);
        if (found == absent) throw std::logic_error("missing occupied tail");
        if (found == key) return;
        set_bit(found, false);
        set_bit(key, true);
        if (found == last) last = key;
    }
};

std::vector<uint32_t> small_odd_primes(uint64_t limit) {
    std::vector<uint32_t> primes;
    std::vector<bool> composite(limit + 1);
    for (uint64_t p = 3; p <= limit; p += 2) {
        if (composite[p]) continue;
        primes.push_back(uint32_t(p));
        for (uint64_t n = p*p; n <= limit; n += 2*p) composite[n] = true;
    }
    return primes;
}

int main(int argc, char** argv) {
    const uint64_t limit = argc > 1 ? std::stoull(argv[1]) : 1000000000;
    const uint64_t checkpoint = argc > 2 ? std::stoull(argv[2]) : 100000000;
    if (limit < 2 || limit > UINT32_MAX || checkpoint == 0) {
        throw std::invalid_argument("use limit in [2,2^32-1] and a positive checkpoint stride");
    }
    constexpr uint64_t block_size = uint64_t{1} << 18;
    const auto primes = small_odd_primes(uint64_t(std::sqrt(limit)) + 1);
    std::vector<uint32_t> value(block_size), remainder(block_size);
    TailSet tails(limit / 2);
    uint64_t prime_count = 0, composite_top = 0, last_composite_top = 0;
    uint64_t composite_lowered_top = 0, last_lowered_top = 0;
    uint64_t sum_of_totients = 0, checksum = 14695981039346656037ULL;
    for (uint64_t left = 1; left <= limit; left += block_size) {
        const uint64_t length = std::min(block_size, limit - left + 1);
        const uint64_t right = left + length - 1;
        for (uint64_t i = 0; i < length; ++i) {
            const uint32_t n = uint32_t(left + i);
            value[i] = n - (n % 2 == 0 ? n / 2 : 0);
            remainder[i] = n >> std::countr_zero(n);
        }
        for (const uint32_t p : primes) {
            if (uint64_t(p)*p > right) break;
            const uint64_t first = ((left + p - 1)/p) * p;
            for (uint64_t i = first - left; i < length; i += p) {
                value[i] -= value[i] / p;
                uint32_t rest = remainder[i] / p;
                while (rest % p == 0) rest /= p;
                remainder[i] = rest;
            }
        }
        for (uint64_t i = 0; i < length; ++i) {
            const uint64_t n = left + i;
            uint32_t phi = value[i];
            if (remainder[i] > 1) phi -= phi / remainder[i];
            sum_of_totients += phi;
            checksum = (checksum ^ phi) * 1099511628211ULL;
            const bool prime = n >= 2 && phi == n - 1;
            if (prime) ++prime_count;
            const uint64_t before = tails.last;
            tails.push(phi / 2);
            if (n >= 2 && tails.size != prime_count) {
                std::cout << "counterexample " << n << ' ' << phi << ' '
                          << tails.size << ' ' << prime_count << '\n';
                return 1;
            }
            if (n >= 4 && !prime && tails.last == phi / 2) {
                ++composite_top;
                last_composite_top = n;
                if (tails.last < before) {
                    ++composite_lowered_top;
                    last_lowered_top = n;
                }
            }
            if (n % checkpoint == 0 || n == limit) {
                std::cout << "through " << n << " lis " << tails.size << " primes " << prime_count
                          << " top " << (tails.last ? tails.last * 2 : 1) << " composite_top " << composite_top
                          << " last_at " << last_composite_top << " lowered_top " << composite_lowered_top
                          << " last_lowered_at " << last_lowered_top << " phi_sum " << sum_of_totients
                          << " phi_checksum " << checksum << std::endl;
            }
        }
    }
}
