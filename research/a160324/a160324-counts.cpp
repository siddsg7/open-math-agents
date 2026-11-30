#include <algorithm>
#include <bit>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

namespace {
constexpr uint32_t modulus = 2013265921;
constexpr uint32_t generator = 31;
constexpr size_t max_transform = size_t{1} << 27;

uint32_t multiply(uint32_t a, uint32_t b) {
    return static_cast<uint64_t>(a) * b % modulus;
}

uint32_t power(uint32_t base, uint32_t exponent) {
    uint32_t product = 1;
    while (exponent != 0) {
        if (exponent & 1) product = multiply(product, base);
        base = multiply(base, base);
        exponent >>= 1;
    }
    return product;
}

uint32_t add(uint32_t a, uint32_t b) {
    const uint32_t sum = a + b;
    return sum >= modulus ? sum - modulus : sum;
}

uint32_t subtract(uint32_t a, uint32_t b) {
    return a >= b ? a - b : a + modulus - b;
}

// Forward transform in bit-reversed order, so no permutation pass is required.
void forward(std::vector<uint32_t>& values) {
    for (size_t span = values.size(); span > 1; span /= 2) {
        const size_t half = span / 2;
        const uint32_t step = power(generator, (modulus - 1) / span);
        for (size_t start = 0; start < values.size(); start += span) {
            uint32_t factor = 1;
            for (size_t i = start; i < start + half; ++i) {
                const uint32_t left = values[i];
                const uint32_t right = values[i + half];
                values[i] = add(left, right);
                values[i + half] = multiply(subtract(left, right), factor);
                factor = multiply(factor, step);
            }
        }
    }
}

void inverse(std::vector<uint32_t>& values) {
    const uint32_t inverse_generator = power(generator, modulus - 2);
    for (size_t span = 2; span <= values.size(); span *= 2) {
        const size_t half = span / 2;
        const uint32_t step = power(inverse_generator, (modulus - 1) / span);
        for (size_t start = 0; start < values.size(); start += span) {
            uint32_t factor = 1;
            for (size_t i = start; i < start + half; ++i) {
                const uint32_t left = values[i];
                const uint32_t right = multiply(values[i + half], factor);
                values[i] = add(left, right);
                values[i + half] = subtract(left, right);
                factor = multiply(factor, step);
            }
        }
    }
    const uint32_t scale = power(values.size(), modulus - 2);
    for (uint32_t& value : values) value = multiply(value, scale);
}

void verify_field() {
    for (uint32_t d = 2; uint64_t{d} * d <= modulus; ++d) {
        if (modulus % d == 0) throw std::runtime_error("composite transform modulus");
    }
    const auto root = power(generator, (modulus - 1) / max_transform);
    if (power(root, max_transform) != 1 || power(root, max_transform / 2) == 1) {
        throw std::runtime_error("root lacks the required order");
    }
}

uint64_t pentagonal(uint64_t y) { return y == 0 ? 0 : y * (3 * y - 1) / 2; }
uint64_t hexagonal(uint64_t z) { return z == 0 ? 0 : z * (2 * z - 1); }

std::vector<uint32_t> count_representations(uint32_t limit) {
    const size_t transform_size = std::bit_ceil(size_t{2} * limit + 1);
    if (transform_size > max_transform) throw std::runtime_error("transform too large");
    std::vector<uint32_t> squares(transform_size);
    std::vector<uint32_t> pairs(transform_size);

    for (uint64_t x = 0; x * x <= limit; ++x) squares[x * x] = 1;
    for (uint64_t y = 0; pentagonal(y) <= limit; ++y) {
        const uint64_t p = pentagonal(y);
        for (uint64_t z = 0; p + hexagonal(z) <= limit; ++z) ++pairs[p + hexagonal(z)];
    }

    // For a fixed n, each (x,y) permits at most one z. Both x and y are at most
    // sqrt(n), so the coefficient is bounded by 4*(limit+1).
    if (uint64_t{4} * (limit + 1) >= modulus) {
        throw std::runtime_error("coefficients may wrap modulo the transform prime");
    }

    forward(squares);
    std::cerr << "Transformed squares\n";
    forward(pairs);
    std::cerr << "Transformed pentagonal-hexagonal sums\n";
    for (size_t i = 0; i < transform_size; ++i) squares[i] = multiply(squares[i], pairs[i]);
    std::vector<uint32_t>().swap(pairs);
    inverse(squares);
    squares.resize(size_t{limit} + 1);
    return squares;
}
}  // namespace

int main(int argc, char** argv) {
    if (argc != 4) {
        std::cerr << "Usage: a160324-counts limit terms-output first-attainments-output\n";
        return 2;
    }
    try {
        const auto limit = std::stoull(argv[1]);
        if (limit >= max_transform / 2) throw std::runtime_error("limit must be below 2^26");
        verify_field();
        const auto values = count_representations(limit);
        std::ofstream terms(argv[2], std::ios::binary);
        std::ofstream first_attainments(argv[3]);
        terms.exceptions(std::ios::failbit | std::ios::badbit);
        first_attainments.exceptions(std::ios::failbit | std::ios::badbit);
        terms.write(reinterpret_cast<const char*>(values.data()), values.size() * sizeof(uint32_t));

        const auto maximum = *std::max_element(values.begin(), values.end());
        const uint32_t absent = UINT32_MAX;
        std::vector<uint32_t> first(maximum + 1, absent);
        for (size_t n = 0; n < values.size(); ++n) {
            if (first[values[n]] == absent) first[values[n]] = n;
        }
        for (size_t count = 1; count < first.size(); ++count) {
            if (first[count] != absent) first_attainments << count << ' ' << first[count] << '\n';
        }
        terms.close();
        first_attainments.close();
        const auto missing = std::find(first.begin() + 1, first.end(), absent) - first.begin();
        std::cout << "N=" << limit << ", first missing positive count=" << missing
                  << ", maximum=" << maximum << " first at " << first[maximum]
                  << ", zero first at " << (first[0] == absent ? "none" : std::to_string(first[0])) << '\n';
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
