#include <algorithm>
#include <cstdint>
#include <iostream>
#include <optional>
#include <stdexcept>
#include <vector>

namespace {
using Word = uint32_t;
using Proof = std::vector<size_t>;

Word multiply(Word a, Word b, Word modulus) {
    return uint64_t{a} * b % modulus;
}

Word power(Word base, Word exponent, Word modulus) {
    Word value = 1;
    while (exponent != 0) {
        if (exponent & 1) value = multiply(value, base, modulus);
        base = multiply(base, base, modulus);
        exponent >>= 1;
    }
    return value;
}

std::vector<Word> primes_up_to(Word limit) {
    std::vector<bool> composite(limit + 1);
    for (Word p = 2; uint64_t{p} * p <= limit; ++p) {
        if (composite[p]) continue;
        for (Word n = p * p; n <= limit; n += p) composite[n] = true;
    }
    std::vector<Word> result;
    for (Word p = 2; p <= limit; ++p) if (!composite[p]) result.push_back(p);
    return result;
}

void append_mask(Proof& proof, Word mask, size_t offset) {
    for (size_t i = offset; mask != 0; ++i, mask >>= 1) {
        if (mask & 1) proof.push_back(i);
    }
}

// Search for a squared divisor residue using at most the first 24 terms.
// The two halves are disjoint, so any match certifies a squarefree divisor.
std::optional<Proof> small_divisor(const std::vector<Word>& terms, Word p, Word target,
                                  std::vector<Word>& stamps, std::vector<Word>& masks,
                                  Word stamp) {
    const size_t left_count = std::min(terms.size(), size_t{12});
    const size_t right_count = std::min(terms.size() - left_count, size_t{12});
    std::vector<Word> left(1, 1);
    left.reserve(size_t{1} << left_count);
    for (size_t i = 0; i < left_count; ++i) {
        const size_t old_size = left.size();
        const Word square = multiply(terms[i] % p, terms[i] % p, p);
        for (size_t j = 0; j < old_size; ++j) left.push_back(multiply(left[j], square, p));
    }
    for (Word mask = 0; mask < left.size(); ++mask) {
        if (left[mask] == target) {
            Proof proof;
            append_mask(proof, mask, 0);
            return proof;
        }
        stamps[left[mask]] = stamp;
        masks[left[mask]] = mask;
    }

    Word squares[12] = {}, prefixes[13] = {1}, inverses[12] = {};
    for (size_t i = 0; i < right_count; ++i) {
        const Word factor = terms[left_count + i] % p;
        squares[i] = multiply(factor, factor, p);
        prefixes[i + 1] = multiply(prefixes[i], squares[i], p);
    }
    Word inverse = power(prefixes[right_count], p - 2, p);
    for (size_t i = right_count; i > 0; --i) {
        inverses[i - 1] = multiply(inverse, prefixes[i - 1], p);
        inverse = multiply(inverse, squares[i - 1], p);
    }
    std::vector<Word> right(1, target);
    right.reserve(size_t{1} << right_count);
    for (size_t i = 0; i < right_count; ++i) {
        const Word old_size = right.size();
        for (Word mask = 0; mask < old_size; ++mask) {
            const Word residue = multiply(right[mask], inverses[i], p);
            if (stamps[residue] == stamp) {
                Proof proof;
                append_mask(proof, masks[residue], 0);
                append_mask(proof, old_size + mask, left_count);
                return proof;
            }
            right.push_back(residue);
        }
    }
    return std::nullopt;
}

// Exact fallback. The reachable residues after a factor are those from the
// old prefix, together with those multiplied once by the new squared factor.
std::optional<Proof> any_divisor(const std::vector<Word>& terms, Word p, Word target) {
    constexpr Word unseen = UINT32_MAX;
    std::vector<Word> previous(p, unseen), step(p), reached(1, 1);
    previous[1] = 1;
    for (size_t i = 0; i < terms.size() && previous[target] == unseen; ++i) {
        const size_t old_size = reached.size();
        const Word square = multiply(terms[i] % p, terms[i] % p, p);
        for (size_t j = 0; j < old_size; ++j) {
            const Word residue = multiply(reached[j], square, p);
            if (previous[residue] != unseen) continue;
            previous[residue] = reached[j];
            step[residue] = i;
            reached.push_back(residue);
        }
    }
    if (previous[target] == unseen) return std::nullopt;
    Proof proof;
    for (Word value = target; value != 1; value = previous[value]) proof.push_back(step[value]);
    std::reverse(proof.begin(), proof.end());
    return proof;
}
}  // namespace

int main(int argc, char** argv) {
    if (argc != 3) {
        std::cerr << "Usage: chua term-count prime-limit\n";
        return 2;
    }
    const auto count = std::stoul(argv[1]);
    const auto limit = std::stoul(argv[2]);
    if (count == 0 || limit < 2 || limit > 10000000 || count > limit) {
        throw std::runtime_error("expected 0 < term-count <= prime-limit <= 10000000");
    }
    const auto primes = primes_up_to(limit);
    std::vector<Word> terms, prefix_residue(primes.size(), 1);
    std::vector<size_t> prefix_length(primes.size());
    std::vector<bool> used(primes.size());
    std::vector<Word> stamps(limit + 1), masks(limit + 1);
    Word stamp = 0;
    size_t first_unused = 0, exceptions = 0, fallbacks = 0;

    while (terms.size() < count) {
        while (first_unused < primes.size() && used[first_unused]) ++first_unused;
        bool found = false;
        for (size_t i = first_unused; i < primes.size(); ++i) {
            if (used[i]) continue;
            const Word p = primes[i];
            Word residue = prefix_residue[i];
            for (size_t j = prefix_length[i]; j < terms.size(); ++j) {
                residue = static_cast<uint64_t>(residue) * terms[j] % p;
            }
            prefix_residue[i] = residue;
            prefix_length[i] = terms.size();
            if (residue == 0) throw std::runtime_error("an unused prime divides the prefix product");
            const Word target = p - residue;
            if (power(target, (p - 1) / 2, p) != 1) continue;

            if (++stamp == 0) {
                std::fill(stamps.begin(), stamps.end(), 0);
                ++stamp;
            }
            auto proof = small_divisor(terms, p, target, stamps, masks, stamp);
            if (!proof) {
                ++fallbacks;
                proof = any_divisor(terms, p, target);
            }
            if (!proof) {
                ++exceptions;
                std::cerr << "Square criterion insufficient at term " << terms.size() + 1
                          << " for candidate " << p << '\n';
                continue;
            }
            terms.push_back(p);
            used[i] = true;
            std::cout << terms.size() << ' ' << p;
            for (const size_t index : *proof) std::cout << ' ' << index;
            std::cout << '\n';
            found = true;
            break;
        }
        if (!found) throw std::runtime_error("prime limit exhausted");
    }
    std::cerr << "Terms=" << terms.size() << ", last=" << terms.back()
              << ", max=" << *std::max_element(terms.begin(), terms.end())
              << ", divisor-search fallbacks=" << fallbacks
              << ", square-criterion exceptions=" << exceptions << '\n';
}
