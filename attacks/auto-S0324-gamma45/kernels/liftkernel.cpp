// liftkernel: solve slice equations for five-term decompositions.
//
// For each base decomposition (five term vectors u_j on m qubits whose Q(i)-span
// contains the base vector A with coefficients c_j, all nonzero), find every choice of
// other slices v_j in {0} u {mu X^a Z^b u_j : mu^4 = 1} with sum_j c_j v_j = B.
//
// Arithmetic in F_p[i], p = 2^61 - 1. The coefficients are obtained by Gaussian
// elimination mod p (the exact coefficients are Gaussian rationals with small
// numerators and denominators, so the mod-p solution is their image and a mod-p
// solution of the slice equation is an exact one; Python re-verifies every output
// exactly over Z[i]). Candidates whose system is inconsistent mod p, or has a zero
// coefficient, are skipped and counted.
//
// Input (text): "m MODE NDEC"
//   MODE 0 (index mode): next line "N", then N dictionary rows (2^m pairs re im),
//          then A (2^m pairs), then B (2^m pairs), then NDEC lines of five indices.
//   MODE 1 (vector mode): then A, then B, then NDEC blocks of five rows (2^m pairs).
// Output: one line per solution: "dec a0 b0 mu0 a1 b1 mu1 ... a4 b4 mu4" with a = b = -1,
//   mu = -1 for the zero option, else v_j = i^mu X^a Z^b u_j (X^a Z^b w)(x) = (-1)^(b.(x^a)) w(x^a).
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <string>
#include <algorithm>
#include <unordered_map>
#include <omp.h>

typedef unsigned long long u64;
typedef __uint128_t u128;
static const u64 P = (1ULL << 61) - 1;
static inline u64 addm(u64 a, u64 b) { u64 r = a + b; if (r >= P) r -= P; return r; }
static inline u64 subm(u64 a, u64 b) { return a >= b ? a - b : a + P - b; }
static inline u64 mulm(u64 a, u64 b) { u128 z = (u128)a * b; u64 lo = (u64)(z & P), hi = (u64)(z >> 61); u64 r = lo + hi; r = (r & P) + (r >> 61); if (r >= P) r -= P; return r; }
static inline u64 powm(u64 a, u64 e) { u64 r = 1; while (e) { if (e & 1) r = mulm(r, a); a = mulm(a, a); e >>= 1; } return r; }
static inline u64 invm(u64 a) { return powm(a, P - 2); }
struct G { u64 a, b; };
static inline G gadd(G x, G y) { return { addm(x.a, y.a), addm(x.b, y.b) }; }
static inline G gsub(G x, G y) { return { subm(x.a, y.a), subm(x.b, y.b) }; }
static inline G gmul(G x, G y) { return { subm(mulm(x.a, y.a), mulm(x.b, y.b)), addm(mulm(x.a, y.b), mulm(x.b, y.a)) }; }
static inline bool gzero(G x) { return x.a == 0 && x.b == 0; }
static inline G ginv(G x) { u64 n = addm(mulm(x.a, x.a), mulm(x.b, x.b)); u64 ni = invm(n); return { mulm(x.a, ni), mulm(x.b ? P - x.b : 0, ni) }; }
static inline G gfromll(long long a, long long b) { G g; g.a = a >= 0 ? (u64)a % P : (P - ((u64)(-a) % P)) % P; g.b = b >= 0 ? (u64)b % P : (P - ((u64)(-b) % P)) % P; return g; }
static inline bool operator==(const G& x, const G& y) { return x.a == y.a && x.b == y.b; }
static inline u64 mix(u64 h, u64 x) { h ^= x + 0x9e3779b97f4a7c15ULL + (h << 6) + (h >> 2); return h; }

static int m, W;
typedef std::vector<G> Vec;   // length W

static int popc(unsigned x) { return __builtin_popcount(x); }

// coefficients c (length 5) with sum c_j u_j = A, by elimination mod p; returns 0 ok,
// 1 inconsistent/dependent, 2 zero coefficient
static int solve_coef(const std::vector<Vec>& U, const Vec& A, std::vector<G>& c) {
    int r = (int)U.size();
    // augmented matrix W x (r+1)
    std::vector<std::vector<G>> M(W, std::vector<G>(r + 1));
    for (int i = 0; i < W; i++) { for (int j = 0; j < r; j++) M[i][j] = U[j][i]; M[i][r] = A[i]; }
    int row = 0; std::vector<int> piv;
    for (int col = 0; col < r; col++) {
        int pr = -1; for (int i = row; i < W; i++) if (!gzero(M[i][col])) { pr = i; break; }
        if (pr < 0) return 1;
        std::swap(M[row], M[pr]);
        G inv = ginv(M[row][col]);
        for (int k = 0; k <= r; k++) M[row][k] = gmul(M[row][k], inv);
        for (int i = 0; i < W; i++) if (i != row && !gzero(M[i][col])) { G f = M[i][col]; for (int k = 0; k <= r; k++) M[i][k] = gsub(M[i][k], gmul(f, M[row][k])); }
        piv.push_back(col); row++;
    }
    for (int i = row; i < W; i++) if (!gzero(M[i][r])) return 1;
    c.assign(r, G{0, 0});
    for (int t = 0; t < (int)piv.size(); t++) c[piv[t]] = M[t][r];
    for (int j = 0; j < r; j++) if (gzero(c[j])) return 2;
    return 0;
}

struct Opt { Vec v; int a, b, mu; };

// options: zero, and i^mu X^a Z^b u over the distinct rays (first (a,b) representative)
static void options(const Vec& u, std::vector<Opt>& out) {
    out.clear();
    out.push_back({Vec(W, G{0, 0}), -1, -1, -1});
    std::unordered_map<u64, std::vector<int>> seen;   // hash of canonical form -> option indices (first of ray)
    std::vector<Vec> canon;
    G I = {0, 1};
    for (int a = 0; a < W; a++) for (int b = 0; b < W; b++) {
        Vec w(W);
        for (int x = 0; x < W; x++) { int y = x ^ a; G val = u[y]; if (popc((unsigned)(b & y)) & 1) val = { val.a ? P - val.a : 0, val.b ? P - val.b : 0 }; w[x] = val; }
        // canonical: divide by lead
        int q = -1; for (int k = 0; k < W; k++) if (!gzero(w[k])) { q = k; break; }
        G inv = ginv(w[q]);
        Vec cw(W); u64 h = 7; for (int k = 0; k < W; k++) { cw[k] = gmul(w[k], inv); h = mix(h, cw[k].a); h = mix(h, cw[k].b); }
        bool dup = false;
        auto it = seen.find(h);
        if (it != seen.end()) for (int idx : it->second) { bool same = true; for (int k = 0; k < W && same; k++) if (!(canon[idx][k] == cw[k])) same = false; if (same) { dup = true; break; } }
        if (dup) continue;
        seen[h].push_back((int)canon.size()); canon.push_back(cw);
        G ph = {1, 0};
        for (int mu = 0; mu < 4; mu++) { Vec wm(W); for (int k = 0; k < W; k++) wm[k] = gmul(w[k], ph); out.push_back({wm, a, b, mu}); ph = gmul(ph, I); }
    }
}

int main(int argc, char** argv) {
    if (argc < 3) { fprintf(stderr, "usage: liftkernel in out [threads]\n"); return 2; }
    FILE* f = fopen(argv[1], "r"); if (!f) { perror("open"); return 2; }
    int MODE; long long NDEC; int R = 5;
    if (fscanf(f, "%d %d %lld %d", &m, &MODE, &NDEC, &R) != 4) return 2;
    if (R < 3 || R > 5) return 2;
    W = 1 << m;
    auto readvec = [&](Vec& v) { v.resize(W); for (int k = 0; k < W; k++) { long long a, b; if (fscanf(f, "%lld %lld", &a, &b) != 2) return false; v[k] = gfromll(a, b); } return true; };
    std::vector<Vec> D; Vec A, B;
    std::vector<std::vector<int>> idx; std::vector<std::vector<Vec>> vecs;
    if (MODE == 0) {
        int N; if (fscanf(f, "%d", &N) != 1) return 2;
        D.resize(N); for (int i = 0; i < N; i++) if (!readvec(D[i])) return 2;
        if (!readvec(A) || !readvec(B)) return 2;
        idx.resize(NDEC, std::vector<int>(R));
        for (long long d = 0; d < NDEC; d++) for (int j = 0; j < R; j++) if (fscanf(f, "%d", &idx[d][j]) != 1) { fprintf(stderr, "short tuples at %lld\n", d); return 2; }
    } else {
        if (!readvec(A) || !readvec(B)) return 2;
        vecs.resize(NDEC, std::vector<Vec>(R));
        for (long long d = 0; d < NDEC; d++) for (int j = 0; j < R; j++) if (!readvec(vecs[d][j])) { fprintf(stderr, "short vectors at %lld\n", d); return 2; }
    }
    fclose(f);
    int threads = argc > 3 ? atoi(argv[3]) : omp_get_max_threads();
    omp_set_num_threads(threads);
    FILE* out = fopen(argv[2], "w");
    long long nsol = 0, nskip_incons = 0, nskip_zero = 0, ndone = 0;
    double t0 = omp_get_wtime();
#pragma omp parallel for schedule(dynamic, 64) reduction(+:nsol, nskip_incons, nskip_zero, ndone)
    for (long long d = 0; d < NDEC; d++) {
        std::vector<Vec> U(R);
        for (int j = 0; j < R; j++) U[j] = (MODE == 0) ? D[idx[d][j]] : vecs[d][j];
        std::vector<G> c;
        int st = solve_coef(U, A, c);
        if (st == 1) { nskip_incons++; continue; }
        if (st == 2) { nskip_zero++; continue; }
        std::vector<std::vector<Opt>> O(R);
        for (int j = 0; j < R; j++) options(U[j], O[j]);
        int K = (int)O[0].size();
        std::vector<Vec> L((size_t)K * K, Vec(W));
        std::unordered_map<u64, std::vector<int>> table; table.reserve((size_t)K * K * 2);
        for (int i0 = 0; i0 < K; i0++) for (int i1 = 0; i1 < K; i1++) {
            size_t t = (size_t)i0 * K + i1; Vec& l = L[t]; u64 h = 11;
            for (int k = 0; k < W; k++) { l[k] = gadd(gmul(c[0], O[0][i0].v[k]), gmul(c[1], O[1][i1].v[k])); h = mix(h, l[k].a); h = mix(h, l[k].b); }
            table[h].push_back((int)t);
        }
        int nr = R - 2;
        std::vector<int> pat(R, 0);
        std::vector<Vec> partial(nr + 1, Vec(W));
        partial[0] = B;
        std::vector<std::string> buf;
        // odometer over the right terms 2..R-1
        std::vector<int> ir(nr, 0);
        int level = 0;
        while (true) {
            // compute partial[level+1] = partial[level] - c[2+level] * O[2+level][ir[level]]
            for (int k = 0; k < W; k++) partial[level + 1][k] = gsub(partial[level][k], gmul(c[2 + level], O[2 + level][ir[level]].v[k]));
            if (level == nr - 1) {
                u64 h = 11; const Vec& rr = partial[nr];
                for (int k = 0; k < W; k++) { h = mix(h, rr[k].a); h = mix(h, rr[k].b); }
                auto it = table.find(h);
                if (it != table.end()) for (int t : it->second) {
                    bool eq = true; for (int k = 0; k < W && eq; k++) if (!(L[t][k] == rr[k])) eq = false;
                    if (!eq) continue;
                    pat[0] = t / K; pat[1] = t % K; for (int j = 0; j < nr; j++) pat[2 + j] = ir[j];
                    std::string s = std::to_string(d);
                    for (int j = 0; j < R; j++) { const Opt& o = O[j][pat[j]]; s += " " + std::to_string(o.a) + " " + std::to_string(o.b) + " " + std::to_string(o.mu); }
                    buf.push_back(s); nsol++;
                }
                // advance odometer
                int lv = nr - 1;
                while (lv >= 0) { ir[lv]++; if (ir[lv] < K) break; ir[lv] = 0; lv--; }
                if (lv < 0) break;
                level = lv;
            } else {
                level++;
            }
        }
        ndone++;
        if (!buf.empty() || (d % 100000 == 0)) {
#pragma omp critical
            {
                for (auto& s : buf) { fputs(s.c_str(), out); fputc('\n', out); }
                fflush(out);
                if (d % 100000 == 0) fprintf(stderr, "dec %lld/%lld, solutions %lld, %.0fs\n", d, NDEC, nsol, omp_get_wtime() - t0);
            }
        }
    }
    fclose(out);
    fprintf(stderr, "done: %lld decompositions, %lld solutions, skipped %lld inconsistent, %lld zero-coefficient, %.0fs\n", ndone, nsol, nskip_incons, nskip_zero, omp_get_wtime() - t0);
    return 0;
}
