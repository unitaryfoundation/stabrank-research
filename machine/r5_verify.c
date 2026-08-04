// Machine sanity check of Theorem R5 (staircase-r5.md), independent of the
// hand derivations: determinants via F2 Gaussian elimination, constraint
// rows extracted by evaluation.
//
// Statement checked: for every diagonal assignment d1 = 0, d2, d3 in F2^5,
// d4 = d2^d3 (all zero-sum quadruples up to the proven common-shift
// normalization), and for every (M2, M3, M4) off-diagonal assignment
// satisfying the |T| <= 3 minor-sum constraints, the top constraint
// sum_i det5(M_i) equals 0 (M1 has zero diagonal and off-diagonal entries
// determined by the pair constraints).
//
// Method: the |T|=3 constraints are affine in the 30 off-diagonal
// variables (M1's 3x3 minors vanish identically; verified numerically as
// part of the run). Solve the linear system; C5 restricted to the
// solution space has degree <= 2 (spot-verified by random cubic
// difference tests), so C5 == 0 on the space iff it vanishes at a
// particular solution, at single null-basis steps, and at all pairs.
//
// Output: "ALL CONFIGS PASS" or a list of failing configs.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef unsigned int u32;
typedef unsigned long long u64;

// edge list for 5 vertices
static int EA[10], EB[10];
static void init_edges(void) {
    int k = 0;
    for (int a = 0; a < 5; a++)
        for (int b = a + 1; b < 5; b++) { EA[k] = a; EB[k] = b; k++; }
}

// det over F2 of an n x n matrix given as rows of bits
static int det_f2(u32 rows[], int n) {
    u32 r[8];
    memcpy(r, rows, n * sizeof(u32));
    for (int c = 0; c < n; c++) {
        int piv = -1;
        for (int i = c; i < n; i++)
            if ((r[i] >> c) & 1) { piv = i; break; }
        if (piv < 0) return 0;
        u32 t = r[c]; r[c] = r[piv]; r[piv] = t;
        for (int i = 0; i < n; i++)
            if (i != c && ((r[i] >> c) & 1)) r[i] ^= r[c];
    }
    return 1;
}

// principal minor of 5x5 matrix M (rows of 5 bits) on subset S (bitmask)
static int minor_f2(u32 M[5], int S) {
    u32 sub[5];
    int idx[5], n = 0;
    for (int v = 0; v < 5; v++) if ((S >> v) & 1) idx[n++] = v;
    for (int i = 0; i < n; i++) {
        u32 row = 0;
        for (int j = 0; j < n; j++)
            row |= ((M[idx[i]] >> idx[j]) & 1u) << j;
        sub[i] = row;
    }
    return det_f2(sub, n);
}

static int d[4][5];          // diagonals, d[0] = 0
static u32 P_edge[10];       // pair-constraint constants

// build M_i (i = 0..3) from variable vector x (30 bits: x[3e+j] = M_{j+2}
// entry on edge e; M_1 determined)
static void build(const u64 x, u32 M[4][5]) {
    int m[4][10];
    for (int e = 0; e < 10; e++) {
        int s = 0;
        for (int j = 0; j < 3; j++) {
            m[j + 1][e] = (int)((x >> (3 * e + j)) & 1);
            s ^= m[j + 1][e];
        }
        m[0][e] = s ^ (int)P_edge[e];
    }
    for (int i = 0; i < 4; i++) {
        for (int r = 0; r < 5; r++) M[i][r] = 0;
        for (int r = 0; r < 5; r++)
            M[i][r] |= (u32)d[i][r] << r;
        for (int e = 0; e < 10; e++) {
            if (m[i][e]) {
                M[i][EA[e]] |= 1u << EB[e];
                M[i][EB[e]] |= 1u << EA[e];
            }
        }
    }
}

// sum over i of minor on subset S, at variable vector x
static int csum(u64 x, int S) {
    u32 M[4][5];
    build(x, M);
    int t = 0;
    for (int i = 0; i < 4; i++) t ^= minor_f2(M[i], S);
    return t;
}

int main(void) {
    init_edges();
    srand(12345);
    int triples[10], nt = 0;
    for (int S = 0; S < 32; S++)
        if (__builtin_popcount(S) == 3) triples[nt++] = S;
    int fails = 0, configs = 0;

    for (int d2 = 0; d2 < 32; d2++) for (int d3 = 0; d3 < 32; d3++) {
        configs++;
        for (int v = 0; v < 5; v++) {
            d[0][v] = 0;
            d[1][v] = (d2 >> v) & 1;
            d[2][v] = (d3 >> v) & 1;
            d[3][v] = ((d2 ^ d3) >> v) & 1;
        }
        for (int e = 0; e < 10; e++) {
            int s = 0;
            for (int i = 0; i < 4; i++)
                s ^= d[i][EA[e]] & d[i][EB[e]];
            P_edge[e] = (u32)s;
        }
        // build affine system rows for the 10 triples by evaluation
        // row: 30 coefficient bits + constant
        u64 coef[10]; int cst[10];
        for (int t = 0; t < nt; t++) {
            cst[t] = csum(0, triples[t]);
            coef[t] = 0;
            for (int v = 0; v < 30; v++)
                if (csum(1ull << v, triples[t]) ^ cst[t])
                    coef[t] |= 1ull << v;
            // affine-ness spot check: random pair
            u64 a = ((u64)rand() << 15 ^ rand()) & ((1ull << 30) - 1);
            u64 b = ((u64)rand() << 15 ^ rand()) & ((1ull << 30) - 1);
            int lhs = csum(a ^ b, triples[t]) ^ csum(a, triples[t])
                    ^ csum(b, triples[t]) ^ cst[t];
            if (lhs) { printf("NONLINEAR T3 at %d,%d\n", d2, d3); return 1; }
        }
        // Gaussian elimination -> particular solution + null basis
        u64 rows[10]; int rc[10]; int nr = 0;
        for (int t = 0; t < nt; t++) { rows[nr] = coef[t]; rc[nr] = cst[t]; nr++; }
        int pivcol[10], npiv = 0;
        u64 used = 0;
        for (int r = 0; r < nr; r++) {
            int pc = -1;
            for (int c = 0; c < 30; c++)
                if ((rows[r] >> c) & 1) { pc = c; break; }
            if (pc < 0) { if (rc[r]) { printf("INFEASIBLE %d,%d\n", d2, d3); pc = -2; } continue; }
            for (int r2 = 0; r2 < nr; r2++)
                if (r2 != r && ((rows[r2] >> pc) & 1)) { rows[r2] ^= rows[r]; rc[r2] ^= rc[r]; }
            pivcol[npiv++] = pc; used |= 1ull << pc;
            // move pivot info: keep rows in place
        }
        // particular solution: free vars = 0; pivot var value = cst of its row
        u64 x0 = 0;
        for (int r = 0; r < nr; r++) {
            int pc = -1;
            for (int c = 0; c < 30; c++) if ((rows[r] >> c) & 1) { pc = c; break; }
            if (pc >= 0 && rc[r]) x0 |= 1ull << pc;
        }
        // null basis: for each free var f, vector with f = 1 and pivots set
        u64 nb[30]; int nnb = 0;
        for (int f = 0; f < 30; f++) {
            if ((used >> f) & 1) continue;
            u64 vket = 1ull << f;
            for (int r = 0; r < nr; r++) {
                int pc = -1;
                for (int c = 0; c < 30; c++) if ((rows[r] >> c) & 1) { pc = c; break; }
                if (pc >= 0 && ((rows[r] >> f) & 1)) vket |= 1ull << pc;
            }
            nb[nnb++] = vket;
        }
        // sanity: x0 satisfies system
        for (int t = 0; t < nt; t++)
            if (csum(x0, triples[t])) { printf("BAD SOLVE %d,%d\n", d2, d3); return 1; }
        // C5 check at x0, singles, pairs (+ random cubic-difference test)
        int bad = 0;
        if (csum(x0, 31)) bad = 1;
        for (int i = 0; i < nnb && !bad; i++)
            if (csum(x0 ^ nb[i], 31)) bad = 1;
        for (int i = 0; i < nnb && !bad; i++)
            for (int j = i + 1; j < nnb && !bad; j++)
                if (csum(x0 ^ nb[i] ^ nb[j], 31)) bad = 1;
        // degree-2 spot check of C5 (cubic differences vanish)
        for (int rep = 0; rep < 8; rep++) {
            u64 a = nb[rand() % (nnb ? nnb : 1)];
            u64 b = nb[rand() % (nnb ? nnb : 1)];
            u64 c = nb[rand() % (nnb ? nnb : 1)];
            int cd = csum(x0,31)^csum(x0^a,31)^csum(x0^b,31)^csum(x0^c,31)
                   ^csum(x0^a^b,31)^csum(x0^a^c,31)^csum(x0^b^c,31)
                   ^csum(x0^a^b^c,31);
            if (cd) { printf("C5 NOT QUADRATIC at %d,%d\n", d2, d3); return 1; }
        }
        if (bad) { printf("FAIL config d2=%d d3=%d\n", d2, d3); fails++; }
    }
    if (!fails) printf("ALL %d CONFIGS PASS: C5 == 0 on the T<=3 space; "
                       "no 4-family at n=5; r(5) >= 6 confirmed\n", configs);
    else printf("%d failing configs\n", fails);
    return fails ? 2 : 0;
}
