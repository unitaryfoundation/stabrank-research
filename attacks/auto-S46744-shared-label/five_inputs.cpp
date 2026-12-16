// Finite verification of FIVE-INPUTS.md. C++17, no external libraries.
// Each edge of K_5 stores the ranks at one pair of sites and its complement.
// The search keeps necessary conditions only. A survivor would stop the check.
#include <algorithm>
#include <array>
#include <cstddef>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

namespace {
using std::array;
using std::max;
using std::min;
using std::size_t;
using std::vector;
using Block = vector<int>;

constexpr int sites = 5, edges = 10, full = 31;
constexpr int budget = 242 - 4 - 8;

// Section 2. All possible lists of left minimal indices.
// n entries in nondecreasing order, sum at most room.
void partitions(int n, int room, int least, Block &row, vector<Block> &out) {
    if (n == 0) {
        if (room >= 0) out.push_back(row);
        return;
    }
    for (int j = least; j * n <= room; ++j) {
        row.push_back(j);
        partitions(n - 1, room - j, j, row, out);
        row.pop_back();
    }
}

const vector<Block> &lists(int n, int room) {
    // The two pencils used here have codomain dimension at most eight
    // or use the full domain of dimension eight.
    static const auto cache = [] {
        array<array<vector<Block>, 9>, 9> result;
        Block row;
        for (int i = 0; i <= 8; ++i)
            for (int j = 0; j <= 8; ++j) partitions(i, j, 1, row, result[i][j]);
        return result;
    }();
    return cache.at(n).at(room);
}

// The map on B* times a d-dimensional subspace is injective.
// p and q may be upper bounds on its actual ranks at this site.
bool one_site(int d, int p, int q) {
    if (p < 2) return false;
    if (p >= 8 || q >= 2 * d) return true;
    return p >= 4 && q >= d && (p - 4) * (q - d) >= 4 * d - 16;
}

struct Site {
    int p, q, A, C;
};

// For each center i the top pencil has e = q_i - C_i left relations.
// Local pencil has dimensions x -> p, rank a. Return -1 if impossible.
// Otherwise return an upper bound on the projected rank at the neighbor.
int projection(int e, int p, int q, int x, int a) {
    // If the top evaluation is onto then the small evaluation is onto.
    if (e == 0 && a != p) return -1;
    int best = -1;
    for (const auto &row : lists(p - a, 2 * a - x)) {
        for (const auto &top : lists(e, 8)) {
            bool ok = true;
            for (int h : row) {
                int d = 8, left = p;
                for (int l : top)
                    if (l <= h) d -= l;
                for (int l : row)
                    if (l <= h) left -= l + 1;
                if (d && !one_site(d, left, q)) {
                    ok = false;
                    break;
                }
            }
            if (ok) {
                int bound = p;
                for (int l : row)
                    if (l * e < 8) bound -= l + 1;
                best = max(best, bound);
                break; // the bound for this row does not depend on top
            }
        }
    }
    return best;
}

// Section 4. A choice for the two evaluations at i next to j.
struct Option {
    int u, w, U, W, k;
};
struct Arc {
    vector<Option> allowed;
    int max_u = 0, min_w = 32, min_U = 32, max_W = 0, max_k = 0;
    void include(Option z) {
        allowed.push_back(z);
        max_u = max(max_u, z.u);
        min_w = min(min_w, z.w);
        min_U = min(min_U, z.U);
        max_W = max(max_W, z.W);
        max_k = max(max_k, z.k);
    }
};

Arc options(Site i, Site j, int x, int y) {
    Arc result;
    for (int a = (j.p + x + 2) / 3; a <= min(j.p, x); ++a) {
        const int u = x - a, w = j.p - a;
        if (u > 2 * (i.p - i.A) || 2 * w < 4 - i.A) continue;
        if (i.C < 8 && u < 2) continue;
        const int k = projection(i.q - i.C, j.p, j.q, x, a);
        if (k < 0) continue;
        for (int g = (j.q + y + 2) / 3; g <= min(j.q, y); ++g) {
            const int U = j.q - g, W = y - g;
            if (W > 2 * (i.q - i.C) || 2 * U < 8 - i.C) continue;
            if (i.A < 4 && W < 4) continue;
            result.include({u, w, U, W, k});
        }
    }
    return result;
}

struct Edge {
    int x, y;
    Arc forward, backward;
    int cost() const { return x + y; }
    const Arc &from(int i, int j) const { return i < j ? forward : backward; }
};
using Table = array<const Edge *, edges>;
using Domains = array<vector<const Edge *>, edges>;

bool compatible(const Option &a, const Option &b) {
    return a.U <= 4 * b.u && b.U <= 4 * a.u && a.w <= 4 * b.W && b.w <= 4 * a.W;
}

bool compatible(const Option &a, const Arc &b) {
    return a.U <= 4 * b.max_u && b.min_U <= 4 * a.u && a.w <= 4 * b.max_W && b.min_w <= 4 * a.W;
}

bool compatible(const Arc &a, const Arc &b) {
    for (auto s : a.allowed)
        if (compatible(s, b)) {
            for (auto t : b.allowed)
                if (compatible(s, t)) return true;
        }
    return false;
}

// Necessary bounds for the cut from S to Si, |S|=2. Here x=r_S, y=r_Si.
// These use the generic kernels at the two ends of the Boolean lattice.
bool middle(Site i, int x, int y) {
    int lo = (x + y + 2) / 3, hi = min(x, y);
    return lo <= hi && 4 * (y - lo) >= 8 - i.C && x - lo >= 2 * (4 - i.A) &&
           y - hi <= 4 * (i.p - i.A) && x - hi <= 4 * (i.q - i.C);
}

int index_of_bit(int mask) {
    // Called only with a single set bit.
    for (int i = 0; i < sites; ++i)
        if (mask == (1 << i)) return i;
    throw std::logic_error("expected a singleton");
}

struct Search {
    vector<Site> types;
    vector<vector<vector<Edge>>> bank;
    array<int, edges> first{}, second{}, bits{};
    array<array<int, sites>, sites> id{};
    array<int, sites> label{};
    array<Site, sites> t{};
    array<Domains, edges + 1> levels;
    Table pick{};
    std::uint64_t profiles = 0, under_budget = 0, nodes = 0, complete = 0;

    Search() {
        int pos = 0;
        for (int i = 0; i < sites; ++i)
            for (int j = i + 1; j < sites; ++j) {
                first[pos] = i;
                second[pos] = j;
                bits[pos] = (1 << i) | (1 << j);
                id[i][j] = id[j][i] = pos++;
            }
        for (int p = 3; p <= 8; ++p)
            for (int q = 5; q <= 16; ++q) {
                if (!one_site(8, p, q)) continue;
                for (int A = (4 + p + 2) / 3; A <= min(4, p); ++A)
                    for (int C = (8 + q + 2) / 3; C <= min(8, q); ++C)
                        if (A == 4 || C == 8) types.push_back({p, q, A, C});
            }
        bank.resize(types.size());
        for (size_t i = 0; i < types.size(); ++i) {
            bank[i].resize(types.size());
            for (size_t j = i; j < types.size(); ++j) {
                // Enumerate in order of x+y, including every allowed tie.
                for (int cost = 11; cost <= 47; ++cost)
                    for (int x = 2; x <= 16; ++x) {
                        int y = cost - x;
                        if (y < 3 || y > 31) continue;
                        auto a = options(types[i], types[j], x, y);
                        if (a.allowed.empty()) continue;
                        auto b = options(types[j], types[i], x, y);
                        if (!b.allowed.empty()) bank[i][j].push_back({x, y, a, b});
                    }
            }
        }
    }
    const Arc *arc(int i, int j) const {
        auto edge = pick[id[i][j]];
        return edge ? &edge->from(i, j) : nullptr;
    }

    bool possible(int r, const Edge &e) const {
        for (int s = 0; s < edges; ++s)
            if (pick[s]) {
                int common = bits[r] & bits[s];
                if (common) {
                    int i = index_of_bit(common);
                    const auto &a = (first[r] == i ? e.forward : e.backward);
                    const auto &b = (first[s] == i ? pick[s]->forward : pick[s]->backward);
                    if (!compatible(a, b)) return false;
                } else {
                    Site i = t[index_of_bit(full ^ bits[r] ^ bits[s])];
                    if (!middle(i, e.x, pick[s]->y) || !middle(i, pick[s]->x, e.y))
                        return false;
                }
            }
        return true;
    }

    // Use the surrounding assigned pairs to narrow the interval for the
    // generic evaluation on each cut between a pair and a triple.
    bool intervals() const {
        for (int r = 0; r < edges; ++r)
            if (pick[r])
                for (int s = 0; s < edges; ++s)
                    if (pick[s] && !(bits[r] & bits[s])) {
                        int i = index_of_bit(full ^ bits[r] ^ bits[s]);
                        int x = pick[r]->x, y = pick[s]->y;
                        int lo = (x + y + 2) / 3, hi = min(x, y);
                        for (int j : {first[r], second[r]})
                            if (auto a = arc(i, j)) {
                                lo = max(lo, y - 2 * a->max_u);
                                hi = min(hi, x - (a->min_w + 1) / 2);
                            }
                        for (int j : {first[s], second[s]})
                            if (auto a = arc(i, j)) {
                                lo = max(lo, x - 2 * a->max_W);
                                hi = min(hi, y - (a->min_U + 1) / 2);
                            }
                        if (lo > hi) return false;
                    }
        return true;
    }

    // Three upper bounds to compare to the support counts in Section 3.
    struct Support {
        int u = 0, W = 0, k = 0;
        void include(int a, int b, int c) {
            u = max(u, min(4, a));
            W = max(W, min(8, b));
            k = max(k, min(4, c));
        }
    };
    bool supports(const Domains &next, int slack, bool final) const {
        for (int i = 0; i < sites; ++i) {
            int u = 0, W = 0, k = 0;
            for (int j = 0; j < sites; ++j)
                if (j != i) {
                    const int r = id[i][j];
                    Support out;
                    if (final) {
                        // A single local option must work in all directions.
                        for (auto a : arc(i, j)->allowed) {
                            bool good = true;
                            for (int l = 0; l < sites; ++l)
                                if (l != i && l != j)
                                    if (!compatible(a, *arc(i, l))) {
                                        good = false;
                                        break;
                                    }
                            if (good) out.include(a.u, a.W, a.k);
                        }
                        if (!out.k) return false;
                    } else if (pick[r]) {
                        auto a = arc(i, j);
                        out.include(a->max_u, a->max_W, a->max_k);
                    } else {
                        int cap = slack + next[r].front()->cost();
                        for (auto e : next[r]) {
                            if (e->cost() > cap) break;
                            const auto &a = e->from(i, j);
                            out.include(a.max_u, a.max_W, a.max_k);
                        }
                    }
                    u += out.u;
                    W += out.W;
                    k += out.k;
                }
            if (k < 12 || (t[i].C < 8 && u < 12) || (t[i].A < 4 && W < 20)) return false;
        }
        return true;
    }

    // base = sum already spent plus the cheapest remaining value on each edge.
    void descend(int depth, int base) {
        ++nodes;
        if (depth == edges) {
            ++complete;
            if (!supports(levels[depth], budget - base, true)) return;
            std::cerr << "unresolved total " << base + 12 << "\n";
            for (auto i : label) std::cerr << i << " ";
            for (auto e : pick) std::cerr << "(" << e->x << "," << e->y << ") ";
            throw std::runtime_error("a rank profile survived");
        }
        auto &old = levels[depth];
        auto &next = levels[depth + 1];
        int chosen = -1;
        for (int r = 0; r < edges; ++r)
            if (!pick[r]) {
                int rest = base - old[r].front()->cost();
                auto &row = next[r];
                row.clear();
                for (auto e : old[r]) {
                    if (rest + e->cost() > budget) break;
                    if (possible(r, *e)) row.push_back(e);
                }
                if (row.empty()) return;
                base = rest + row.front()->cost();
                if (chosen < 0 || row.size() < next[chosen].size()) chosen = r;
            }
        if (!supports(next, budget - base, false)) return;
        const auto &row = next[chosen];
        for (auto e : row) {
            int trial = base - row.front()->cost() + e->cost();
            if (trial > budget) break;
            pick[chosen] = e;
            if (intervals()) descend(depth + 1, trial);
            pick[chosen] = nullptr;
        }
    }

    void visit(int depth, size_t start, int spent) {
        if (depth < sites) {
            for (size_t i = start; i < types.size(); ++i) {
                t[depth] = types[i];
                label[depth] = static_cast<int>(i);
                visit(depth + 1, i, spent + types[i].p + types[i].q);
            }
            return;
        }
        ++profiles;
        int base = spent;
        for (int r = 0; r < edges; ++r) {
            auto &row = bank[label[first[r]]][label[second[r]]];
            if (row.empty()) return;
            base += row.front().cost();
        }
        if (base > budget) return;
        ++under_budget;
        for (int r = 0; r < edges; ++r) {
            auto &row = bank[label[first[r]]][label[second[r]]];
            auto &domain = levels[0][r];
            domain.clear();
            for (const auto &e : row) {
                if (base - row.front().cost() + e.cost() > budget) break;
                domain.push_back(&e);
            }
        }
        descend(0, base);
    }
};
} // namespace

int main() {
    std::cout << "At most 33 x 33 type pairs, 15 x 29 candidate ranks per pair.\n"
              << std::flush;
    Search test;
    test.visit(0, 0, 0);
    std::cout << test.types.size() << " types, " << test.profiles << " multisets, "
              << test.under_budget << " within the initial budget\n"
              << test.nodes << " search nodes, " << test.complete
              << " complete assignments before the final test\n";
    if (test.types.size() != 33 || test.profiles != 435897 || test.under_budget != 154607 ||
        test.nodes != 14594838 || test.complete != 23)
        throw std::runtime_error("unexpected count");
    std::cout << "No rank sum below 243.\n";
}
