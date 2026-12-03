// dec5kernel: candidates for independent five-term decompositions of a target A over a
// dictionary D of N vectors in Z[i]^W (W = 8 here), i.e. five-sets {s1<s2<s3<s4<s5} such
// that the residues of s4 and s5 modulo span(A, s1, s2, s3) are nonzero and parallel,
// while modulo span(s1, s2, s3) they are nonzero and not parallel.
//
// Arithmetic is in F_p[i], p = 2^61 - 1 (p = 3 mod 4, so i^2 = -1 gives a field).
// All entries are small integers, so every minor of the matrices involved is far below
// p in absolute value and ranks mod p equal ranks over Q: both tests are exact. Python
// confirms every emitted candidate by an exact solve over Q(i).
//
// Usage: dec5kernel <input.txt> <output.txt> [threads]
// input: first line "N W", then A (2W integers re im ...), then N rows.
// output: one candidate per line "s1 s2 s3 s4 s5".
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <string>
#include <omp.h>
#include <algorithm>

typedef unsigned long long u64;
typedef __uint128_t u128;
static const u64 P = (1ULL << 61) - 1;

static inline u64 addm(u64 a, u64 b) { u64 r = a + b; if (r >= P) r -= P; return r; }
static inline u64 subm(u64 a, u64 b) { return a >= b ? a - b : a + P - b; }
static inline u64 mulm(u64 a, u64 b) {
    u128 z = (u128)a * b;
    u64 lo = (u64)(z & P), hi = (u64)(z >> 61);
    u64 r = lo + hi;
    r = (r & P) + (r >> 61);
    if (r >= P) r -= P;
    return r;
}
static inline u64 powm(u64 a, u64 e) { u64 r = 1; while (e) { if (e & 1) r = mulm(r, a); a = mulm(a, a); e >>= 1; } return r; }
static inline u64 invm(u64 a) { return powm(a, P - 2); }

struct G { u64 a, b; };
static inline G gmul(G x, G y) { return { subm(mulm(x.a, y.a), mulm(x.b, y.b)), addm(mulm(x.a, y.b), mulm(x.b, y.a)) }; }
static inline G gsub(G x, G y) { return { subm(x.a, y.a), subm(x.b, y.b) }; }
static inline bool gzero(G x) { return x.a == 0 && x.b == 0; }
static inline u64 gnorm(G x) { return addm(mulm(x.a, x.a), mulm(x.b, x.b)); }
static inline G gconj(G x) { return { x.a, x.b ? P - x.b : 0 }; }

static int W;
static const int WMAX = 8;
struct Row { G v[WMAX]; };

static inline bool rowzero(const Row& r) { for (int k = 0; k < W; k++) if (!gzero(r.v[k])) return false; return true; }
static inline int lead(const Row& r) { for (int k = 0; k < W; k++) if (!gzero(r.v[k])) return k; return -1; }
// residue of x modulo the row piv with lead position q: piv[q] * x - x[q] * piv
static inline Row residue(const Row& x, const Row& piv, int q) {
    Row r; G l = piv.v[q], c = x.v[q];
    for (int k = 0; k < W; k++) r.v[k] = gsub(gmul(l, x.v[k]), gmul(c, piv.v[k]));
    return r;
}
static inline u64 mix(u64 h, u64 x) { h ^= x + 0x9e3779b97f4a7c15ULL + (h << 6) + (h >> 2); return h; }

// canonical forms (row divided by its lead) for a set of rows, with batch inversion
static void canon_rows(std::vector<Row>& rows, const std::vector<int>& which, std::vector<Row>& out, std::vector<u64>& hash) {
    size_t n = which.size();
    out.resize(n); hash.resize(n);
    std::vector<u64> norms(n), pref(n);
    std::vector<G> leads(n);
    u64 acc = 1;
    for (size_t t = 0; t < n; t++) {
        const Row& r = rows[which[t]];
        int q = lead(r);
        leads[t] = r.v[q];
        norms[t] = gnorm(leads[t]);
        acc = mulm(acc, norms[t]);
        pref[t] = acc;
    }
    u64 inv = invm(acc);
    for (size_t t = n; t-- > 0;) {
        u64 inv_t = (t == 0) ? inv : mulm(inv, pref[t - 1]);
        inv = mulm(inv, norms[t]);
        // 1/lead = conj(lead) / norm
        G il = gconj(leads[t]); il.a = mulm(il.a, inv_t); il.b = mulm(il.b, inv_t);
        const Row& r = rows[which[t]];
        Row& c = out[t];
        u64 h = 0x1234567ULL;
        for (int k = 0; k < W; k++) { c.v[k] = gmul(r.v[k], il); h = mix(h, c.v[k].a); h = mix(h, c.v[k].b); }
        hash[t] = h;
    }
}
static inline bool roweq(const Row& a, const Row& b) { for (int k = 0; k < W; k++) if (a.v[k].a != b.v[k].a || a.v[k].b != b.v[k].b) return false; return true; }

int main(int argc, char** argv) {
    if (argc < 3) { fprintf(stderr, "usage: dec5kernel in out [threads]\n"); return 2; }
    FILE* f = fopen(argv[1], "r");
    if (!f) { perror("open"); return 2; }
    int N; if (fscanf(f, "%d %d", &N, &W) != 2 || W > WMAX) { fprintf(stderr, "bad header\n"); return 2; }
    auto readrow = [&](Row& r) { for (int k = 0; k < W; k++) { long long a, b; if (fscanf(f, "%lld %lld", &a, &b) != 2) return false; r.v[k].a = a >= 0 ? (u64)a % P : P - ((u64)(-a) % P); r.v[k].b = b >= 0 ? (u64)b % P : P - ((u64)(-b) % P); if (r.v[k].a == P) r.v[k].a = 0; if (r.v[k].b == P) r.v[k].b = 0; } return true; };
    Row A; if (!readrow(A)) return 2;
    std::vector<Row> D(N);
    for (int i = 0; i < N; i++) if (!readrow(D[i])) { fprintf(stderr, "short input\n"); return 2; }
    fclose(f);
    int threads = argc > 3 ? atoi(argv[3]) : omp_get_max_threads();
    omp_set_num_threads(threads);
    // residues modulo A
    int qA = lead(A);
    std::vector<Row> Rv(N);
    for (int i = 0; i < N; i++) Rv[i] = residue(D[i], A, qA);
    FILE* out = fopen(argv[2], "w");
    long long total_cand = 0, total_rows = 0;
    double t0 = omp_get_wtime();
    int done = 0;
#pragma omp parallel for schedule(dynamic, 1) reduction(+:total_cand, total_rows)
    for (int s1 = 0; s1 < N; s1++) {
        if (rowzero(Rv[s1])) continue;
        std::vector<std::string> buf;
        int q1 = lead(Rv[s1]), q10 = lead(D[s1]);
        std::vector<Row> R2(N), R20(N);
        for (int s = s1 + 1; s < N; s++) { R2[s] = residue(Rv[s], Rv[s1], q1); R20[s] = residue(D[s], D[s1], q10); }
        std::vector<Row> R3(N), R30(N), r4(N), r40(N), c4, c40;
        std::vector<int> which, which0, groupstart;
        std::vector<u64> h4, h40;
        for (int s2 = s1 + 1; s2 < N; s2++) {
            if (rowzero(R2[s2]) || rowzero(R20[s2])) continue;
            int q2 = lead(R2[s2]), q20 = lead(R20[s2]);
            for (int s = s2 + 1; s < N; s++) { R3[s] = residue(R2[s], R2[s2], q2); R30[s] = residue(R20[s], R20[s2], q20); }
            for (int s3 = s2 + 1; s3 < N; s3++) {
                if (rowzero(R3[s3]) || rowzero(R30[s3])) continue;
                int q3 = lead(R3[s3]), q30 = lead(R30[s3]);
                which.clear();
                for (int s = s3 + 1; s < N; s++) {
                    r4[s] = residue(R3[s], R3[s3], q3);
                    if (!rowzero(r4[s])) which.push_back(s);
                }
                total_rows += (N - s3 - 1);
                if (which.size() < 2) continue;
                canon_rows(r4, which, c4, h4);
                // group by hash with exact canonical comparison
                size_t n = which.size();
                // sort indices by hash
                std::vector<int> ord(n); for (size_t t = 0; t < n; t++) ord[t] = (int)t;
                std::sort(ord.begin(), ord.end(), [&](int x, int y) { return h4[x] < h4[y]; });
                for (size_t t = 0; t < n;) {
                    size_t u = t + 1;
                    while (u < n && h4[ord[u]] == h4[ord[t]]) u++;
                    if (u - t >= 2) {
                        // exact grouping inside the hash class
                        for (size_t x = t; x < u; x++) for (size_t y = x + 1; y < u; y++) {
                            if (!roweq(c4[ord[x]], c4[ord[y]])) continue;
                            int s4 = which[ord[x]], s5 = which[ord[y]];
                            if (s4 > s5) { int tmp = s4; s4 = s5; s5 = tmp; }
                            // dependent-set filter: residues modulo span(s1, s2, s3)
                            Row a = residue(R30[s4], R30[s3], q30), b = residue(R30[s5], R30[s3], q30);
                            if (rowzero(a) || rowzero(b)) continue;
                            int qa = lead(a), qb = lead(b);
                            if (qa != qb) { total_cand++; buf.push_back(std::to_string(s1) + " " + std::to_string(s2) + " " + std::to_string(s3) + " " + std::to_string(s4) + " " + std::to_string(s5)); continue; }
                            // parallel iff a[k] * b[qa] == b[k] * a[qa] for all k
                            bool par = true;
                            for (int k = 0; k < W && par; k++) { G l = gmul(a.v[k], b.v[qa]), r = gmul(b.v[k], a.v[qa]); if (l.a != r.a || l.b != r.b) par = false; }
                            if (par) continue;
                            total_cand++;
                            buf.push_back(std::to_string(s1) + " " + std::to_string(s2) + " " + std::to_string(s3) + " " + std::to_string(s4) + " " + std::to_string(s5));
                        }
                    }
                    t = u;
                }
            }
        }
#pragma omp critical
        {
            for (auto& l : buf) { fputs(l.c_str(), out); fputc('\n', out); }
            fflush(out);
            done++;
            if (done % 20 == 0 || done == N) fprintf(stderr, "pivots done %d/%d, candidates %lld, rows %lld, %.0fs\n", done, N, total_cand, total_rows, omp_get_wtime() - t0);
        }
    }
    fclose(out);
    fprintf(stderr, "done: %lld candidates, %lld residue rows, %.0fs\n", total_cand, total_rows, omp_get_wtime() - t0);
    return 0;
}
