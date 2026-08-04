// Enumerate canonical diagonal configurations for the r(n) family search.
// A configuration is a tuple (d_1..d_N) in (F2^n)^N with XOR-sum 0 and
// d_1 = 0 (common-shift normalization). Canonical form: minimum, over
// shifts by any tuple element and all coordinate permutations, of the
// sorted packed tuple. Output: unique canonical tuples, one per line.
//
// Usage: canon <n> <N> <outfile>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int n, N, NP;
static uint32_t *pt;      // pt[p*(1<<n) + mask] = permuted mask
static int perm[10][8];

static void gen_perms(int *idx, int k, int *count) {
    if (k == n) {
        for (int v = 0; v < n; v++) perm[0][v] = idx[v];
        uint32_t *row = pt + (uint64_t)(*count) * (1u << n);
        for (uint32_t m = 0; m < (1u << n); m++) {
            uint32_t r = 0;
            for (int v = 0; v < n; v++)
                if ((m >> v) & 1) r |= 1u << idx[v];
            row[m] = r;
        }
        (*count)++;
        return;
    }
    for (int v = 0; v < n; v++) {
        int used = 0;
        for (int j = 0; j < k; j++) if (idx[j] == v) used = 1;
        if (used) continue;
        idx[k] = v;
        gen_perms(idx, k + 1, count);
    }
}

static int cmp_u64(const void *a, const void *b) {
    uint64_t x = *(const uint64_t *)a, y = *(const uint64_t *)b;
    return x < y ? -1 : x > y ? 1 : 0;
}

int main(int argc, char **argv) {
    if (argc != 4) { fprintf(stderr, "usage: canon n N out\n"); return 1; }
    n = atoi(argv[1]); N = atoi(argv[2]);
    if (n > 6 || N > 8) { fprintf(stderr, "too big\n"); return 1; }
    int fact = 1;
    for (int i = 2; i <= n; i++) fact *= i;
    NP = fact;
    pt = malloc((uint64_t)NP * (1u << n) * sizeof(uint32_t));
    int idx[8], cnt = 0;
    gen_perms(idx, 0, &cnt);
    if (cnt != NP) { fprintf(stderr, "perm gen bug\n"); return 1; }

    int freeN = N - 2;                     // d_0 = 0, last = xor of rest
    uint64_t total = 1;
    for (int i = 0; i < freeN; i++) total <<= n;
    uint64_t cap = total, sz = 0;
    uint64_t *out = malloc(cap * sizeof(uint64_t));

    uint32_t d[8], tmp[8];
    for (uint64_t c = 0; c < total; c++) {
        d[0] = 0;
        uint32_t x = 0;
        uint64_t cc = c;
        for (int i = 0; i < freeN; i++) {
            d[i + 1] = cc & ((1u << n) - 1);
            cc >>= n;
            x ^= d[i + 1];
        }
        d[N - 1] = x;
        uint64_t best = UINT64_MAX;
        for (int s = 0; s < N; s++) {
            if (s > 0) {
                int dup = 0;
                for (int j = 0; j < s; j++) if (d[j] == d[s]) dup = 1;
                if (dup) continue;
            }
            uint32_t sh = d[s];
            for (int p = 0; p < NP; p++) {
                const uint32_t *row = pt + (uint64_t)p * (1u << n);
                for (int j = 0; j < N; j++) tmp[j] = row[d[j] ^ sh];
                for (int a = 1; a < N; a++) {          // insertion sort
                    uint32_t v = tmp[a]; int b = a - 1;
                    while (b >= 0 && tmp[b] > v) { tmp[b + 1] = tmp[b]; b--; }
                    tmp[b + 1] = v;
                }
                uint64_t pk = 0;
                for (int j = 0; j < N; j++) pk = (pk << n) | tmp[j];
                if (pk < best) best = pk;
            }
        }
        out[sz++] = best;
    }
    qsort(out, sz, sizeof(uint64_t), cmp_u64);
    FILE *f = fopen(argv[3], "w");
    uint64_t uniq = 0;
    for (uint64_t i = 0; i < sz; i++) {
        if (i && out[i] == out[i - 1]) continue;
        uniq++;
        uint64_t pk = out[i];
        for (int j = N - 1; j >= 0; j--) { d[j] = pk & ((1u << n) - 1); pk >>= n; }
        for (int j = 0; j < N; j++) fprintf(f, "%u%c", d[j], j == N - 1 ? '\n' : ' ');
    }
    fclose(f);
    fprintf(stderr, "n=%d N=%d: %llu raw -> %llu orbits\n", n, N,
            (unsigned long long)total, (unsigned long long)uniq);
    return 0;
}
