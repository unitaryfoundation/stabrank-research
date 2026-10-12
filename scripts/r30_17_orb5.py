#!/usr/bin/env python3
"""Round 30 route 17: representatives of the AGL(5,2)-orbits on subsets of F_2^5 (expected 382,
OEIS A000214), by union-find over all 2^32 masks (16 GiB parent array) in embedded C, generators:
translation by e_0, the transvection x -> x + x_0 e_1, the cyclic coordinate shift.  Writes the
least mask of every orbit, one per line.  Usage: r30_17_orb5.py OUTFILE"""
import os
import subprocess
import sys
import tempfile

SRC = r'''
#include <stdio.h>
#include <stdlib.h>
typedef unsigned int u32;
static u32 *par;
static u32 find(u32 a) { while (par[a] != a) { par[a] = par[par[a]]; a = par[a]; } return a; }
static u32 tab[3][4][256];
int main(void) {
  int perm[3][32];
  for (int x = 0; x < 32; x++) {
    perm[0][x] = x ^ 1;
    perm[1][x] = x ^ ((x & 1) << 1);
    perm[2][x] = ((x << 1) | (x >> 4)) & 31;
  }
  for (int g = 0; g < 3; g++) for (int b = 0; b < 4; b++) for (int v = 0; v < 256; v++) {
    u32 m = 0; for (int i = 0; i < 8; i++) if (v >> i & 1) m |= 1u << perm[g][8 * b + i];
    tab[g][b][v] = m; }
  par = malloc(sizeof(u32) * (1ull << 32));
  if (!par) { fprintf(stderr, "alloc failed\n"); return 1; }
  for (unsigned long long a = 0; a < (1ull << 32); a++) par[a] = (u32)a;
  for (int g = 0; g < 3; g++) {
    for (unsigned long long a = 0; a < (1ull << 32); a++) {
      u32 x = (u32)a, y = tab[g][0][x & 255] | tab[g][1][(x >> 8) & 255] | tab[g][2][(x >> 16) & 255]
             | tab[g][3][x >> 24];
      u32 rx = find(x), ry = find(y);
      if (rx != ry) { if (rx < ry) par[ry] = rx; else par[rx] = ry; }
    }
    fprintf(stderr, "generator %d done\n", g);
  }
  long cnt = 0;
  for (unsigned long long a = 0; a < (1ull << 32); a++) if (find((u32)a) == (u32)a) { printf("%u\n", (u32)a); cnt++; }
  fprintf(stderr, "orbits %ld\n", cnt);
  return 0;
}
'''


def main(outf):
    d = tempfile.mkdtemp()
    src, exe = os.path.join(d, "orb.c"), os.path.join(d, "orb")
    with open(src, "w") as fh:
        fh.write(SRC)
    subprocess.run(["gcc", "-O2", "-o", exe, src], check=True)
    with open(outf, "w") as fo:
        r = subprocess.run([exe], stdout=fo, stderr=subprocess.PIPE, text=True)
    print(r.stderr, "exit", r.returncode, flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
