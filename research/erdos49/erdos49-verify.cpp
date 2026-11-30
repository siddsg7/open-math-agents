#include <algorithm>
#include <bit>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

std::vector<uint32_t> odd_divisors(uint64_t limit) {
    std::vector<uint32_t> primes;
    for (uint32_t n = 3; n <= limit; n += 2) {
        bool prime = true;
        for (const auto p : primes) {
            if (uint64_t(p)*p > n) break;
            if (n % p == 0) { prime = false; break; }
        }
        if (prime) primes.push_back(n);
    }
    return primes;
}

size_t tail_position(const std::vector<uint32_t>& tails, uint32_t phi, uint32_t hint) {
    if (hint == UINT32_MAX) {
        return size_t(std::lower_bound(tails.begin(), tails.end(), phi) - tails.begin());
    }
    const size_t middle = hint;
    size_t low, high;
    if (tails[middle] < phi) {
        low = middle + 1;
        for (size_t step = 1;; step *= 2) {
            high = std::min(middle + step, tails.size() - 1);
            if (tails[high] >= phi) break;
            low = high + 1;
        }
    } else {
        high = middle;
        for (size_t step = 1;; step *= 2) {
            low = step >= middle ? 0 : middle - step;
            if (low == 0 || tails[low - 1] < phi) break;
            high = low;
        }
    }
    return size_t(std::lower_bound(tails.begin() + low, tails.begin() + high, phi) - tails.begin());
}

int main(int argc, char** argv) {
    const uint64_t limit = argc > 1 ? std::stoull(argv[1]) : 1000000000;
    const uint64_t checkpoint = argc > 2 ? std::stoull(argv[2]) : 100000000;
    if (limit < 2 || limit > UINT32_MAX || checkpoint == 0) {
        throw std::invalid_argument("use limit in [2,2^32-1] and a positive checkpoint stride");
    }
    const auto primes = odd_divisors(uint64_t(std::sqrt(limit)) + 1);
    constexpr uint64_t block_size = uint64_t{1} << 20;
    std::vector<uint16_t> least(block_size / 2);
    std::vector<uint32_t> odd_phi(limit / 4 + 1);
    odd_phi[0] = 1;
    std::vector<uint32_t> tails;
    tails.reserve(size_t(1.1 * limit / std::log(limit)));
    std::vector<uint32_t> hint((limit >> 8) + 1, UINT32_MAX);
    uint64_t pi = 0, top_composites = 0, latest_top = 0, lowered = 0, latest_lowered = 0;
    uint64_t sum = 0, checksum = 14695981039346656037ULL;
    for (uint64_t start = 1; start <= limit; start += block_size) {
        const uint64_t end = std::min(limit, start + block_size - 1);
        std::fill(least.begin(), least.end(), 0);
        for (const uint64_t p : primes) {
            if (p*p > end) break;
            uint64_t first = std::max(p*p, ((start + p - 1) / p) * p);
            if ((first & 1) == 0) first += p;
            for (uint64_t n = first; n <= end; n += 2*p) {
                auto& factor = least[(n - start)/2];
                if (!factor) factor = uint16_t(p);
            }
        }
        for (uint64_t n = start; n <= end; ++n) {
            uint32_t phi;
            bool prime = false;
            if (n == 1) {
                phi = 1;
            } else if ((n & 1) == 0) {
                const auto exponent = std::countr_zero(n);
                const auto odd = n >> exponent;
                phi = odd_phi[odd / 2] << (exponent - 1);
                prime = n == 2;
            } else {
                const uint32_t divisor = least[(n - start) / 2];
                prime = divisor == 0;
                if (prime) {
                    phi = uint32_t(n - 1);
                } else {
                    const uint64_t quotient = n / divisor;
                    const uint32_t factor = quotient % divisor == 0 ? divisor : divisor - 1;
                    phi = odd_phi[quotient / 2] * factor;
                }
                if (n <= limit / 2) odd_phi[n / 2] = phi;
            }
            sum += phi;
            checksum = (checksum ^ phi) * 1099511628211ULL;
            pi += prime;
            const uint32_t old_top = tails.empty() ? 0 : tails.back();
            if (phi > old_top) {
                tails.push_back(phi);
            } else {
                auto& saved = hint[phi >> 8];
                const auto pos = tail_position(tails, phi, saved);
                tails[pos] = phi;
                saved = uint32_t(pos);
            }
            if (n >= 2 && tails.size() != pi) {
                std::cout << "counterexample " << n << ' ' << phi << ' ' << tails.size() << ' ' << pi << '\n';
                return 1;
            }
            if (n >= 4 && !prime && tails.back() == phi) {
                ++top_composites;
                latest_top = n;
                if (phi < old_top) {
                    ++lowered;
                    latest_lowered = n;
                }
            }
            if (n % checkpoint == 0 || n == limit) {
                std::cout << "through " << n << " lis " << tails.size() << " primes " << pi
                          << " top " << tails.back() << " composite_top " << top_composites
                          << " last_at " << latest_top << " lowered_top " << lowered
                          << " last_lowered_at " << latest_lowered << " phi_sum " << sum
                          << " phi_checksum " << checksum << std::endl;
            }
        }
    }
}
