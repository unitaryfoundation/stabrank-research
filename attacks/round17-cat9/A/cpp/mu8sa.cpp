// Round 17 A: unsliced SA for cat_{n+1} in the parity picture g_n = sum_y i^{ceil(|y|/2)} |y>, 2^n amplitudes.
// Slots j = 1..r hold a canonical mu_4 stabilizer vector t_j (first nonzero amplitude > 0, entries in mu_4 / sqrt|S|)
// and a phase class e_j in {0,1,2,3} (zeta_j = omega^{e_j}, omega = e^{i pi/4}).
//   mode real   : minimise min_{c in R^r} || g_n - sum_j c_j zeta_j t_j ||   (mu_8-phased decompositions, Lemma P)
//   mode complex: minimise min_{c in C^r} || g_n - sum_j c_j t_j ||         (plain rank)
// The cost uses the Gram matrix C_ab = <t_a, t_b>, h_a = <t_a, psi>; real mode takes G = Re(conj(z_a) z_b C_ab), b = Re(conj(z_a) h_a).
// Moves: Pauli-projector t + lam P t (lam in mu_4), Pauli image P t, single Clifford gate (H, S, CZ, CX), random reset,
// two-slot moves, and (real mode) phase changes; after a t-move the phase of that slot is re-chosen greedily with prob PG.
// usage: mu8sa n r mode chains moves T0 T1 seed outprefix [plant]
//   plant: replace the target by a random real combination of r random mu_8-phased stabilizer vectors (real mode)
//          or a random complex combination (complex mode) -- planted positive control.
#include <complex>
#include <vector>
#include <random>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <cstring>
#include <string>
#include <chrono>
typedef std::complex<double> cd;
static int n, D, R; static bool REAL;
static std::mt19937_64 rng;
static double U01() { return std::uniform_real_distribution<double>(0, 1)(rng); }
static int RI(int k) { return std::uniform_int_distribution<int>(0, k - 1)(rng); }
static const cd I1(0, 1);
static cd ipow(int k) { k &= 3; return k == 0 ? cd(1, 0) : k == 1 ? cd(0, 1) : k == 2 ? cd(-1, 0) : cd(0, -1); }
static cd zeta(int e) { return std::polar(1.0, M_PI / 4 * e); }

// canonicalise and snap: first nonzero amplitude positive real, entries mu_4 / sqrt(support). returns false if zero / not stabilizer-like
static bool canon(std::vector<cd>& v) {
    double nrm = 0; for (auto& a : v) nrm += std::norm(a);
    if (nrm < 1e-12) return false;
    double thr = 1e-6 * std::sqrt(nrm); int first = -1, cnt = 0;
    for (int x = 0; x < D; ++x) if (std::abs(v[x]) > thr) { if (first < 0) first = x; ++cnt; }
    cd ph = std::conj(v[first]) / std::abs(v[first]); double amp = 1.0 / std::sqrt((double)cnt);
    double mag0 = std::abs(v[first]);
    for (int x = 0; x < D; ++x) {
        if (std::abs(v[x]) > thr) {
            if (std::fabs(std::abs(v[x]) - mag0) > 1e-6 * mag0 + 1e-9) return false;
            cd a = v[x] * ph; double ang = std::arg(a) / (M_PI / 2); long k = std::lround(ang);
            if (std::fabs(ang - k) > 1e-5) return false;
            v[x] = ipow((int)k) * amp;
        } else v[x] = 0;
    }
    return true;
}
static void applyP(const std::vector<cd>& t, std::vector<cd>& out, int a, int b) {   // Hermitian Pauli i^{|a&b|} X^a Z^b
    cd g = ipow(__builtin_popcount(a & b));
    for (int x = 0; x < D; ++x) { int y = x ^ a; out[x] = t[y] * ((__builtin_popcount(b & y) & 1) ? -g : g); }
}
static int bit(int x, int q) { return (x >> (n - 1 - q)) & 1; }
static void gate(std::vector<cd>& v, int type) {
    int q = RI(n), p = RI(n - 1); if (p >= q) ++p;
    if (type == 0) {   // H
        int m = 1 << (n - 1 - q); double s = 1 / std::sqrt(2.0);
        for (int x = 0; x < D; ++x) if (!(x & m)) { cd a = v[x], b = v[x | m]; v[x] = (a + b) * s; v[x | m] = (a - b) * s; }
    } else if (type == 1) { for (int x = 0; x < D; ++x) if (bit(x, q)) v[x] *= I1; }
    else if (type == 2) { for (int x = 0; x < D; ++x) if (bit(x, q) && bit(x, p)) v[x] = -v[x]; }
    else { int mq = 1 << (n - 1 - q), mp = 1 << (n - 1 - p);   // CX control p target q
        for (int x = 0; x < D; ++x) if ((x & mp) && !(x & mq)) std::swap(v[x], v[x | mq]); }
}
static std::vector<cd> random_stab() {
    std::vector<cd> v(D, 0); v[RI(D)] = 1;
    for (int s = 0; s < 4 * n; ++s) gate(v, RI(4));
    canon(v); return v;
}
static bool mutate(std::vector<cd>& t) {
    std::vector<cd> w(D); double u = U01();
    if (u < 0.45) {   // t + lam P t
        int a = RI(D), b = RI(D); if (!a && !b) return false;
        applyP(t, w, a, b); cd lam = ipow(RI(4)); cd ov = 0; for (int x = 0; x < D; ++x) ov += std::conj(t[x]) * w[x];
        if (std::abs(ov) > 1e-6) return false;   // P t ~ t
        for (int x = 0; x < D; ++x) w[x] = t[x] + lam * w[x];
    } else if (u < 0.55) { int a = RI(D), b = RI(D); applyP(t, w, a, b); }
    else if (u < 0.97) { w = t; gate(w, RI(4)); }
    else w = random_stab();
    if (!canon(w)) return false;
    t.swap(w); return true;
}
static std::vector<cd> psi; static double psi2;
static cd dot(const std::vector<cd>& a, const std::vector<cd>& b) { cd s = 0; for (int x = 0; x < D; ++x) s += std::conj(a[x]) * b[x]; return s; }
struct State { std::vector<std::vector<cd>> t; std::vector<int> e; std::vector<std::vector<cd>> C; std::vector<cd> h; };
static void refresh_row(State& S, int j) {
    for (int a = 0; a < R; ++a) { cd c = dot(S.t[j], S.t[a]); S.C[j][a] = c; S.C[a][j] = std::conj(c); }
    S.h[j] = dot(S.t[j], psi);
}
static double cost(const State& S) {   // residual norm via pivot-skipping Cholesky of the Gram matrix
    static cd L[32][32]; static cd y[32]; static bool dead[32];
    double proj = 0;
    for (int j = 0; j < R; ++j) {
        cd zj = REAL ? zeta(S.e[j]) : cd(1, 0);
        for (int k = 0; k <= j; ++k) {
            cd zk = REAL ? zeta(S.e[k]) : cd(1, 0);
            cd g = std::conj(zj) * zk * S.C[j][k];   // G_jk = <w_j, w_k>
            if (REAL) g = cd(g.real(), 0);
            for (int l = 0; l < k; ++l) if (!dead[l]) g -= std::conj(L[k][l]) * L[j][l];
            if (k < j) L[j][k] = dead[k] ? cd(0, 0) : g / L[k][k].real();
            else {
                double d = g.real();
                if (d < 1e-10) { dead[j] = true; L[j][j] = 0; }
                else { dead[j] = false; L[j][j] = std::sqrt(d); }
            }
        }
        // convention G = L L^H, G_jk = sum_l L_jl conj(L_kl); forward solve L y = b, proj = |y|^2 = b^H G^{-1} b
        cd bj = std::conj(zj) * S.h[j]; if (REAL) bj = cd(bj.real(), 0);
        if (dead[j]) { y[j] = 0; continue; }
        for (int l = 0; l < j; ++l) if (!dead[l]) bj -= L[j][l] * y[l];
        y[j] = bj / L[j][j].real(); proj += std::norm(y[j]);
    }
    return std::sqrt(std::max(psi2 - proj, 0.0));
}
int main(int argc, char** argv) {
    if (argc < 10) { fprintf(stderr, "usage: mu8sa n r mode chains moves T0 T1 seed outprefix [plant]\n"); return 1; }
    n = atoi(argv[1]); R = atoi(argv[2]); REAL = std::string(argv[3]) == "real"; int chains = atoi(argv[4]); long moves = atol(argv[5]);
    double T0 = atof(argv[6]), T1 = atof(argv[7]); uint64_t seed = strtoull(argv[8], 0, 10); std::string out = argv[9]; bool plant = argc > 10;
    double PG = getenv("PG") ? atof(getenv("PG")) : 0.7;
    D = 1 << n; rng.seed(seed);
    psi.assign(D, 0);
    for (int y = 0; y < D; ++y) psi[y] = ipow((__builtin_popcount(y) + 1) / 2);
    if (plant) {
        psi.assign(D, 0);
        for (int j = 0; j < R; ++j) { auto t = random_stab(); cd c = std::normal_distribution<double>(0, 1)(rng);
            if (REAL) c *= zeta(RI(4)); else c += I1 * std::normal_distribution<double>(0, 1)(rng);
            for (int x = 0; x < D; ++x) psi[x] += c * t[x]; }
    }
    psi2 = 0; for (auto& a : psi) psi2 += std::norm(a); for (auto& a : psi) a /= std::sqrt(psi2); psi2 = 1;
    auto tstart = std::chrono::steady_clock::now(); double floor = 9; int hits = 0;
    for (int ch = 0; ch < chains; ++ch) {
        State S; S.C.assign(R, std::vector<cd>(R)); S.h.assign(R, 0); S.e.assign(R, 0);
        for (int j = 0; j < R; ++j) { S.t.push_back(random_stab()); S.e[j] = RI(4); }
        for (int j = 0; j < R; ++j) refresh_row(S, j);
        double cur = cost(S), best = cur; State B = S;
        long it = 0;
        for (; it < moves; ++it) {
            double T = std::exp(std::log(T0) + (std::log(T1) - std::log(T0)) * it / moves);
            double u = U01(); int j = RI(R), j2 = -1;
            std::vector<cd> oldt = S.t[j], oldt2; int olde = S.e[j], olde2 = 0;
            if (REAL && u < 0.08) { S.e[j] = (S.e[j] + 1 + RI(3)) & 3; }
            else {
                if (!mutate(S.t[j])) continue;
                refresh_row(S, j);
                if (u > 0.9) { j2 = RI(R - 1); if (j2 >= j) ++j2; oldt2 = S.t[j2]; olde2 = S.e[j2];
                    if (mutate(S.t[j2])) refresh_row(S, j2); else j2 = -1; }
                if (REAL && U01() < PG) {   // greedy phase for slot j
                    int be = S.e[j]; double bc = 9;
                    for (int e = 0; e < 4; ++e) { S.e[j] = e; double c = cost(S); if (c < bc) { bc = c; be = e; } }
                    S.e[j] = be;
                }
            }
            double nw = cost(S);
            if (nw <= cur || U01() < std::exp(-(nw - cur) / T)) {
                cur = nw; if (cur < best) { best = cur; B = S; }
                if (best < 1e-7) break;
            } else {
                bool tch = S.t[j] != oldt; S.t[j] = oldt; S.e[j] = olde; if (tch) refresh_row(S, j);
                if (j2 >= 0) { S.t[j2] = oldt2; S.e[j2] = olde2; refresh_row(S, j2); }
            }
        }
        double el = std::chrono::duration<double>(std::chrono::steady_clock::now() - tstart).count();
        if (best < floor) floor = best;
        printf(" chain %d: best residual %.6f after %ld moves (%.0fs)\n", ch, best, it, el); fflush(stdout);
        if (best < 1e-7) {
            ++hits; char fn[512]; snprintf(fn, sizeof fn, "%s_c%d.bin", out.c_str(), ch);
            FILE* f = fopen(fn, "wb"); fwrite(&n, 4, 1, f); fwrite(&R, 4, 1, f);
            for (int j = 0; j < R; ++j) { fwrite(&B.e[j], 4, 1, f); fwrite(B.t[j].data(), sizeof(cd), D, f); }
            fclose(f); printf(" HIT saved %s\n", fn); fflush(stdout);
        }
    }
    double el = std::chrono::duration<double>(std::chrono::steady_clock::now() - tstart).count();
    printf("RESULT g_%d (cat_%d) r=%d %s%s: hits %d/%d, floor %.6f, %.0fs\n", n, n + 1, R, REAL ? "real(mu_8)" : "complex", plant ? " PLANT" : "", hits, chains, floor, el);
}
