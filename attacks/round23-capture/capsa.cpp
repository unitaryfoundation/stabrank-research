// Round 23 agent 01: capture experiment for the Dicke layer target psi = D^n_k.
// For M = 1..Mmax, search for M stabilizer states maximising ||P_S psi||^2 (a LOWER bound on cap_M).
// States: s = 2^{-d/2} i^{l(x)} (-1)^{q(x)} 1_A(x), A = x0 + span(G), phases at the x-level:
//   l(x) = |x & L0| + 2|x & L1| (mod 4), q(x) = sum_{j<l, x_j=x_l=1} Q_{jl} (mod 2).
// Search: per M, all threads run iterated local search (exchange descent over a refreshed pool of
// structured random states + mutations of the current members), seeded from the best (M-1)-set.
// Build: clang++ -O3 -march=native -std=c++17 -pthread capsa.cpp -o capsa
// Run:   ./capsa n k Mmax secsPerM threads dmax outfile [fixm]
//        fixm > 0: every state has the SAME support, the parity subcube {supp x in [fixm], |x| = k mod 2};
//        only the phases vary (single-support / Kerdock-type cluster experiment). Use fixm = n.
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
static int n, K, N, DMAX, FIXM = 0;
static vector<double> psi;
static vector<uint32_t> layer;

struct State {
    uint32_t x0 = 0;
    vector<uint32_t> G;
    uint32_t L0 = 0, L1 = 0;
    uint32_t Q[32] = {0};
};
struct Mat {
    vector<uint32_t> idx;
    vector<double> re, im;
    double fid = 0;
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
    while (y) {
        int j = __builtin_ctz(y);
        y &= y - 1;
        q += __builtin_popcount(x & s.Q[j]);
    }
    e += 2 * (q & 1);
    return e & 3;
}
static const double PRE[4] = {1, 0, -1, 0}, PIM[4] = {0, 1, 0, -1};
static void materialize(const State& s, Mat& m) {
    int d = s.G.size();
    size_t np = (size_t)1 << d;
    m.idx.resize(np); m.re.resize(np); m.im.resize(np);
    double sc = pow(2.0, -0.5 * d);
    uint32_t x = s.x0;
    double fr = 0, fi = 0;
    for (size_t t = 0; t < np; t++) {
        if (t) x ^= s.G[__builtin_ctzll(t)];
        int e = phase_of(s, x);
        m.idx[t] = x; m.re[t] = sc * PRE[e]; m.im[t] = sc * PIM[e];
        fr += m.re[t] * psi[x]; fi += m.im[t] * psi[x];
    }
    m.fid = fr * fr + fi * fi;
}

// ---------------- random generation and mutation ----------------
using RNG = mt19937_64;
static inline double U01(RNG& g) { return (g() >> 11) * (1.0 / 9007199254740992.0); }
static uint32_t universe() { return FIXM ? ((1u << FIXM) - 1) : ((1u << n) - 1); }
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
    int nu = __builtin_popcount(uni);
    double u = U01(g);
    if (FIXM) {
        // parity subcube on 0..FIXM-1 (parity = K mod 2), then restrictions / phases
        uint32_t b0 = 1;
        if (K & 1) s.x0 = b0;
        for (int j = 1; j < FIXM; j++) s.G.push_back(b0 | (1u << j));
        random_phase(s, g);  // phase-only mode: the support stays fixed
        return s;
    }
    if (u < 0.75) {
        // product of parity blocks
        int m = max(2, K - 1) + g() % (nu - max(2, K - 1) + 1);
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
        // flat through layer points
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
    if (FIXM) {  // phase-only mutations
        if (u < 0.5) u = 0.1;
        else if (u < 0.9) u = 0.3;
        else u = 0.95;
    }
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

// ---------------- linear algebra ----------------
struct Basis {
    vector<vector<double>> br, bi;
    vector<double> rr, ri;
    double res = 1;
};
static double build_basis(const vector<const Mat*>& S, Basis& B) {
    B.br.clear(); B.bi.clear();
    vector<double> vr(N), vi(N);
    for (auto m : S) {
        fill(vr.begin(), vr.end(), 0.0); fill(vi.begin(), vi.end(), 0.0);
        size_t np = m->idx.size();
        for (size_t t = 0; t < np; t++) { vr[m->idx[t]] = m->re[t]; vi[m->idx[t]] = m->im[t]; }
        for (int pass = 0; pass < 2; pass++)
            for (size_t b = 0; b < B.br.size(); b++) {
                const double* ar = B.br[b].data(); const double* ai = B.bi[b].data();
                double pr = 0, pi = 0;
                for (int x = 0; x < N; x++) { pr += ar[x] * vr[x] + ai[x] * vi[x]; pi += ar[x] * vi[x] - ai[x] * vr[x]; }
                for (int x = 0; x < N; x++) { vr[x] -= pr * ar[x] - pi * ai[x]; vi[x] -= pr * ai[x] + pi * ar[x]; }
            }
        double nr = 0;
        for (int x = 0; x < N; x++) nr += vr[x] * vr[x] + vi[x] * vi[x];
        if (nr < 1e-9) continue;
        nr = 1 / sqrt(nr);
        for (int x = 0; x < N; x++) { vr[x] *= nr; vi[x] *= nr; }
        B.br.push_back(vr); B.bi.push_back(vi);
    }
    B.rr = psi; B.ri.assign(N, 0.0);
    for (size_t b = 0; b < B.br.size(); b++) {
        const double* ar = B.br[b].data(); const double* ai = B.bi[b].data();
        double pr = 0, pi = 0;
        for (uint32_t x : layer) { pr += ar[x] * psi[x]; pi -= ai[x] * psi[x]; }
        for (int x = 0; x < N; x++) { B.rr[x] -= pr * ar[x] - pi * ai[x]; B.ri[x] -= pr * ai[x] + pi * ar[x]; }
    }
    double s = 0;
    for (int x = 0; x < N; x++) s += B.rr[x] * B.rr[x] + B.ri[x] * B.ri[x];
    B.res = s;
    return s;
}
// gain in captured mass from adding m to span(B)
static inline double gain(const Mat& m, const Basis& B) {
    size_t np = m.idx.size();
    const uint32_t* ix = m.idx.data(); const double* cr = m.re.data(); const double* ci = m.im.data();
    double dr = 0, di = 0;  // <m, r> = sum conj(m) r
    for (size_t t = 0; t < np; t++) { uint32_t x = ix[t]; dr += cr[t] * B.rr[x] + ci[t] * B.ri[x]; di += cr[t] * B.ri[x] - ci[t] * B.rr[x]; }
    double num = dr * dr + di * di;
    if (num < 1e-14) return 0;
    double proj = 0;
    for (size_t b = 0; b < B.br.size(); b++) {
        const double* ar = B.br[b].data(); const double* ai = B.bi[b].data();
        double pr = 0, pi = 0;
        for (size_t t = 0; t < np; t++) { uint32_t x = ix[t]; pr += ar[x] * cr[t] + ai[x] * ci[t]; pi += ar[x] * ci[t] - ai[x] * cr[t]; }
        proj += pr * pr + pi * pi;
    }
    double pd = 1 - proj;
    if (pd < 1e-7) return 0;
    return num / pd;
}

// ---------------- search ----------------
static chrono::steady_clock::time_point T0;
static double el() { return chrono::duration<double>(chrono::steady_clock::now() - T0).count(); }
static mutex mu;
static vector<double> bestres;
static vector<vector<State>> bestset;
static int POOL = 1500, NMUT = 150;

static double eval_set(const vector<Mat>& mats) {
    vector<const Mat*> S;
    for (auto& m : mats) S.push_back(&m);
    Basis B;
    return build_basis(S, B);
}

static void worker(int M, unsigned seed, double tend) {
    RNG g(seed * 1000003ULL + M * 7919ULL + 12345);
    vector<State> ps(POOL);
    vector<Mat> pm(POOL);
    for (int i = 0; i < POOL; i++) { ps[i] = gen_fresh(g); materialize(ps[i], pm[i]); }
    vector<State> cur;
    {
        lock_guard<mutex> lk(mu);
        if (M > 1 && (seed % 3 != 0)) cur = bestset[M - 1];
    }
    vector<Mat> cm(cur.size());
    for (size_t i = 0; i < cur.size(); i++) materialize(cur[i], cm[i]);
    Basis B;
    // greedy fill
    while ((int)cur.size() < M) {
        vector<const Mat*> S;
        for (auto& m : cm) S.push_back(&m);
        build_basis(S, B);
        double bg = -1; int bi = 0;
        for (int i = 0; i < POOL; i++) { double gg = gain(pm[i], B); if (gg > bg) { bg = gg; bi = i; } }
        cur.push_back(ps[bi]); cm.push_back(pm[bi]);
        ps[bi] = gen_fresh(g); materialize(ps[bi], pm[bi]);
    }
    auto descend = [&](vector<State>& st, vector<Mat>& mt) {
        bool improved = true;
        double res = eval_set(mt);
        while (improved && el() < tend) {
            improved = false;
            vector<int> ord(M);
            for (int i = 0; i < M; i++) ord[i] = i;
            shuffle(ord.begin(), ord.end(), g);
            for (int p : ord) {
                if (el() >= tend) break;
                vector<const Mat*> S;
                for (int q = 0; q < M; q++) if (q != p) S.push_back(&mt[q]);
                build_basis(S, B);
                // refresh part of the pool
                for (int z = 0; z < POOL / 10; z++) {
                    int i = g() % POOL;
                    if (U01(g) < 0.3) { ps[i] = st[g() % M]; int t = 1 + g() % 3; for (int y = 0; y < t; y++) mutate(ps[i], g); }
                    else ps[i] = gen_fresh(g);
                    materialize(ps[i], pm[i]);
                }
                double g0 = gain(mt[p], B), bg = g0;
                int bi = -1;
                State bs; Mat bm;
                for (int i = 0; i < POOL; i++) { double gg = gain(pm[i], B); if (gg > bg + 1e-12) { bg = gg; bi = i; } }
                if (bi >= 0) { bs = ps[bi]; bm = pm[bi]; }
                // local mutations of the current member (chains)
                State base = st[p];
                for (int z = 0; z < NMUT; z++) {
                    State c = (bi == -2 && U01(g) < 0.5) ? bs : base;
                    int t = 1 + g() % 3;
                    for (int y = 0; y < t; y++) mutate(c, g);
                    Mat m; materialize(c, m);
                    double gg = gain(m, B);
                    if (gg > bg + 1e-12) { bg = gg; bi = -2; bs = c; bm = m; }
                }
                if (bi != -1) { st[p] = bs; mt[p] = bm; improved = true; }
            }
            res = eval_set(mt);
        }
        return res;
    };
    double res = descend(cur, cm);
    vector<State> tb = cur; vector<Mat> tbm = cm; double tres = res;
    auto publish = [&](const vector<State>& st, double r) {
        lock_guard<mutex> lk(mu);
        if (r < bestres[M] - 1e-13) { bestres[M] = r; bestset[M] = st; }
    };
    publish(tb, tres);
    while (el() < tend && tres > 1e-10) {
        cur = tb; cm = tbm;
        int q = 1 + (U01(g) < 0.3) + (U01(g) < 0.1);
        for (int z = 0; z < q; z++) {
            int p = g() % M;
            if (U01(g) < 0.5) { int t = 1 + g() % 4; for (int y = 0; y < t; y++) mutate(cur[p], g); }
            else cur[p] = ps[g() % POOL];
            materialize(cur[p], cm[p]);
        }
        res = descend(cur, cm);
        if (res < tres - 1e-13) { tb = cur; tbm = cm; tres = res; publish(tb, tres); }
        // occasionally adopt the global best
        if (U01(g) < 0.05) {
            lock_guard<mutex> lk(mu);
            if (bestres[M] < tres - 1e-9) { tb = bestset[M]; tres = bestres[M]; tbm.assign(M, Mat()); for (int i = 0; i < M; i++) materialize(tb[i], tbm[i]); }
        }
    }
}

static string bits(uint32_t v) { string s; for (int j = 0; j < n; j++) s += (v >> j & 1) ? '1' : '0'; return s; }

static void report_set(FILE* f, int M, const vector<State>& st, double F1) {
    vector<Mat> mt(M);
    for (int i = 0; i < M; i++) materialize(st[i], mt[i]);
    vector<const Mat*> S;
    for (auto& m : mt) S.push_back(&m);
    Basis B;
    double res = build_basis(S, B);
    double cap = 1 - res, sf = 0;
    for (auto& m : mt) sf += m.fid;
    // projection P psi = psi - r: split on/off layer
    double on = 0, off = 0;
    for (int x = 0; x < N; x++) {
        double pr = psi[x] - B.rr[x], pi = -B.ri[x];
        if (__builtin_popcount(x) == K) on += pr * pr + pi * pi; else off += pr * pr + pi * pi;
    }
    fprintf(f, "SET M=%d cap=%.10f cap/(M F1)=%.4f sumfid=%.6f cap/sumfid=%.4f |Ppsi|^2 on-layer=%.6f off-layer=%.6f rank=%zu\n",
            M, cap, cap / (M * F1), sf, cap / sf, on, off, B.br.size());
    for (int i = 0; i < M; i++) {
        const State& s = st[i];
        uint32_t act = 0;
        for (auto v : s.G) act |= v;
        vector<int> wh(n + 1, 0);
        for (auto x : mt[i].idx) wh[__builtin_popcount(x)]++;
        fprintf(f, " S%d d=%zu fid=%.6f fid/F1=%.4f |A cap L|=%d act=%s x0=%s wt:", i, s.G.size(), mt[i].fid, mt[i].fid / F1, wh[K], bits(act).c_str(), bits(s.x0).c_str());
        for (int w = 0; w <= n; w++) if (wh[w]) fprintf(f, " %d:%d", w, wh[w]);
        fprintf(f, "\n   G:");
        for (auto v : s.G) fprintf(f, " %s", bits(v).c_str());
        fprintf(f, "\n   L0=%s L1=%s Q:", bits(s.L0).c_str(), bits(s.L1).c_str());
        for (int j = 0; j < n; j++) for (int l = j + 1; l < n; l++) if (s.Q[j] >> l & 1) fprintf(f, " %d-%d", j, l);
        fprintf(f, "\n");
    }
    fprintf(f, " |Gram|:\n");
    vector<vector<double>> dr(M, vector<double>(N)), di(M, vector<double>(N));
    for (int i = 0; i < M; i++) for (size_t t = 0; t < mt[i].idx.size(); t++) { dr[i][mt[i].idx[t]] = mt[i].re[t]; di[i][mt[i].idx[t]] = mt[i].im[t]; }
    for (int i = 0; i < M; i++) {
        fprintf(f, "  ");
        for (int j = 0; j < M; j++) {
            double pr = 0, pi = 0;
            for (int x = 0; x < N; x++) { pr += dr[i][x] * dr[j][x] + di[i][x] * di[j][x]; pi += dr[i][x] * di[j][x] - di[i][x] * dr[j][x]; }
            fprintf(f, " %.3f", sqrt(pr * pr + pi * pi));
        }
        fprintf(f, "\n");
    }
    fflush(f);
}

int main(int argc, char** argv) {
    if (argc < 8) { fprintf(stderr, "usage: capsa n k Mmax secsPerM threads dmax outfile [fixm] [pool] [nmut]\n"); return 1; }
    n = atoi(argv[1]); K = atoi(argv[2]);
    int Mmax = atoi(argv[3]);
    double spm = atof(argv[4]);
    int nth = atoi(argv[5]);
    DMAX = atoi(argv[6]);
    const char* outf = argv[7];
    if (argc > 8) FIXM = atoi(argv[8]);
    if (argc > 9) POOL = atoi(argv[9]);
    if (argc > 10) NMUT = atoi(argv[10]);
    N = 1 << n;
    psi.assign(N, 0.0);
    for (int x = 0; x < N; x++) if (__builtin_popcount(x) == K && (!FIXM || (x >> FIXM) == 0)) layer.push_back(x);
    // target is always the full D^n_k; in fixm mode only its part inside the subcube is reachable
    vector<uint32_t> full;
    for (int x = 0; x < N; x++) if (__builtin_popcount(x) == K) full.push_back(x);
    double c = 1 / sqrt((double)full.size());
    for (auto x : full) psi[x] = c;
    if (FIXM) layer = full;  // (layer used for sampling flats only in non-fix mode)
    if (argc > 11 && string(argv[11]) == "pt") {
        // power test: target = point mass at x = 1 (Kerdock clusters capture it at ~ M^2 2^{-d})
        psi.assign(N, 0.0); psi[1] = 1; layer = {1}; full = {1};
    }
    T0 = chrono::steady_clock::now();
    // reference: best parity subcube fidelity
    double rho = 0; int bm = 0;
    for (int m = K; m <= n; m++) {
        double b = 1; for (int i = 0; i < K; i++) b = b * (m - i) / (i + 1);
        double r = b * b / pow(2.0, m - 1);
        if (r > rho) { rho = r; bm = m; }
    }
    double Fsub = rho / full.size();
    printf("n=%d k=%d |L|=%zu  parity-subcube F=%.6f (m=%d, rho=%.4f)  Mmax=%d secsPerM=%.0f threads=%d dmax=%d fixm=%d pool=%d nmut=%d\n",
           n, K, full.size(), Fsub, bm, rho, Mmax, spm, nth, DMAX, FIXM, POOL, NMUT);
    fflush(stdout);
    bestres.assign(Mmax + 1, 2.0);
    bestset.assign(Mmax + 1, {});
    bestres[0] = 1;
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
        if (bestres[M] < 1e-9) { printf("EXACT: cap_%d = 1 (chi <= %d)\n", M, M); break; }
    }
    fclose(f);
    return 0;
}
