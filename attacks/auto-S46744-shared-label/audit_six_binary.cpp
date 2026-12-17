// Independent check of SIX-BINARY.md. Compile with -O3 -std=c++17.
// Keep all 47 possible complement ranks. No grouping or dominance test.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using namespace std;
constexpr int inf = 1000000;
void check(bool x) {
  if (!x)
    throw runtime_error("audit failure");
}
int pc(unsigned n) { return __builtin_popcount(n); }
int floors3[33];

// Coordinate compression can only reduce projection counts. Enumerate
// all coordinate downsets of the five-cube as a separate shadow check.
void downsets(int i, unsigned mask) {
  if (i == 32) {
    int sum = 0;
    for (unsigned a = 0; a < 32; a++)
      if (pc(a) == 3) {
        unsigned seen = 0;
        for (int j = 0; j < 32; j++)
          if ((mask >> j) & 1U)
            seen |= 1U << (j & a);
        sum += pc(seen);
      }
    int m = pc(mask);
    floors3[m] = min(floors3[m], sum);
    return;
  }
  downsets(i + 1, mask);
  for (int a = i; a; a &= a - 1)
    if (!(mask & (1U << (i ^ (a & -a)))))
      return;
  downsets(i + 1, mask | (1U << i));
}
int shadow[16];

bool pair_ok(int d, int x, int y) {
  int f = 64 / d;
  if (2 * x <= d || 2 * y <= f || x > 2 * d || y > 2 * f)
    return false;
  if (x == 2 * d || y == 2 * f)
    return true;
  return 3 * d <= 2 * x && 3 * f <= 2 * y;
}
bool local(int d, int p, int q, int f, int t, int m, int e) {
  int r = 64 / d; // full input dimension on the opposite side
  int gap = r / 2;
  if (t > min(p, q) || t < 0 || q - t + p - t > t || m > (q - t) * gap ||
      p - t > e * gap)
    return false;
  for (int h = 3; h; --h) {
    int remaining = 32 - h * e;
    if (remaining <= 0)
      continue;
    int n = p - t, budget = 2 * t - q;
    int short_rows = n;
    while (short_rows &&
           short_rows - 1 + (h + 1) * (n + 1 - short_rows) <= budget)
      --short_rows;
    int s = p - 2 * short_rows;
    if (r * s < remaining)
      return false;
    if (s < d) {
      int one = d - s;
      int two = (2 * d - s + 1) / 2;
      int lower = min(2 * one, two);
      if ((2 * r - f) * lower > 4 * h * e)
        return false;
    }
  }
  return true;
}
using Matrix = array<int, 144>;
Matrix price[47][3];
int slot[47][47][47];
vector<Matrix> tables;
void build() {
  fill_n(floors3, 33, inf);
  downsets(0, 0);
  for (int m = 0; m < 16; ++m) {
    shadow[m] = inf;
    for (int a = 0; a <= m; ++a)
      shadow[m] = min(shadow[m], floors3[a] + floors3[m - a]);
  }
  cout << "Projections";
  for (int a = 10; a <= 15; ++a)
    cout << " " << shadow[a];
  cout << endl;
  for (auto &a : price)
    for (auto &b : a)
      b.fill(inf);
  long long cases = 0;
  for (int v = 17; v < 64; ++v)
    for (int m = 0; m <= 15; ++m) {
      int e = v - 32 + m;
      if (e < 0 || m + e > 32 - m)
        continue;
      for (int x = 3; x <= 8; ++x)
        for (int y = 9; y <= 32; ++y) {
          if (!pair_ok(4, x, y))
            continue;
          for (int w = 5; w <= 16; ++w)
            for (int z = 5; z <= 16; ++z) {
              if (!pair_ok(8, w, z))
                continue;
              for (int i = 0; i <= x; ++i)
                if (local(4, x, w, y, i, m, e)) {
                  for (int j = 0; j <= z; ++j)
                    if (local(8, z, y, w, j, m, e)) {
                      ++cases;
                      int q = 580 + 60 * v + 150 * (x + y) + 100 * (w + z);
                      if (m >= 10)
                        q += 7 * shadow[m] - 70 * min(m, y - j);
                      for (int a = 0; a <= 2; ++a) {
                        if (a > 0 && y <= 12)
                          continue;
                        if (a != 2 && x == 3)
                          continue;
                        int &p = price[v - 17][a][12 * (w - 5) + z - 5];
                        p = min(q, p);
                      }
                    }
                }
            }
        }
    }
  cout << "Local evaluations " << cases << endl;
  for (int i = 0; i < 47; ++i)
    for (int j = i; j < 47; ++j)
      for (int k = j; k < 47; ++k) {
        slot[i][j][k] = int(tables.size());
        int a = (i >= 8) + (j >= 8) + (k >= 8);
        Matrix q{};
        for (int u = 0; u < 144; ++u)
          q[u] = price[i][a - (i >= 8)][u] + price[j][a - (j >= 8)][u] +
                 price[k][a - (k >= 8)][u];
        tables.push_back(q);
      }
}
array<int, 20> idx;
array<array<int, 3>, 20> parts;
array<int, 6> z;
long long count6;
int ans[7];
vector<Matrix> alt;
void record(int i, int p) {
  if (i < 6) {
    for (z[i] = p; z[i] < 47; ++z[i])
      record(i + 1, z[i]);
    return;
  }
  int total = 0;
  for (int j = 0; j < 20; ++j) {
    auto a = parts[j];
    idx[j] = slot[z[a[0]]][z[a[1]]][z[a[2]]];
  }
  for (int j = 0; j < 10; ++j) {
    const Matrix &s = tables[idx[j]];
    const Matrix &t = alt[idx[19 - j]];
    int low = inf;
    for (int h = 0; h < 144; ++h)
      low = min(low, s[h] + t[h]);
    total += low;
  }
  int n = 0;
  for (int x : z)
    n += (x >= 8);
  ans[n] = min(ans[n], total);
  ++count6;
}
int main() {
  cout << "Largest tables 18424 x 144 int32" << endl;
  build();
  alt = tables;
  for (auto &t : alt)
    for (int i = 0; i < 12; ++i)
      for (int j = 0; j < i; ++j)
        swap(t[i * 12 + j], t[j * 12 + i]);
  int a = 0;
  for (int i = 0; i < 6; ++i)
    for (int j = i + 1; j < 6; ++j)
      for (int k = j + 1; k < 6; ++k)
        parts[a++] = {i, j, k};
  check(a == 20);
  for (int j = 0; j < 10; ++j)
    for (int i : parts[j])
      for (int k : parts[19 - j])
        check(i != k);
  fill_n(ans, 7, 100000000);
  record(0, 0);
  cout << "Complement rank multisets " << count6 << " minima x600";
  for (int x : ans) {
    cout << " " << x;
    check(x > 600 * 729);
  }
  cout << endl << "PASS" << endl;
}
