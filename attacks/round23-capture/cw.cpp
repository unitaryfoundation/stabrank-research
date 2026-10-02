// cw.cpp -- route 53: constant-weight quadratic maps.
// Find quadratic Boolean functions f_1..f_m on F_2^h with f_j(0)=0 and
// #{j : f_j(x)=1} = k for every x != 0. Then sum_j (-1)^{f_j} = (m-2k) + 2k delta_0, so
// delta_0 is in the span of the m+1 real Clifford phases {1, (-1)^{f_j}} (m if m=2k): E(h) <= m+1.
// Simulated annealing on the coefficients, energy sum_{x!=0} (w(x)-k)^2.
// usage: cw h m k seconds seed
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <chrono>
using namespace std;
int h, m, k, N, NM;  // NM = number of monomials (h linear + h(h-1)/2 quadratic)
vector<unsigned> mono;  // monomial as bitmask of variables
int main(int argc, char** argv) {
  if (argc < 6) { fprintf(stderr, "usage: cw h m k seconds seed\n"); return 1; }
  h = atoi(argv[1]); m = atoi(argv[2]); k = atoi(argv[3]); double secs = atof(argv[4]);
  mt19937_64 rng(atoll(argv[5])); N = 1 << h;
  int maxsol = argc > 6 ? atoi(argv[6]) : 1, nsol = 0;
  for (int s = 0; s < h; s++) mono.push_back(1u << s);
  for (int s = 0; s < h; s++) for (int t = s + 1; t < h; t++) mono.push_back((1u << s) | (1u << t));
  NM = mono.size();
  // support list of each monomial
  vector<vector<int>> sup(NM);
  for (int u = 0; u < NM; u++) for (int x = 1; x < N; x++) if ((x & mono[u]) == mono[u]) sup[u].push_back(x);
  auto t0 = chrono::steady_clock::now();
  auto el = [&]() { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
  long long best = 1LL << 60; long long restarts = 0;
  uniform_real_distribution<double> U(0, 1);
  while (el() < secs) {
    restarts++;
    vector<vector<char>> co(m, vector<char>(NM, 0));
    vector<vector<char>> val(m, vector<char>(N, 0));
    vector<int> w(N, 0);
    for (int j = 0; j < m; j++) for (int u = 0; u < NM; u++) if (rng() & 1) { co[j][u] = 1; for (int x : sup[u]) { val[j][x] ^= 1; } }
    for (int x = 1; x < N; x++) { w[x] = 0; for (int j = 0; j < m; j++) w[x] += val[j][x]; }
    long long E = 0; for (int x = 1; x < N; x++) E += (long long)(w[x] - k) * (w[x] - k);
    double T = 2.0 * N / 64; long long steps = 0; long long stepsMax = 4000000LL * (h <= 8 ? 1 : 2);
    while (steps < stepsMax && E > 0) {
      steps++;
      int j = rng() % m, u = rng() % NM;
      long long dE = 0;
      for (int x : sup[u]) { int d = val[j][x] ? -1 : 1; long long a = w[x] - k; dE += (a + d) * (a + d) - a * a; }
      if (dE <= 0 || U(rng) < exp(-dE / T)) {
        co[j][u] ^= 1; for (int x : sup[u]) { int d = val[j][x] ? -1 : 1; val[j][x] ^= 1; w[x] += d; }
        E += dE;
      }
      T *= 0.999997; if (T < 0.05) T = 0.05;
    }
    if (E < best) {
      best = E;
      printf("t=%.1f restart=%lld E=%lld\n", el(), restarts, E);
      if (E == 0) {
        printf("FAM h=%d p=%d c=1.000000000000 2^hc=%d ratio_p2=0 (constant weight k=%d, m=%d)\n", h, m + 1, N, k, m);
        printf("PH a="); for (int s = 0; s < h; s++) printf("0"); printf(" b=\n");
        for (int j = 0; j < m; j++) {
          printf("PH a="); for (int s = 0; s < h; s++) printf("%d", co[j][s] ? 2 : 0);
          printf(" b="); for (int u = h; u < NM; u++) if (co[j][u]) printf("%d-%d,", __builtin_ctz(mono[u]), 31 - __builtin_clz(mono[u]));
          printf("\n");
        }
        printf("END\n"); fflush(stdout);
        if (++nsol >= maxsol) return 0;
        best = 1LL << 60;
      }
      fflush(stdout);
    }
  }
  printf("DONE best E=%lld restarts=%lld\n", best, restarts);
  return 0;
}
