#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

namespace {

constexpr int word_capacity = 32;

struct Pool {
    std::array<std::uint64_t, word_capacity> bits{};

    void insert(int v) { bits[v / 64] |= std::uint64_t{1} << (v % 64); }
    void erase(int v) { bits[v / 64] &= ~(std::uint64_t{1} << (v % 64)); }

    int smallest(int words) const {
        for (int w = 0; w < words; ++w) {
            if (bits[w]) return 64*w + std::countr_zero(bits[w]);
        }
        return -1;
    }

    int size(int words) const {
        int total = 0;
        for (int w = 0; w < words; ++w) total += std::popcount(bits[w]);
        return total;
    }

    Pool common(const Pool& other, int words) const {
        Pool result;
        for (int w = 0; w < words; ++w) result.bits[w] = bits[w] & other.bits[w];
        return result;
    }

    void remove_all(const Pool& other, int words) {
        for (int w = 0; w < words; ++w) bits[w] &= ~other.bits[w];
    }
};

std::vector<bool> squarefree_table(int limit) {
    std::vector<bool> allowed(limit + 1, true);
    for (int d = 2; d*d <= limit; ++d) {
        for (int n = d*d; n <= limit; n += d*d) allowed[n] = false;
    }
    return allowed;
}

class Search {
public:
    Search(int last, int goal, const std::vector<bool>& allowed) : required(goal - 1) {
        // 2a is squarefree, a+last is squarefree, and a has the same odd
        // residue modulo four as last. Every candidate must satisfy these.
        for (int a = last % 4; a < last; a += 4) {
            if (allowed[2*a] && allowed[a+last]) values.push_back(a);
        }
        if (values.size() > 64*word_capacity) throw std::runtime_error("Too many candidates");
        std::vector<int> degrees(last,0);
        for (int a : values) {
            for (int b : values) {
                if (a != b && allowed[a+b]) ++degrees[a];
            }
        }
        std::sort(values.begin(), values.end(), [&](int a,int b) {
            return degrees[a] == degrees[b] ? a < b : degrees[a] > degrees[b];
        });
        words = (values.size()+63)/64;
        neighbors.resize(values.size());
        for (int v = 0; v < static_cast<int>(values.size()); ++v) {
            available.insert(v);
            modulo9[values[v] % 9].insert(v);
            modulo25[values[v] % 25].insert(v);
            for (int u = 0; u < v; ++u) {
                if (allowed[values[u]+values[v]]) {
                    neighbors[v].insert(u);
                    neighbors[u].insert(v);
                }
            }
        }
        trails.assign(required, std::vector<Candidate>(values.size()));
    }

    bool solve() { return split(available); }
    std::uint64_t clique_nodes = 0;
    std::uint64_t residue_nodes = 0;

    std::vector<int> witness() const {
        std::vector<int> out;
        for (int v : chosen) out.push_back(values[v]);
        return out;
    }

private:
    struct Candidate {
        int vertex;
        int upper_bound;
    };

    template<std::size_t mod>
    int inspect_residues(Pool pool, const std::array<Pool,mod>& classes, int preference,
                         const Pool*& first, const Pool*& second, int& best_score) {
        int cap = pool.size(words);
        for (std::size_t r = 1; r <= mod/2; ++r) {
            const int count1 = pool.common(classes[r],words).size(words);
            const int count2 = pool.common(classes[mod-r],words).size(words);
            const int minimum = std::min(count1,count2);
            cap -= minimum;
            if (preference * minimum > best_score) {
                best_score = preference * minimum;
                first = &classes[r];
                second = &classes[mod-r];
            }
        }
        return cap;
    }

    bool split(Pool pool) {
        ++residue_nodes;
        const Pool* first = nullptr;
        const Pool* second = nullptr;
        int score = 0;
        if (inspect_residues(pool,modulo9,3,first,second,score) < required) return false;
        if (inspect_residues(pool,modulo25,1,first,second,score) < required) return false;
        if (!first) return extend(pool);
        Pool left = pool;
        Pool right = pool;
        left.remove_all(*first,words);
        right.remove_all(*second,words);
        if (left.size(words) < right.size(words)) std::swap(left,right);
        return split(left) || split(right);
    }

    bool extend(Pool pool) {
        ++clique_nodes;
        const int depth = chosen.size();
        if (depth == required) return true;
        if (depth + pool.size(words) < required) return false;
        auto& trail = trails[depth];
        int entered = 0;
        int colors = 0;
        Pool remaining = pool;
        while (remaining.smallest(words) >= 0) {
            Pool independent = remaining;
            ++colors;
            for (int v = independent.smallest(words); v >= 0; v = independent.smallest(words)) {
                trail[entered++] = {v,colors};
                remaining.erase(v);
                independent.erase(v);
                independent.remove_all(neighbors[v],words);
            }
        }
        while (entered) {
            const auto [vertex,upper_bound] = trail[--entered];
            if (depth + upper_bound < required) return false;
            chosen.push_back(vertex);
            if (extend(pool.common(neighbors[vertex],words))) return true;
            chosen.pop_back();
            pool.erase(vertex);
        }
        return false;
    }

    int required;
    int words = 0;
    Pool available;
    std::array<Pool,9> modulo9;
    std::array<Pool,25> modulo25;
    std::vector<int> values;
    std::vector<int> chosen;
    std::vector<Pool> neighbors;
    std::vector<std::vector<Candidate>> trails;
};
} // namespace

int main(int argc, char** argv) {
    if (argc != 3) {
        std::cerr << "Usage: exact-new-maximum LAST TARGET_SIZE\n";
        return 2;
    }
    const int last = std::stoi(argv[1]);
    const int target = std::stoi(argv[2]);
    if (last < 1 || last > 8192 || target < 2 || target > last) return 2;
    const auto allowed = squarefree_table(2*last);
    if (!allowed[2*last]) {
        std::cout << "ineligible " << last << '\n';
        return 0;
    }
    Search search(last,target,allowed);
    const bool found = search.solve();
    std::cout << last << ' ' << target << ' ' << found << ' '
              << search.clique_nodes << ' ' << search.residue_nodes << '\n';
    if (found) {
        auto witness = search.witness();
        witness.push_back(last);
        std::sort(witness.begin(),witness.end());
        for (std::size_t i = 0; i < witness.size(); ++i) {
            for (std::size_t j = i; j < witness.size(); ++j) {
                if (!allowed[witness[i]+witness[j]]) std::abort();
            }
        }
        for (int v : witness) std::cout << v << ' ';
        std::cout << '\n';
    }
}
