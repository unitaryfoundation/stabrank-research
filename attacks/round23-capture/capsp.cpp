// Round 23 agent 01: SPARSE capture search for psi = D^n_k at large n (n <= 31), terms of affine dim <= dmax.
// Nothing of size 2^n is stored: the target is evaluated by weight, the current states live on a compact
// "universe" (union of their supports), and all capture computations go through the Gram matrix:
//   cap(S) = b^* G^{-1} b,  b_i = <s_i, psi>.
// Exchange at position p (others O, Cholesky G_O = L L^*, w = G_O^{-1} b_O, res_O = 1 - b_O^* w):
//   candidate c: g_j = <s_j, c>, z = L^{-1} g, gain = |<c,psi> - sum_j conj(g_j) w_j|^2 / (1 - |z|^2).
// This is the regime M << 1/F, where superlinear capture (R = cap/(M F) growing in M) would be visible.
// Build: g++ -O3 -march=native -std=c++17 -pthread capsp.cpp -o capsp
// Run:   ./capsp n k Mmax secsPerM threads dmax outfile [pool] [nmut]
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
static inline double psi_at(uint32_t x) { return __builtin_popcount(x) == K ? PSI : 0.0; }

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
// the current set, with dense copies of its states over the universe
struct Cur {
    int M;
    vector<State> st;
    vector<Mat> mt;
    Universe U;
    vector<vector<cd>> dense;  // dense[i][u]
    vector<vector<cd>> G;      // Gram
    vector<cd> b;              // <s_i, psi>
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
// Cholesky of Hermitian A (m x m), returns false if not PD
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
// residual 1 - cap for the whole set; returns 2 if singular
static double set_res(const Cur& C) {
    vector<vector<cd>> L;
    if (!chol(C.G, L)) return 2;
    vector<cd> z;
    fsolve(L, C.b, z);
    double s = 0;
    for (auto& v : z) s += norm(v);
    return 1 - s;
}
// context for exchange at position p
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
    cd num = m.cp;  // <c, psi> - <c, P_O psi>, with <c, s_a> = conj(g_a)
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
        if (M > 1 && (seed % 3 != 0)) C.st = bestset[M - 1];
    }
    C.mt.resize(C.st.size());
    for (size_t i = 0; i < C.st.size(); i++) materialize(C.st[i], C.mt[i]);
    vector<int> uidx; vector<cd> gv, z;
    // greedy fill: add at position M-1 using the exchange machinery (dummy slot)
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

static string bits(uint32_t v) { string s; for (int j = 0; j < n; j++) s += (v >> j & 1) ? '1' : '0'; return s; }
static void report_set(FILE* f, int M, const vector<State>& st, double F1) {
    Cur C; C.M = M; C.st = st; C.mt.resize(M);
    for (int i = 0; i < M; i++) materialize(st[i], C.mt[i]);
    C.rebuild();
    double cap = 1 - set_res(C), sf = 0;
    for (auto& m : C.mt) sf += norm(m.cp);
    fprintf(f, "SET M=%d cap=%.10f cap/(M F1)=%.4f sumfid=%.6f cap/sumfid=%.4f\n", M, cap, cap / (M * F1), sf, cap / sf);
    for (int i = 0; i < M; i++) {
        const State& s = st[i];
        uint32_t act = 0;
        for (auto v : s.G) act |= v;
        vector<int> wh(n + 1, 0);
        for (auto x : C.mt[i].idx) wh[__builtin_popcount(x)]++;
        fprintf(f, " S%d d=%zu fid=%.6f fid/F1=%.4f |A cap L|=%d act=%s x0=%s wt:", i, s.G.size(), norm(C.mt[i].cp), norm(C.mt[i].cp) / F1, wh[K], bits(act).c_str(), bits(s.x0).c_str());
        for (int w = 0; w <= n; w++) if (wh[w]) fprintf(f, " %d:%d", w, wh[w]);
        fprintf(f, "\n   G:");
        for (auto v : s.G) fprintf(f, " %s", bits(v).c_str());
        fprintf(f, "\n   L0=%s L1=%s Q:", bits(s.L0).c_str(), bits(s.L1).c_str());
        for (int j = 0; j < n; j++) for (int l = j + 1; l < n; l++) if (s.Q[j] >> l & 1) fprintf(f, " %d-%d", j, l);
        fprintf(f, "\n");
    }
    fprintf(f, " |Gram|:\n");
    for (int i = 0; i < M; i++) { fprintf(f, "  "); for (int j = 0; j < M; j++) fprintf(f, " %.3f", abs(C.G[i][j])); fprintf(f, "\n"); }
    fflush(f);
}

int main(int argc, char** argv) {
    if (argc < 8) { fprintf(stderr, "usage: capsp n k Mmax secsPerM threads dmax outfile [pool] [nmut]\n"); return 1; }
    n = atoi(argv[1]); K = atoi(argv[2]);
    int Mmax = atoi(argv[3]);
    double spm = atof(argv[4]);
    int nth = atoi(argv[5]);
    DMAX = atoi(argv[6]);
    const char* outf = argv[7];
    if (argc > 8) POOL = atoi(argv[8]);
    if (argc > 9) NMUT = atoi(argv[9]);
    // layer points (combinations)
    vector<int> sel(n, 0);
    fill(sel.end() - K, sel.end(), 1);
    do { uint32_t x = 0; for (int j = 0; j < n; j++) if (sel[j]) x |= 1u << j; layer.push_back(x); } while (next_permutation(sel.begin(), sel.end()));
    PSI = 1 / sqrt((double)layer.size());
    T0 = chrono::steady_clock::now();
    double rho = 0; int bm = 0;
    for (int m = K; m <= n; m++) {
        double bb = 1; for (int i = 0; i < K; i++) bb = bb * (m - i) / (i + 1);
        double r = bb * bb / pow(2.0, m - 1);
        if (r > rho) { rho = r; bm = m; }
    }
    double Fsub = rho / layer.size();
    printf("SPARSE n=%d k=%d |L|=%zu parity-subcube F=%.6f (m=%d, rho=%.4f, 1/F=%.1f) Mmax=%d secsPerM=%.0f threads=%d dmax=%d pool=%d nmut=%d\n",
           n, K, layer.size(), Fsub, bm, rho, 1 / Fsub, Mmax, spm, nth, DMAX, POOL, NMUT);
    fflush(stdout);
    bestres.assign(Mmax + 1, 2.0);
    bestset.assign(Mmax + 1, {});
    FILE* f = fopen(outf, "w");
    double F1 = Fsub;
    for (int M = 1; M <= Mmax; M++) {
        double tend = el() + spm;
        vector<thread> th;
        for (int t = 0; t < nth; t++) th.emplace_back(worker, M, (unsigned)t, tend);
        for (auto& x : th) x.join();
        double cap = 1 - bestres[M];
        if (M == 1) F1 = cap;
        printf("M=%d cap=%.10f  cap/(M F1)=%.4f  cap/(M Fsub)=%.4f  log(cap/F1)/log(M)=%.4f  (%.0fs)\n", M, cap, cap / (M * F1), cap / (M * Fsub),
               M > 1 ? log(cap / F1) / log((double)M) : 1.0, el());
        fflush(stdout);
        report_set(f, M, bestset[M], F1);
        if (bestres[M] < 1e-9) { printf("EXACT: cap_%d = 1\n", M); break; }
    }
    fclose(f);
    return 0;
}
