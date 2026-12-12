#include "nauty.h"

#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>

constexpr int max_vertices = 10;
using Count = std::int64_t;
using Matrix = std::array<std::array<Count, max_vertices - 1>, max_vertices - 1>;

struct Frequencies {
    Count unlabeled = 0;
    Count labeled = 0;
};

// The input graphs are connected, so the reduced Laplacian is positive definite.
Count cofactor(Matrix matrix, int order) {
    Count previous = 1;
    for (int k = 0; k < order - 1; ++k) {
        const Count pivot = matrix[k][k];
        if (pivot <= 0) {
            throw std::runtime_error("input graph must be connected");
        }
        for (int i = k + 1; i < order; ++i) {
            for (int j = k + 1; j <= i; ++j) {
                const __int128 numerator =
                    static_cast<__int128>(pivot) * matrix[i][j] -
                    static_cast<__int128>(matrix[i][k]) * matrix[j][k];
                if (numerator % previous != 0) {
                    throw std::logic_error("non-exact Bareiss division");
                }
                matrix[i][j] = static_cast<Count>(numerator / previous);
            }
        }
        previous = pivot;
    }
    return order == 0 ? 1 : matrix[order - 1][order - 1];
}

int main() {
    static DEFAULTOPTIONS_GRAPH(options);
    std::array<std::unordered_map<Count, Frequencies>, max_vertices + 1> by_order;
    std::array<Count, max_vertices + 1> factorial{1};
    for (int n = 1; n <= max_vertices; ++n) {
        factorial[n] = n * factorial[n - 1];
    }

    for (std::string line; std::getline(std::cin, line);) {
        if (line.rfind(">>graph6<<", 0) == 0) {
            line.erase(0, 10);
        }
        if (line.empty()) {
            continue;
        }
        const int n = line[0] - 63;
        const int edges = n * (n - 1) / 2;
        if (n < 1 || n > max_vertices ||
            line.size() != static_cast<std::size_t>(1 + (edges + 5) / 6) ||
            std::any_of(line.begin(), line.end(),
                [](unsigned char c) { return c < 63 || c > 126; })) {
            throw std::runtime_error("expected short graph6 for n = 1 through 10");
        }

        graph adjacency[max_vertices];
        EMPTYGRAPH(adjacency, 1, n);
        Matrix reduced{};
        int edge_index = 0;
        for (int j = 1; j < n; ++j) {
            for (int i = 0; i < j; ++i, ++edge_index) {
                if (((line[1 + edge_index / 6] - 63) >> (5 - edge_index % 6) & 1) == 0) {
                    continue;
                }
                ADDONEEDGE(adjacency, i, j, 1);
                ++reduced[i][i];
                if (j < n - 1) {
                    ++reduced[j][j];
                    reduced[j][i] = -1;
                }
            }
        }

        const Count value = cofactor(reduced, n - 1);
        int labels[max_vertices], partition[max_vertices], orbits[max_vertices];
        statsblk stats;
        densenauty(adjacency, labels, partition, orbits, &options, &stats, 1, n, nullptr);
        const Count automorphisms = static_cast<Count>(stats.grpsize1);
        if (value <= 0 || stats.errstatus || stats.grpsize2 != 0 ||
            automorphisms <= 0 || stats.grpsize1 != automorphisms ||
            factorial[n] % automorphisms != 0) {
            throw std::runtime_error("invalid cofactor or automorphism group order");
        }
        auto& counts = by_order[n][value];
        ++counts.unlabeled;
        counts.labeled += factorial[n] / automorphisms;
    }

    std::cout << "vertices,trees,unlabeled,labeled\n";
    for (int n = 1; n <= max_vertices; ++n) {
        std::vector<Count> values;
        for (const auto& entry : by_order[n]) {
            values.push_back(entry.first);
        }
        std::sort(values.begin(), values.end());
        for (const Count value : values) {
            const auto counts = by_order[n].at(value);
            std::cout << n << ',' << value << ',' << counts.unlabeled << ','
                      << counts.labeled << '\n';
        }
    }
}
