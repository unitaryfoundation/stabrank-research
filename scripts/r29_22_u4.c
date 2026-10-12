/* r29_22_u4.c -- round 29 route 22, case A3 of the base: candidate 4-dim stabilizer spans
   U containing a = u' (x) u' on 4 qubits, U = span(a, s1, s2, q), s1 over the orbit
   representatives of r29_22_prep.py, s2 over all rays.  Arithmetic modulo p = 65537
   (i -> 256).  For fixed (s1, s2) every ray is reduced modulo span(a, s1, s2) and grouped by
   its projective image; a class of >= 2 rays together with the rays of image 0 is a
   candidate Sigma(U) (mod-p classes are unions of exact classes, so no exact span is
   missed unless a, s1, s2 become dependent mod p, which is counted and reported).
   Candidates of rank 4 mod p are deduplicated and printed as sorted ray-index lists;
   exactness is restored in Python (r29_22_base.py).
   Usage: r29_22_u4 INPUT k K   (handles reps with index % K == k; output to stdout) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#define P 65537u
#define NC 16
static uint32_t inv[P];
static int nrays, nreps, nperms;
static uint32_t (*R)[NC];     /* rays mod p */
static uint32_t A0[NC];       /* target a */
static int *reps;

static uint32_t mulm(uint32_t x, uint32_t y) { return (uint32_t)(((uint64_t)x * y) % P); }
static uint32_t subm(uint32_t x, uint32_t y) { return x >= y ? x - y : x + P - y; }

static void read_input(const char *fn) {
    FILE *f = fopen(fn, "r");
    if (!f) { perror("input"); exit(1); }
    if (fscanf(f, "%d %d %d", &nrays, &nreps, &nperms) != 3) exit(2);
    R = malloc(sizeof(*R) * nrays);
    const uint32_t ip[4] = {1u, 256u, P - 1u, P - 256u};
    for (int r = 0; r < nrays; r++)
        for (int c = 0; c < NC; c++) {
            int k; if (fscanf(f, "%d", &k) != 1) exit(3);
            R[r][c] = (k < 0) ? 0u : ip[k];
        }
    for (int c = 0; c < NC; c++) { int k; if (fscanf(f, "%d", &k) != 1) exit(4); A0[c] = (uint32_t)k; }
    reps = malloc(sizeof(int) * nreps);
    for (int i = 0; i < nreps; i++) if (fscanf(f, "%d", &reps[i]) != 1) exit(5);
    fclose(f);
}

static int first_nz(const uint32_t *v) { for (int c = 0; c < NC; c++) if (v[c]) return c; return -1; }

/* rank mod p of a list of rays (indices) */
static int rank_of(const int *idx, int m) {
    uint32_t B[NC][NC]; int pc[NC]; int rk = 0;
    for (int i = 0; i < m && rk < NC; i++) {
        uint32_t v[NC]; memcpy(v, R[idx[i]], sizeof(v));
        for (int j = 0; j < rk; j++) if (v[pc[j]]) {
            uint32_t f = v[pc[j]];
            for (int k = 0; k < NC; k++) v[k] = subm(v[k], mulm(f, B[j][k]));
        }
        int c = first_nz(v);
        if (c < 0) continue;
        uint32_t iv = inv[v[c]];
        for (int k = 0; k < NC; k++) B[rk][k] = mulm(v[k], iv);
        pc[rk++] = c;
    }
    return rk;
}

/* reduce v (in place) by the normalised pivot row w at column c: v -= v[c] * w */
static void red(uint32_t *v, const uint32_t *w, int c) {
    uint32_t f = v[c];
    if (!f) return;
    for (int k = 0; k < NC; k++) if (w[k]) v[k] = subm(v[k], mulm(f, w[k]));
}

static uint64_t W64[NC];
static uint64_t vhash(const uint32_t *v) {   /* v normalised projectively */
    uint64_t h = 0x9E3779B97F4A7C15ull;
    for (int k = 0; k < NC; k++) h += W64[k] * (uint64_t)(v[k] + 1u);
    h ^= h >> 31; h *= 0xBF58476D1CE4E5B9ull; h ^= h >> 29;
    return h;
}

/* global dedupe of candidate sets */
#define GBITS 25
static uint64_t *gset; static long gcount = 0;
static int gadd(uint64_t key) {
    if (key == 0) key = 1;
    uint64_t m = (1ull << GBITS) - 1, i = key & m;
    while (gset[i]) { if (gset[i] == key) return 0; i = (i + 1) & m; }
    gset[i] = key; gcount++;
    if (gcount > (long)(0.7 * (double)(1ull << GBITS))) { fprintf(stderr, "gset full\n"); exit(7); }
    return 1;
}

static int cmpint(const void *x, const void *y) { return (*(const int *)x) - (*(const int *)y); }

static void normz(uint32_t *v, int c) { uint32_t iv = inv[v[c]]; for (int k = 0; k < NC; k++) v[k] = mulm(v[k], iv); }

#define TBITS 17
#define TB (1 << TBITS)
static uint64_t th[TB]; static int thead[TB], tcnt[TB]; static uint32_t tstamp[TB];
static uint64_t s2h[TB]; static int s2seen[TB], s2rep[TB]; static long nskip = 0, nzdeg = 0;
static uint32_t trho[TB]; static int tdist[TB];
#define MAXM 40000
static uint32_t MV[MAXM][NC], mrho[MAXM]; static int mem[MAXM], massig[MAXM];
static uint32_t LW[3][NC]; static long nhz = 0;
static uint32_t (*HR)[3];
static uint32_t lin(int j, const uint32_t *v) {
    uint64_t s = 0;
    for (int k = 0; k < NC; k++) s += (uint64_t)LW[j][k] * v[k];
    return (uint32_t)(s % P);
}

static void emit(int s1, int s2, int *set, int m, long *nout) {
    qsort(set, m, sizeof(int), cmpint);   /* no global dedupe: every candidate is printed */
    (*nout)++;
    printf("%d %d %d", s1, s2, m);
    for (int i = 0; i < m; i++) printf(" %d", set[i]);
    printf("\n");
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage\n"); return 1; }
    read_input(argv[1]);
    int kk = atoi(argv[2]), KK = atoi(argv[3]);
    inv[1] = 1;
    for (uint32_t i = 2; i < P; i++) inv[i] = (uint32_t)((uint64_t)(P - P / i) * inv[P % i] % P);
    uint64_t sm = 12345;
    for (int k = 0; k < NC; k++) { sm += 0x9E3779B97F4A7C15ull; uint64_t z = sm; z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ull; z = (z ^ (z >> 27)) * 0x94D049BB133111EBull; W64[k] = z ^ (z >> 31); }
    gset = calloc((size_t)1 << GBITS, sizeof(uint64_t));
    uint32_t (*R1)[NC] = malloc(sizeof(*R1) * nrays);
    uint32_t (*Rp)[NC] = malloc(sizeof(*Rp) * nrays);
    HR = malloc(sizeof(*HR) * nrays);
    for (int j = 0; j < 3; j++) for (int k = 0; k < NC; k++) {
        sm += 0x9E3779B97F4A7C15ull; uint64_t z = sm; z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ull;
        z = (z ^ (z >> 27)) * 0x94D049BB133111EBull; z ^= z >> 31; LW[j][k] = 1u + (uint32_t)(z % (P - 1));
    }
    int *nxt = malloc(sizeof(int) * nrays), *zl = malloc(sizeof(int) * nrays);
    int *used = malloc(sizeof(int) * nrays), *set = malloc(sizeof(int) * nrays);
    long ndeg = 0, nclass = 0, ncand = 0, nout = 0; uint32_t stamp = 0;
    for (int ri = kk; ri < nreps; ri += KK) {
        int s1 = reps[ri];
        /* Rp = rays mod span(s1); ap = a mod span(s1); R1 = rays mod span(a, s1) (s2 dedupe only) */
        uint32_t S1[NC], ap[NC], apn[NC];
        memcpy(S1, R[s1], sizeof(S1)); int c1 = first_nz(S1); normz(S1, c1);
        for (int r = 0; r < nrays; r++) {
            memcpy(Rp[r], R[r], sizeof(Rp[r])); red(Rp[r], S1, c1);
            for (int j = 0; j < 3; j++) HR[r][j] = lin(j, Rp[r]);
        }
        memcpy(ap, A0, sizeof(ap)); red(ap, S1, c1);
        int ca1 = first_nz(ap);
        if (ca1 < 0) continue;
        memcpy(apn, ap, sizeof(apn)); normz(apn, ca1);
        for (int r = 0; r < nrays; r++) { memcpy(R1[r], Rp[r], sizeof(R1[r])); red(R1[r], apn, ca1); }
        for (int s2 = 0; s2 < nrays; s2++) {
            int c3 = first_nz(R1[s2]);
            if (c3 < 0) { if (s2 != s1) ndeg++; continue; }
            uint32_t C[NC]; memcpy(C, R1[s2], sizeof(C)); normz(C, c3);
            {   /* skip s2 whose image mod span(a, s1) was already used for this s1 */
                uint64_t h2 = vhash(C) ^ 0x5bd1e995ull; int sl = (int)(h2 & (TB - 1)), dup = 0;
                while (s2seen[sl] == s1 + 1) {
                    if (s2h[sl] == h2) {     /* exact (mod p) comparison of the normalised images */
                        uint32_t E[NC]; memcpy(E, R1[s2rep[sl]], sizeof(E)); normz(E, first_nz(E));
                        if (memcmp(E, C, sizeof(E)) == 0) { dup = 1; break; }
                    }
                    sl = (sl + 1) & (TB - 1);
                }
                if (dup) { nskip++; continue; }
                s2seen[sl] = s1 + 1; s2h[sl] = h2; s2rep[sl] = s2;
            }
            /* basis s1, s2hat (= s2 mod s1, pivot c2), ahat (= a mod s1, s2; pivot ca) */
            uint32_t S2[NC], AH[NC]; memcpy(S2, Rp[s2], sizeof(S2)); int c2 = first_nz(S2);
            if (c2 < 0) { ndeg++; continue; }
            normz(S2, c2);
            memcpy(AH, ap, sizeof(AH)); red(AH, S2, c2); int ca = first_nz(AH);
            if (ca < 0) { ndeg++; continue; }
            normz(AH, ca);
            stamp++; int nz = 0, nused = 0, wcase = 0;
            uint32_t HS[3], HA[3];
            for (int j = 0; j < 3; j++) { HS[j] = lin(j, S2); HA[j] = lin(j, AH); }
            const uint32_t s2a = S2[ca];
            for (int r = 0; r < nrays; r++) {
                /* v = Rp[r] - f1 S2 - kap AH, never formed: its 3 linear hashes suffice */
                uint32_t f1 = Rp[r][c2];
                uint32_t kap = subm(Rp[r][ca], mulm(f1, s2a));     /* a-coefficient */
                uint32_t hh[3];
                for (int j = 0; j < 3; j++) hh[j] = subm(subm(HR[r][j], mulm(f1, HS[j])), mulm(kap, HA[j]));
                int t = (hh[0] ? 0 : hh[1] ? 1 : hh[2] ? 2 : -1);
                uint64_t h; uint32_t rho;
                if (t < 0) {    /* all three hashes vanish: form v and test v = 0 mod p exactly */
                    uint32_t v[NC]; memcpy(v, Rp[r], sizeof(v)); red(v, S2, c2); red(v, AH, ca);
                    int c = first_nz(v);
                    if (c < 0) { zl[nz++] = r; if (kap) wcase = 1; continue; }
                    nhz++;
                    uint32_t iv = inv[v[c]];
                    for (int k = 0; k < NC; k++) v[k] = mulm(v[k], iv);
                    rho = mulm(kap, iv);
                    h = (3ull << 60) ^ (vhash(v) >> 4);
                } else {        /* projective class of v: normalise by the first nonzero hash */
                    uint32_t iv = inv[hh[t]];
                    rho = mulm(kap, iv);   /* q, q' in one class are independent mod span(s1,s2) iff rho differs */
                    h = ((uint64_t)t << 60) ^ ((uint64_t)mulm(hh[(t + 1) % 3], iv) << 20) ^ (uint64_t)mulm(hh[(t + 2) % 3], iv);
                }
                int sl = (int)(h & (TB - 1));
                while (tstamp[sl] == stamp && th[sl] != h) sl = (sl + 1) & (TB - 1);
                if (tstamp[sl] != stamp) { tstamp[sl] = stamp; th[sl] = h; thead[sl] = r; tcnt[sl] = 1; trho[sl] = rho; tdist[sl] = 0; nxt[r] = -1; used[nused++] = sl; }
                else { nxt[r] = thead[sl]; thead[sl] = r; tcnt[sl]++; if (rho != trho[sl]) tdist[sl] = 1; }
            }
            for (int u = 0; u < nused; u++) {
                int sl = used[u];
                if (tcnt[sl] < 2 || (!tdist[sl] && !wcase)) continue;
                nclass++;
                /* split the hash class into true mod-p classes (full normalised vectors) */
                int nm = 0;
                for (int r = thead[sl]; r >= 0; r = nxt[r]) {
                    if (nm >= MAXM) { fprintf(stderr, "class too big\n"); exit(8); }
                    mem[nm] = r; uint32_t *v = MV[nm];
                    memcpy(v, Rp[r], sizeof(MV[nm])); red(v, S2, c2);
                    uint32_t kap = v[ca]; red(v, AH, ca);
                    int c = first_nz(v); uint32_t iv = inv[v[c]];
                    for (int k = 0; k < NC; k++) v[k] = mulm(v[k], iv);
                    mrho[nm] = mulm(kap, iv); massig[nm] = -1; nm++;
                }
                for (int i = 0; i < nm; i++) {
                    if (massig[i] >= 0) continue;
                    int m = 0, dist = 0;
                    for (int q = 0; q < nz; q++) set[m++] = zl[q];
                    int cnt = 0;
                    for (int j = i; j < nm; j++)
                        if (massig[j] < 0 && memcmp(MV[i], MV[j], sizeof(MV[i])) == 0) {
                            massig[j] = i; set[m++] = mem[j]; cnt++;
                            if (mrho[j] != mrho[i]) dist = 1;
                        }
                    if (cnt < 2 || (!dist && !wcase)) continue;
                    if (rank_of(set, m) < 4) continue;
                    ncand++;
                    emit(s1, s2, set, m, &nout);
                }
            }
            if (nz >= 4 && rank_of(zl, nz) >= 4) {   /* mod-p degeneracy: keep as candidate */
                nzdeg++;
                memcpy(set, zl, sizeof(int) * nz);
                emit(s1, s2, set, nz, &nout);
            }
        }
        fprintf(stderr, "rep %d (ray %d) done: classes %ld cand %ld out %ld deg %ld zdeg %ld skip %ld hz %ld\n",
                ri, s1, nclass, ncand, nout, ndeg, nzdeg, nskip, nhz);
        fflush(stdout); fflush(stderr);
    }
    fprintf(stderr, "DONE classes %ld cand %ld out %ld deg %ld zdeg %ld skip %ld\n", nclass, ncand, nout, ndeg, nzdeg, nskip);
    return 0;
}

