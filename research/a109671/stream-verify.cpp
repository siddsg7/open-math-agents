#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>

using Number = uint64_t;
using Wide = unsigned __int128;

struct Generator {
    Generator* half = nullptr;
    Number index = 0;
    Number prior_even = 0;
    Number prior_odd = 1;

    Number take() {
        ++index;
        if (index == 1) return 1;
        if (index % 2 == 0) {
            if (!half) throw std::overflow_error("generator depth exhausted");
            prior_even = half->take();
            return prior_even;
        }
        const Wide result = prior_odd > prior_even ? prior_odd - prior_even
                                                   : Wide{prior_odd} + prior_even;
        if (result > std::numeric_limits<Number>::max()) {
            throw std::overflow_error("term exceeds 64 bits");
        }
        prior_odd = static_cast<Number>(result);
        return prior_odd;
    }
};

std::string show(Wide number) {
    if (number <= 9) return std::string(1, static_cast<char>('0' + number));
    return show(number / 10) + static_cast<char>('0' + number % 10);
}

int main(int argc, char** argv) {
    const unsigned exponent = argc > 1 ? std::stoul(argv[1]) : 33;
    if (exponent < 3 || exponent > 50) throw std::invalid_argument("use an exponent from 3 to 50");
    const Number limit = Number{1} << exponent;
    std::array<Generator, 64> generators{};
    for (size_t j = 0; j + 1 < generators.size(); ++j) generators[j].half = &generators[j + 1];

    std::vector<bool> seen(1'000'001);
    std::map<Number, Number> powers;
    std::map<Number, Number> focusing;
    std::array<Number, 3> history{};
    bool focusing_before_window = false;
    Wide debt = 0;
    Wide total = 0;
    Number maximum = 0;
    Number maximum_index = 0;

    for (Number n = 1; n < limit; ++n) {
        const Number value = generators[0].take();
        if ((value & (value - 1)) == 0) powers.try_emplace(value, n);
        if (value < seen.size()) seen[value] = true;
        if (value > maximum) {
            maximum = value;
            maximum_index = n;
        }
        if (n % 6 == 3 && n > 3 && focusing_before_window && Wide{history[0]} + 1 == history[1] &&
            history[1] == history[2] && value == Wide{2} * history[1]) {
            focusing.try_emplace(history[1], n - 3);
        }
        if (n % 6 == 0) focusing_before_window = debt == 0;
        debt = std::max(debt > value ? debt - value : 0, Wide{2} * value - 2);
        total += value;
        history = {history[1], history[2], value};

        if (n >= 3 && (n & (n + 1)) == 0) {
            const auto missing = std::find(seen.begin() + 1, seen.end(), false) - seen.begin();
            std::cout << "prefix " << n << " missing " << missing << " max " << maximum
                      << " index " << maximum_index << " sum " << show(total)
                      << " centers " << focusing.size() << '\n' << std::flush;
        }
    }

    for (auto [value, index] : powers) std::cout << "power " << value << ' ' << index << '\n';
    for (auto [value, index] : focusing) std::cout << "focusing " << value << ' ' << index << '\n';
}
