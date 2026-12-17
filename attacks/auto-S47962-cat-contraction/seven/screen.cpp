// An exact filter for independent expansions at lengths 5 and 6.
// Each row has a width, a common denominator and (word, real, z) triples.
// For every eligible split, price sum_j c_j (z - bit_j) word_j by
// contracting to triples of letters. Both components are integers.
#include <algorithm>
#include <array>
#include <atomic>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <memory>
#include <mutex>
#include <string>
#include <thread>
#include <vector>
using namespace std;
using Clock = chrono::steady_clock;
using Byte = unsigned char;
struct Z {
    int u, v;
    bool operator==(const Z &b) const { return u == b.u && v == b.v; }
    Z operator*(int p) const { return {u * p, v * p}; }
    Z operator+(Z b) const { return {u + b.u, v + b.v}; }
    Z times_z() const { return {-v, u + v}; }
    int nonzero() const { return u != 0 || v != 0; }
};
constexpr Z unit[6] = {{1, 0}, {0, 1}, {-1, 1}, {-1, 0}, {0, -1}, {1, -1}};
void check(bool b) {
    if (!b) {
        cerr << "failed check" << endl;
        abort();
    }
}
constexpr int pw[6] = {1, 3, 9, 27, 81, 243};
int digit(int w, int j) { return w / pw[j] % 3; }
int factor(int x, int i) { return x == i ? 0 : (x == (i + 1) % 3 ? 1 : -1); }
struct Seed {
    int k;
    int word[17];
    Z c[17];
    int n[6][3]{};
    bool read(istream &f, int nslots) {
        int den;
        if (!(f >> k))
            return false;
        f >> den;
        check(den > 0 && den < 1000 && k >= 9 && k <= 17);
        for (int i = 0; i < k; ++i) {
            int &w = word[i];
            f >> w >> c[i].u >> c[i].v;
            check(bool(f) && w >= 0 && w < pw[nslots] && abs(c[i].u) < 1000 && abs(c[i].v) < 1000);
            for (int j = 0; j < nslots; ++j)
                ++n[j][digit(w, j)];
        }
        for (int i = 0; i < (1 << nslots); ++i) {
            Z t{};
            for (int p = 0; p < k; ++p) {
                int m = 1;
                for (int j = 0; j < nslots; ++j) {
                    int d = digit(word[p], j);
                    m *= d == 2 ? -1 : d == ((i >> j) & 1);
                }
                t = t + c[p] * m;
            }
            check(t == unit[__builtin_popcount(i) % 6] * den);
        }
        return true;
    }
};
inline int fold(int a, int b, int c) { return max(max(a, b), max(c, (1 + a + b + c) / 2)); }
int level2(const Z *x, int dx, int dy) {
    Z h[3][3];
    int z = 0;
    for (int i = 0; i < 3; ++i)
        for (int j = 0; j < 3; ++j) {
            h[i][j] = x[i * dx + j * dy];
            z += h[i][j].nonzero();
        }
    if (!z)
        return 0;
    if (z <= 4)
        return 1;
    if (z <= 7)
        return 2;
    if (z < 9)
        return 3;
    for (int i = 0; i < 3; ++i)
        for (int j = 0; j < 3; ++j)
            if (i != j && h[0][i] == h[1][j])
                return 3;
    return 4;
}
using Values = array<Z, 27>;
int level3(const Values &x) {
    int bound = 0;
    for (int j = 0; j < 3; ++j) {
        int v[3];
        for (int d = 0; d < 3; ++d)
            v[d] = level2(&x[pw[j] * d], pw[(j + 1) % 3], pw[(j + 2) % 3]);
        bound = max(bound, fold(v[0], v[1], v[2]));
    }
    return bound;
}

// With four or five tail letters, run through every set of cuts.
// The projected values only depend on terms surviving all the cuts.
struct Cost {
    int id[2][512]{};
    vector<Byte> q;
    int operator()(int m) const { return q[id[0][m & 511] + id[1][m >> 9]]; }
    void build(const Seed &s, int n, int i, int a, int j = -1, int b = 0) {
        int h = 0, left[3]{}, p[17]{};
        for (int t = 0; t < n; ++t)
            if (t != i && t != j)
                left[h++] = t;
        check(h == 3 && s.k <= 17);
        Values cur{}, cols[17]{};
        int cnt = 0;
        for (int k = 0; k < s.k; ++k) {
            int w = s.word[k];
            int scalar = factor(digit(w, i), a);
            if (j >= 0)
                scalar *= factor(digit(w, j), b);
            if (!scalar)
                continue;
            p[k] = 1 << cnt;
            for (int u = 0; u < 27; ++u) {
                int b0 = scalar;
                for (int t = 0; t < 3; ++t)
                    b0 *= factor(digit(w, left[t]), digit(u, t));
                cur[u] = cur[u] + s.c[k].times_z() * b0;
                cols[cnt][u] = s.c[k] * (-b0);
            }
            ++cnt;
        }
        q.resize(1 << cnt);
        q[0] = level3(cur);
        for (int x = 1; x < (1 << cnt); ++x) {
            int m = x ^ (x >> 1), t = __builtin_ctz(x);
            int sign = (m >> t) & 1 ? 1 : -1;
            for (int y = 0; y < 27; ++y)
                cur[y] = cur[y] + cols[t][y] * sign;
            q[m] = level3(cur);
        }
        for (int d = 0; d < 2; ++d)
            for (int u = 1; u < (d ? 256 : 512); ++u)
                id[d][u] = id[d][u & (u - 1)] + p[9 * d + __builtin_ctz(u)];
    }
};
struct Prices {
    Cost t[10][3][3];
    void build(const Seed &s, int n) {
        if (n == 4) {
            for (int i = 0; i < n; ++i)
                for (int a = 0; a < 3; ++a)
                    t[i][a][0].build(s, n, i, a);
        } else {
            int r = 0;
            for (int i = 0; i < n; ++i)
                for (int j = i + 1; j < n; ++j, ++r)
                    for (int a = 0; a < 3; ++a)
                        for (int b = 0; b < 3; ++b)
                            t[r][a][b].build(s, n, i, a, j, b);
        }
    }
    bool pass(const Seed &s, int n, int m, int k) const {
        if (n == 4) {
            for (int i = 0; i < n; ++i) {
                int p[3];
                for (int a = 0; a < 3; ++a)
                    p[a] = max(s.n[i][a], t[i][a][0](m));
                if (fold(p[0], p[1], p[2]) > k)
                    return false;
            }
            return true;
        }
        int need[5][3];
        for (int i = 0; i < 5; ++i)
            for (int a = 0; a < 3; ++a)
                need[i][a] = s.n[i][a];
        int r = 0;
        for (int i = 0; i < 5; ++i)
            for (int j = i + 1; j < 5; ++j, ++r) {
                int p[3][3];
                for (int a = 0; a < 3; ++a)
                    for (int b = 0; b < 3; ++b)
                        p[a][b] = t[r][a][b](m);
                for (int a = 0; a < 3; ++a) {
                    need[i][a] = max(need[i][a], fold(p[a][0], p[a][1], p[a][2]));
                    need[j][a] = max(need[j][a], fold(p[0][a], p[1][a], p[2][a]));
                }
                for (int d : {i, j})
                    if (fold(need[d][0], need[d][1], need[d][2]) > k)
                        return false;
            }
        return true;
    }
};

struct Outcome {
    long long tested = 0;
    vector<int> hits;
};
Outcome early(const Seed &s, int n, int goal) {
    Outcome r;
    auto p = make_unique<Prices>();
    p->build(s, n);
    int k = goal - s.k;
    for (int m = 0; m < 1 << s.k; ++m) {
        int a = __builtin_popcount(m);
        if (a > k || s.k - a > k)
            continue;
        ++r.tested;
        if (p->pass(s, n, m, k))
            r.hits.push_back(m);
    }
    return r;
}
int main(int argc, char **argv) {
    if (argc != 5) {
        cerr << "usage: screen width input output threads\n";
        return 1;
    }
    int n = stoi(argv[1]), threads = stoi(argv[4]);
    check(n >= 4 && n <= 5 && threads >= 1 && threads <= 24);
    vector<Seed> S;
    ifstream in(argv[2]);
    check(bool(in));
    while (true) {
        Seed t{};
        if (!t.read(in, n))
            break;
        check(t.k >= (n == 4 ? 9 : 15) && t.k <= (n == 4 ? 11 : 17));
        S.push_back(t);
    }
    check(in.eof() && !S.empty());
    ofstream out(argv[3]);
    check(bool(out));
    cout << "Largest lookup table capped at 2^17 bytes. Workers " << threads << ". Seeds "
         << S.size() << endl;
    auto t0 = Clock::now();
    atomic<int> next{0};
    int goal = n == 4 ? 17 : 26;
    long long tested = 0, kept = 0;
    int count = 0;
    mutex mu;
    vector<thread> jobs;
    for (int i = 0; i < threads; ++i)
        jobs.emplace_back([&]() {
            for (;;) {
                int t = next.fetch_add(1);
                if (t >= int(S.size()))
                    break;
                const Seed &s = S[t];
                auto q = early(s, n, goal);
                lock_guard<mutex> guard(mu);
                ++count;
                tested += q.tested;
                kept += q.hits.size();
                for (int a : q.hits)
                    out << t << " " << a << "\n";
                if (count == 1 || count % 2000 == 0 || count == int(S.size())) {
                    out.flush();
                    check(bool(out));
                    double dt = chrono::duration<double>(Clock::now() - t0).count();
                    cout << count << " inputs " << tested << " eligible " << kept << " remaining "
                         << dt << " seconds" << endl;
                }
            }
        });
    for (auto &t : jobs)
        t.join();
    check(count == int(S.size()));
    out.close();
    check(bool(out));
    return 0;
}
