// Round 17 A: heat-bath SA over full Pauli neighbourhoods, unsliced, for cat_{n+1} in the parity picture
// g_n = sum_y i^{ceil(|y|/2)} |y>.  Slot j holds a canonical mu_4 stabilizer vector t_j and a phase class e_j (zeta_j = omega^{e_j}).
//   mode real   : cost min_{c in R^r} || g_n - sum_j c_j zeta_j t_j ||   (mu_8-phased decompositions, Lemma P)
//   mode complex: cost min_{c in C^r} || g_n - sum_j c_j t_j ||
// A move picks a slot j and scores, with the other r-1 slots fixed, every candidate
//   zeta * u_{a,s}                     (u_{a,s} = Pauli images of t_j: 2^n rays, incl. t_j itself)
//   zeta * (t_j + lam u_{a,s}) / sqrt2  (lam in mu_4, (a,s) != (0,0): every stabilizer state at overlap 1/sqrt2)
// with zeta in {1, omega, i, omega^3} (real mode; the sign is absorbed by the real coefficient) or zeta = 1 (complex mode).
// The overlaps of all u_{a,s} with the residual and with the orthonormalised other slots are computed by Walsh-Hadamard
// transforms over the support of t_j (cost n 2^n per vector).  The new state is drawn from exp(-(E - Emin)/T).
// usage: mu8hb n r mode chains moves T0 T1 seed outprefix [plant]
// env: LNS rounds per chain (re-draw KMIN..KMAX slots of the best configuration, anneal only them for M2 moves, keep if better);
//      INIT seed file, RAND slots re-drawn, DROP slot index dropped, FREEZE (diagnostic: only the first RAND slots move)
#include <complex>
#include <vector>
#include <random>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <string>
#include <chrono>
#include <algorithm>
typedef std::complex<double> cd;
static int n, D, R; static bool REAL;
static std::mt19937_64 rng;
static double U01() { return std::uniform_real_distribution<double>(0, 1)(rng); }
static int RI(int k) { return std::uniform_int_distribution<int>(0, k - 1)(rng); }
static const cd I1(0, 1);
static cd ipow(int k) { k &= 3; return k == 0 ? cd(1, 0) : k == 1 ? cd(0, 1) : k == 2 ? cd(-1, 0) : cd(0, -1); }
static cd zeta(int e) { return std::polar(1.0, M_PI / 4 * e); }
static const double S2 = 1 / std::sqrt(2.0);

// canonicalise: first nonzero amplitude > 0, snap to mu_4 / sqrt(support); returns the mu_8 exponent (mod 8) of the removed phase, -1 on failure
static int canon(std::vector<cd>& v) {
    double nrm = 0; for (auto& a : v) nrm += std::norm(a);
    if (nrm < 1e-12) return -1;
    double thr = 1e-6 * std::sqrt(nrm); int first = -1, cnt = 0;
    for (int x = 0; x < D; ++x) if (std::abs(v[x]) > thr) { if (first < 0) first = x; ++cnt; }
    double a0 = std::arg(v[first]) / (M_PI / 4); long e = std::lround(a0);
    cd ph = std::conj(v[first]) / std::abs(v[first]); double amp = 1.0 / std::sqrt((double)cnt), mag0 = std::abs(v[first]);
    for (int x = 0; x < D; ++x) {
        if (std::abs(v[x]) > thr) {
            if (std::fabs(std::abs(v[x]) - mag0) > 1e-6 * mag0 + 1e-9) return -1;
            cd a = v[x] * ph; double ang = std::arg(a) / (M_PI / 2); long k = std::lround(ang);
            if (std::fabs(ang - k) > 1e-5) return -1;
            v[x] = ipow((int)k) * amp;
        } else v[x] = 0;
    }
    if (std::fabs(a0 - e) > 1e-5) return 100;   // phase not in mu_8
    return (int)(((e % 8) + 8) % 8);
}
static int bit(int x, int q) { return (x >> (n - 1 - q)) & 1; }
static void gate(std::vector<cd>& v, int type) {
    int q = RI(n), p = RI(n - 1); if (p >= q) ++p;
    if (type == 0) { int m = 1 << (n - 1 - q);
        for (int x = 0; x < D; ++x) if (!(x & m)) { cd a = v[x], b = v[x | m]; v[x] = (a + b) * S2; v[x | m] = (a - b) * S2; }
    } else if (type == 1) { for (int x = 0; x < D; ++x) if (bit(x, q)) v[x] *= I1; }
    else if (type == 2) { for (int x = 0; x < D; ++x) if (bit(x, q) && bit(x, p)) v[x] = -v[x]; }
    else { int mq = 1 << (n - 1 - q), mp = 1 << (n - 1 - p);
        for (int x = 0; x < D; ++x) if ((x & mp) && !(x & mq)) std::swap(v[x], v[x | mq]); }
}
static std::vector<cd> random_stab() {
    std::vector<cd> v(D, 0); v[RI(D)] = 1;
    for (int s = 0; s < 4 * n; ++s) gate(v, RI(4));
    canon(v); return v;
}
static std::vector<cd> psi;
static double rdot(const std::vector<cd>& a, const std::vector<cd>& b) { double s = 0; for (int x = 0; x < D; ++x) s += a[x].real() * b[x].real() + a[x].imag() * b[x].imag(); return s; }
static cd cdot(const std::vector<cd>& a, const std::vector<cd>& b) { cd s = 0; for (int x = 0; x < D; ++x) s += std::conj(a[x]) * b[x]; return s; }
static cd ip(const std::vector<cd>& a, const std::vector<cd>& b) { return REAL ? cd(rdot(a, b), 0) : cdot(a, b); }

// orthonormal basis (real or complex inner product) of the span of the given vectors; residual of psi
static void onb(const std::vector<std::vector<cd>>& ws, std::vector<std::vector<cd>>& Q) {
    Q.clear();
    for (auto w : ws) {
        for (auto& q : Q) { cd c = ip(q, w); for (int x = 0; x < D; ++x) w[x] -= c * q[x]; }
        for (auto& q : Q) { cd c = ip(q, w); for (int x = 0; x < D; ++x) w[x] -= c * q[x]; }
        double nr = std::sqrt(rdot(w, w)); if (nr < 1e-7) continue;
        for (auto& a : w) a /= nr; Q.push_back(w);
    }
}
static double resid(const std::vector<std::vector<cd>>& ws) {
    std::vector<std::vector<cd>> Q; onb(ws, Q); std::vector<cd> r = psi;
    for (auto& q : Q) { cd c = ip(q, r); for (int x = 0; x < D; ++x) r[x] -= c * q[x]; }
    return std::sqrt(rdot(r, r));
}
static void wht(std::vector<cd>& f, int k) {
    int N = 1 << k;
    for (int h = 1; h < N; h <<= 1) for (int i = 0; i < N; i += h << 1) for (int j = i; j < i + h; ++j) { cd a = f[j], b = f[j + h]; f[j] = a + b; f[j + h] = a - b; }
}
static std::string INIT; static int RAND = 0, DROP = -1, FREEZE = 0, LNS = 0, KMIN = 3, KMAX = 6; static long M2 = 30000; static std::vector<std::vector<cd>> IT; static std::vector<int> IE;
struct Cand { int ai, s, lam, z; };   // lam = -1: type 1 (pure Pauli image)

// heat-bath move on slot j; ws = current weighted vectors zeta_i t_i. Returns new residual.
static double hb_move(std::vector<std::vector<cd>>& t, std::vector<int>& e, int j, double T) {
    std::vector<std::vector<cd>> others, Q;
    for (int i = 0; i < R; ++i) if (i != j) { std::vector<cd> w = t[i]; cd z = REAL ? zeta(e[i]) : cd(1, 0); for (auto& a : w) a *= z; others.push_back(w); }
    onb(others, Q);
    std::vector<cd> Rv = psi;
    for (auto& q : Q) { cd c = ip(q, Rv); for (int x = 0; x < D; ++x) Rv[x] -= c * q[x]; }
    double R2 = rdot(Rv, Rv);
    // support of t_j: affine x0 + V, RREF basis of V
    const std::vector<cd>& tj = t[j];
    std::vector<int> S; for (int x = 0; x < D; ++x) if (std::abs(tj[x]) > 1e-9) S.push_back(x);
    int x0 = S[0]; std::vector<int> basis; std::vector<int> piv;
    for (int y : S) {   // insert y^x0 into an RREF basis (pivot = highest bit)
        int v = y ^ x0;
        for (size_t i = 0; i < basis.size(); ++i) if (v & piv[i]) v ^= basis[i];
        if (!v) continue;
        int p = 1 << (31 - __builtin_clz(v));
        for (size_t i = 0; i < basis.size(); ++i) if (basis[i] & p) basis[i] ^= v;
        basis.push_back(v); piv.push_back(p);
    }
    int k = basis.size(), K = 1 << k; int pivmask = 0; for (int p : piv) pivmask |= p;
    std::vector<int> ys(K); for (int c = 0; c < K; ++c) { int y = x0; for (int i = 0; i < k; ++i) if (c >> i & 1) y ^= basis[i]; ys[c] = y; }
    std::vector<int> free; for (int q = 0; q < n; ++q) if (!(pivmask & (1 << q))) free.push_back(1 << q);
    int NA = 1 << free.size(); std::vector<int> as(NA); for (int m = 0; m < NA; ++m) { int a = 0; for (size_t i = 0; i < free.size(); ++i) if (m >> i & 1) a |= free[i]; as[m] = a; }
    // overlaps: X in {Rv, Q...}: ov[X][ai*K + s] = <u_{a,s}, X>
    int nv = 1 + Q.size(); std::vector<std::vector<cd>> ov(nv, std::vector<cd>(NA * K)); std::vector<cd> f(K);
    for (int vi = 0; vi < nv; ++vi) {
        const std::vector<cd>& X = vi == 0 ? Rv : Q[vi - 1];
        for (int ai = 0; ai < NA; ++ai) {
            for (int c = 0; c < K; ++c) f[c] = std::conj(tj[ys[c]]) * X[ys[c] ^ as[ai]];
            wht(f, k); std::copy(f.begin(), f.end(), ov[vi].begin() + (size_t)ai * K);
        }
    }
    // score candidates
    int nz = REAL ? 4 : 1; std::vector<cd> zs(nz); for (int z = 0; z < nz; ++z) zs[z] = zeta(z);
    std::vector<Cand> cands; std::vector<double> en; cands.reserve(NA * K * 20); en.reserve(NA * K * 20);
    std::vector<cd> o(nv), o0(nv); for (int vi = 0; vi < nv; ++vi) o0[vi] = ov[vi][0];   // (a,s)=(0,0): t_j itself
    auto score = [&](const std::vector<cd>& oo, double nrm2, const cd& z) {   // oo = <u, X>, candidate w = z u, |u|^2 = nrm2
        cd a = std::conj(z) * oo[0]; double num, den = nrm2;
        if (REAL) { num = a.real() * a.real(); for (int vi = 1; vi < nv; ++vi) { double b = (std::conj(z) * oo[vi]).real(); den -= b * b; } }
        else { num = std::norm(a); for (int vi = 1; vi < nv; ++vi) den -= std::norm(oo[vi]); }
        double e2 = den > 1e-9 * nrm2 ? R2 - num / den : R2;
        return std::sqrt(std::max(e2, 0.0));
    };
    for (int ai = 0; ai < NA; ++ai) for (int s = 0; s < K; ++s) {
        size_t idx = (size_t)ai * K + s;
        for (int vi = 0; vi < nv; ++vi) o[vi] = ov[vi][idx];
        for (int z = 0; z < nz; ++z) { cands.push_back({ai, s, -1, z}); en.push_back(score(o, 1.0, zs[z])); }
        if (idx == 0) continue;
        for (int l = 0; l < 4; ++l) {
            std::vector<cd> oo(nv); cd lb = std::conj(ipow(l));
            for (int vi = 0; vi < nv; ++vi) oo[vi] = (o0[vi] + lb * o[vi]) * S2;
            for (int z = 0; z < nz; ++z) { cands.push_back({ai, s, l, z}); en.push_back(score(oo, 1.0, zs[z])); }
        }
    }
    double emin = *std::min_element(en.begin(), en.end()); double tot = 0;
    std::vector<double> w(en.size()); for (size_t i = 0; i < en.size(); ++i) { w[i] = std::exp(-(en[i] - emin) / T); tot += w[i]; }
    double u = U01() * tot; size_t ch = 0; for (; ch + 1 < w.size(); ++ch) { u -= w[ch]; if (u <= 0) break; }
    Cand c = cands[ch];
    // build the chosen vector
    std::vector<cd> nv_(D, 0);
    for (int cc = 0; cc < K; ++cc) { int y = ys[cc]; double sg = (__builtin_popcount(c.s & cc) & 1) ? -1 : 1; nv_[y ^ as[c.ai]] += tj[y] * sg; }
    if (c.lam >= 0) { for (int x = 0; x < D; ++x) nv_[x] = (tj[x] + ipow(c.lam) * nv_[x]) * S2; }
    for (auto& a : nv_) a *= zs[c.z];
    int ee = canon(nv_);
    if (ee < 0 || ee == 100) { fprintf(stderr, "canon failure %d\n", ee); exit(2); }
    t[j] = nv_; e[j] = ee & 3;   // omega^{e+4} = -omega^e, sign absorbed
    return en[ch];
}
int main(int argc, char** argv) {
    if (argc < 10) { fprintf(stderr, "usage: mu8hb n r mode chains moves T0 T1 seed outprefix [plant]\n"); return 1; }
    n = atoi(argv[1]); R = atoi(argv[2]); REAL = std::string(argv[3]) == "real"; int chains = atoi(argv[4]); long moves = atol(argv[5]);
    double T0 = atof(argv[6]), T1 = atof(argv[7]); uint64_t seed = strtoull(argv[8], 0, 10); std::string out = argv[9]; bool plant = argc > 10;
    D = 1 << n; rng.seed(seed);
    if (getenv("LNS")) { LNS = atoi(getenv("LNS")); } if (getenv("KMIN")) KMIN = atoi(getenv("KMIN")); if (getenv("KMAX")) KMAX = atoi(getenv("KMAX")); if (getenv("M2")) M2 = atol(getenv("M2"));
    FREEZE = getenv("FREEZE") ? atoi(getenv("FREEZE")) : 0;   // diagnostic: only the first RAND slots move
    if (getenv("INIT")) { INIT = getenv("INIT"); RAND = getenv("RAND") ? atoi(getenv("RAND")) : 0; DROP = getenv("DROP") ? atoi(getenv("DROP")) : -1;
        FILE* f = fopen(INIT.c_str(), "rb"); int nn, rr; fread(&nn, 4, 1, f); fread(&rr, 4, 1, f); if (nn != n) { fprintf(stderr, "n mismatch\n"); return 1; }
        for (int j = 0; j < rr; ++j) { int ee; std::vector<cd> v(D); fread(&ee, 4, 1, f); fread(v.data(), sizeof(cd), D, f); IE.push_back(ee); IT.push_back(v); }
        fclose(f); }
    psi.assign(D, 0);
    for (int y = 0; y < D; ++y) psi[y] = ipow((__builtin_popcount(y) + 1) / 2);
    if (plant) {
        psi.assign(D, 0);
        for (int j = 0; j < R; ++j) { auto t = random_stab(); cd c = std::normal_distribution<double>(0, 1)(rng);
            if (REAL) c *= zeta(RI(4)); else c += I1 * std::normal_distribution<double>(0, 1)(rng);
            for (int x = 0; x < D; ++x) psi[x] += c * t[x]; }
    }
    double p2 = rdot(psi, psi); for (auto& a : psi) a /= std::sqrt(p2);
    auto tstart = std::chrono::steady_clock::now(); double floor = 9; int hits = 0;
    for (int ch = 0; ch < chains; ++ch) {
        std::vector<std::vector<cd>> t; std::vector<int> e(R);
        for (int j = 0; j < R; ++j) { t.push_back(random_stab()); e[j] = REAL ? RI(4) : 0; }
        if (INIT.size()) {   // seed: a random R-subset of the file's slots (or all but DROP), then RAND random slots re-drawn
            std::vector<int> idx(IT.size()); for (size_t i = 0; i < idx.size(); ++i) idx[i] = i;
            std::shuffle(idx.begin(), idx.end(), rng);
            if (DROP >= 0) { idx.erase(std::find(idx.begin(), idx.end(), DROP)); }
            for (int j = 0; j < R && j < (int)idx.size(); ++j) { t[j] = IT[idx[j]]; e[j] = IE[idx[j]]; }
            std::vector<int> sl(R); for (int j = 0; j < R; ++j) sl[j] = j; if (!FREEZE) std::shuffle(sl.begin(), sl.end(), rng);
            for (int j = 0; j < RAND; ++j) { t[sl[j]] = random_stab(); e[sl[j]] = REAL ? RI(4) : 0; }
            std::vector<std::vector<cd>> ws; for (int j = 0; j < R; ++j) { auto w = t[j]; if (REAL) for (auto& a : w) a *= zeta(e[j]); ws.push_back(w); }
            if (ch == 0) { printf(" seeded from %s (%zu slots), drop %d, rand %d: initial residual %.6f\n", INIT.c_str(), IT.size(), DROP, RAND, resid(ws)); fflush(stdout); }
        }
        double best = 9; std::vector<std::vector<cd>> bt = t; std::vector<int> be = e; long it = 0;
        for (; it < moves; ++it) {
            double T = std::exp(std::log(T0) + (std::log(T1) - std::log(T0)) * it / moves);
            double cur = hb_move(t, e, FREEZE ? RI(RAND) : RI(R), T);
            if (cur < best) { best = cur; bt = t; be = e; }
            if (best < 1e-7) break;
        }
        // large-neighbourhood rounds: re-draw k random slots of the best configuration, anneal only those, keep if better
        for (int l = 0; l < LNS && best >= 1e-7; ++l) {
            int k = KMIN + RI(KMAX - KMIN + 1); std::vector<int> sl(R); for (int j = 0; j < R; ++j) sl[j] = j; std::shuffle(sl.begin(), sl.end(), rng);
            t = bt; e = be; for (int j = 0; j < k; ++j) { t[sl[j]] = random_stab(); e[sl[j]] = REAL ? RI(4) : 0; }
            double rb = 9; std::vector<std::vector<cd>> rt = t; std::vector<int> re = e;
            for (long i2 = 0; i2 < M2; ++i2, ++it) {
                double T = std::exp(std::log(T0) + (std::log(T1) - std::log(T0)) * i2 / M2);
                double cur = hb_move(t, e, sl[RI(k)], T);
                if (cur < rb) { rb = cur; rt = t; re = e; }
                if (rb < 1e-7) break;
            }
            if (rb < best) { best = rb; bt = rt; be = re; }
        }
        std::vector<std::vector<cd>> ws; for (int j = 0; j < R; ++j) { auto w = bt[j]; if (REAL) for (auto& a : w) a *= zeta(be[j]); ws.push_back(w); }
        double chk = resid(ws);
        double el = std::chrono::duration<double>(std::chrono::steady_clock::now() - tstart).count();
        if (chk < floor) floor = chk;
        printf(" chain %d: best residual %.6f (recomputed %.2e) after %ld moves (%.0fs)\n", ch, best, chk, it, el); fflush(stdout);
        if (chk < 1e-6) {
            ++hits; char fn[512]; snprintf(fn, sizeof fn, "%s_c%d.bin", out.c_str(), ch);
            FILE* f = fopen(fn, "wb"); fwrite(&n, 4, 1, f); fwrite(&R, 4, 1, f);
            for (int j = 0; j < R; ++j) { fwrite(&be[j], 4, 1, f); fwrite(bt[j].data(), sizeof(cd), D, f); }
            fclose(f); printf(" HIT saved %s\n", fn); fflush(stdout);
        }
    }
    double el = std::chrono::duration<double>(std::chrono::steady_clock::now() - tstart).count();
    printf("RESULT HB g_%d (cat_%d) r=%d %s%s: hits %d/%d, floor %.6f, %.0fs\n", n, n + 1, R, REAL ? "real(mu_8)" : "complex", plant ? " PLANT" : "", hits, chains, floor, el);
}
