#include <bit>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

class OddPrimeTable {
    uint64_t max_index;
    std::vector<uint64_t> words;

    void remove(uint64_t index) {
        words[index / 64] &= ~(uint64_t{1} << (index % 64));
    }

public:
    explicit OddPrimeTable(uint64_t limit)
        : max_index((limit - 1) / 2), words(max_index / 64 + 1, UINT64_MAX) {
        remove(0);
        for (uint64_t i = max_index + 1; i < words.size() * 64; ++i) remove(i);
        for (uint64_t n = 3; n <= limit / n; n += 2) {
            if (!is_odd_prime(n)) continue;
            for (uint64_t i = (n * n) / 2; i <= max_index; i += n) remove(i);
        }
    }

    bool is_odd_prime(uint64_t n) const {
        const uint64_t index = n / 2;
        return (n % 2) && index <= max_index &&
               (words[index / 64] & (uint64_t{1} << (index % 64)));
    }

    uint64_t next(uint64_t n) const {
        const uint64_t first = (n + 1) / 2;
        uint64_t i = first / 64;
        if (i >= words.size()) return 0;
        uint64_t word = words[i] & (UINT64_MAX << (first % 64));
        while (!word && ++i < words.size()) word = words[i];
        return word ? 2 * (64 * i + std::countr_zero(word)) + 1 : 0;
    }

    uint64_t previous(uint64_t n) const {
        const uint64_t first = (n - 2) / 2;
        uint64_t i = first / 64;
        const uint64_t mask = UINT64_MAX >> (63 - first % 64);
        uint64_t word = words[i] & mask;
        while (!word && i) word = words[--i];
        return word ? 2 * (64 * i + 63 - std::countl_zero(word)) + 1 : 0;
    }

    uint64_t count() const {
        uint64_t result = 1;
        for (uint64_t word : words) result += std::popcount(word);
        return result;
    }
};

bool trial_prime(uint64_t n, const std::vector<uint64_t>& factors) {
    if (n < 2) return false;
    for (auto p : factors) {
        if (p * p > n) return true;
        if (n % p == 0) return false;
    }
    return true;
}

std::vector<uint64_t> trial_factors(uint64_t limit) {
    std::vector<uint64_t> primes{2};
    for (uint64_t p = 3; p <= limit; p += 2) {
        if (trial_prime(p, primes)) primes.push_back(p);
    }
    return primes;
}

bool bracket_by_trial(uint64_t middle, const std::vector<uint64_t>& factors) {
    if (trial_prime(middle, factors)) return false;
    uint64_t below = middle - 1;
    while (!trial_prime(below, factors)) --below;
    uint64_t above = middle + 1;
    while (!trial_prime(above, factors)) ++above;
    return above - middle == middle - below;
}

int main(int argc, char** argv) {
    const uint64_t limit = argc > 1 ? std::stoull(argv[1]) : (uint64_t{1} << 31) - 1;
    const uint64_t sources = argc > 2 ? std::stoull(argv[2]) : 1000000;
    const uint64_t cutoff = argc > 3 ? std::stoull(argv[3]) : 4096;
    if (limit < 17 || limit > UINT32_MAX || sources < 1 || cutoff < 6 || cutoff > 100000) {
        throw std::invalid_argument("use limit in [17,2^32-1], positive sources, and cutoff 6..100000");
    }
    const OddPrimeTable table(limit);
    const uint64_t last = table.previous(limit + 1);
    const auto divisors = trial_factors(uint64_t(std::sqrt(2 * cutoff * limit)) + 1);
    std::cout << "primes " << table.count() << " last " << last << '\n';
    std::map<uint64_t, std::pair<uint64_t, uint64_t>> counts{{6, {1, 1}}};
    uint64_t missing = 0, outside = 0, checksum = 14695981039346656037ULL;
    auto summarize = [&](uint64_t value) {
        for (int i = 0; i < 8; ++i, value >>= 8) checksum = (checksum ^ (value & 255)) * 1099511628211ULL;
    };
    summarize(5);
    summarize(6);
    uint64_t p = 3;
    for (uint64_t index = 2; index <= sources; ++index) {
        const uint64_t q = table.next(p);
        if (!q) throw std::invalid_argument("sieve must contain all source pairs");
        const uint64_t center = (p + q) / 2;
        p = q;
        uint64_t answer = 0;
        for (uint64_t r = 2; r <= cutoff; ++r) {
            const uint64_t target = r * center;
            bool attained;
            if (target <= last) {
                attained = false;
                if (!table.is_odd_prime(target)) {
                    const uint64_t left = table.previous(target);
                    const uint64_t right = table.next(target);
                    attained = right && (left + right == 2 * target);
                }
            } else {
                ++outside;
                attained = bracket_by_trial(target, divisors);
            }
            if (!attained) continue;
            answer = r;
            auto& [count, first] = counts[r];
            if (count++ == 0) first = index;
            break;
        }
        summarize(2 * center);
        summarize(answer);
        if (!answer) ++missing;
    }
    std::cout << "sources " << sources << " missing " << missing << " through " << cutoff
              << " fallback_queries " << outside << " fnv1a " << checksum << '\n';
    std::cout << "ratio count first_n\n";
    for (const auto& [ratio, values] : counts) {
        std::cout << ratio << ' ' << values.first << ' ' << values.second << '\n';
    }
}
