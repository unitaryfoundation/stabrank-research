#!/usr/bin/env python3
"""Round 30 route 17: C enumerator of connected exact 2-covers (same complete search as
scripts/r30_17_enum.py; the C source is embedded, also in scripts/r30_17_enumc.c).  Writes the C
file to a temp dir, compiles with gcc -O2, runs it.  Output lines "U K piece_1 ... piece_K"
(decimal masks), least K per union U.  Usage: r30_17_enumc.py N KMAX DMAX OUTFILE"""
import os
import subprocess
import sys
import tempfile

SRC = r'''
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned int u32;
static int n, N, KMAX;
static u32 *fl; static int nfl, *fdim;
static int *thr[32], nthr[32];
#define HS (1u << 24)
static u32 hU[HS]; static unsigned char hK[HS], hused[HS]; static u32 hP[HS][8];
static long nodes, nuniq;
static u32 tr(u32 m, int a) { u32 r = 0; for (int x = 0; x < N; x++) if (m >> x & 1) r |= 1u << (x ^ a); return r; }
static int cmpu(const void *a, const void *b) { u32 x = *(u32 *)a, y = *(u32 *)b; return x < y ? -1 : x > y; }
static int dedupe(u32 *a, int k) { qsort(a, k, 4, cmpu); int w = 0;
  for (int i = 0; i < k; i++) if (!w || a[i] != a[w - 1]) a[w++] = a[i]; return w; }
static void gen(void) {
  u32 *sub = malloc(sizeof(u32) * 400000), *lev = malloc(sizeof(u32) * 400000);
  u32 *nxt = malloc(sizeof(u32) * 400000); int ns = 0, nl = 1, nn;
  lev[0] = 1u; sub[ns++] = 1u;
  for (int k = 1; k <= n; k++) { nn = 0;
    for (int i = 0; i < nl; i++) for (int v = 1; v < N; v++) if (!(lev[i] >> v & 1))
      nxt[nn++] = lev[i] | tr(lev[i], v);
    nn = dedupe(nxt, nn); memcpy(lev, nxt, 4 * nn); nl = nn;
    for (int i = 0; i < nl; i++) sub[ns++] = lev[i]; }
  u32 *tmp = malloc(sizeof(u32) * (ns * N + 1)); int nt = 0;
  for (int i = 0; i < ns; i++) for (int a = 0; a < N; a++) tmp[nt++] = tr(sub[i], a);
  int w = dedupe(tmp, nt);
  fl = tmp; nfl = w; fdim = malloc(sizeof(int) * w);
  for (int i = 0; i < w; i++) { int c = __builtin_popcount(fl[i]), d = 0; while ((1 << d) < c) d++; fdim[i] = d; }
}
static void record(u32 U, int K, u32 *pcs) {
  u32 h = (U * 2654435761u) >> 8;
  while (hused[h & (HS - 1)] && hU[h & (HS - 1)] != U) h++;
  h &= HS - 1;
  if (!hused[h]) { hused[h] = 1; hU[h] = U; hK[h] = 255; nuniq++; }
  if (K < hK[h]) { hK[h] = K; memcpy(hP[h], pcs, sizeof(u32) * K); }
}
static u32 pcs[16];
static void dfs(int K, u32 c1, u32 c2, int d0) {
  nodes++;
  if (!c1) { record(c2, K, pcs); return; }
  int need = (__builtin_popcount(c1) + (1 << d0) - 1) >> d0;
  if (K + need > KMAX) return;
  int x = __builtin_ctz(c1);
  for (int i = 0; i < nthr[x]; i++) { u32 m = fl[thr[x][i]];
    if (m & c2) continue;
    pcs[K] = m; dfs(K + 1, c1 ^ m, c2 | (c1 & m), d0); }
}
int main(int argc, char **argv) {
  n = atoi(argv[1]); KMAX = atoi(argv[2]); int DMAX = atoi(argv[3]); N = 1 << n;
  gen(); fprintf(stderr, "n=%d flats=%d\n", n, nfl);
  for (int d0 = DMAX; d0 >= 0; d0--) {
    for (int x = 0; x < N; x++) { nthr[x] = 0; thr[x] = malloc(sizeof(int) * nfl);
      for (int i = 0; i < nfl; i++) if (fdim[i] <= d0 && (fl[i] >> x & 1)) thr[x][nthr[x]++] = i; }
    u32 first = (d0 == 5) ? 0xffffffffu : ((1u << (1 << d0)) - 1);
    pcs[0] = first; long n0 = nodes; dfs(1, first, 0, d0);
    fprintf(stderr, "d0=%d nodes=%ld unions so far %ld\n", d0, nodes - n0, nuniq);
  }
  for (u32 h = 0; h < HS; h++) if (hused[h]) { printf("%u %d", hU[h], hK[h]);
    for (int j = 0; j < hK[h]; j++) printf(" %u", hP[h][j]); printf("\n"); }
  return 0;
}
'''


def main(argv):
    n, kmax, dmax, outf = argv[0], argv[1], argv[2], argv[3]
    d = tempfile.mkdtemp()
    src, exe = os.path.join(d, "enum.c"), os.path.join(d, "enum")
    with open(src, "w") as fh:
        fh.write(SRC)
    subprocess.run(["gcc", "-O2", "-o", exe, src], check=True)
    with open(outf, "w") as fo:
        r = subprocess.run([exe, n, kmax, dmax], stdout=fo, stderr=subprocess.PIPE, text=True)
    print(r.stderr, flush=True)
    print("exit", r.returncode, "->", outf, flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
