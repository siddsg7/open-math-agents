#include <algorithm>
#include <bit>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>

namespace {
constexpr uint64_t prime = 2281701377;
constexpr uint64_t generator = 3;

uint64_t power(uint64_t x, size_t n) {
    uint64_t result = 1;
    for (; n > 0; n >>= 1) {
        if (n % 2) result = result * x % prime;
        x = x * x % prime;
    }
    return result;
}

void transform(std::vector<uint32_t>& values, uint64_t base) {
    const size_t n = values.size();
    for (size_t i = 1, rev = 0; i < n; ++i) {
        size_t bit = n / 2;
        while (rev & bit) {
            rev ^= bit;
            bit /= 2;
        }
        rev ^= bit;
        if (i < rev) std::swap(values[i], values[rev]);
    }

    for (size_t width = 2; width <= n; width *= 2) {
        const size_t half = width / 2;
        const uint64_t step = power(base, (prime - 1) / width);
        for (size_t start = 0; start < n; start += width) {
            uint64_t factor = 1;
            for (size_t j = start; j < start + half; ++j) {
                const uint64_t a = values[j];
                const uint64_t b = values[j + half] * factor % prime;
                values[j] = a + b < prime ? a + b : a + b - prime;
                values[j + half] = a >= b ? a - b : a + prime - b;
                factor = factor * step % prime;
            }
        }
    }
}

uint32_t direct_count(uint32_t n) {
    std::vector<bool> hexagonal(n + 1);
    for (uint64_t z = 0; z * (2 * z - (z > 0)) <= n; ++z) {
        hexagonal[z * (2 * z - (z > 0))] = true;
    }
    uint32_t count = 0;
    for (uint64_t x = 0; x * x <= n; ++x) {
        const uint32_t remainder = n - x * x;
        for (uint64_t y = 0; y * (3 * y - (y > 0)) / 2 <= remainder; ++y) {
            count += hexagonal[remainder - y * (3 * y - (y > 0)) / 2];
        }
    }
    return count;
}
}  // namespace

int main(int argc, char** argv) {
    try {
        if (argc < 3) throw std::runtime_error("Usage: a160324-verify limit terms-input [direct-index ...]");
        const size_t limit = std::stoull(argv[1]);
        if (limit >= (size_t{1} << 26)) throw std::runtime_error("limit must be below 2^26");
        const size_t n = std::bit_ceil(2 * limit + 1);
        for (uint64_t d = 2; d * d <= prime; ++d) {
            if (prime % d == 0) throw std::runtime_error("composite modulus");
        }
        if (n > 1 && power(generator, (prime - 1) / 2) != prime - 1) {
            throw std::runtime_error("invalid root");
        }

        std::vector<uint32_t> pentagonal(n), square_hexagonal(n);
        for (uint64_t y = 0; y * (3 * y - (y > 0)) / 2 <= limit; ++y) {
            pentagonal[y * (3 * y - (y > 0)) / 2] = 1;
        }
        for (uint64_t z = 0; 2 * z * z - z <= limit; ++z) {
            for (uint64_t x = 0; x * x + 2 * z * z - z <= limit; ++x) {
                ++square_hexagonal[x * x + 2 * z * z - z];
            }
        }
        transform(pentagonal, generator);
        transform(square_hexagonal, generator);
        for (size_t i = 0; i < n; ++i) {
            pentagonal[i] = uint64_t{pentagonal[i]} * square_hexagonal[i] % prime;
        }
        std::vector<uint32_t>().swap(square_hexagonal);
        transform(pentagonal, power(generator, prime - 2));

        const uint64_t scale = power(n, prime - 2);
        std::ifstream input(argv[2], std::ios::binary);
        if (!input) throw std::runtime_error("could not read terms file");
        std::vector<uint32_t> block(1 << 16);
        for (size_t i = 0; i <= limit; i += block.size()) {
            const size_t count = std::min(block.size(), limit + 1 - i);
            input.read(reinterpret_cast<char*>(block.data()), count * sizeof(uint32_t));
            if (!input) throw std::runtime_error("truncated terms file");
            for (size_t j = 0; j < count; ++j) {
                if (pentagonal[i + j] * scale % prime != block[j]) {
                    throw std::runtime_error("mismatch at n=" + std::to_string(i + j));
                }
            }
        }
        if (input.peek() != EOF) throw std::runtime_error("unexpected extra terms");
        std::cout << "Verified every coefficient through n=" << limit << '\n';
        for (int arg = 3; arg < argc; ++arg) {
            const auto index = std::stoull(argv[arg]);
            if (index > limit) throw std::runtime_error("direct index exceeds the limit");
            const auto count = direct_count(index);
            if (count != pentagonal[index] * scale % prime) {
                throw std::runtime_error("direct mismatch at n=" + std::to_string(index));
            }
            std::cout << "Direct count a(" << index << ")=" << count << '\n';
        }
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
