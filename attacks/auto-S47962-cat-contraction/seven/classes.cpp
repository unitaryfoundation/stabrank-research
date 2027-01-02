// Orbit closure and the two-support join for the residual dependent case.
// Supports use ternary word numbers. All successful rational lifts and
// rejected dependencies are multiplied back over the integers.
#include <iostream>
#include <sstream>
#include <vector>
#include <array>
#include <algorithm>
#include <numeric>
#include <map>
#include <set>
#include <chrono>
#include <string>
#include <fstream>
#include <cstdint>
#include <cassert>
using namespace std;
using u16 = uint16_t;
template <int N, int B> struct Canon {
    static constexpr int M = N == 3 ? 27 : N == 4 ? 81 : N == 5 ? 243 : 729;
    using Row = array<u16, B>;
    vector<array<u16, M>> perms;
    array<array<u16, M>, M> sub{};
    array<u16, M> least;
    array<vector<int>, M> best;
    int power[6] = {1, 3, 9, 27, 81, 243};
    int digit(int w, int t) const { return w / power[t] % 3; }
    Canon() {
        array<int, N> ind;
        iota(ind.begin(), ind.end(), 0);
        do {
            array<u16, M> d;
            for (int i = 0; i < M; ++i) {
                int z = 0;
                for (int j = 0; j < N; ++j)
                    z += power[j] * digit(i, ind[j]);
                d[i] = z;
            }
            perms.push_back(d);
        } while (next_permutation(ind.begin(), ind.end()));
        for (int i = 0; i < M; ++i) {
            for (int j = 0; j < M; ++j) {
                int d = 0;
                for (int k = 0; k < N; ++k)
                    d += power[k] * ((3 + digit(j, k) - digit(i, k)) % 3);
                sub[i][j] = d;
            }
            int q = M;
            for (auto &r : perms)
                q = min<int>(q, r[i]);
            least[i] = q;
            for (int k = 0; k < int(perms.size()); ++k)
                if (perms[k][i] == q)
                    best[i].push_back(k);
        }
    }
    // Every lexicographically first representative starts with zero.
    // Try the ordered pair that gives the smallest possible second entry
    // after translation and permutation. Reverse the order for reflection.
    Row canon(const Row &s) const {
        int q = M;
        for (int i : s)
            for (int j : s)
                if (i != j)
                    q = min<int>(q, least[sub[i][j]]);
        assert(q != 0 && q < M);
        Row w, r;
        w.fill(M);
        for (int i : s) {
            for (int j : s) {
                int p = sub[i][j];
                if (least[p] != q)
                    continue;
                for (int t : best[p]) {
                    const auto &d = perms[t];
                    for (int k = 0; k < B; ++k)
                        r[k] = d[sub[i][s[k]]];
                    sort(r.begin(), r.end());
                    if (r < w)
                        w = r;
                    for (int k = 0; k < B; ++k)
                        r[k] = d[sub[s[k]][j]];
                    sort(r.begin(), r.end());
                    if (r < w)
                        w = r;
                }
            }
        }
        return w;
    }
};
constexpr long long P = 2147483647;
using Int = long long;
int small(Int a) {
    a %= P;
    return a < 0 ? a + P : a;
}
int sym(Int a) {
    int r = small(a);
    return r > P / 2 ? r - P : r;
}
int inv(int a) {
    Int v = a, u = 1;
    for (int d = P - 2; d; d >>= 1) {
        if (d & 1)
            u = u * v % P;
        v = v * v % P;
    }
    return u;
}
using Coef = array<int, 2>;
Coef Z[6] = {{1, 0}, {0, 1}, {-1, 1}, {-1, 0}, {0, -1}, {1, -1}};
template <int N, int B> struct Solver : Canon<N, B> {
    using Base = Canon<N, B>;
    using Row = typename Base::Row;
    static constexpr int W = 1 << N, M = Base::M;
    using R = array<int, B + 2>;
    array<array<int, W>, M> cols;
    Solver() {
        for (int w = 0; w < M; w++)
            for (int i = 0; i < W; ++i) {
                int y = 1;
                for (int k = 0; k < N; ++k) {
                    int t = this->digit(w, k);
                    y *= t == 2 ? -1 : (t == ((i >> k) & 1));
                }
                cols[w][i] = y;
            }
    }
    // Return 1 for a verified basis, 0 for a dependent set mod P,
    // -1 for a missing span and -2 for an extra zero.
    int solve(const Row &r, array<Coef, B> &A, int &D) {
        array<R, W> V;
        for (int i = 0; i < W; ++i) {
            for (int j = 0; j < B; ++j)
                V[i][j] = cols[r[j]][i];
            for (int b : {0, 1})
                V[i][B + b] = Z[__builtin_popcount(i) % 6][b];
        }
        for (int p = 0; p < B; ++p) {
            int i = p;
            while (i < W && !V[i][p])
                ++i;
            if (i == W) {
                // Verify the dependence over the integers before discarding.
                for (int a = 1; a <= 120; ++a) {
                    bool ok = true;
                    for (int t = 0; t < W; ++t) {
                        Int q = Int(a) * cols[r[p]][t];
                        for (int j = 0; j < p; ++j)
                            q -= Int(cols[r[j]][t]) * sym(Int(a) * V[j][p]);
                        if (q) {
                            ok = false;
                            break;
                        }
                    }
                    if (ok)
                        return 0;
                }
                throw runtime_error("rank drop not certified");
            }
            swap(V[i], V[p]);
            int d = inv(V[p][p]);
            for (int j = p; j < B + 2; ++j)
                V[p][j] = small(Int(V[p][j]) * d);
            for (i = 0; i < W; ++i)
                if (i != p && V[i][p]) {
                    Int c = V[i][p];
                    for (int j = p; j < B + 2; ++j)
                        V[i][j] = small(V[i][j] - c * V[p][j]);
                }
        }
        for (int i = B; i < W; ++i)
            if (V[i][B] || V[i][B + 1])
                return -1;
        for (D = 1; D <= 120; ++D) {
            int a = 0;
            for (int i = 0; i < B; i++)
                for (int h : {0, 1})
                    a = max(a, abs(A[i][h] = sym(Int(D) * V[i][B + h])));
            if (a <= 120)
                break;
        }
        if (D > 120)
            throw runtime_error("unknown coefficient");
        for (int i = 0; i < W; ++i)
            for (int h : {0, 1}) {
                int a = 0;
                for (int t = 0; t < B; ++t)
                    a += cols[r[t]][i] * A[t][h];
                if (a != Z[__builtin_popcount(i) % 6][h] * D)
                    throw runtime_error("bad lift");
            }
        for (auto &a : A)
            if (!a[0] && !a[1])
                return -2;
        return 1;
    }
    bool contains(const Row &r) {
        array<Coef, B> A;
        int d;
        return solve(r, A, d) == 1;
    }
    void closure(set<Row> &S, vector<Row> &todo) {
        long long checks = 0;
        for (size_t h = 0; h < todo.size(); ++h) {
            Row r = todo[h];
            array<Coef, B> a;
            int d = 0;
            if (solve(r, a, d) != 1)
                throw runtime_error("unexpected closure source");
            for (int i = 0; i < B; ++i)
                for (int j = 0; j < B; ++j)
                    if (i != j && a[i] != a[j]) {
                        int m = this->sub[r[i]][r[j]], index = 0;
                        while (m > 2 && m % 3 == 0) {
                            ++index;
                            m /= 3;
                        }
                        if (m > 2)
                            continue;
                        int x = this->digit(r[i], index), y = this->digit(r[j], index);
                        Row s = r;
                        s[i] += (3 - 2 * x - y) * this->power[index];
                        Row b = this->canon(s);
                        ++checks;
                        if (S.insert(b).second)
                            todo.push_back(b);
                    }
        }
        cerr << "closure checked " << checks << " pivots\n";
    }
    void expand(set<Row> &S, vector<Row> &todo, string name) {
        ifstream in(name);
        if (!in)
            throw runtime_error(name);
        Row r{};
        long long extra = 0;
        while (in >> r[0]) {
            for (int j = 1; j < B - 1; ++j)
                in >> r[j];
            for (int i = 0; i < B - 1; ++i)
                for (int l = 0; l < N; ++l) {
                    Row q = r;
                    int x = this->digit(q[i], l), d = this->power[l];
                    q[i] = r[i] + d * ((x + 1) % 3 - x);
                    q[B - 1] = r[i] + d * ((x + 2) % 3 - x);
                    auto t = q;
                    sort(t.begin(), t.end());
                    if (adjacent_find(t.begin(), t.end()) != t.end())
                        continue;
                    q = this->canon(q);
                    if (!S.count(q) && contains(q)) {
                        S.insert(q);
                        todo.push_back(q);
                        ++extra;
                    }
                }
        }
        cerr << "new from expansion " << extra << "\n";
    }
    void save(const vector<Row> &X, string name) {
        ofstream out(name);
        int d;
        array<Coef, B> c;
        map<int, int> freq, denom;
        for (auto &r : X) {
            if (solve(r, c, d) != 1)
                throw runtime_error("bad candidate");
            out << B << " " << d;
            int score = 0;
            for (int i = 0; i < B; ++i) {
                out << " " << r[i] << " " << c[i][0] << " " << c[i][1];
                for (int t = 0; t < 6; ++t)
                    if (c[i][0] == d * Z[t][0] && c[i][1] == d * Z[t][1])
                        score += 1 - 2 * (t & 1);
            }
            ++freq[score];
            ++denom[d];
            out << "\n";
        }
        if (!out || denom.size() != 1 || denom.begin()->first != 1)
            throw runtime_error("output");
        if (N == 6 && freq.rbegin()->first != -12)
            throw runtime_error("score failure");
        cerr << "score histogram ";
        for (auto &[s, n] : freq)
            cerr << s << ":" << n << " ";
        cerr << "\n";
        cerr << "denominator histogram ";
        for (auto &[s, n] : denom)
            cerr << s << ":" << n << " ";
        cerr << "\n";
    }
    void build(string before, string path) {
        set<Row> S;
        Row r;
        long long count = 0, skip = 0;
        while (cin >> r[0]) {
            for (int i = 1; i < B; ++i)
                cin >> r[i];
            if (!cin || *max_element(r.begin(), r.end()) >= M)
                throw runtime_error("malformed support");
            ++count;
            Row b = this->canon(r);
            if (S.count(b))
                continue;
            array<Coef, B> co;
            int d;
            auto status = solve(b, co, d);
            if (status != 1) {
                ++skip;
                continue;
            }
            S.insert(b);
        }
        if (!cin.eof() || !count)
            throw runtime_error("missing records");
        cerr << count << " candidates " << S.size() << " orbits " << skip << " skipped\n";
        vector<Row> W(S.begin(), S.end());
        expand(S, W, before);
        closure(S, W);
        cerr << W.size() << " classes\n";
        sort(W.begin(), W.end());
        save(W, path);
        if (W.size() != (B == 17 ? 35520 : 5397))
            throw runtime_error("wrong class count");
    }
};

// If every contraction at a most frequent letter is dependent, take
// two such letters in one slot. Their projected supports must share
// the words of the smallest group, possibly more.

template <int N, int B> struct Pairs {
    static constexpr int K = (B + 1) / 2, L = 3 * K - 1;
    using Source = Canon<N, B>;
    using Row = typename Source::Row;
    using Final = Solver<N + 1, L>;
    using Wide = typename Final::Row;
    static constexpr int M = Source::M;
    Source canon;
    Final target;
    set<Row> Dset;
    vector<Row> D;
    set<Wide> seen;
    long long candidates = 0, raw = 0, tested = 0, matched = 0, allprojs = 0;
    bool possible(const Wide &s) {
        for (int j = 0; j < N; ++j) {
            array<int, 3> c{};
            int h = target.power[j];
            for (int i : s)
                ++c[(i / h) % 3];
            if (*max_element(c.begin(), c.end()) > K)
                return false;
        }
        ++tested;
        for (int j = 0; j < N; ++j) {
            int h = target.power[j];
            for (int d = 0; d < 3; ++d) {
                Row w;
                int n = 0;
                for (int i : s)
                    if (i / h % 3 != d) {
                        if (n < B)
                            w[n] = i / (3 * h) * h + i % h;
                        ++n;
                    }
                if (n > B)
                    continue;
                if (n != B)
                    throw runtime_error("unbalanced");
                sort(w.begin(), w.end());
                if (adjacent_find(w.begin(), w.end()) != w.end())
                    return false;
                if (!Dset.count(canon.canon(w)))
                    return false;
            }
        }
        ++allprojs;
        Wide t = target.canon(s);
        if (!seen.insert(t).second)
            return false;
        if (!target.contains(t))
            return false;
        ++matched;
        for (int c : t)
            cout << c << " ";
        cout << "\n";
        return true;
    }
    void merge(const Row &s, const Row &r, const array<bool, M> &here) {
        int both[B], m = 0;
        bool common[M]{};
        Wide w;
        int a = 0;
        for (int i : r)
            if (here[i]) {
                both[m++] = i;
                common[i] = true;
            } else
                w[a++] = i + M;
        for (int i : s)
            if (!common[i])
                w[a++] = i;
        auto rec = [&](auto &&self, int q, int t, int h) -> void {
            if (h == m) {
                ++candidates;
                possible(w);
                return;
            }
            if (q < K - 1) {
                w[t] = 2 * M + both[h];
                self(self, q + 1, t + 1, h + 1);
            }
            if (q + m - h > K - 1) {
                w[t] = both[h];
                w[t + 1] = both[h] + M;
                self(self, q, t + 2, h + 1);
            }
        };
        rec(rec, 0, a, 0);
    }
    void run(string fname) {
        ifstream in(fname);
        if (!in)
            throw runtime_error(fname);
        Row s;
        while (in >> s[0]) {
            for (int i = 1; i < B; ++i)
                in >> s[i];
            Dset.insert(canon.canon(s));
            D.push_back(s);
            for (auto &a : s)
                a = canon.sub[a][0];
            D.push_back(s);
        }
        if (Dset.size() != (N == 4 ? 98 : 25))
            throw runtime_error("dependent list");
        cerr << N << " classes " << Dset.size() << "\n";
        for (auto &t : D) {
            array<bool, M> here{};
            for (auto i : t)
                here[i] = true;
            for (auto &h : D)
                for (auto &p : canon.perms) {
                    array<int, M> n{};
                    Row a;
                    for (int j = 0; j < B; ++j)
                        a[j] = p[h[j]];
                    for (int i : t)
                        for (int j : a)
                            ++n[canon.sub[j][i]];
                    for (int x = 0; x < M; ++x)
                        if (n[x] >= K - 1) {
                            ++raw;
                            Row y;
                            for (int j = 0; j < B; ++j)
                                y[j] = canon.sub[canon.sub[x][0]][a[j]];
                            merge(t, y, here);
                        }
                }
        }
        if (allprojs)
            throw runtime_error("check an unexpected dependent join");
        cerr << "match opportunities " << raw << " ways to choose C " << candidates << " balanced "
             << tested << " all dependent " << allprojs << " supports " << seen.size()
             << " solutions " << matched << "\n";
    }
};

int main(int argc, char **argv) {
    ios::sync_with_stdio(false);
    if (argc != 2)
        throw runtime_error("usage: classes join|5|6");
    cerr << "Largest tables 729 x 729 and 720 x 729. Candidate rows streamed.\n";
    string which = argv[1];
    if (which == "join") {
        static Pairs<4, 11> first;
        first.run("dep4.in");
        static Pairs<5, 17> second;
        second.run("dep5.in");
    } else if (which == "5") {
        static Solver<5, 17> a;
        a.build("inc5.in", "I5.txt");
    } else if (which == "6") {
        static Solver<6, 26> b;
        b.build("inc6.in", "I6.txt");
    } else
        throw runtime_error("unknown task");
}
