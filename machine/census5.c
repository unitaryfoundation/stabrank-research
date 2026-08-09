// 5-term census of F_3 over the TRUE 512-term dictionary.
// DFS with incremental Gram-Schmidt: maintains the candidate vectors
// orthogonalized against the current basis, so each leaf costs O(dim)
// instead of a full least-squares solve. C(512,5) = 2.86e11 leaves.
// Usage: census5 <shard> <nshards>
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>

#define D 8          // dimension (2^3 points)
#define N 512        // dictionary size
#define EPS 1e-9

static double complex T[N][D];
static double complex F[D];

typedef double complex vec[D];

static double norm2(const double complex *v) {
    double s = 0;
    for (int i = 0; i < D; i++) s += creal(v[i]*conj(v[i]));
    return s;
}
static double complex dot(const double complex *a, const double complex *b) {
    double complex s = 0;                       // <a,b> = sum conj(a) b
    for (int i = 0; i < D; i++) s += conj(a[i]) * b[i];
    return s;
}

static long long found = 0;
static int idxs[5];

static void leaf_check(const double complex *W, double rn2,
                       const double complex *r, int k) {
    // adding candidate k: residual^2 becomes rn2 - |<q,r>|^2/|q|^2
    double qn2 = norm2(W + k*D);
    if (qn2 < EPS) return;
    double complex ip = dot(W + k*D, r);
    double red = creal(ip*conj(ip)) / qn2;
    if (fabs(rn2 - red) < 1e-16 * (1.0 + rn2)) {
        idxs[4] = k;
        printf("HIT (%d, %d, %d, %d, %d)\n",
               idxs[0], idxs[1], idxs[2], idxs[3], idxs[4]);
        found++;
    }
}

static void dfs(int depth, int start, double complex *W, double complex *r,
                double rn2, int shard, int nsh) {
    if (depth == 4) {
        for (int k = start; k < N; k++) leaf_check(W, rn2, r, k);
        return;
    }
    static double complex Wbuf[4][N*D];
    static double complex rbuf[4][D];
    for (int k = start; k < N; k++) {
        if (depth == 0 && (k % nsh) != shard) continue;
        double qn2 = norm2(W + k*D);
        if (qn2 < EPS) continue;
        double complex ip = dot(W + k*D, r);
        double red = creal(ip*conj(ip)) / qn2;
        double nrn2 = rn2 - red;
        if (nrn2 < -1e-12) nrn2 = 0;
        // new residual
        double complex *nr = rbuf[depth];
        for (int i = 0; i < D; i++)
            nr[i] = r[i] - (ip/qn2) * W[k*D + i];
        // orthogonalize remaining candidates against q = W[k]
        double complex *NW = Wbuf[depth];
        for (int j = k+1; j < N; j++) {
            double complex c = dot(W + k*D, W + j*D) / qn2;
            for (int i = 0; i < D; i++)
                NW[j*D + i] = W[j*D + i] - c * W[k*D + i];
        }
        idxs[depth] = k;
        dfs(depth+1, k+1, NW, nr, nrn2, shard, nsh);
    }
}

int main(int argc, char **argv) {
    int shard = atoi(argv[1]), nsh = atoi(argv[2]);
    // build dictionary: d in F_2^3, lin in F_2^3, cross in F_2^3
    int E[3][2] = {{0,1},{0,2},{1,2}};
    int t = 0;
    for (int d = 0; d < 8; d++)
      for (int l = 0; l < 8; l++)
        for (int c = 0; c < 8; c++) {
          for (int z = 0; z < 8; z++) {
            int zb[3] = {z&1, (z>>1)&1, (z>>2)&1};
            int de = 0, ex = 0;
            for (int v = 0; v < 3; v++) {
              de += ((d>>v)&1) * zb[v];
              ex += ((l>>v)&1) * zb[v];
            }
            for (int e = 0; e < 3; e++)
              ex += ((c>>e)&1) * zb[E[e][0]] * zb[E[e][1]];
            double complex ip = cpow(I, de);
            T[t][z] = ip * ((ex & 1) ? -1.0 : 1.0);
          }
          t++;
        }
    if (t != N) { fprintf(stderr, "dict size %d\n", t); return 1; }
    for (int z = 0; z < 8; z++) {
        int zb[3] = {z&1, (z>>1)&1, (z>>2)&1};
        int w = zb[0]+zb[1]+zb[2];
        F[z] = cexp(I * M_PI * w / 4.0);
    }
    static double complex W0[N*D];
    for (int k = 0; k < N; k++)
      for (int i = 0; i < D; i++) W0[k*D+i] = T[k][i];
    static double complex r0[D];
    for (int i = 0; i < D; i++) r0[i] = F[i];
    dfs(0, 0, W0, r0, norm2(r0), shard, nsh);
    fprintf(stderr, "shard %d done: %lld hits\n", shard, found);
    printf("DONE %lld\n", found);
    return 0;
}
