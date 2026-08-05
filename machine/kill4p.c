// Pair-structured 4-family exclusion for orbits with diagonals
// (0, 0, d, d). The pair constraints force M2 = M1 + U and M4 = M3 + U
// for a common difference graph U; the |T| = 3 layer depends only on U
// (constant filter), and fixing U drops the free dimension by |E|.
// Loop U over the T3-consistent candidates, add the 21 pairing rows to
// the linear system, and run the same elimination + bitsliced
// enumeration as kill4.c. Constraints still come from generic ANF
// interpolation; solutions are re-verified against the original
// definition.
//
// Usage: kill4p <n> <orbitfile> <orbit-index>
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

#define MAXV 128            // max total variables N*E
#define MAXMON 4096
#define MAXCON 256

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

// in-place Gaussian elimination; returns 1 if infeasible.
// If combo != NULL it must hold nl rows of 4 words each, initialized
// to unit vectors; row operations are mirrored so that on return
// combo[r] records which original rows XOR to reduced row r. If
// infeas_row != NULL it receives the index of a reduced row that is
// zero on all variables with right-hand side 1.
static int eliminate(vmask *lrow, int *lrhs, int nl, int nv,
                     int *pivvar, int *npiv, vmask *used,
                     uint64_t (*combo)[4], int *infeas_row) {
    int infeas = 0;
    *npiv = 0;
    used->w[0] = used->w[1] = 0;
    for (int r = 0; r < nl; r++) {
        int pv = -1;
        for (int v = 0; v < nv; v++)
            if (vm_get(&lrow[r], v)) { pv = v; break; }
        if (pv < 0) {
            if (lrhs[r]) { infeas = 1; if (infeas_row) *infeas_row = r; }
            continue;
        }
        for (int r2 = 0; r2 < nl; r2++)
            if (r2 != r && vm_get(&lrow[r2], pv)) {
                lrow[r2].w[0] ^= lrow[r].w[0];
                lrow[r2].w[1] ^= lrow[r].w[1];
                lrhs[r2] ^= lrhs[r];
                if (combo)
                    for (int w = 0; w < 4; w++)
                        combo[r2][w] ^= combo[r][w];
            }
        pivvar[(*npiv)++] = pv;
        vm_set(used, pv);
    }
    return infeas;
}

static int only_orbit = 0;

int main(int argc, char **argv) {
    if (argc != 4 && argc != 5) {
        fprintf(stderr, "usage: kill4p n orbitfile orbit-index [cert]\n");
        return 1;
    }
    int certmode = (argc == 5);
    only_orbit = atoi(argv[3]);
    n = atoi(argv[1]); N = 4;
    E = 0;
    for (int a = 0; a < n; a++)
        for (int b = a + 1; b < n; b++) { ea[E] = a; eb[E] = b; E++; }
    int nv = N * E;
    if (nv > MAXV) { fprintf(stderr, "too many vars\n"); return 1; }
    FILE *f = fopen(argv[2], "r");
    if (!f) { perror("orbitfile"); return 1; }

    static con cons[MAXCON];
    static int contag[MAXCON];
    static uint32_t monbuf[1 << 12];
    uint32_t ds[8];
    long long grand = 0;
    int orbit = 0, families = 0, certprinted = 0;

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
            contag[nc] = T;
            nc++;
        }

        // split off linear constraints (base rows, U-independent)
        vmask blrow[MAXCON]; int blrhs[MAXCON]; int nbl = 0;
        int btag[MAXCON];              // constraint subset per base row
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
                blrow[nbl] = r;
                blrhs[nbl] = cons[ci].target ^ cons[ci].cst;
                btag[nbl] = contag[ci];
                nbl++;
            } else keep[nk++] = ci;
        }
        if (!(ds[0] == ds[1] && ds[2] == ds[3])) {
            printf("orbit %d: not a pair pattern, SKIPPED\n", orbit);
            continue;
        }
        long long orbsols = 0;
        long long feas = 0;
        static vmask sterms[1 << 16];
        for (uint64_t U = 0; U < (1ull << E); U++) {
        vmask lrow[MAXCON]; int lrhs[MAXCON]; int nl = nbl;
        int pivvar[MAXCON], npiv; vmask used;
        int rkind[MAXCON], rval[MAXCON];   // 0=constraint,1=pairing,2=subst
        memcpy(lrow, blrow, nbl * sizeof(vmask));
        memcpy(lrhs, blrhs, nbl * sizeof(int));
        for (int r = 0; r < nbl; r++) { rkind[r] = 0; rval[r] = btag[r]; }
        for (int e = 0; e < E; e++) {          // M2 = M1 + U pairing rows
            vmask r = {{0, 0}};
            vm_set(&r, e);                     // x[M1][e]
            vm_set(&r, E + e);                 // x[M2][e]
            lrow[nl] = r;
            lrhs[nl] = (int)((U >> e) & 1);
            rkind[nl] = 1; rval[nl] = e;
            nl++;
        }
        // stage 1: cheap feasibility with base + pairing rows only
        {
            vmask t1row[MAXCON]; int t1rhs[MAXCON];
            memcpy(t1row, lrow, nl * sizeof(vmask));
            memcpy(t1rhs, lrhs, nl * sizeof(int));
            if (eliminate(t1row, t1rhs, nl, nv, pivvar, &npiv, &used,
                          NULL, NULL))
                continue;
        }
        // stage 2: substitute x2 = x1 + U, x4 = x3 + U into each
        // nonlinear constraint; append the ones that become affine
        for (int ki = 0; ki < nk; ki++) {
            con *c = &cons[keep[ki]];
            int nt = 0;
            int cparity = c->cst;
            for (int j = 0; j < c->nm; j++) {
                // decompose monomial: fixed bits + substitutable bits
                vmask fixed = {{0, 0}};
                int sub_tv[4], sub_ue[4], nsub = 0;
                for (int wdx = 0; wdx < 2; wdx++) {
                    uint64_t bits = c->mons[j].w[wdx];
                    while (bits) {
                        int v = wdx * 64 + __builtin_ctzll(bits);
                        bits &= bits - 1;
                        int mi = v / E, e = v % E;
                        if (mi == 1 || mi == 3) {
                            sub_tv[nsub] = (mi - 1) * E + e;  // x1 or x3
                            sub_ue[nsub] = (int)((U >> e) & 1);
                            nsub++;
                        } else vm_set(&fixed, v);
                    }
                }
                int base = nt;
                sterms[nt++] = fixed;
                for (int s = 0; s < nsub; s++) {
                    int cur = nt;
                    for (int t = base; t < cur; t++) {
                        vmask withv = sterms[t];
                        vm_set(&withv, sub_tv[s]);
                        if (sub_ue[s]) sterms[nt++] = sterms[t]; // constant branch
                        sterms[t] = withv;
                    }
                }
            }
            // parity-dedupe
            qsort(sterms, nt, sizeof(vmask), cmp_vm);
            int deg = 0, w = 0;
            for (int j = 0; j < nt; ) {
                int j2 = j;
                while (j2 < nt && vm_eq(&sterms[j], &sterms[j2])) j2++;
                if ((j2 - j) & 1) sterms[w++] = sterms[j];
                j = j2;
            }
            for (int j = 0; j < w; j++) {
                int pc = __builtin_popcountll(sterms[j].w[0])
                       + __builtin_popcountll(sterms[j].w[1]);
                if (pc > deg) deg = pc;
            }
            if (deg > 1) continue;              // still nonlinear: checked
                                                // during enumeration
            vmask row = {{0, 0}};
            int rhs = c->target ^ cparity;
            for (int j = 0; j < w; j++) {
                if (vm_zero(&sterms[j])) rhs ^= 1;
                else { row.w[0] |= sterms[j].w[0]; row.w[1] |= sterms[j].w[1]; }
            }
            lrow[nl] = row; lrhs[nl] = rhs;
            rkind[nl] = 2; rval[nl] = contag[keep[ki]];
            nl++;
        }
        static uint64_t combo[MAXCON][4];
        int infrow = -1;
        if (certmode) {
            memset(combo, 0, sizeof(combo));
            for (int r = 0; r < nl; r++) combo[r][r >> 6] = 1ull << (r & 63);
        }
        int infeas = eliminate(lrow, lrhs, nl, nv, pivvar, &npiv, &used,
                               certmode ? combo : NULL,
                               certmode ? &infrow : NULL);
        if (infeas) {
            if (certmode && infrow >= 0) {
                printf("CERT orbit %d U=%llu edges{", orbit,
                       (unsigned long long)U);
                for (int e = 0; e < E; e++)
                    if ((U >> e) & 1) printf(" %d-%d", ea[e], eb[e]);
                printf(" }  rows XORing to 0=1:\n");
                for (int r = 0; r < nl; r++) {
                    if (!((combo[infrow][r >> 6] >> (r & 63)) & 1)) continue;
                    if (rkind[r] == 1)
                        printf("  pairing edge %d-%d\n", ea[rval[r]], eb[rval[r]]);
                    else {
                        printf("  %s constraint T={", rkind[r] ? "subst" : "linear");
                        for (int v = 0; v < n; v++)
                            if ((rval[r] >> v) & 1) printf("%d ", v + 1);
                        printf("}\n");
                    }
                }
                if (++certprinted >= 4) return 0;
            }
            continue;
        }
        feas++;
        int freev[MAXV], nf = 0;
        for (int v = 0; v < nv; v++)
            if (!vm_get(&used, v)) freev[nf++] = v;
        if (nf > 32) {
            printf("orbit %d: U=%llu free dim %d too large, ABORT\n",
                   orbit, (unsigned long long)U, nf);
            return 1;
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
        for (uint64_t oc = 0; oc < (1ull << outer); oc++) {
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
        orbsols += sols;
        }   // end U loop
        grand += orbsols;
        printf("orbit %d: feasible U count=%lld solutions=%lld\n",
               orbit, feas, orbsols);
        fflush(stdout);
    }
    printf("TOTAL solutions across %d orbits: %lld -> %s\n", orbit, grand,
           grand ? "family EXISTS" : "NO family");
    return grand ? 0 : 0;
}
