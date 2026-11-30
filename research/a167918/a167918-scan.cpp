#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

std::vector<uint32_t> odd_primes(uint64_t limit) {
    std::vector<bool> composite(limit + 1);
    std::vector<uint32_t> result;
    for (uint64_t p = 3; p <= limit; p += 2) {
        if (composite[p]) continue;
        result.push_back(uint32_t(p));
        if (p <= limit / p) {
            for (uint64_t n = p * p; n <= limit; n += 2 * p) composite[n] = true;
        }
    }
    return result;
}

struct Midpoints {
    std::vector<uint32_t> ordered;
    std::vector<uint64_t> bits;
    uint32_t last_prime = 2;

    bool contains(uint64_t center) const {
        return bits[center / 64] & (uint64_t{1} << (center % 64));
    }

    uint64_t index_of(uint64_t center) const {
        const auto it = std::lower_bound(ordered.begin(), ordered.end(), center);
        if (it == ordered.end() || *it != center) throw std::logic_error("midpoint not in index");
        return uint64_t(it - ordered.begin()) + 2;
    }
};

Midpoints sieve(uint32_t limit) {
    const auto base = odd_primes(uint64_t(std::sqrt(limit)) + 1);
    constexpr uint64_t block = uint64_t{1} << 20;
    Midpoints result;
    result.bits.resize(uint64_t(limit) / 64 + 1);
    result.ordered.reserve(size_t(1.08 * limit / std::log(limit)));
    std::vector<uint8_t> composite(block);
    for (uint64_t left = 3; left <= limit; left += 2 * block) {
        const auto count = std::min(block, (limit - left) / 2 + 1);
        const auto right = left + 2 * (count - 1);
        std::fill_n(composite.begin(), count, 0);
        for (const uint64_t p : base) {
            if (p * p > right) break;
            auto start = std::max(p * p, ((left + p - 1) / p) * p);
            if (!(start % 2)) start += p;
            for (uint64_t offset = (start - left) / 2; offset < count; offset += p) {
                composite[offset] = 1;
            }
        }
        for (uint64_t i = 0; i < count; ++i) {
            if (composite[i]) continue;
            const uint64_t next = left + 2 * i;
            if (result.last_prime >= 3) {
                const uint64_t midpoint = (result.last_prime + next) / 2;
                result.ordered.push_back(uint32_t(midpoint));
                result.bits[midpoint / 64] |= uint64_t{1} << (midpoint % 64);
            }
            result.last_prime = uint32_t(next);
        }
    }
    return result;
}

uint64_t mulmod(uint64_t a, uint64_t b, uint64_t n) {
    return uint64_t((__uint128_t(a) * b) % n);
}

uint64_t powmod(uint64_t b, uint64_t e, uint64_t n) {
    uint64_t out = 1;
    while (e) {
        if (e & 1) out = mulmod(out, b, n);
        e >>= 1;
        if (e) b = mulmod(b, b, n);
    }
    return out;
}

bool prime(uint64_t n) {
    if (n < 2) return false;
    for (const uint64_t q : {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37}) {
        if (n % q == 0) return n == q;
    }
    uint64_t odd = n - 1;
    int twos = 0;
    while (!(odd & 1)) { odd >>= 1; ++twos; }
    for (const uint64_t witness : {2, 325, 9375, 28178, 450775, 9780504, 1795265022}) {
        if (witness % n == 0) continue;
        uint64_t residue = powmod(witness % n, odd, n);
        if (residue == 1 || residue == n - 1) continue;
        for (int j = 1; j < twos && residue != n - 1; ++j) residue = mulmod(residue, residue, n);
        if (residue != n - 1) return false;
    }
    return true;
}

uint64_t radius_if_midpoint(uint64_t center) {
    if (prime(center)) return 0;
    for (uint64_t radius = center % 2 ? 2 : 1; radius < center - 1; radius += 2) {
        const bool left = prime(center - radius);
        const bool right = prime(center + radius);
        if (left || right) return left && right ? radius : 0;
    }
    return 0;
}

struct Witness {
    uint64_t count = 0;
    uint64_t index = 0;
    uint64_t source_sum = 0;
    uint64_t target_index = 0;
};

int main(int argc, char** argv) {
    const auto limit = argc > 1 ? std::stoull(argv[1]) : (uint64_t{1} << 31) - 1;
    const auto sources = argc > 2 ? std::stoull(argv[2]) : 1000000;
    const auto bound = argc > 3 ? std::stoull(argv[3]) : 4096;
    if (limit < 17 || limit > UINT32_MAX || sources < 1 || bound < 6 || bound > 100000000) {
        throw std::invalid_argument("use limit in [17,2^32-1], positive sources, and multiplier cutoff 6..100000000");
    }
    const auto midpoint = sieve(uint32_t(limit));
    if (sources - 1 > midpoint.ordered.size()) throw std::invalid_argument("sieve must cover all source pairs");
    std::cout << "primes " << midpoint.ordered.size() + 2 << " last " << midpoint.last_prime << '\n';
    std::map<uint64_t, Witness> histogram;
    histogram[6] = {1, 1, 5, 6};
    uint64_t missing = 0;
    uint64_t fallbacks = 0;
    uint64_t checksum = 14695981039346656037ULL;
    auto incorporate = [&](uint64_t value) {
        for (int byte = 0; byte < 8; ++byte) {
            checksum ^= (value >> (8 * byte)) & 255;
            checksum *= 1099511628211ULL;
        }
    };
    incorporate(5);
    incorporate(6);
    for (uint64_t index = 2; index <= sources; ++index) {
        const uint64_t source = midpoint.ordered[index - 2];
        uint64_t found = 0;
        uint64_t target_index = 0;
        for (uint64_t r = 2; r <= bound; ++r) {
            const uint64_t target = r * source;
            if (target <= midpoint.last_prime) {
                if (!midpoint.contains(target)) continue;
                target_index = midpoint.index_of(target);
            } else {
                ++fallbacks;
                if (!radius_if_midpoint(target)) continue;
            }
            found = r;
            auto& entry = histogram[r];
            if (entry.count++ == 0) {
                entry.index = index;
                entry.source_sum = 2 * source;
                entry.target_index = target_index;
            }
            break;
        }
        incorporate(2 * source);
        incorporate(found);
        if (!found) ++missing;
    }
    std::cout << "sources " << sources << " missing " << missing << " through " << bound
              << " fallback_queries " << fallbacks << " fnv1a " << checksum << '\n';
    std::cout << "ratio count first_n source_p source_q target_p target_q target_k_or_0\n";
    for (const auto& [r, e] : histogram) {
        const uint64_t x = e.source_sum / 2;
        const uint64_t y = r * e.source_sum / 2;
        const uint64_t left = e.index == 1 ? 2 : x - radius_if_midpoint(x);
        const uint64_t right = e.index == 1 ? 3 : x + radius_if_midpoint(x);
        const uint64_t h = radius_if_midpoint(y);
        if (!h || (e.index != 1 && left == right)) throw std::logic_error("witness replay failed");
        std::cout << r << ' ' << e.count << ' ' << e.index << ' '
                  << left << ' ' << right << ' ' << y - h << ' ' << y + h << ' '
                  << e.target_index << '\n';
    }
}
