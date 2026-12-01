#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <set>
#include <unordered_map>
#include <utility>
#include <vector>

#ifndef GRID_WIDTH
#define GRID_WIDTH 10
#endif
#ifndef TARGET_SIZE
#define TARGET_SIZE 8
#endif

namespace {
constexpr int width = GRID_WIDTH;
constexpr int total_points = width * width;
constexpr int target = TARGET_SIZE;
static_assert(width >= 3 && width <= 24);
static_assert(target >= 5 && target <= 9);
using Point = std::pair<int, int>;
using Shape = std::array<Point, target>;
std::array<Point, total_points> points;
std::array<std::array<std::size_t, 6>, total_points + 1> choose{};
std::vector<int> radii;
std::vector<bool> allowed_four;
std::vector<uint8_t> five_cache;
std::array<int, target> chosen;
std::array<std::array<int, total_points>, target> eligible{};
std::array<uint64_t, target + 1> counts{};
std::set<Shape> representatives;

int distance_squared(Point a, Point b) {
    const auto dx = a.first - b.first;
    const auto dy = a.second - b.second;
    return dx * dx + dy * dy;
}

int determinant(Point a, Point b, Point c) {
    return (b.first - a.first) * (c.second - a.second) -
           (b.second - a.second) * (c.first - a.first);
}

std::size_t triple_index(int a, int b, int c) {
    return a + choose[b][2] + choose[c][3];
}

std::size_t quadruple_index(int a, int b, int c, int d) {
    return triple_index(a, b, c) + choose[d][4];
}

bool cocircular(Point a, Point b, Point c, Point d) {
    const int u = distance_squared(a, b);
    const int v = distance_squared(a, c);
    const int x = u * (c.second - a.second) - v * (b.second - a.second);
    const int y = v * (b.first - a.first) - u * (c.first - a.first);
    return determinant(a, b, c) * distance_squared(a, d) ==
           x * (d.first - a.first) + y * (d.second - a.second);
}

void build_tables() {
    choose[0][0] = 1;
    for (int n = 1; n <= total_points; ++n) {
        choose[n][0] = 1;
        for (int k = 1; k <= 5; ++k) {
            choose[n][k] = choose[n - 1][k - 1] + choose[n - 1][k];
        }
    }
    for (int i = 0; i < total_points; ++i) points[i] = {i / width, i % width};
    radii.resize(choose[total_points][3]);
    allowed_four.resize(choose[total_points][4]);
    if (width <= 12) five_cache.resize(choose[total_points][5]);
    std::unordered_map<uint64_t, int> ids;
    for (int c = 2; c < total_points; ++c) {
        for (int b = 1; b < c; ++b) {
            for (int a = 0; a < b; ++a) {
                const Point p = points[a], q = points[b], r = points[c];
                const int area = determinant(p, q, r);
                if (area == 0) continue;
                const int numerator = distance_squared(p, q) * distance_squared(p, r) * distance_squared(q, r);
                const int denominator = area * area;
                const int divisor = std::gcd(numerator, denominator);
                const auto key = uint64_t(numerator / divisor) << 32 | uint64_t(denominator / divisor);
                const int id = ids.try_emplace(key, int(ids.size()) + 1).first->second;
                radii[triple_index(a, b, c)] = id;
            }
        }
    }
    for (int d = 3; d < total_points; ++d) {
        for (int c = 2; c < d; ++c) {
            for (int b = 1; b < c; ++b) {
                for (int a = 0; a < b; ++a) {
                    const auto ok = radii[triple_index(a, b, c)] && radii[triple_index(a, b, d)] &&
                                    radii[triple_index(a, c, d)] && radii[triple_index(b, c, d)] &&
                                    !cocircular(points[a], points[b], points[c], points[d]);
                    allowed_four[quadruple_index(a, b, c, d)] = ok;
                }
            }
        }
    }
}

bool has_repeated_radius(int a, int b, int c, int d, int e) {
    const auto index = quadruple_index(a, b, c, d) + choose[e][5];
    uint8_t* cached = five_cache.empty() ? nullptr : &five_cache[index];
    if (cached && *cached) return *cached == 2;
    const std::array<int, 5> ids{a, b, c, d, e};
    std::array<int, 10> seen{};
    int size = 0;
    for (int i = 0; i < 3; ++i) {
        for (int j = i + 1; j < 4; ++j) {
            for (int k = j + 1; k < 5; ++k) {
                const int radius = radii[triple_index(ids[i], ids[j], ids[k])];
                if (std::find(seen.begin(), seen.begin()+size, radius) != seen.begin()+size) {
                    if (cached) *cached = 2;
                    return true;
                }
                seen[size++] = radius;
            }
        }
    }
    if (cached) *cached = 1;
    return false;
}

// q was eligible at the parent. The only new constraints include both
// the newest selected point p and the possible next point q.
bool compatible_with_newest(int size, int p, int q) {
    for (int i = 0; i < size; ++i) {
        const int a = chosen[i];
        if (!radii[triple_index(a,p,q)]) return false;
        for (int j = i + 1; j < size; ++j) {
            const int b = chosen[j];
            if (!allowed_four[quadruple_index(a,b,p,q)]) return false;
            for (int k = j + 1; k < size; ++k) {
                if (!has_repeated_radius(a,b,chosen[k],p,q)) return false;
            }
        }
    }
    return true;
}

Shape canonical() {
    Shape best;
    best.fill({width,width});
    for (bool swap : {false,true}) {
        for (int sx : {-1,1}) {
            for (int sy : {-1,1}) {
                Shape candidate;
                int min_x = width, min_y = width;
                for (int i = 0; i < target; ++i) {
                    auto [a,b] = points[chosen[i]];
                    if (swap) std::swap(a,b);
                    candidate[i] = {sx*a,sy*b};
                    min_x = std::min(min_x,candidate[i].first);
                    min_y = std::min(min_y,candidate[i].second);
                }
                for (auto& [x,y] : candidate) { x -= min_x; y -= min_y; }
                std::sort(candidate.begin(),candidate.end());
                best = std::min(best,candidate);
            }
        }
    }
    return best;
}

void search(int size, int available, bool touches_bottom) {
    ++counts[size];
    if (size == target) {
        if (touches_bottom) representatives.insert(canonical());
        return;
    }
    const int endpoint = size == 0 ? width : available;
    for (int index = 0; index < endpoint; ++index) {
        const int p = eligible[size][index];
        chosen[size] = p;
        int survivors = 0;
        if (size + 1 < target) {
            for (int next = index + 1; next < available; ++next) {
                const int q = eligible[size][next];
                if (compatible_with_newest(size,p,q)) {
                    eligible[size+1][survivors++] = q;
                }
            }
        }
        search(size+1,survivors,touches_bottom || points[p].second == 0);
    }
}

}  // namespace

int main() {
    build_tables();
    std::iota(eligible[0].begin(), eligible[0].end(), 0);
    search(0,total_points,false);
    std::cerr << "Depth counts";
    for (uint64_t count : counts) std::cerr << ' ' << count;
    std::cerr << "\nRepresentatives " << representatives.size() << '\n';
    for (const Shape& shape : representatives) {
        for (int i = 0; i < target; ++i) {
            const auto [x, y] = shape[i];
            if (i > 0) std::cout << ' ';
            std::cout << x << ' ' << y;
        }
        std::cout << '\n';
    }
}
