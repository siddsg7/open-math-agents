#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <limits>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>

using Term = uint64_t;
using Sum = unsigned __int128;

std::string decimal(Sum number) {
    std::string result;
    do {
        result.push_back(static_cast<char>('0' + number % 10));
        number /= 10;
    } while (number);
    std::reverse(result.begin(), result.end());
    return result;
}

Term step(Term odd, Term even) {
    if (odd > even) return odd - even;
    if (odd > std::numeric_limits<Term>::max() - even) {
        throw std::overflow_error("term exceeds 64 bits");
    }
    return odd + even;
}

struct Layer {
    Term odd = 1;
    Term even = 0;
};

// Calls visit(1), visit(2), ... in order. Layer d visits only multiples of 2^d.
class StreamingValues {
    std::array<Layer, 64> layers{};

public:
    Term visit(uint64_t index) {
        unsigned depth = std::countr_zero(index);
        Layer& terminal = layers[depth];
        if ((index >> depth) != 1) terminal.odd = step(terminal.odd, terminal.even);
        const Term value = terminal.odd;
        while (depth > 0) layers[--depth].even = value;
        return value;
    }
};

int main(int argc, char** argv) {
    const unsigned exponent = argc > 1 ? std::stoul(argv[1]) : 33;
    if (exponent < 3 || exponent > 50) throw std::invalid_argument("use an exponent from 3 to 50");
    const uint64_t limit = uint64_t{1} << exponent;
    StreamingValues centers;
    std::vector<uint64_t> first(1'000'001);
    first[1] = 1;
    std::map<Term, uint64_t> focusing;
    std::map<Term, uint64_t> powers{{1, 1}};
    Term odd = 1;
    Term pending = 0;
    Term maximum = 1;
    uint64_t maximum_index = 1;
    Sum prefix = 1;
    Sum focus_ceiling = 3;

    auto consume = [&](Term value) {
        prefix += value;
        focus_ceiling = std::max(focus_ceiling, prefix + Sum{2} * value);
    };

    for (uint64_t k = 1; k < limit / 2; ++k) {
        const uint64_t index = 2 * k + 1;
        const Term even = centers.visit(k);
        const Term next = step(odd, even);

        if (pending && even == pending && next == Sum{2} * pending) {
            focusing.try_emplace(pending, index - 3);
        }
        pending = k % 3 == 0 && even > 1 && focus_ceiling <= prefix + 2 &&
                  Sum{even} + 1 == next ? next : 0;
        consume(even);
        consume(next);
        if (next < first.size() && !first[next]) first[next] = index;
        if (std::has_single_bit(next)) powers.try_emplace(next, index);
        if (next > maximum) {
            maximum = next;
            maximum_index = index;
        }
        odd = next;

        if (std::has_single_bit(index + 1)) {
            const auto missing = std::find(first.begin() + 1, first.end(), 0) - first.begin();
            std::cout << "prefix " << index << " missing " << missing << " max " << maximum
                      << " index " << maximum_index << " sum " << decimal(prefix)
                      << " centers " << focusing.size() << '\n' << std::flush;
        }
    }

    for (auto [value, index] : powers) std::cout << "power " << value << ' ' << index << '\n';
    for (auto [value, index] : focusing) std::cout << "focusing " << value << ' ' << index << '\n';
}
