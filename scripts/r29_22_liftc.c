/* r29_22_liftc.c -- round 29 route 22: S0373(4) lifts of 4-term decompositions, in C.
   For each decomposition a = sum_j (Dc_j / D) u_j (u_j stabilizer states on n qubits) find
   all (v_1..v_4), v_j in {0} u { mu (-1)^{z.y} u_j(y ^ alpha) }, with sum_j Dc_j v_j = D b.
   Meet in the middle on linear hashes modulo two primes p = 1 mod 4 (i -> sqrt(-1) mod p),
   pairs (1,2) against pairs (3,4), processed in NB buckets of the left key to bound memory.
   A linear hash of an exact solution always matches, so nothing is missed; every hash match
   is printed as (alpha, z, mu) per term and re-verified exactly in Python
   (r29_22_chainc.py), so collisions cost nothing but time.
   Input (text): n ndec, then b (N ints 0/1), then per decomposition one line with
   Dc_1re Dc_1im .. Dc_4re Dc_4im Dre Dim and four lines of N codes (-1 zero, k = i^k).
   Output: "dec a1 z1 m1 a2 z2 m2 a3 z3 m3 a4 z4 m4" (m = -1 means v_j = 0).
   Usage: r29_22_liftc INPUT k K   (decompositions with index % K == k) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static const uint64_t PR[2] = {2013265921ull, 1004535809ull};
static uint64_t IM[2];
static int n, N, ndec;

static uint64_t pw(uint64_t b, uint64_t e, uint64_t p) { uint64_t r = 1; b %= p; while (e) { if (e & 1) r = r * b % p; b = b * b % p; e >>= 1; } return r; }
static uint64_t gmod(long re, long im, int q) {
    uint64_t p = PR[q];
    uint64_t a = (uint64_t)((re % (long)p + (long)p) % (long)p), b = (uint64_t)((im % (long)p + (long)p) % (long)p);
    return (a + b * IM[q]) % p;
}

typedef struct { int nval; int *alpha, *z; uint64_t *h[2]; } orbit_t;   /* nval = 4 * 2^n + 1 */

static int popc(int x) { return __builtin_popcount((unsigned)x); }

/* orbit of a stabilizer state given by codes c[0..N-1]; hashes with weights w[q][y] */
static void make_orbit(const int *c, uint64_t *w[2], orbit_t *o) {
    int npts = 0, x0 = -1;
    for (int y = 0; y < N; y++) if (c[y] >= 0) { if (x0 < 0) x0 = y; npts++; }
    /* basis of the direction space */
    int basis[32], d = 0, lead[32]; memset(lead, -1, sizeof(lead));
    for (int y = 0; y < N; y++) if (c[y] >= 0) {
        int v = y ^ x0;
        for (int b = n - 1; b >= 0 && v; b--) if ((v >> b) & 1) { if (lead[b] < 0) { lead[b] = d; basis[d++] = v; v = 0; } else v ^= basis[lead[b]]; }
    }
    if ((1 << d) != npts) { fprintf(stderr, "support not a flat\n"); exit(3); }
    char *cos = calloc(N, 1); int *reps = malloc(sizeof(int) * N), nr = 0;
    int *span = malloc(sizeof(int) * npts); span[0] = 0;
    for (int k = 0, sz = 1; k < d; k++, sz *= 2) for (int s = 0; s < sz; s++) span[sz + s] = span[s] ^ basis[k];
    for (int a = 0; a < N; a++) if (!cos[a]) { reps[nr++] = a; for (int s = 0; s < npts; s++) cos[a ^ span[s]] = 1; }
    /* z representatives: one z per pattern (z.basis_k)_k */
    int *zr = malloc(sizeof(int) * npts), *seen = malloc(sizeof(int) * npts), nz = 0;
    for (int s = 0; s < npts; s++) seen[s] = 0;
    for (int z = 0; z < N && nz < npts; z++) {
        int pat = 0; for (int k = 0; k < d; k++) pat |= (popc(z & basis[k]) & 1) << k;
        if (!seen[pat]) { seen[pat] = 1; zr[nz++] = z; }
    }
    int cnt = nr * nz;
    if (cnt != N) { fprintf(stderr, "orbit size %d != %d\n", cnt, N); exit(4); }
    o->nval = 4 * cnt + 1;
    o->alpha = malloc(sizeof(int) * o->nval); o->z = malloc(sizeof(int) * o->nval);
    for (int q = 0; q < 2; q++) o->h[q] = malloc(sizeof(uint64_t) * o->nval);
    o->alpha[0] = o->z[0] = -1; o->h[0][0] = o->h[1][0] = 0;
    int *pts = malloc(sizeof(int) * npts); for (int s = 0; s < npts; s++) pts[s] = x0 ^ span[s];
    int k = 1;
    for (int ia = 0; ia < nr; ia++) for (int iz = 0; iz < nz; iz++) {
        int a = reps[ia], z = zr[iz];
        uint64_t acc[2][4] = {{0}};   /* sum of weights by the Z4 exponent of v(y) */
        for (int s = 0; s < npts; s++) {
            int x = pts[s], y = x ^ a;                 /* v(y) = (-1)^{z.y} u(x), x = y ^ a */
            int e = (c[x] + 2 * (popc(z & y) & 1)) & 3;
            for (int q = 0; q < 2; q++) acc[q][e] += w[q][y];
        }
        for (int q = 0; q < 2; q++) {
            uint64_t p = PR[q], i1 = IM[q], i2 = p - 1, i3 = p - IM[q];
            uint64_t base = (acc[q][0] % p + (acc[q][1] % p) * i1 % p + (acc[q][2] % p) * i2 % p + (acc[q][3] % p) * i3 % p) % p;
            uint64_t cur = base;
            for (int m = 0; m < 4; m++) { o->h[q][k + m] = cur; cur = cur * IM[q] % p; }
        }
        for (int m = 0; m < 4; m++) { o->alpha[k + m] = a; o->z[k + m] = z; }
        k += 4;
    }
    free(cos); free(reps); free(span); free(zr); free(seen); free(pts);
}

static void free_orbit(orbit_t *o);
static void solve(int di, orbit_t *o, const uint64_t g[4][2], const uint64_t hb[2]);
static void solve2(int di, orbit_t *o, const uint64_t g[4][2], const uint64_t hb[2]);
static void solve_multi(int di, orbit_t *o, const uint64_t g[4][2], int nb, uint64_t (*hb)[2]);
static void emit4(int di, orbit_t *o, uint32_t l, uint32_t r);

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage\n"); return 1; }
    for (int q = 0; q < 2; q++) {
        for (uint64_t g = 2; g < 100; g++) { uint64_t r = pw(g, (PR[q] - 1) / 4, PR[q]); if (r * r % PR[q] == PR[q] - 1) { IM[q] = r; break; } }
    }
    int kk = atoi(argv[2]), KK = atoi(argv[3]);
    FILE *f = fopen(argv[1], "r");
    if (!f || fscanf(f, "%d %d", &n, &ndec) != 2) { fprintf(stderr, "bad input\n"); return 2; }
    N = 1 << n;
    int multi = (argc > 4 && strcmp(argv[4], "multi") == 0), nb = 1;
    if (multi && fscanf(f, "%d", &nb) != 1) return 3;
    int *b = malloc(sizeof(int) * N * nb);
    for (int y = 0; y < N * nb; y++) if (fscanf(f, "%d", &b[y]) != 1) return 3;
    uint64_t *w[2]; uint64_t sm = 777;
    for (int q = 0; q < 2; q++) {
        w[q] = malloc(sizeof(uint64_t) * N);
        for (int y = 0; y < N; y++) { sm += 0x9E3779B97F4A7C15ull; uint64_t z = sm; z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ull; z = (z ^ (z >> 27)) * 0x94D049BB133111EBull; z ^= z >> 31; w[q][y] = 1 + z % (PR[q] - 1); }
    }
    uint64_t hb0[2] = {0, 0};
    for (int q = 0; q < 2; q++) for (int y = 0; y < N; y++) if (b[y]) hb0[q] = (hb0[q] + w[q][y] * (uint64_t)b[y]) % PR[q];
    uint64_t (*hbm)[2] = malloc(sizeof(*hbm) * nb), (*hbl)[2] = malloc(sizeof(*hbl) * nb);
    for (int bi = 0; bi < nb; bi++) for (int q = 0; q < 2; q++) {
        hbm[bi][q] = 0;
        for (int y = 0; y < N; y++) if (b[bi * N + y]) hbm[bi][q] = (hbm[bi][q] + w[q][y] * (uint64_t)b[bi * N + y]) % PR[q];
    }
    int *codes = malloc(sizeof(int) * 4 * N);
    for (int di = 0; di < ndec; di++) {
        long co[10];
        for (int j = 0; j < 10; j++) if (fscanf(f, "%ld", &co[j]) != 1) return 4;
        for (int j = 0; j < 4 * N; j++) if (fscanf(f, "%d", &codes[j]) != 1) return 5;
        if (di % KK != kk) continue;
        orbit_t o[4]; uint64_t g[4][2], hb[2];
        for (int j = 0; j < 4; j++) {
            make_orbit(codes + j * N, w, &o[j]);
            for (int q = 0; q < 2; q++) g[j][q] = gmod(co[2 * j], co[2 * j + 1], q);
        }
        for (int q = 0; q < 2; q++) hb[q] = gmod(co[8], co[9], q) * hb0[q] % PR[q];
        if (multi) {
            for (int bi = 0; bi < nb; bi++) for (int q = 0; q < 2; q++) hbl[bi][q] = gmod(co[8], co[9], q) * hbm[bi][q] % PR[q];
            solve_multi(di, o, g, nb, hbl);
        } else if (getenv("R22_HASHJOIN")) solve(di, o, g, hb); else solve2(di, o, g, hb);
        for (int j = 0; j < 4; j++) free_orbit(&o[j]);
        fflush(stdout);
        if (di % 50 == kk) fprintf(stderr, "dec %d of %d done\n", di, ndec);
    }
    fprintf(stderr, "DONE\n");
    return 0;
}

static void free_orbit(orbit_t *o) { free(o->alpha); free(o->z); free(o->h[0]); free(o->h[1]); }

static uint64_t *tkey; static uint32_t *tidx; static uint64_t tmask;

/* many targets b at once (small n): left table built once, right side scanned per target;
   output lines are prefixed by the target index */
static void solve_multi(int di, orbit_t *o, const uint64_t g[4][2], int nb, uint64_t (*hb)[2]) {
    uint64_t L = (uint64_t)o[0].nval, npair = L * (uint64_t)o[1].nval;
    uint64_t tsz = 1; while (tsz < 2 * npair + 2) tsz *= 2;
    tkey = realloc(tkey, sizeof(uint64_t) * tsz); tidx = realloc(tidx, sizeof(uint32_t) * tsz); tmask = tsz - 1;
    memset(tidx, 0xff, sizeof(uint32_t) * tsz);
    for (uint64_t k1 = 0; k1 < L; k1++) for (uint64_t k2 = 0; k2 < (uint64_t)o[1].nval; k2++) {
        uint64_t s0 = (g[0][0] * o[0].h[0][k1] % PR[0] + g[1][0] * o[1].h[0][k2]) % PR[0];
        uint64_t s1 = (g[0][1] * o[0].h[1][k1] % PR[1] + g[1][1] * o[1].h[1][k2]) % PR[1];
        uint64_t key = (s0 << 32) | s1, sl = (key * 0x9E3779B97F4A7C15ull >> 20) & tmask;
        while (tidx[sl] != 0xffffffffu) sl = (sl + 1) & tmask;
        tkey[sl] = key; tidx[sl] = (uint32_t)(k1 * o[1].nval + k2);
    }
    for (int bi = 0; bi < nb; bi++)
        for (uint64_t k3 = 0; k3 < (uint64_t)o[2].nval; k3++) {
            uint64_t b0 = (hb[bi][0] + PR[0] - g[2][0] * o[2].h[0][k3] % PR[0]) % PR[0];
            uint64_t b1 = (hb[bi][1] + PR[1] - g[2][1] * o[2].h[1][k3] % PR[1]) % PR[1];
            for (uint64_t k4 = 0; k4 < (uint64_t)o[3].nval; k4++) {
                uint64_t s0 = (b0 + PR[0] - g[3][0] * o[3].h[0][k4] % PR[0]) % PR[0];
                uint64_t s1 = (b1 + PR[1] - g[3][1] * o[3].h[1][k4] % PR[1]) % PR[1];
                uint64_t key = (s0 << 32) | s1, sl = (key * 0x9E3779B97F4A7C15ull >> 20) & tmask;
                for (; tidx[sl] != 0xffffffffu; sl = (sl + 1) & tmask) {
                    if (tkey[sl] != key) continue;
                    printf("%d ", bi);
                    emit4(di, o, tidx[sl], (uint32_t)(k3 * o[3].nval + k4));
                }
            }
        }
}

static void solve(int di, orbit_t *o, const uint64_t g[4][2], const uint64_t hb[2]) {
    uint64_t L = (uint64_t)o[0].nval, L2 = (uint64_t)o[2].nval;
    uint64_t npair = L * (uint64_t)o[1].nval;
    int NB = 1; while (npair / NB > (1ull << 23)) NB *= 2;
    uint64_t tsz = 1; while (tsz < 2 * (npair / NB + 1)) tsz *= 2;
    tkey = realloc(tkey, sizeof(uint64_t) * tsz); tidx = realloc(tidx, sizeof(uint32_t) * tsz); tmask = tsz - 1;
    for (int bk = 0; bk < NB; bk++) {
        memset(tidx, 0xff, sizeof(uint32_t) * tsz);
        for (uint64_t k1 = 0; k1 < L; k1++) {
            uint64_t a0 = g[0][0] * o[0].h[0][k1] % PR[0], a1 = g[0][1] * o[0].h[1][k1] % PR[1];
            for (uint64_t k2 = 0; k2 < (uint64_t)o[1].nval; k2++) {
                uint64_t s0 = (a0 + g[1][0] * o[1].h[0][k2]) % PR[0], s1 = (a1 + g[1][1] * o[1].h[1][k2]) % PR[1];
                if ((int)((s0 ^ s1) & (NB - 1)) != bk) continue;
                uint64_t key = (s0 << 32) | s1, sl = (key * 0x9E3779B97F4A7C15ull >> 20) & tmask;
                while (tidx[sl] != 0xffffffffu) sl = (sl + 1) & tmask;
                tkey[sl] = key; tidx[sl] = (uint32_t)(k1 * o[1].nval + k2);
            }
        }
        for (uint64_t k3 = 0; k3 < L2; k3++) {
            uint64_t b0 = (hb[0] + PR[0] - g[2][0] * o[2].h[0][k3] % PR[0]) % PR[0];
            uint64_t b1 = (hb[1] + PR[1] - g[2][1] * o[2].h[1][k3] % PR[1]) % PR[1];
            for (uint64_t k4 = 0; k4 < (uint64_t)o[3].nval; k4++) {
                uint64_t s0 = (b0 + PR[0] - g[3][0] * o[3].h[0][k4] % PR[0]) % PR[0];
                uint64_t s1 = (b1 + PR[1] - g[3][1] * o[3].h[1][k4] % PR[1]) % PR[1];
                if ((int)((s0 ^ s1) & (NB - 1)) != bk) continue;
                uint64_t key = (s0 << 32) | s1, sl = (key * 0x9E3779B97F4A7C15ull >> 20) & tmask;
                for (; tidx[sl] != 0xffffffffu; sl = (sl + 1) & tmask) {
                    if (tkey[sl] != key) continue;
                    uint32_t k1 = tidx[sl] / o[1].nval, k2 = tidx[sl] % o[1].nval;
                    uint32_t ks[4] = {k1, k2, (uint32_t)k3, (uint32_t)k4};
                    printf("%d", di);
                    for (int j = 0; j < 4; j++) {
                        uint32_t kk = ks[j];
                        if (kk == 0) printf(" -1 -1 -1"); else printf(" %d %d %d", o[j].alpha[kk], o[j].z[kk], (int)((kk - 1) % 4));
                    }
                    printf("\n");
                }
            }
        }
    }
}

/* ---- sort-merge version (no random access): LSD radix sort, 16-bit digits, 4 passes ---- */
static uint64_t *LK, *RK, *TK; static uint32_t *LI, *RI, *TI; static size_t cap = 0;
static size_t cnt16[65536];
static void rsort(uint64_t *k, uint32_t *v, size_t m) {
    uint64_t *a = k, *ta = TK; uint32_t *b = v, *tb = TI;
    for (int pass = 0; pass < 4; pass++) {
        int sh = 16 * pass; memset(cnt16, 0, sizeof(cnt16));
        for (size_t i = 0; i < m; i++) cnt16[(a[i] >> sh) & 0xffff]++;
        size_t s = 0; for (int d = 0; d < 65536; d++) { size_t c = cnt16[d]; cnt16[d] = s; s += c; }
        for (size_t i = 0; i < m; i++) { size_t p = cnt16[(a[i] >> sh) & 0xffff]++; ta[p] = a[i]; tb[p] = b[i]; }
        uint64_t *x = a; a = ta; ta = x; uint32_t *y = b; b = tb; tb = y;
    }   /* even number of passes: sorted data are back in k, v */
}

static void emit4(int di, orbit_t *o, uint32_t l, uint32_t r) {
    uint32_t ks[4] = {l / o[1].nval, l % o[1].nval, r / o[3].nval, r % o[3].nval};
    printf("%d", di);
    for (int j = 0; j < 4; j++) {
        uint32_t kk = ks[j];
        if (kk == 0) printf(" -1 -1 -1"); else printf(" %d %d %d", o[j].alpha[kk], o[j].z[kk], (int)((kk - 1) % 4));
    }
    printf("\n");
}

static void solve2(int di, orbit_t *o, const uint64_t g[4][2], const uint64_t hb[2]) {
    size_t nl = (size_t)o[0].nval * o[1].nval, nr = (size_t)o[2].nval * o[3].nval;
    size_t need = nl > nr ? nl : nr;
    if (need > cap) {
        cap = need;
        LK = realloc(LK, 8 * cap); RK = realloc(RK, 8 * cap); TK = realloc(TK, 8 * cap);
        LI = realloc(LI, 4 * cap); RI = realloc(RI, 4 * cap); TI = realloc(TI, 4 * cap);
        if (!LK || !RK || !TK || !LI || !RI || !TI) { fprintf(stderr, "out of memory\n"); exit(9); }
    }
    size_t m = 0;
    for (uint32_t k1 = 0; k1 < (uint32_t)o[0].nval; k1++) {
        uint64_t a0 = g[0][0] * o[0].h[0][k1] % PR[0], a1 = g[0][1] * o[0].h[1][k1] % PR[1];
        for (uint32_t k2 = 0; k2 < (uint32_t)o[1].nval; k2++, m++) {
            uint64_t s0 = (a0 + g[1][0] * o[1].h[0][k2]) % PR[0], s1 = (a1 + g[1][1] * o[1].h[1][k2]) % PR[1];
            LK[m] = (s0 << 31) | s1; LI[m] = k1 * o[1].nval + k2;
        }
    }
    m = 0;
    for (uint32_t k3 = 0; k3 < (uint32_t)o[2].nval; k3++) {
        uint64_t b0 = (hb[0] + PR[0] - g[2][0] * o[2].h[0][k3] % PR[0]) % PR[0];
        uint64_t b1 = (hb[1] + PR[1] - g[2][1] * o[2].h[1][k3] % PR[1]) % PR[1];
        for (uint32_t k4 = 0; k4 < (uint32_t)o[3].nval; k4++, m++) {
            uint64_t s0 = (b0 + PR[0] - g[3][0] * o[3].h[0][k4] % PR[0]) % PR[0];
            uint64_t s1 = (b1 + PR[1] - g[3][1] * o[3].h[1][k4] % PR[1]) % PR[1];
            RK[m] = (s0 << 31) | s1; RI[m] = k3 * o[3].nval + k4;
        }
    }
    rsort(LK, LI, nl); rsort(RK, RI, nr);
    size_t i = 0, j = 0;
    while (i < nl && j < nr) {
        if (LK[i] < RK[j]) i++;
        else if (LK[i] > RK[j]) j++;
        else {
            size_t i2 = i, j2 = j;
            while (i2 < nl && LK[i2] == LK[i]) i2++;
            while (j2 < nr && RK[j2] == RK[j]) j2++;
            for (size_t x = i; x < i2; x++) for (size_t y = j; y < j2; y++) emit4(di, o, LI[x], RI[y]);
            i = i2; j = j2;
        }
    }
}
