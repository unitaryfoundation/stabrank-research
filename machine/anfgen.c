// ANF table generator for the r(n) family search: for each vertex subset
// T (|T| >= 2) and each diagonal d subseteq T, the ANF of the map
// (edge assignment within T) -> det over F2 of the symmetric matrix with
// diagonal d, restricted to T. Determinants by bit Gaussian elimination;
// ANF by in-place Moebius transform. Output lines:
//   d T count mon1 mon2 ...
// where monomials are global edge bitmasks (edge e = (a,b), a<b, indexed
// in lexicographic order). Python side looks up (d & T, T).
//
// Usage: anfgen <n> <outfile>
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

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

int main(int argc, char **argv) {
    if (argc != 3) { fprintf(stderr, "usage: anfgen n out\n"); return 1; }
    int n = atoi(argv[1]);
    if (n < 2 || n > 7) { fprintf(stderr, "n out of range\n"); return 1; }
    int ea[32], eb[32], E = 0;
    for (int a = 0; a < n; a++)
        for (int b = a + 1; b < n; b++) { ea[E] = a; eb[E] = b; E++; }
    FILE *f = fopen(argv[2], "w");
    uint8_t *vals = malloc(1u << E);

    for (int T = 0; T < (1 << n); T++) {
        int tv[8], t = 0;
        for (int v = 0; v < n; v++) if ((T >> v) & 1) tv[t++] = v;
        if (t < 2) continue;
        int inv[8];
        for (int i = 0; i < t; i++) inv[tv[i]] = i;
        int eT[32], k = 0;                      // global edge ids within T
        int la[32], lb[32];                     // local endpoints
        for (int e = 0; e < E; e++)
            if (((T >> ea[e]) & 1) && ((T >> eb[e]) & 1)) {
                la[k] = inv[ea[e]]; lb[k] = inv[eb[e]]; eT[k] = e; k++;
            }
        for (int dsub = 0; dsub < (1 << t); dsub++) {
            // diagonal on local vertices = bits of dsub
            for (uint32_t s = 0; s < (1u << k); s++) {
                uint32_t rows[8] = {0};
                for (int i = 0; i < t; i++)
                    rows[i] = ((dsub >> i) & 1u) << i;
                for (int j = 0; j < k; j++)
                    if ((s >> j) & 1) {
                        rows[la[j]] |= 1u << lb[j];
                        rows[lb[j]] |= 1u << la[j];
                    }
                vals[s] = (uint8_t)det_f2(rows, t);
            }
            for (int j = 0; j < k; j++)          // Moebius transform
                for (uint32_t s = 0; s < (1u << k); s++)
                    if ((s >> j) & 1) vals[s] ^= vals[s ^ (1u << j)];
            int cnt = 0;
            for (uint32_t s = 0; s < (1u << k); s++) if (vals[s]) cnt++;
            // global diagonal mask: local bit i -> vertex tv[i]
            uint32_t d = 0;
            for (int i = 0; i < t; i++)
                if ((dsub >> i) & 1) d |= 1u << tv[i];
            fprintf(f, "%u %u %d", d, (unsigned)T, cnt);
            for (uint32_t s = 0; s < (1u << k); s++)
                if (vals[s]) {
                    uint32_t g = 0;              // local edge set -> global
                    for (int j = 0; j < k; j++)
                        if ((s >> j) & 1) g |= 1u << eT[j];
                    fprintf(f, " %u", g);
                }
            fputc('\n', f);
        }
    }
    fclose(f);
    free(vals);
    return 0;
}
