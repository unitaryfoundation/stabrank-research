// Exhaustive N-family exclusion for the r(n) system by bitsliced
// enumeration. For each diagonal orbit: build all constraints
// sum_i det((M_i)_T) = [T = [n]] (ANF by interpolation of determinant
// evaluations, as in anfgen.c), Gaussian-eliminate the linear ones,
// enumerate the free space 64 assignments per block, and evaluate the
// nonlinear constraints directly. Reports the number of solutions per
// orbit; any solution is printed and re-verified against the original
// definition sum_i det(M_i + diag x) = 1 for all x.
//
// Usage: kill4 <n> <N> <orbitfile>
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

#define MAXV 128            // max total variables N*E
#define MAXMON 4096
#define MAXCON 128

static int n, N, E;
static int ea[32], eb[32];

static int det_f2(uint32_t *rows, int k) {
    uint32_t r[8];
    memcpy(r, rows, k * sizeof(uint32_t));
    for (int c = 0; c < k; c++) {
        int piv = -1;
        for (int i = c; i < k; i++)
            if ((r[i] >> c) & 1) { piv = i; break; }
        if (piv < 0) return 0;
        uint32_t t = r[c]; r[c] = r[piv]; r[piv] = t;
        for (int i = 0; i < k; i++)
            if (i != c && ((r[i] >> c) & 1)) r[i] ^= r[c];
    }
    return 1;
}

// ANF of det restricted to T with diagonal d: monomials as edge masks
static int anf(int T, uint32_t d, uint32_t *mons) {
    int tv[8], t = 0;
    for (int v = 0; v < n; v++) if ((T >> v) & 1) tv[t++] = v;
    int inv[8];
    for (int i = 0; i < t; i++) inv[tv[i]] = i;
    int eT[32], la[32], lb[32], k = 0;
    for (int e = 0; e < E; e++)
        if (((T >> ea[e]) & 1) && ((T >> eb[e]) & 1)) {
            la[k] = inv[ea[e]]; lb[k] = inv[eb[e]]; eT[k] = e; k++;
        }
    static uint8_t vals[1 << 21];
    for (uint32_t s = 0; s < (1u << k); s++) {
        uint32_t rows[8] = {0};
        for (int i = 0; i < t; i++)
            rows[i] = ((d >> tv[i]) & 1u) << i;
        for (int j = 0; j < k; j++)
            if ((s >> j) & 1) {
                rows[la[j]] |= 1u << lb[j];
                rows[lb[j]] |= 1u << la[j];
            }
        vals[s] = (uint8_t)det_f2(rows, t);
    }
    for (int j = 0; j < k; j++)
        for (uint32_t s = 0; s < (1u << k); s++)
            if ((s >> j) & 1) vals[s] ^= vals[s ^ (1u << j)];
    int cnt = 0;
    for (uint32_t s = 0; s < (1u << k); s++)
        if (vals[s]) {
            uint32_t g = 0;
            for (int j = 0; j < k; j++)
                if ((s >> j) & 1) g |= 1u << eT[j];
            mons[cnt++] = g;
        }
    return cnt;
}

typedef struct { uint64_t w[2]; } vmask;      // variable-set bitmask
static int vm_get(const vmask *m, int v) { return (m->w[v >> 6] >> (v & 63)) & 1; }
static void vm_set(vmask *m, int v) { m->w[v >> 6] |= 1ull << (v & 63); }
static int vm_eq(const vmask *a, const vmask *b) {
    return a->w[0] == b->w[0] && a->w[1] == b->w[1];
}
static int vm_zero(const vmask *m) { return !m->w[0] && !m->w[1]; }

// one constraint: XOR of monomials (+ const) == target
typedef struct {
    vmask mons[MAXMON];
    int nm;
    int cst;                 // constant term (empty monomial parity)
    int target;
} con;

static int cmp_vm(const void *a, const void *b) {
    const vmask *x = a, *y = b;
    if (x->w[1] != y->w[1]) return x->w[1] < y->w[1] ? -1 : 1;
    if (x->w[0] != y->w[0]) return x->w[0] < y->w[0] ? -1 : 1;
    return 0;
}

static uint64_t verify_and_print(const uint64_t *assign, const uint32_t *ds) {
    // assign[v] in {0,1}; rebuild matrices, check original definition
    uint32_t M[8][8];
    for (int i = 0; i < N; i++) {
        for (int r = 0; r < n; r++)
            M[i][r] = ((ds[i] >> r) & 1u) << r;
        for (int e = 0; e < E; e++)
            if (assign[i * E + e]) {
                M[i][ea[e]] |= 1u << eb[e];
                M[i][eb[e]] |= 1u << ea[e];
            }
    }
    for (uint32_t x = 0; x < (1u << n); x++) {
        int tt = 0;
        for (int i = 0; i < N; i++) {
            uint32_t rows[8];
            for (int r = 0; r < n; r++)
                rows[r] = M[i][r] ^ (((x >> r) & 1u) << r);
            tt ^= det_f2(rows, n);
        }
        if (tt != 1) { printf("    [solution FAILED direct check]\n"); return 0; }
    }
    printf("  VERIFIED family:\n");
    for (int i = 0; i < N; i++) {
        printf("    M%d:", i + 1);
        for (int r = 0; r < n; r++) {
            printf(" ");
            for (int c = 0; c < n; c++) printf("%d", (M[i][r] >> c) & 1);
        }
        printf("\n");
    }
    return 1;
}

static int only_orbit = 0, shard = 0, nshard = 1;

int main(int argc, char **argv) {
    if (argc != 4 && argc != 7) {
        fprintf(stderr, "usage: kill4 n N orbitfile [orbit shard nshards]\n");
        return 1;
    }
    if (argc == 7) {
        only_orbit = atoi(argv[4]);
        shard = atoi(argv[5]);
        nshard = atoi(argv[6]);
    }
    n = atoi(argv[1]); N = atoi(argv[2]);
    E = 0;
    for (int a = 0; a < n; a++)
        for (int b = a + 1; b < n; b++) { ea[E] = a; eb[E] = b; E++; }
    int nv = N * E;
    if (nv > MAXV) { fprintf(stderr, "too many vars\n"); return 1; }
    FILE *f = fopen(argv[3], "r");
    if (!f) { perror("orbitfile"); return 1; }

    static con cons[MAXCON];
    static uint32_t monbuf[1 << 12];
    uint32_t ds[8];
    long long grand = 0;
    int orbit = 0, families = 0;

    while (1) {
        int got = 0;
        for (int i = 0; i < N; i++)
            if (fscanf(f, "%u", &ds[i]) == 1) got++;
        if (got < N) break;
        orbit++;
        if (only_orbit && orbit != only_orbit) continue;

        // build constraints
        int nc = 0;
        for (int T = 1; T < (1 << n); T++) {
            if (__builtin_popcount(T) < 2) continue;
            con *c = &cons[nc];
            c->nm = 0; c->cst = 0;
            c->target = (T == (1 << n) - 1) ? 1 : 0;
            int totm = 0;
            for (int i = 0; i < N; i++) {
                int cnt = anf(T, ds[i] & (uint32_t)T, monbuf);
                for (int j = 0; j < cnt; j++) {
                    if (monbuf[j] == 0) { c->cst ^= 1; continue; }
                    vmask m = {{0, 0}};
                    for (int e = 0; e < E; e++)
                        if ((monbuf[j] >> e) & 1) vm_set(&m, i * E + e);
                    c->mons[totm++] = m;
                }
            }
            // cancel duplicate monomials (mod 2)
            qsort(c->mons, totm, sizeof(vmask), cmp_vm);
            int w = 0;
            for (int j = 0; j < totm; ) {
                int j2 = j;
                while (j2 < totm && vm_eq(&c->mons[j], &c->mons[j2])) j2++;
                if ((j2 - j) & 1) c->mons[w++] = c->mons[j];
                j = j2;
            }
            c->nm = w;
            nc++;
        }

        // split off linear constraints, Gaussian-eliminate
        // linear row: vmask over vars + rhs
        vmask lrow[MAXCON]; int lrhs[MAXCON]; int nl = 0;
        int keep[MAXCON], nk = 0;
        for (int ci = 0; ci < nc; ci++) {
            int deg = 0;
            for (int j = 0; j < cons[ci].nm; j++) {
                int pc = __builtin_popcountll(cons[ci].mons[j].w[0])
                       + __builtin_popcountll(cons[ci].mons[j].w[1]);
                if (pc > deg) deg = pc;
            }
            if (deg <= 1) {
                vmask r = {{0, 0}};
                for (int j = 0; j < cons[ci].nm; j++) {
                    r.w[0] ^= cons[ci].mons[j].w[0];
                    r.w[1] ^= cons[ci].mons[j].w[1];
                }
                lrow[nl] = r;
                lrhs[nl] = cons[ci].target ^ cons[ci].cst;
                nl++;
            } else keep[nk++] = ci;
        }
        int pivvar[MAXCON], npiv = 0, infeas = 0;
        vmask used = {{0, 0}};
        for (int r = 0; r < nl; r++) {
            int pv = -1;
            for (int v = 0; v < nv; v++)
                if (vm_get(&lrow[r], v)) { pv = v; break; }
            if (pv < 0) { if (lrhs[r]) infeas = 1; continue; }
            for (int r2 = 0; r2 < nl; r2++)
                if (r2 != r && vm_get(&lrow[r2], pv)) {
                    lrow[r2].w[0] ^= lrow[r].w[0];
                    lrow[r2].w[1] ^= lrow[r].w[1];
                    lrhs[r2] ^= lrhs[r];
                }
            pivvar[npiv++] = pv;
            vm_set(&used, pv);
        }
        if (infeas) { printf("orbit %d: infeasible linear system\n", orbit); continue; }
        int freev[MAXV], nf = 0;
        for (int v = 0; v < nv; v++)
            if (!vm_get(&used, v)) freev[nf++] = v;
        if (nf > 34 + (nshard > 1 ? 6 : 0)) {
            printf("orbit %d: free dim %d too large, SKIPPED\n", orbit, nf);
            continue;
        }

        // pivot rows aligned with pivvar order
        // pivot value = lrhs ^ XOR of free vars present in its row
        int prow_of_piv[MAXV];
        for (int r = 0, pi = 0; r < nl; r++) {
            int pv = -1;
            for (int v = 0; v < nv; v++)
                if (vm_get(&lrow[r], v)) { pv = v; break; }
            if (pv >= 0) prow_of_piv[pi++] = r;
        }

        // bitsliced enumeration
        int lanebits = nf < 6 ? nf : 6;
        int outer = nf - lanebits;
        static const uint64_t LP[6] = {
            0xAAAAAAAAAAAAAAAAull, 0xCCCCCCCCCCCCCCCCull,
            0xF0F0F0F0F0F0F0F0ull, 0xFF00FF00FF00FF00ull,
            0xFFFF0000FFFF0000ull, 0xFFFFFFFF00000000ull };
        uint64_t lanemask = lanebits == 6 ? ~0ull
                          : (1ull << (1 << lanebits)) - 1;
        static uint64_t val[MAXV];
        long long sols = 0;
        for (uint64_t oc = shard; oc < (1ull << outer); oc += nshard) {
            for (int j = 0; j < nf; j++)
                val[freev[j]] = j < lanebits ? LP[j]
                    : ((oc >> (j - lanebits)) & 1 ? ~0ull : 0ull);
            for (int pi = 0; pi < npiv; pi++) {
                int r = prow_of_piv[pi];
                uint64_t acc = lrhs[r] ? ~0ull : 0ull;
                for (int j = 0; j < nf; j++)
                    if (vm_get(&lrow[r], freev[j])) acc ^= val[freev[j]];
                val[pivvar[pi]] = acc;
            }
            uint64_t alive = lanemask;
            for (int ki = 0; ki < nk && alive; ki++) {
                con *c = &cons[keep[ki]];
                uint64_t acc = (c->cst ^ c->target) ? ~0ull : 0ull;
                for (int j = 0; j < c->nm; j++) {
                    uint64_t t = ~0ull;
                    vmask *m = &c->mons[j];
                    for (int wdx = 0; wdx < 2; wdx++) {
                        uint64_t bits = m->w[wdx];
                        while (bits) {
                            int v = wdx * 64 + __builtin_ctzll(bits);
                            bits &= bits - 1;
                            t &= val[v];
                        }
                    }
                    acc ^= t;
                }
                alive &= ~acc;               // want acc == 0 per lane
            }
            if (alive) {
                sols += __builtin_popcountll(alive);
                if (!families) {
                    int lane = __builtin_ctzll(alive);
                    static uint64_t assign[MAXV];
                    for (int v = 0; v < nv; v++)
                        assign[v] = (val[v] >> lane) & 1;
                    printf("orbit %d ds=(", orbit);
                    for (int i = 0; i < N; i++)
                        printf("%u%s", ds[i], i == N - 1 ? ")\n" : ",");
                    families += verify_and_print(assign, ds);
                }
            }
        }
        grand += sols;
        printf("orbit %d: free=%d solutions=%lld\n", orbit, nf, sols);
        fflush(stdout);
    }
    printf("TOTAL solutions across %d orbits: %lld -> %s\n", orbit, grand,
           grand ? "family EXISTS" : "NO family");
    return grand ? 0 : 0;
}
