/* r29_49_u4.c -- referee route 49: independent enumeration of the 4-dim stabilizer spans
   U containing a = u' x u' (4 qubits) in which a has a decomposition by 4 independent rays
   with nonzero coefficients, and of the 3-dim spans W containing a with a 3-term one.
   Arithmetic mod p = 65537, i -> 256; every decision is a rank statement about <= 5 rays
   and a, exact by the Hadamard bound (5^5 < p).  For s1 = orbit rep, every s2 (one per
   W = span(a,s1,s2)), every ray r: v(r) = r mod W (canonical projection, pivots zeroed),
   kappa(r) = a-coefficient of r mod span(s1,s2).  Rays with v != 0 are grouped by the
   normalised v; a class containing q, q' with kappa/nu different (q' not in span(s1,s2,q))
   gives U = W + q, printed as Sigma(U) = (rays with v = 0) u class.  No hashing shortcut
   on the vectors: classes are keyed by full normalised vectors (hash + memcmp).
   Usage: r29_49_u4 INPUT k K  (reps with index % K == k); output "U m ids" / "W m ids". */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define P 65537u
#define NC 16
#define TB (1 << 17)
typedef uint32_t vec[NC];
static uint32_t inv[P];
static int nrays, nreps, *reps;
static vec *R, A0;
static inline uint32_t mm(uint32_t x, uint32_t y) { return (uint32_t)(((uint64_t)x * y) % P); }
static inline uint32_t sb(uint32_t x, uint32_t y) { return x >= y ? x - y : x + P - y; }
static int fnz(const uint32_t *v) { for (int c = 0; c < NC; c++) if (v[c]) return c; return -1; }
static void nrm(uint32_t *v, int c) { uint32_t q = inv[v[c]]; for (int k = 0; k < NC; k++) v[k] = mm(v[k], q); }
static void red(uint32_t *v, const uint32_t *w, int c) {   /* w normalised at c */
    uint32_t f = v[c]; if (!f) return;
    for (int k = 0; k < NC; k++) if (w[k]) v[k] = sb(v[k], mm(f, w[k]));
}
static uint64_t hv(const uint32_t *v) {
    uint64_t h = 1469598103934665603ull;
    for (int k = 0; k < NC; k++) { h ^= v[k]; h *= 1099511628211ull; h ^= h >> 29; }
    return h ? h : 1;
}
static void readin(const char *fn) {
    FILE *f = fopen(fn, "r"); if (!f) exit(1);
    if (fscanf(f, "%d %d", &nrays, &nreps) != 2) exit(2);
    R = malloc(sizeof(vec) * nrays);
    const uint32_t ip[4] = {1u, 256u, P - 1u, P - 256u};
    for (int r = 0; r < nrays; r++) for (int c = 0; c < NC; c++) {
        int k; if (fscanf(f, "%d", &k) != 1) exit(3); R[r][c] = k < 0 ? 0u : ip[k]; }
    for (int c = 0; c < NC; c++) { int k; if (fscanf(f, "%d", &k) != 1) exit(4); A0[c] = (uint32_t)k; }
    reps = malloc(sizeof(int) * nreps);
    for (int i = 0; i < nreps; i++) if (fscanf(f, "%d", &reps[i]) != 1) exit(5);
    fclose(f);
}
static int cmpi(const void *x, const void *y) { return *(const int *)x - *(const int *)y; }
static void emit(char t, int *s, int m) {
    qsort(s, m, sizeof(int), cmpi); printf("%c %d", t, m);
    for (int i = 0; i < m; i++) printf(" %d", s[i]); printf("\n");
}
/* rank mod p of rays s[0..m-1] */
static int rk(const int *s, int m) {
    vec B[NC]; int pc[NC], r = 0;
    for (int i = 0; i < m && r < NC; i++) {
        vec v; memcpy(v, R[s[i]], sizeof(vec));
        for (int j = 0; j < r; j++) red(v, B[j], pc[j]);
        int c = fnz(v); if (c < 0) continue;
        nrm(v, c); memcpy(B[r], v, sizeof(vec)); pc[r++] = c;
    }
    return r;
}
static vec *Rp, *KV;
static uint64_t th[TB], sh[TB]; static uint32_t ts[TB], ss[TB], trho[TB];
static int thd[TB], tcn[TB], tds[TB], srep[TB];
static int *nxt, *zl, *used, *set;
static uint32_t *rho;
int main(int argc, char **argv) {
    if (argc < 4) return 1;
    readin(argv[1]);
    int kk = atoi(argv[2]), KK = atoi(argv[3]);
    inv[1] = 1;
    for (uint32_t i = 2; i < P; i++) inv[i] = (uint32_t)((uint64_t)(P - P / i) * inv[P % i] % P);
    Rp = malloc(sizeof(vec) * nrays); KV = malloc(sizeof(vec) * nrays);
    vec *R1 = malloc(sizeof(vec) * nrays);
    nxt = malloc(sizeof(int) * nrays); zl = malloc(sizeof(int) * nrays);
    used = malloc(sizeof(int) * nrays); set = malloc(sizeof(int) * nrays);
    rho = malloc(sizeof(uint32_t) * nrays);
    uint32_t stamp = 0, sstamp = 0; long nU = 0, nW = 0, nWsp = 0, ndup = 0;
    for (int ri = kk; ri < nreps; ri += KK) {
        int s1 = reps[ri];
        vec S1, ap, apn; memcpy(S1, R[s1], sizeof(vec)); int c1 = fnz(S1); nrm(S1, c1);
        for (int r = 0; r < nrays; r++) { memcpy(Rp[r], R[r], sizeof(vec)); red(Rp[r], S1, c1); }
        memcpy(ap, A0, sizeof(vec)); red(ap, S1, c1); int ca1 = fnz(ap);
        if (ca1 < 0) { fprintf(stderr, "a ~ s1 ?!\n"); exit(6); }
        memcpy(apn, ap, sizeof(vec)); nrm(apn, ca1);
        for (int r = 0; r < nrays; r++) { memcpy(R1[r], Rp[r], sizeof(vec)); red(R1[r], apn, ca1); }
        sstamp++; long nWr = 0, nUr = 0;
        for (int s2 = 0; s2 < nrays; s2++) {
            int c3 = fnz(R1[s2]); if (c3 < 0) continue;          /* s2 in span(a, s1) */
            vec C; memcpy(C, R1[s2], sizeof(vec)); nrm(C, c3);
            uint64_t h = hv(C); int sl = (int)(h & (TB - 1)), dup = 0;
            while (ss[sl] == sstamp) {                                 /* same W already done */
                if (sh[sl] == h) { vec E; memcpy(E, R1[srep[sl]], sizeof(vec)); nrm(E, fnz(E));
                    if (!memcmp(E, C, sizeof(vec))) { dup = 1; break; } }
                sl = (sl + 1) & (TB - 1);
            }
            if (dup) { ndup++; continue; }
            ss[sl] = sstamp; sh[sl] = h; srep[sl] = s2; nWsp++; nWr++;
            vec S2, AH; memcpy(S2, Rp[s2], sizeof(vec)); int c2 = fnz(S2); nrm(S2, c2);
            memcpy(AH, ap, sizeof(vec)); red(AH, S2, c2); int ca = fnz(AH); nrm(AH, ca);
            stamp++; int nz = 0, nu = 0, wf = 0;
            for (int r = 0; r < nrays; r++) {
                uint32_t *v = KV[r]; memcpy(v, Rp[r], sizeof(vec)); red(v, S2, c2);
                uint32_t kap = v[ca]; red(v, AH, ca);
                int c = fnz(v);
                if (c < 0) { zl[nz++] = r; if (kap) wf = 1; continue; }
                uint32_t q = inv[v[c]];
                for (int k = 0; k < NC; k++) v[k] = mm(v[k], q);
                rho[r] = mm(kap, q);
                uint64_t hh = hv(v); int t = (int)(hh & (TB - 1));
                while (ts[t] == stamp && !(th[t] == hh && !memcmp(KV[thd[t]], v, sizeof(vec)))) t = (t + 1) & (TB - 1);
                if (ts[t] != stamp) { ts[t] = stamp; th[t] = hh; thd[t] = r; tcn[t] = 1; trho[t] = rho[r]; tds[t] = 0; nxt[r] = -1; used[nu++] = t; }
                else { nxt[r] = thd[t]; thd[t] = r; tcn[t]++; if (rho[r] != trho[t]) tds[t] = 1; }
            }
            for (int u = 0; u < nu; u++) {
                int t = used[u]; if (tcn[t] < 2 || !tds[t]) continue;
                int m = 0; for (int q = 0; q < nz; q++) set[m++] = zl[q];
                for (int r = thd[t]; r >= 0; r = nxt[r]) set[m++] = r;
                if (rk(set, m) != 4) { fprintf(stderr, "rank anomaly U\n"); exit(9); }
                emit('U', set, m); nU++; nUr++;
            }
            if (wf) { memcpy(set, zl, sizeof(int) * nz);
                if (rk(set, nz) != 3) { fprintf(stderr, "rank anomaly W\n"); exit(9); }
                emit('W', set, nz); nW++; }
        }
        fprintf(stderr, "rep %d ray %d Wspans %ld U %ld\n", ri, s1, nWr, nUr); fflush(stdout); fflush(stderr);
    }
    fprintf(stderr, "DONE U %ld W %ld Wspans %ld dupskip %ld\n", nU, nW, nWsp, ndup);
    return 0;
}
