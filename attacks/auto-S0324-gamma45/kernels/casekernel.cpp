// casekernel: the one-up cases A and B2 (structured-rank note, Proposition 3) mod p.
//
// Base: A = sum_j c_j d_j over an optimal (r-1)-term decomposition {d_j} (dictionary
// indices), target other slice B, options v_j in {0} u {i^mu X^a Z^b d_j}.
//   caseA : one invisible term. For every pattern, the residual R = B - sum c_j v_j must
//           be a nonzero multiple of a dictionary ray w; output "dec (a b mu)*R1 w".
//   caseB2: the fifth ray w = sum beta_j d_j lies in the span (w may equal a d_j). For
//           every pattern X = sum c_j v_j - B and Y0 = sum beta_j v_j; for every option
//           o of w the vector Z = Y0 - o must be nonzero and parallel to X (then the free
//           coefficient is lam = X / Z); output "pair (a b mu)*R1 (a b mu)_w".
// All quantities are small Gaussian rationals, so equalities mod p = 2^61 - 1 are exact;
// Python recomputes coefficients exactly and verifies every output.
//
// Input: "mode m N R1 NDEC" (mode 0 = caseA, 1 = caseB2); N dictionary rows (2^m pairs);
//        A; B; NDEC lines of R1 indices (caseA) or R1 + 1 indices (caseB2).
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
static inline bool operator==(const G& x, const G& y) { return x.a == y.a && x.b == y.b; }
static inline G gadd(G x, G y) { return { addm(x.a, y.a), addm(x.b, y.b) }; }
static inline G gsub(G x, G y) { return { subm(x.a, y.a), subm(x.b, y.b) }; }
static inline G gmul(G x, G y) { return { subm(mulm(x.a, y.a), mulm(x.b, y.b)), addm(mulm(x.a, y.b), mulm(x.b, y.a)) }; }
static inline bool gzero(G x) { return x.a == 0 && x.b == 0; }
static inline G ginv(G x) { u64 n = addm(mulm(x.a, x.a), mulm(x.b, x.b)); u64 ni = invm(n); return { mulm(x.a, ni), mulm(x.b ? P - x.b : 0, ni) }; }
static inline G gfromll(long long a, long long b) { G g; g.a = a >= 0 ? (u64)a % P : (P - ((u64)(-a) % P)) % P; g.b = b >= 0 ? (u64)b % P : (P - ((u64)(-b) % P)) % P; return g; }
static inline u64 mix(u64 h, u64 x) { h ^= x + 0x9e3779b97f4a7c15ULL + (h << 6) + (h >> 2); return h; }
static int m, W;
typedef std::vector<G> Vec;
static int popc(unsigned x) { return __builtin_popcount(x); }

static int solve_coef(const std::vector<Vec>& U, const Vec& A, std::vector<G>& c) {
    int r = (int)U.size();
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
    return 0;
}

struct Opt { Vec v; int a, b, mu; };
static void options(const Vec& u, std::vector<Opt>& out) {
    out.clear();
    out.push_back({Vec(W, G{0, 0}), -1, -1, -1});
    std::unordered_map<u64, std::vector<int>> seen;
    std::vector<Vec> canon;
    G I = {0, 1};
    for (int a = 0; a < W; a++) for (int b = 0; b < W; b++) {
        Vec w(W);
        for (int x = 0; x < W; x++) { int y = x ^ a; G val = u[y]; if (popc((unsigned)(b & y)) & 1) val = { val.a ? P - val.a : 0, val.b ? P - val.b : 0 }; w[x] = val; }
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

static u64 canon_hash(const Vec& r, Vec& c) {
    int q = -1; for (int k = 0; k < W; k++) if (!gzero(r[k])) { q = k; break; }
    if (q < 0) return 0;
    G inv = ginv(r[q]); c.resize(W); u64 h = 7;
    for (int k = 0; k < W; k++) { c[k] = gmul(r[k], inv); h = mix(h, c[k].a); h = mix(h, c[k].b); }
    return h;
}

int main(int argc, char** argv) {
    if (argc < 3) { fprintf(stderr, "usage: casekernel in out [threads]\n"); return 2; }
    FILE* f = fopen(argv[1], "r"); if (!f) { perror("open"); return 2; }
    int mode, N, R1; long long NDEC;
    if (fscanf(f, "%d %d %d %d %lld", &mode, &m, &N, &R1, &NDEC) != 5) return 2;
    W = 1 << m;
    auto readvec = [&](Vec& v) { v.resize(W); for (int k = 0; k < W; k++) { long long a, b; if (fscanf(f, "%lld %lld", &a, &b) != 2) return false; v[k] = gfromll(a, b); } return true; };
    std::vector<Vec> D(N); for (int i = 0; i < N; i++) if (!readvec(D[i])) return 2;
    Vec A, B; if (!readvec(A) || !readvec(B)) return 2;
    int per = (mode == 0) ? R1 : R1 + 1;
    std::vector<std::vector<int>> idx(NDEC, std::vector<int>(per));
    for (long long d = 0; d < NDEC; d++) for (int j = 0; j < per; j++) if (fscanf(f, "%d", &idx[d][j]) != 1) { fprintf(stderr, "short input\n"); return 2; }
    fclose(f);
    int threads = argc > 3 ? atoi(argv[3]) : omp_get_max_threads();
    omp_set_num_threads(threads);
    // dictionary canonical table (case A)
    std::unordered_map<u64, std::vector<int>> dict; std::vector<Vec> dcanon(N);
    for (int i = 0; i < N; i++) { u64 h = canon_hash(D[i], dcanon[i]); dict[h].push_back(i); }
    FILE* out = fopen(argv[2], "w");
    long long nsol = 0, nzero = 0, ndone = 0;
    double t0 = omp_get_wtime();
#pragma omp parallel for schedule(dynamic, 1) reduction(+:nsol, nzero, ndone)
    for (long long d = 0; d < NDEC; d++) {
        std::vector<Vec> U(R1);
        for (int j = 0; j < R1; j++) U[j] = D[idx[d][j]];
        std::vector<G> c, beta;
        if (solve_coef(U, A, c) != 0) { fprintf(stderr, "base %lld does not decompose A\n", d); continue; }
        std::vector<std::vector<Opt>> O(R1);
        for (int j = 0; j < R1; j++) options(U[j], O[j]);
        int K = (int)O[0].size();
        std::vector<Opt> Ow;
        if (mode == 1) { if (solve_coef(U, D[idx[d][R1]], beta) != 0) { fprintf(stderr, "w %lld not in span\n", d); continue; } options(D[idx[d][R1]], Ow); }
        std::vector<std::string> buf;
        std::vector<int> ir(R1, 0);
        std::vector<Vec> px(R1 + 1, Vec(W)), py(R1 + 1, Vec(W));
        // px[0] = -B for case A residual as B - sum = -(sum - B); we track S = sum c_j v_j - B
        for (int k = 0; k < W; k++) { px[0][k] = { B[k].a ? P - B[k].a : 0, B[k].b ? P - B[k].b : 0 }; py[0][k] = {0, 0}; }
        int level = 0;
        Vec cres;
        while (true) {
            for (int k = 0; k < W; k++) {
                px[level + 1][k] = gadd(px[level][k], gmul(c[level], O[level][ir[level]].v[k]));
                if (mode == 1) py[level + 1][k] = gadd(py[level][k], gmul(beta[level], O[level][ir[level]].v[k]));
            }
            if (level == R1 - 1) {
                const Vec& X = px[R1];   // sum c_j v_j - B
                bool xz = true; for (int k = 0; k < W && xz; k++) if (!gzero(X[k])) xz = false;
                if (xz) { nzero++; }
                else if (mode == 0) {
                    u64 h = canon_hash(X, cres);
                    auto it = dict.find(h);
                    if (it != dict.end()) for (int w : it->second) {
                        bool same = true; for (int k = 0; k < W && same; k++) if (!(dcanon[w][k] == cres[k])) same = false;
                        if (!same) continue;
                        std::string s = std::to_string(d);
                        for (int j = 0; j < R1; j++) { const Opt& o = O[j][ir[j]]; s += " " + std::to_string(o.a) + " " + std::to_string(o.b) + " " + std::to_string(o.mu); }
                        s += " " + std::to_string(w);
                        buf.push_back(s); nsol++;
                    }
                } else {
                    const Vec& Y0 = py[R1];
                    int q = -1; for (int k = 0; k < W; k++) if (!gzero(X[k])) { q = k; break; }
                    for (int ko = 0; ko < (int)Ow.size(); ko++) {
                        const Vec& o = Ow[ko].v;
                        // Z = Y0 - o ; parallel to X: Z_k X_q == X_k Z_q for all k, and Z nonzero
                        G zq = gsub(Y0[q], o[q]);
                        if (gzero(zq)) continue;        // X_q != 0 and Z_q = 0 cannot be parallel unless Z = 0
                        bool par = true;
                        for (int k = 0; k < W && par; k++) { G zk = gsub(Y0[k], o[k]); if (!(gmul(zk, X[q]) == gmul(X[k], zq))) par = false; }
                        if (!par) continue;
                        std::string s = std::to_string(d);
                        for (int j = 0; j < R1; j++) { const Opt& oo = O[j][ir[j]]; s += " " + std::to_string(oo.a) + " " + std::to_string(oo.b) + " " + std::to_string(oo.mu); }
                        s += " " + std::to_string(Ow[ko].a) + " " + std::to_string(Ow[ko].b) + " " + std::to_string(Ow[ko].mu);
                        buf.push_back(s); nsol++;
                    }
                }
                int lv = R1 - 1;
                while (lv >= 0) { ir[lv]++; if (ir[lv] < K) break; ir[lv] = 0; lv--; }
                if (lv < 0) break;
                level = lv;
            } else level++;
        }
        ndone++;
#pragma omp critical
        {
            for (auto& s : buf) { fputs(s.c_str(), out); fputc('\n', out); }
            fflush(out);
            if (ndone % 100 == 0) fprintf(stderr, "done %lld/%lld, solutions %lld, zero residuals %lld, %.0fs\n", ndone, NDEC, nsol, nzero, omp_get_wtime() - t0);
        }
    }
    fclose(out);
    fprintf(stderr, "done: %lld bases, %lld solutions, %lld zero residuals (four-term decompositions, must be 0), %.0fs\n", ndone, nsol, nzero, omp_get_wtime() - t0);
    return 0;
}
