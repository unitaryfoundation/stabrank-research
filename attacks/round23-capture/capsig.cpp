// Round 23 agent 27 (route 37 Q 6.2): capsp.cpp (agent 01) with a PHASE-TWISTED layer target
//   psi_sigma = N^{-1/2} sigma(x) 1[|x| = k],  |sigma| = 1.
// Everything else (sparse universe, Gram capture b^* G^{-1} b, exchange search) is agent 01's capsp unchanged.
// sigma modes: 0 const; 1 random unimodular (hash); 2 random sign; 3 T on a random half A: w^{|x & A|};
//              4 controlled-T graph: w^{sum_{st in E} x_s x_t}, E random (p=1/2); 5 read from file;
//              6 random eighth roots w^{r(x)}.
// Optional output: phases of P_S psi_sigma on the layer for the final M (for the alternating adversary).
// Build: g++ -O3 -march=native -std=c++17 -pthread capsig.cpp -o capsig
// Run:   ./capsig n k Mmax secsPerM threads dmax outfile pool nmut sigmode sigseed [sigin] [sigout]
#include <algorithm>
#include <atomic>
#include <chrono>
#include <cmath>
#include <complex>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <mutex>
#include <random>
#include <string>
#include <thread>
#include <vector>

using namespace std;
using cd = complex<double>;
static int n, K, DMAX;
static double PSI;  // 1/sqrt(binom(n,k))
static vector<uint32_t> layer;
static vector<cd> sigl;  // sigma on layer points, same order as `layer` (sorted)
static inline cd psi_at(uint32_t x) {
    if (__builtin_popcount(x) != K) return cd(0, 0);
    size_t i = lower_bound(layer.begin(), layer.end(), x) - layer.begin();
    return PSI * sigl[i];
}

struct State {
    uint32_t x0 = 0;
    vector<uint32_t> G;
    uint32_t L0 = 0, L1 = 0;
    uint32_t Q[32] = {0};
};
struct Mat {
    vector<uint32_t> idx;
    vector<cd> c;
    cd cp;  // <s, psi>
};
static int rank_of(const vector<uint32_t>& G) {
    uint32_t piv[32] = {0};
    int r = 0;
    for (uint32_t v : G) {
        for (int b = 31; b >= 0; b--) {
            if (!(v >> b & 1)) continue;
            if (!piv[b]) { piv[b] = v; r++; break; }
            v ^= piv[b];
        }
    }
    return r;
}
static bool indep_add(const vector<uint32_t>& G, uint32_t v) {
    if (!v) return false;
    vector<uint32_t> H = G;
    H.push_back(v);
    return rank_of(H) == (int)H.size();
}
static inline int phase_of(const State& s, uint32_t x) {
    int e = __builtin_popcount(x & s.L0) + 2 * __builtin_popcount(x & s.L1);
    int q = 0;
    uint32_t y = x;
    while (y) { int j = __builtin_ctz(y); y &= y - 1; q += __builtin_popcount(x & s.Q[j]); }
    return (e + 2 * (q & 1)) & 3;
}
static const cd PH[4] = {cd(1, 0), cd(0, 1), cd(-1, 0), cd(0, -1)};
static void materialize(const State& s, Mat& m) {
    int d = s.G.size();
    size_t np = (size_t)1 << d;
    m.idx.resize(np); m.c.resize(np);
    double sc = pow(2.0, -0.5 * d);
    uint32_t x = s.x0;
    m.cp = 0;  // <s, psi> = sum conj(s) psi
    for (size_t t = 0; t < np; t++) {
        if (t) x ^= s.G[__builtin_ctzll(t)];
        m.idx[t] = x; m.c[t] = sc * PH[phase_of(s, x)];
        m.cp += conj(m.c[t]) * psi_at(x);
    }
}

using RNG = mt19937_64;
static inline double U01(RNG& g) { return (g() >> 11) * (1.0 / 9007199254740992.0); }
static uint32_t universe() { return n >= 32 ? 0xffffffffu : ((1u << n) - 1); }
static int rand_coord(RNG& g, uint32_t mask) {
    int c = __builtin_popcount(mask);
    int r = g() % c;
    for (int j = 0; j < 32; j++) if (mask >> j & 1) { if (!r) return j; r--; }
    return 0;
}
static void random_phase(State& s, RNG& g) {
    uint32_t act = 0;
    for (auto v : s.G) act |= v;
    s.L0 = s.L1 = 0;
    for (int j = 0; j < 32; j++) s.Q[j] = 0;
    double u = U01(g);
    if (u < 0.3) return;
    if (u < 0.5) {
        int c = g() % 4, b = g() % 2;
        if (c & 1) s.L0 = act;
        if (c & 2) s.L1 = act;
        if (b) for (int j = 0; j < n; j++) if (act >> j & 1) s.Q[j] = act & ~((2u << j) - 1);
        return;
    }
    double dens = 0.5 * U01(g);
    for (int j = 0; j < n; j++) {
        if (!(act >> j & 1)) continue;
        if (U01(g) < dens) { int c = g() % 4; if (c & 1) s.L0 |= 1u << j; if (c & 2) s.L1 |= 1u << j; }
        for (int l = j + 1; l < n; l++) if ((act >> l & 1) && U01(g) < dens) s.Q[j] |= 1u << l;
    }
}
static void restrict_once(State& s, RNG& g) {
    int d = s.G.size();
    if (d < 1) return;
    uint32_t T = 0;
    while (!T) T = g() & ((1u << d) - 1);
    int a = rand_coord(g, T);
    if (g() & 1) s.x0 ^= s.G[a];
    for (int b = 0; b < d; b++) if (b != a && (T >> b & 1)) s.G[b] ^= s.G[a];
    s.G.erase(s.G.begin() + a);
}
static State gen_fresh(RNG& g) {
    State s;
    uint32_t uni = universe();
    double u = U01(g);
    if (u < 0.75) {
        int lo_m = max(2, K - 1), hi_m = min(n, DMAX + 3);
        int m = lo_m + g() % (hi_m - lo_m + 1);
        vector<int> co;
        for (int j = 0; j < n; j++) co.push_back(j);
        shuffle(co.begin(), co.end(), g);
        double v = U01(g);
        int t = v < 0.6 ? 1 : (v < 0.9 ? 2 : 3);
        t = min(t, m);
        vector<int> cut;
        for (int z = 0; z < t - 1; z++) cut.push_back(1 + g() % (m - 1));
        cut.push_back(0); cut.push_back(m);
        sort(cut.begin(), cut.end());
        for (int b = 0; b + 1 < (int)cut.size(); b++) {
            int lo = cut[b], hi = cut[b + 1];
            if (hi <= lo) continue;
            int par = (t == 1 && U01(g) < 0.8) ? (K & 1) : (g() & 1);
            if (par) s.x0 |= 1u << co[lo];
            for (int j = lo + 1; j < hi; j++) s.G.push_back((1u << co[lo]) | (1u << co[j]));
        }
        if (m < n && U01(g) < 0.2) { int z = 1 + g() % 2; for (int y = 0; y < z; y++) s.x0 |= 1u << co[m + g() % (n - m)]; }
        random_phase(s, g);
        if (U01(g) < 0.4) { int z = 1 + g() % 3; for (int y = 0; y < z; y++) restrict_once(s, g); }
    } else if (u < 0.95) {
        int d = 1 + g() % max(1, min(DMAX, n - 1));
        auto lp = [&]() { return layer[g() % layer.size()]; };
        s.x0 = lp();
        for (int tries = 0; tries < 4 * d && (int)s.G.size() < d; tries++) {
            uint32_t v = lp() ^ s.x0;
            if (indep_add(s.G, v)) s.G.push_back(v);
        }
        random_phase(s, g);
    } else {
        int d = 1 + g() % max(1, min(DMAX, n - 1));
        s.x0 = g() & uni;
        for (int tries = 0; tries < 4 * d && (int)s.G.size() < d; tries++) {
            uint32_t v = g() & uni;
            if (indep_add(s.G, v)) s.G.push_back(v);
        }
        random_phase(s, g);
    }
    while ((int)s.G.size() > DMAX) restrict_once(s, g);
    return s;
}
static void mutate(State& s, RNG& g) {
    uint32_t act = 0;
    for (auto v : s.G) act |= v;
    uint32_t uni = universe();
    uint32_t pick = (act && U01(g) < 0.85) ? act : uni;
    int d = s.G.size();
    double u = U01(g);
    if (u < 0.25) {
        int j = rand_coord(g, pick), l = rand_coord(g, pick);
        if (j == l) return;
        if (j > l) swap(j, l);
        s.Q[j] ^= 1u << l;
    } else if (u < 0.45) {
        int j = rand_coord(g, pick);
        int c = (((s.L0 >> j) & 1) + 2 * ((s.L1 >> j) & 1) + 1 + g() % 3) & 3;
        s.L0 = (s.L0 & ~(1u << j)) | ((uint32_t)(c & 1) << j);
        s.L1 = (s.L1 & ~(1u << j)) | ((uint32_t)(c >> 1) << j);
    } else if (u < 0.55) {
        restrict_once(s, g);
    } else if (u < 0.65) {
        if (d >= DMAX) { restrict_once(s, g); return; }
        uint32_t v = 1u << rand_coord(g, uni);
        if (g() & 1) v ^= 1u << rand_coord(g, uni);
        if (indep_add(s.G, v)) s.G.push_back(v);
    } else if (u < 0.75) {
        uint32_t v = 1u << rand_coord(g, uni);
        if (g() & 1) v ^= 1u << rand_coord(g, uni);
        s.x0 ^= v;
    } else if (u < 0.92) {
        if (!d) return;
        int a = g() % d;
        uint32_t old = s.G[a];
        uint32_t v = old ^ (1u << rand_coord(g, uni));
        s.G.erase(s.G.begin() + a);
        if (indep_add(s.G, v)) s.G.insert(s.G.begin() + a, v);
        else s.G.insert(s.G.begin() + a, old);
    } else {
        if (g() & 1) {
            int c = 1 + g() % 3;
            for (int j = 0; j < n; j++) if (act >> j & 1) {
                int e = (((s.L0 >> j) & 1) + 2 * ((s.L1 >> j) & 1) + c) & 3;
                s.L0 = (s.L0 & ~(1u << j)) | ((uint32_t)(e & 1) << j);
                s.L1 = (s.L1 & ~(1u << j)) | ((uint32_t)(e >> 1) << j);
            }
        } else {
            for (int j = 0; j < n; j++) if (act >> j & 1) s.Q[j] ^= act & ~((2u << j) - 1);
        }
    }
    s.x0 &= uni;
}

// ---------------- universe (open addressing) ----------------
struct Universe {
    vector<uint32_t> key;
    vector<int> val;
    uint32_t mask = 0;
    int size = 0;
    void init(size_t expected) {
        size_t cap = 16;
        while (cap < 2 * expected + 16) cap <<= 1;
        key.assign(cap, 0xffffffffu); val.assign(cap, -1); mask = cap - 1; size = 0;
    }
    static inline uint32_t h(uint32_t x) { x ^= x >> 16; x *= 0x7feb352d; x ^= x >> 15; x *= 0x846ca68b; x ^= x >> 16; return x; }
    int insert(uint32_t x) {
        uint32_t i = h(x) & mask;
        while (key[i] != 0xffffffffu) { if (key[i] == x) return val[i]; i = (i + 1) & mask; }
        key[i] = x; val[i] = size; return size++;
    }
    inline int find(uint32_t x) const {
        uint32_t i = h(x) & mask;
        while (key[i] != 0xffffffffu) { if (key[i] == x) return val[i]; i = (i + 1) & mask; }
        return -1;
    }
};
struct Cur {
    int M;
    vector<State> st;
    vector<Mat> mt;
    Universe U;
    vector<vector<cd>> dense;
    vector<vector<cd>> G;
    vector<cd> b;
    void rebuild() {
        size_t tot = 0;
        for (auto& m : mt) tot += m.idx.size();
        U.init(tot);
        for (auto& m : mt) for (auto x : m.idx) U.insert(x);
        dense.assign(M, vector<cd>(U.size, 0));
        for (int i = 0; i < M; i++) for (size_t t = 0; t < mt[i].idx.size(); t++) dense[i][U.find(mt[i].idx[t])] = mt[i].c[t];
        G.assign(M, vector<cd>(M, 0));
        b.resize(M);
        for (int i = 0; i < M; i++) {
            b[i] = mt[i].cp;
            for (int j = 0; j < M; j++) {
                cd s = 0;
                const Mat& m = mt[j];
                for (size_t t = 0; t < m.idx.size(); t++) s += conj(dense[i][U.find(m.idx[t])]) * m.c[t];
                G[i][j] = s;
            }
        }
    }
};
static bool chol(const vector<vector<cd>>& A, vector<vector<cd>>& L) {
    int m = A.size();
    L.assign(m, vector<cd>(m, 0));
    for (int j = 0; j < m; j++) {
        cd s = A[j][j];
        for (int k = 0; k < j; k++) s -= L[j][k] * conj(L[j][k]);
        if (s.real() < 1e-9) return false;
        L[j][j] = sqrt(s.real());
        for (int i = j + 1; i < m; i++) {
            cd t = A[i][j];
            for (int k = 0; k < j; k++) t -= L[i][k] * conj(L[j][k]);
            L[i][j] = t / L[j][j];
        }
    }
    return true;
}
static void fsolve(const vector<vector<cd>>& L, const vector<cd>& rhs, vector<cd>& z) {
    int m = L.size();
    z.resize(m);
    for (int i = 0; i < m; i++) { cd t = rhs[i]; for (int k = 0; k < i; k++) t -= L[i][k] * z[k]; z[i] = t / L[i][i]; }
}
static void bsolve(const vector<vector<cd>>& L, const vector<cd>& rhs, vector<cd>& z) {
    int m = L.size();
    z.resize(m);
    for (int i = m - 1; i >= 0; i--) { cd t = rhs[i]; for (int k = i + 1; k < m; k++) t -= conj(L[k][i]) * z[k]; z[i] = t / L[i][i]; }
}
static double set_res(const Cur& C) {
    vector<vector<cd>> L;
    if (!chol(C.G, L)) return 2;
    vector<cd> z;
    fsolve(L, C.b, z);
    double s = 0;
    for (auto& v : z) s += norm(v);
    return 1 - s;
}
struct Ctx {
    vector<int> O;
    vector<vector<cd>> L;
    vector<cd> w;
    double res0;
    bool ok;
};
static void make_ctx(const Cur& C, int p, Ctx& X) {
    X.O.clear();
    for (int i = 0; i < C.M; i++) if (i != p) X.O.push_back(i);
    int m = X.O.size();
    vector<vector<cd>> A(m, vector<cd>(m));
    vector<cd> bo(m);
    for (int a = 0; a < m; a++) { bo[a] = C.b[X.O[a]]; for (int c = 0; c < m; c++) A[a][c] = C.G[X.O[a]][X.O[c]]; }
    X.ok = chol(A, X.L);
    if (!X.ok) return;
    vector<cd> z;
    fsolve(X.L, bo, z);
    bsolve(X.L, z, X.w);
    double s = 0;
    for (auto& v : z) s += norm(v);
    X.res0 = 1 - s;
}
static double gain(const Cur& C, const Ctx& X, const Mat& m, vector<int>& uidx, vector<cd>& gv, vector<cd>& z) {
    size_t np = m.idx.size();
    uidx.resize(np);
    for (size_t t = 0; t < np; t++) uidx[t] = C.U.find(m.idx[t]);
    int mo = X.O.size();
    gv.assign(mo, 0);
    for (int a = 0; a < mo; a++) {
        const cd* D = C.dense[X.O[a]].data();
        cd s = 0;
        for (size_t t = 0; t < np; t++) if (uidx[t] >= 0) s += conj(D[uidx[t]]) * m.c[t];
        gv[a] = s;
    }
    cd num = m.cp;
    for (int a = 0; a < mo; a++) num -= conj(gv[a]) * X.w[a];
    double nn = norm(num);
    if (nn < 1e-16) return 0;
    fsolve(X.L, gv, z);
    double pd = 1;
    for (auto& v : z) pd -= norm(v);
    if (pd < 1e-7) return 0;
    return nn / pd;
}

static chrono::steady_clock::time_point T0;
static double el() { return chrono::duration<double>(chrono::steady_clock::now() - T0).count(); }
static mutex mu;
static vector<double> bestres;
static vector<vector<State>> bestset;
static int POOL = 1500, NMUT = 150;

static void worker(int M, unsigned seed, double tend) {
    RNG g(seed * 1000003ULL + M * 7919ULL + 4242);
    vector<State> ps(POOL);
    vector<Mat> pm(POOL);
    for (int i = 0; i < POOL; i++) { ps[i] = gen_fresh(g); materialize(ps[i], pm[i]); }
    Cur C;
    {
        lock_guard<mutex> lk(mu);
        if (!bestset[M].empty() && (seed % 3 != 0)) C.st = bestset[M];          // later rounds: keep the current best
        else if (M > 1 && (seed % 3 != 0)) C.st = bestset[M - 1];
    }
    C.mt.resize(C.st.size());
    for (size_t i = 0; i < C.st.size(); i++) materialize(C.st[i], C.mt[i]);
    vector<int> uidx; vector<cd> gv, z;
    while ((int)C.st.size() < M) {
        C.st.push_back(gen_fresh(g));
        C.mt.emplace_back(); materialize(C.st.back(), C.mt.back());
        C.M = C.st.size(); C.rebuild();
        Ctx X; make_ctx(C, C.M - 1, X);
        if (!X.ok) continue;
        double bg = gain(C, X, C.mt.back(), uidx, gv, z); int bi = -1;
        for (int i = 0; i < POOL; i++) { double gg = gain(C, X, pm[i], uidx, gv, z); if (gg > bg) { bg = gg; bi = i; } }
        if (bi >= 0) { C.st.back() = ps[bi]; C.mt.back() = pm[bi]; ps[bi] = gen_fresh(g); materialize(ps[bi], pm[bi]); }
    }
    C.M = M; C.rebuild();
    auto descend = [&](Cur& C) {
        bool improved = true;
        while (improved && el() < tend) {
            improved = false;
            vector<int> ord(M);
            for (int i = 0; i < M; i++) ord[i] = i;
            shuffle(ord.begin(), ord.end(), g);
            for (int p : ord) {
                if (el() >= tend) break;
                Ctx X; make_ctx(C, p, X);
                if (!X.ok) { C.st[p] = gen_fresh(g); materialize(C.st[p], C.mt[p]); C.rebuild(); improved = true; continue; }
                for (int zz = 0; zz < POOL / 10; zz++) {
                    int i = g() % POOL;
                    if (U01(g) < 0.3) { ps[i] = C.st[g() % M]; int t = 1 + g() % 3; for (int y = 0; y < t; y++) mutate(ps[i], g); }
                    else ps[i] = gen_fresh(g);
                    materialize(ps[i], pm[i]);
                }
                double g0 = gain(C, X, C.mt[p], uidx, gv, z), bg = g0;
                int bi = -1; State bs; Mat bm;
                for (int i = 0; i < POOL; i++) { double gg = gain(C, X, pm[i], uidx, gv, z); if (gg > bg + 1e-12) { bg = gg; bi = i; } }
                if (bi >= 0) { bs = ps[bi]; bm = pm[bi]; }
                State base = C.st[p];
                for (int zz = 0; zz < NMUT; zz++) {
                    State c = (bi == -2 && U01(g) < 0.5) ? bs : base;
                    int t = 1 + g() % 3;
                    for (int y = 0; y < t; y++) mutate(c, g);
                    Mat m; materialize(c, m);
                    double gg = gain(C, X, m, uidx, gv, z);
                    if (gg > bg + 1e-12) { bg = gg; bi = -2; bs = c; bm = m; }
                }
                if (bi != -1) { C.st[p] = bs; C.mt[p] = bm; C.rebuild(); improved = true; }
            }
        }
        return set_res(C);
    };
    double res = descend(C);
    Cur B = C; double tres = res;
    auto publish = [&](const vector<State>& st, double r) {
        lock_guard<mutex> lk(mu);
        if (r < bestres[M] - 1e-13) { bestres[M] = r; bestset[M] = st; }
    };
    publish(B.st, tres);
    while (el() < tend && tres > 1e-10) {
        C = B;
        int q = 1 + (U01(g) < 0.3) + (U01(g) < 0.1);
        for (int zz = 0; zz < q; zz++) {
            int p = g() % M;
            if (U01(g) < 0.5) { int t = 1 + g() % 4; for (int y = 0; y < t; y++) mutate(C.st[p], g); }
            else C.st[p] = ps[g() % POOL];
            materialize(C.st[p], C.mt[p]);
        }
        C.rebuild();
        res = descend(C);
        if (res < tres - 1e-13) { B = C; tres = res; publish(B.st, tres); }
        if (U01(g) < 0.05) {
            lock_guard<mutex> lk(mu);
            if (bestres[M] < tres - 1e-9) {
                B.st = bestset[M]; B.mt.assign(M, Mat());
                for (int i = 0; i < M; i++) materialize(B.st[i], B.mt[i]);
                B.M = M; B.rebuild(); tres = bestres[M];
            }
        }
    }
}

static double eval_set(const vector<State>& st) {
    int M = st.size();
    Cur C; C.M = M; C.st = st; C.mt.resize(M);
    for (int i = 0; i < M; i++) materialize(st[i], C.mt[i]);
    C.rebuild();
    return set_res(C);
}
// replace sigma by the phase of P_S psi_sigma on the layer (alternating adversary); returns new cap of S
static double update_sigma(const vector<State>& st, const char* fn) {
    int M = st.size();
    Cur C; C.M = M; C.st = st; C.mt.resize(M);
    for (int i = 0; i < M; i++) materialize(st[i], C.mt[i]);
    C.rebuild();
    vector<vector<cd>> L;
    if (!chol(C.G, L)) { fprintf(stderr, "singular\n"); return -1; }
    vector<cd> z, w;
    fsolve(L, C.b, z); bsolve(L, z, w);
    double capS = 0;
    for (auto& v : z) capS += norm(v);
    vector<cd> f(layer.size(), 0);
    for (int i = 0; i < M; i++)
        for (size_t t = 0; t < C.mt[i].idx.size(); t++) {
            uint32_t x = C.mt[i].idx[t];
            if (__builtin_popcount(x) != K) continue;
            size_t j = lower_bound(layer.begin(), layer.end(), x) - layer.begin();
            f[j] += w[i] * C.mt[i].c[t];
        }
    // f = P_S psi_sigma restricted to the layer; ||f||^2 (full) = capS
    FILE* o = fn ? fopen(fn, "w") : nullptr;
    double l1 = 0;
    for (size_t j = 0; j < layer.size(); j++) {
        double a = abs(f[j]);
        l1 += a;
        cd s = a > 1e-12 ? f[j] / a : sigl[j];
        sigl[j] = s;
        if (o) fprintf(o, "%.12f\n", arg(s));
    }
    if (o) fclose(o);
    double lb = l1 * l1 / (layer.size() * capS);
    printf("SIGMA_UPDATE M=%d: cap before %.6f, lower bound after ||f||_1^2/(N cap) = %.6f\n", M, capS, lb);
    return lb;
}

int main(int argc, char** argv) {
    if (argc < 12) { fprintf(stderr, "usage: capsig n k Mmax secsPerM threads dmax outfile pool nmut sigmode sigseed [rounds] [sigin] [sigout]\n"); return 1; }
    n = atoi(argv[1]); K = atoi(argv[2]);
    int Mmax = atoi(argv[3]);
    double spm = atof(argv[4]);
    int nth = atoi(argv[5]);
    DMAX = atoi(argv[6]);
    const char* outf = argv[7];
    POOL = atoi(argv[8]);
    NMUT = atoi(argv[9]);
    int smode = atoi(argv[10]);
    unsigned long long sseed = strtoull(argv[11], 0, 10);
    int ROUNDS = argc > 12 ? atoi(argv[12]) : 1;
    const char* sigin = argc > 13 ? argv[13] : "-";
    const char* sigout = (argc > 14 && string(argv[14]) != "-") ? argv[14] : nullptr;
    vector<int> sel(n, 0);
    fill(sel.end() - K, sel.end(), 1);
    do { uint32_t x = 0; for (int j = 0; j < n; j++) if (sel[j]) x |= 1u << j; layer.push_back(x); } while (next_permutation(sel.begin(), sel.end()));
    sort(layer.begin(), layer.end());
    PSI = 1 / sqrt((double)layer.size());
    // sigma
    RNG sg(sseed * 7777ULL + 12345ULL);
    uint32_t A = 0;
    for (int j = 0; j < n; j++) if (sg() & 1) A |= 1u << j;
    vector<uint32_t> E(n, 0);
    for (int j = 0; j < n; j++) for (int l = j + 1; l < n; l++) if (sg() & 1) E[j] |= 1u << l;
    const double PI = acos(-1.0);
    sigl.assign(layer.size(), cd(1, 0));
    if (smode == 5) {
        FILE* fi = fopen(sigin, "r");
        for (size_t j = 0; j < layer.size(); j++) { double a; if (fscanf(fi, "%lf", &a) != 1) a = 0; sigl[j] = polar(1.0, a); }
        fclose(fi);
    } else {
        for (size_t j = 0; j < layer.size(); j++) {
            uint32_t x = layer[j];
            double ang = 0;
            if (smode == 1) ang = 2 * PI * U01(sg);
            else if (smode == 2) ang = (sg() & 1) ? PI : 0;
            else if (smode == 3) ang = PI / 4 * __builtin_popcount(x & A);
            else if (smode == 4) { int e = 0; uint32_t y = x; while (y) { int jj = __builtin_ctz(y); y &= y - 1; e += __builtin_popcount(x & E[jj]); } ang = PI / 4 * e; }
            else if (smode == 6) ang = PI / 4 * (sg() % 8);
            sigl[j] = polar(1.0, ang);
        }
    }
    T0 = chrono::steady_clock::now();
    double rho = 0; int bm = 0;
    for (int m = K; m <= n; m++) {
        double bb = 1; for (int i = 0; i < K; i++) bb = bb * (m - i) / (i + 1);
        double r = bb * bb / pow(2.0, m - 1);
        if (r > rho) { rho = r; bm = m; }
    }
    double Fsub = rho / layer.size();
    printf("CAPSIG n=%d k=%d |L|=%zu sigmode=%d seed=%llu F(D)=%.6f (1/F=%.1f) Mmax=%d secsPerM=%.0f threads=%d dmax=%d pool=%d nmut=%d\n",
           n, K, layer.size(), smode, sseed, Fsub, 1 / Fsub, Mmax, spm, nth, DMAX, POOL, NMUT);
    fflush(stdout);
    bestres.assign(Mmax + 1, 2.0);
    bestset.assign(Mmax + 1, {});
    FILE* f = fopen(outf, "w");
    double F1 = Fsub;
    int lastM = 1;
    for (int r = 0; r < ROUNDS; r++) {
        if (r > 0) {
            update_sigma(bestset[lastM], sigout);
            for (int M = 1; M <= Mmax; M++) if (!bestset[M].empty()) bestres[M] = eval_set(bestset[M]);
            printf("ROUND %d (sigma = phase of P_S psi from M=%d)\n", r, lastM);
        }
        for (int M = 1; M <= Mmax; M++) {
            double tend = el() + spm;
            vector<thread> th;
            for (int t = 0; t < nth; t++) th.emplace_back(worker, M, (unsigned)(t + 100 * r), tend);
            for (auto& x : th) x.join();
            double cap = 1 - bestres[M];
            if (M == 1) F1 = cap;
            lastM = M;
            printf("r=%d M=%d cap=%.10f  cap/(M Fsig)=%.4f  cap/(M F(D))=%.4f  log(cap/Fsig)/log(M)=%.4f  (%.0fs)\n", r, M, cap, cap / (M * F1), cap / (M * Fsub),
                   M > 1 ? log(cap / F1) / log((double)M) : 1.0, el());
            fflush(stdout);
            fprintf(f, "r=%d M=%d cap=%.10f\n", r, M, cap);
            if (bestres[M] < 1e-9) { printf("EXACT: cap_%d = 1\n", M); break; }
        }
    }
    fclose(f);
    return 0;
}
