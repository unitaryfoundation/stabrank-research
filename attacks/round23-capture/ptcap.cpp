// ptcap.cpp -- route 53: point capture c_V(0) = ||P_V delta_0||^2 by p full-support
// Clifford phases omega = i^{Q}, Q(x) = sum a_s x_s + 2 sum_{s<t} b_st x_s x_t (mod 4), on F_2^h.
// Iterated local search with EXACT best single-phase replacement over all a in Z_4^h for a
// candidate set of quadratic parts b (all b if h small and full=1; else neighbours + random).
// omega_1 = 1 is fixed (WLOG: multiply the family by conj(omega_1)).
// usage: ptcap h p seconds seed full(0/1) D(double flips per phase) R(random b per step) stop(0/1)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <complex>
#include <vector>
#include <random>
#include <chrono>
#include <unordered_set>
#include <algorithm>
using namespace std;
typedef complex<double> cd;
typedef unsigned __int128 u128;

int h, p, N, NP; long long NA;
int pi_[16][16];             // pair index
int ps_[128], pt_[128];      // pair -> (s,t)
mt19937_64 rng;

struct Ph { vector<int> a; u128 b; };

static inline int bitb(u128 b, int k) { return (int)((b >> k) & 1); }

void qb_table(u128 b, vector<int>& qb) {
  unsigned rows[16];
  for (int s = 0; s < h; s++) rows[s] = 0;
  for (int k = 0; k < NP; k++) if (bitb(b, k)) { rows[ps_[k]] |= 1u << pt_[k]; rows[pt_[k]] |= 1u << ps_[k]; }
  qb.assign(N, 0);
  for (int x = 1; x < N; x++) {
    int s = 31 - __builtin_clz(x); int y = x ^ (1 << s);
    qb[x] = qb[y] ^ (__builtin_popcount(rows[s] & (unsigned)y) & 1);
  }
}
void vec_of(const Ph& ph, vector<cd>& v) {
  vector<int> qb; qb_table(ph.b, qb);
  static const cd I4[4] = {cd(1,0), cd(0,1), cd(-1,0), cd(0,-1)};
  v.assign(N, 0);
  vector<int> lin(N, 0);
  for (int x = 1; x < N; x++) { int s = 31 - __builtin_clz(x); lin[x] = lin[x ^ (1 << s)] + ph.a[s]; }
  for (int x = 0; x < N; x++) v[x] = I4[(lin[x] + 2 * qb[x]) & 3];
}
// Gram-Schmidt; returns orthonormal basis
void gs(const vector<vector<cd>>& vs, vector<vector<cd>>& Q) {
  Q.clear();
  for (auto& v0 : vs) {
    vector<cd> v = v0;
    for (int rep = 0; rep < 2; rep++)
      for (auto& q : Q) { cd d = 0; for (int x = 0; x < N; x++) d += conj(q[x]) * v[x]; for (int x = 0; x < N; x++) v[x] -= d * q[x]; }
    double nn = 0; for (int x = 0; x < N; x++) nn += norm(v[x]);
    if (nn > 1e-9 * N) { double s = 1 / sqrt(nn); for (int x = 0; x < N; x++) v[x] *= s; Q.push_back(v); }
  }
}
double capture(const vector<Ph>& fam) {
  vector<vector<cd>> vs(fam.size()), Q; for (size_t j = 0; j < fam.size(); j++) vec_of(fam[j], vs[j]);
  gs(vs, Q); double c = 0; for (auto& q : Q) c += norm(q[0]); return c;
}
vector<cd> B0, B1;
// T[a] = sum_x i^{-a.x} g(x); result in B0 (size 4^h), index a = sum a_s 4^s
void transform(const vector<cd>& g) {
  for (int x = 0; x < N; x++) B0[x] = g[x];
  long long L = 1;
  for (int s = 0; s < h; s++) {
    long long H = 1LL << (h - s - 1);
    for (long long hi = 0; hi < H; hi++) for (long long lo = 0; lo < L; lo++) {
      cd v0 = B0[lo + L * (2 * hi)], v1 = B0[lo + L * (1 + 2 * hi)];
      cd mi(v1.imag(), -v1.real());
      B1[lo + L * (4 * hi)] = v0 + v1; B1[lo + L * (1 + 4 * hi)] = v0 + mi;
      B1[lo + L * (2 + 4 * hi)] = v0 - v1; B1[lo + L * (3 + 4 * hi)] = v0 - mi;
    }
    swap(B0, B1); L *= 4;
  }
}
u128 randb() { u128 b = 0; for (int k = 0; k < NP; k++) if (rng() & 1) b |= (u128)1 << k; return b; }
Ph randph() { Ph q; q.a.resize(h); for (int s = 0; s < h; s++) q.a[s] = rng() & 3; q.b = randb(); return q; }
struct H128 { size_t operator()(u128 x) const { return std::hash<unsigned long long>()((unsigned long long)x ^ (unsigned long long)(x >> 64) * 0x9E3779B97F4A7C15ULL); } };

int FULL, D, R, F = -1;
// best replacement of position j; returns new capture, writes best phase
double best_replace(vector<Ph>& fam, int j, Ph& best) {
  vector<vector<cd>> vs, Q;
  for (int i = 0; i < p; i++) if (i != j) { vector<cd> v; vec_of(fam[i], v); vs.push_back(v); }
  gs(vs, Q);
  double c0 = 0; for (auto& q : Q) c0 += norm(q[0]);
  vector<cd> r(N, 0); r[0] = 1; for (auto& q : Q) { cd d = conj(q[0]); for (int x = 0; x < N; x++) r[x] -= d * q[x]; }
  // candidate b set
  unordered_set<u128, H128> cand;
  if (FULL) { for (unsigned long long m = 0; m < (1ULL << NP); m++) cand.insert((u128)m); }
  else {
    for (int i = 0; i < p; i++) {
      u128 b = fam[i].b; cand.insert(b);
      if (F < 0 || F >= NP) { for (int k = 0; k < NP; k++) cand.insert(b ^ ((u128)1 << k)); }
      else for (int t = 0; t < F; t++) cand.insert(b ^ ((u128)1 << (rng() % NP)));
      for (int t = 0; t < D; t++) { int k1 = rng() % NP, k2 = rng() % NP; cand.insert(b ^ ((u128)1 << k1) ^ ((u128)1 << k2)); }
    }
    for (int t = 0; t < R; t++) cand.insert(randb());
  }
  double bestc = -1; best = fam[j];
  vector<double> num(NA), den(NA); vector<int> qb; vector<cd> g(N);
  for (u128 b : cand) {
    qb_table(b, qb);
    for (int x = 0; x < N; x++) g[x] = qb[x] ? -r[x] : r[x];
    transform(g); for (long long a = 0; a < NA; a++) { num[a] = norm(B0[a]); den[a] = N; }
    for (auto& q : Q) { for (int x = 0; x < N; x++) g[x] = qb[x] ? -q[x] : q[x]; transform(g); for (long long a = 0; a < NA; a++) den[a] -= norm(B0[a]); }
    for (long long a = 0; a < NA; a++) if (den[a] > 1e-7 * N) {
      double c = c0 + num[a] / den[a];
      if (c > bestc + 1e-12) { bestc = c; best.b = b; long long aa = a; for (int s = 0; s < h; s++) { best.a[s] = aa & 3; aa >>= 2; } }
    }
  }
  if (bestc < 0) bestc = c0;
  return bestc;
}
void printfam(const vector<Ph>& fam, double c) {
  printf("FAM h=%d p=%d c=%.12f 2^hc=%.6f ratio_p2=%.6f\n", h, p, c, c * N, c * N / ((double)p * p));
  for (auto& q : fam) {
    printf("PH a="); for (int s = 0; s < h; s++) printf("%d", q.a[s]);
    printf(" b="); for (int k = 0; k < NP; k++) if (bitb(q.b, k)) printf("%d-%d,", ps_[k], pt_[k]);
    printf("\n");
  }
  printf("END\n"); fflush(stdout);
}
int main(int argc, char** argv) {
  if (argc < 9) { fprintf(stderr, "usage: ptcap h p seconds seed full D R stop\n"); return 1; }
  h = atoi(argv[1]); p = atoi(argv[2]); double secs = atof(argv[3]); rng.seed(atoll(argv[4]));
  FULL = atoi(argv[5]); D = atoi(argv[6]); R = atoi(argv[7]); int stop = atoi(argv[8]); if (argc > 9) F = atoi(argv[9]);
  N = 1 << h; NA = 1LL << (2 * h); NP = 0;
  for (int s = 0; s < h; s++) for (int t = s + 1; t < h; t++) { pi_[s][t] = NP; ps_[NP] = s; pt_[NP] = t; NP++; }
  if (FULL && NP > 15) FULL = 0;
  B0.assign(NA, 0); B1.assign(NA, 0);
  auto t0 = chrono::steady_clock::now();
  auto el = [&]() { return chrono::duration<double>(chrono::steady_clock::now() - t0).count(); };
  // optional init family (argv[10]): lines "PH a=.... b=s-t,..."; normalised so that omega_1 = 1
  vector<Ph> init;
  if (argc > 10) {
    FILE* fi = fopen(argv[10], "r"); char line[4096];
    while (fi && fgets(line, sizeof line, fi)) {
      if (strncmp(line, "PH a=", 5)) continue;
      Ph q; q.a.assign(h, 0); q.b = 0; char* s = line + 5; int k = 0;
      while (*s >= '0' && *s <= '3' && k < h) q.a[k++] = *s++ - '0';
      char* bb = strstr(line, "b=");
      if (bb) { bb += 2; int s1, t1, n; while (sscanf(bb, "%d-%d,%n", &s1, &t1, &n) == 2) { int u = min(s1, t1), v = max(s1, t1); q.b |= (u128)1 << pi_[u][v]; bb += n; } }
      init.push_back(q);
    }
    if (fi) fclose(fi);
    if ((int)init.size() != p) { fprintf(stderr, "init has %d phases, p=%d\n", (int)init.size(), p); return 1; }
    Ph z = init[0];
    for (auto& q : init) { for (int s = 0; s < h; s++) q.a[s] = (q.a[s] - z.a[s] + 4) & 3; q.b ^= z.b; }
  }
  double gbest = -1; long long restarts = 0;
  while (el() < secs) {
    restarts++;
    vector<Ph> fam(p); fam[0].a.assign(h, 0); fam[0].b = 0; for (int i = 1; i < p; i++) fam[i] = randph();
    if (!init.empty()) {
      fam = init;
      if (restarts > 1) { int k = rng() % 4; for (int t = 0; t < k; t++) { int j = 1 + rng() % (p - 1); if (rng() % 3 == 0) fam[j] = randph(); else { for (int u = 0; u < 1 + (int)(rng() % 3); u++) fam[j].b ^= (u128)1 << (rng() % NP); fam[j].a[rng() % h] = rng() & 3; } } }
    }
    double c = capture(fam); vector<Ph> cur = fam; double cc = c; int fails = 0;
    while (el() < secs && fails < 12) {
      // local search: sweeps of best replacement
      bool imp = true;
      while (imp && el() < secs) {
        imp = false;
        vector<int> ord; for (int j = 1; j < p; j++) ord.push_back(j); shuffle(ord.begin(), ord.end(), rng);
        for (int j : ord) { Ph bp; double nc = best_replace(fam, j, bp); if (nc > c + 1e-10) { fam[j] = bp; c = nc; imp = true; } }
      }
      c = capture(fam);
      if (c > gbest + 1e-9) { gbest = c; printf("t=%.1f restart=%lld\n", el(), restarts); printfam(fam, c); if (stop && c > 1 - 1e-9) return 0; }
      if (c > cc + 1e-10) { cc = c; cur = fam; fails = 0; } else { fam = cur; c = cc; fails++; }
      // perturb
      int k = 1 + rng() % min(3, p - 1);
      for (int t = 0; t < k; t++) { int j = 1 + rng() % (p - 1); if (rng() & 1) fam[j] = randph(); else { for (int u = 0; u < 2; u++) fam[j].b ^= (u128)1 << (rng() % NP); fam[j].a[rng() % h] = rng() & 3; } }
      c = capture(fam);
    }
  }
  printf("DONE best=%.12f 2^hc=%.6f restarts=%lld\n", gbest, gbest * N, restarts);
  return 0;
}
