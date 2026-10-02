// Round 23 agent 01, request from route 18 (18-mu-route.md sec 3.5).
// (a) Is V4 = span(delta_0, 1, i^{|x|}, i^{2x1+2x2+x3+2x1x2+2x1x3}) on 3 qubits rigid? List the stabilizer states in V4.
// (b) lambda_min(M_S), M_S = D^{-1} G D^{-1}, for every stabilizer basis S of V4.
// (c) min over rigid 4-dim V = span(delta_0, s, t, u) (3 qubits) of lambda_min(M_V).
// Build: g++ -O3 -std=c++17 -pthread rigid4.cpp -o rigid4
#include <algorithm>
#include <atomic>
#include <cmath>
#include <complex>
#include <cstdio>
#include <mutex>
#include <thread>
#include <vector>
using namespace std;
using cd = complex<double>;
const int n = 3, NN = 8;
struct St { vector<cd> v; int d; vector<int> ph; };
static vector<St> S;
static void enumerate() {
    for (int k = 0; k <= n; k++) {
        vector<int> sel(n, 0);
        fill(sel.begin(), sel.begin() + k, 1);
        sort(sel.begin(), sel.end());
        do {
            vector<int> piv;
            for (int i = 0; i < n; i++) if (sel[i]) piv.push_back(i);
            vector<vector<int>> fr(k);
            int nfree = 0;
            for (int a = 0; a < k; a++) { for (int j = piv[a] + 1; j < n; j++) if (!sel[j]) fr[a].push_back(j); nfree += fr[a].size(); }
            vector<int> nonpiv;
            for (int j = 0; j < n; j++) if (!sel[j]) nonpiv.push_back(j);
            vector<pair<int, int>> pairs;
            for (int a = 0; a < k; a++) for (int b = a + 1; b < k; b++) pairs.push_back({a, b});
            for (long bits = 0; bits < (1L << nfree); bits++) {
                vector<int> G(k);
                long bb = bits;
                for (int a = 0; a < k; a++) { int v = 1 << piv[a]; for (int j : fr[a]) { if (bb & 1) v |= 1 << j; bb >>= 1; } G[a] = v; }
                for (int sh = 0; sh < (1 << nonpiv.size()); sh++) {
                    int x0 = 0;
                    for (size_t t = 0; t < nonpiv.size(); t++) if (sh >> t & 1) x0 |= 1 << nonpiv[t];
                    for (long c = 0; c < (1L << (2 * k)); c++)
                        for (long qb = 0; qb < (1L << pairs.size()); qb++) {
                            St s; s.v.assign(NN, 0); s.d = k; s.ph.assign(NN, -1);
                            double sc = pow(2.0, -0.5 * k);
                            for (int y = 0; y < (1 << k); y++) {
                                int e = 0, x = x0;
                                for (int a = 0; a < k; a++) if (y >> a & 1) { e += (c >> (2 * a)) & 3; x ^= G[a]; }
                                for (size_t t = 0; t < pairs.size(); t++)
                                    if ((qb >> t & 1) && (y >> pairs[t].first & 1) && (y >> pairs[t].second & 1)) e += 2;
                                s.v[x] = sc * pow(cd(0, 1), e & 3); s.ph[x] = e & 3;
                            }
                            S.push_back(s);
                        }
                }
            }
        } while (next_permutation(sel.begin(), sel.end()));
    }
}
static cd ip(const vector<cd>& a, const vector<cd>& b) { cd s = 0; for (int x = 0; x < NN; x++) s += conj(a[x]) * b[x]; return s; }
static double eigmin(const vector<vector<cd>>& A) {
    int m = A.size(), r = 2 * m;
    vector<vector<double>> R(r, vector<double>(r));
    for (int i = 0; i < m; i++) for (int j = 0; j < m; j++) {
        R[i][j] = A[i][j].real(); R[i + m][j + m] = A[i][j].real();
        R[i][j + m] = -A[i][j].imag(); R[i + m][j] = A[i][j].imag();
    }
    for (int sweep = 0; sweep < 100; sweep++) {
        double off = 0;
        for (int p = 0; p < r; p++) for (int q = p + 1; q < r; q++) off += R[p][q] * R[p][q];
        if (off < 1e-26) break;
        for (int p = 0; p < r; p++) for (int q = p + 1; q < r; q++) {
            if (fabs(R[p][q]) < 1e-300) continue;
            double th = 0.5 * atan2(2 * R[p][q], R[q][q] - R[p][p]);
            double c = cos(th), s = sin(th);
            for (int k = 0; k < r; k++) { double a = R[k][p], b = R[k][q]; R[k][p] = c * a - s * b; R[k][q] = s * a + c * b; }
            for (int k = 0; k < r; k++) { double a = R[p][k], b = R[q][k]; R[p][k] = c * a - s * b; R[q][k] = s * a + c * b; }
        }
    }
    double e = 1e18;
    for (int i = 0; i < r; i++) e = min(e, R[i][i]);
    return e;
}
static bool is_pd(const vector<vector<cd>>& A, double t) {  // A - tI positive definite?
    int m = A.size();
    cd L[8][8];
    for (int j = 0; j < m; j++) {
        cd s = A[j][j] - t;
        for (int k = 0; k < j; k++) s -= L[j][k] * conj(L[j][k]);
        if (s.real() <= 1e-12) return false;
        double dj = sqrt(s.real());
        L[j][j] = dj;
        for (int i = j + 1; i < m; i++) {
            cd u = A[i][j];
            for (int k = 0; k < j; k++) u -= L[i][k] * conj(L[j][k]);
            L[i][j] = u / dj;
        }
    }
    return true;
}
// orthonormal basis; returns rank
static int onb(const vector<vector<cd>>& vs, vector<vector<cd>>& B) {
    B.clear();
    for (auto v : vs) {
        for (int pass = 0; pass < 2; pass++) for (auto& u : B) { cd p = ip(u, v); for (int x = 0; x < NN; x++) v[x] -= p * u[x]; }
        double nr = 0; for (auto z : v) nr += norm(z);
        if (nr < 1e-10) continue;
        nr = sqrt(nr); for (auto& z : v) z /= nr;
        B.push_back(v);
    }
    return B.size();
}
static vector<int> in_span(const vector<vector<cd>>& B) {
    vector<int> r;
    for (size_t i = 0; i < S.size(); i++) {
        double pr = 0;
        for (auto& u : B) pr += norm(ip(u, S[i].v));
        if (pr > 1 - 1e-9) r.push_back(i);
    }
    return r;
}
static vector<vector<cd>> Mmat(const vector<int>& id) {
    int m = id.size();
    vector<vector<cd>> M(m, vector<cd>(m));
    for (int a = 0; a < m; a++) for (int b = 0; b < m; b++) M[a][b] = ip(S[id[a]].v, S[id[b]].v) * pow(2.0, 0.5 * (S[id[a]].d + S[id[b]].d));
    return M;
}
static void show(int i) {
    printf("    d=%d amplitudes (x: i^ph):", S[i].d);
    for (int x = 0; x < NN; x++) if (S[i].ph[x] >= 0) printf(" %d:%d", x, S[i].ph[x]);
    printf("\n");
}
int main() {
    enumerate();
    printf("stabilizer states: %zu\n", S.size());
    // (a)
    vector<vector<cd>> V(4, vector<cd>(NN, 0));
    V[0][0] = 1;
    for (int x = 0; x < NN; x++) {
        int x1 = x & 1, x2 = x >> 1 & 1, x3 = x >> 2 & 1;
        V[1][x] = 1;
        V[2][x] = pow(cd(0, 1), x1 + x2 + x3);
        V[3][x] = pow(cd(0, 1), (2 * x1 + 2 * x2 + x3 + 2 * x1 * x2 + 2 * x1 * x3) % 4);
    }
    vector<vector<cd>> B;
    printf("(a) dim span = %d\n", onb(V, B));
    auto inV = in_span(B);
    printf("    stabilizer states in V4: %zu\n", inV.size());
    for (int i : inV) show(i);
    // (b)
    printf("(b) stabilizer bases of V4:\n");
    double bestmax = -1;
    int nb = 0;
    for (size_t a = 0; a < inV.size(); a++) for (size_t b = a + 1; b < inV.size(); b++)
        for (size_t c = b + 1; c < inV.size(); c++) for (size_t e = c + 1; e < inV.size(); e++) {
            vector<int> id = {inV[a], inV[b], inV[c], inV[e]};
            vector<vector<cd>> vs, BB;
            for (int i : id) vs.push_back(S[i].v);
            if (onb(vs, BB) < 4) continue;
            nb++;
            double lm = eigmin(Mmat(id)), lg = 0;
            {
                vector<vector<cd>> G(4, vector<cd>(4));
                for (int p = 0; p < 4; p++) for (int q = 0; q < 4; q++) G[p][q] = ip(S[id[p]].v, S[id[q]].v);
                lg = eigmin(G);
            }
            printf("    basis dims (%d,%d,%d,%d): lambda_min(M)=%.6f lambda_min(G)=%.6f\n", S[id[0]].d, S[id[1]].d, S[id[2]].d, S[id[3]].d, lm, lg);
            bestmax = max(bestmax, lm);
        }
    printf("    %d bases; max over bases of lambda_min(M) = %.6f; log_4(1/max) = %.4f\n", nb, bestmax, log(1 / bestmax) / log(4.0));
    // (c) delta_0 + triples
    int i0 = -1;
    for (size_t i = 0; i < S.size(); i++) if (S[i].d == 0 && S[i].ph[0] >= 0) i0 = i;
    int R = S.size();
    mutex mu;
    double best = 1.0;
    atomic<double> bestA{1.0};
    vector<int> bestid;
    long nrig = 0;
    atomic<int> next{0};
    vector<vector<cd>> MF(R, vector<cd>(R));
    for (int i = 0; i < R; i++) for (int j = 0; j < R; j++) MF[i][j] = ip(S[i].v, S[j].v) * pow(2.0, 0.5 * (S[i].d + S[j].d));
    auto work = [&]() {
        long lr = 0;
        vector<vector<cd>> M(4, vector<cd>(4));
        while (true) {
            int j = next++;
            if (j >= R) break;
            if (j == i0) continue;
            for (int k = j + 1; k < R; k++) {
                if (k == i0) continue;
                for (int l = k + 1; l < R; l++) {
                    if (l == i0) continue;
                    vector<int> id = {i0, j, k, l};
                    for (int a = 0; a < 4; a++) for (int b = 0; b < 4; b++) M[a][b] = MF[id[a]][id[b]];
                    double t = bestA.load(memory_order_relaxed);
                    if (is_pd(M, t - 1e-9)) continue;  // lambda_min >= current best
                    vector<vector<cd>> vs, BB;
                    for (int i : id) vs.push_back(S[i].v);
                    if (onb(vs, BB) < 4) continue;
                    double lm = eigmin(M);
                    if (lm >= t - 1e-9) continue;
                    if (in_span(BB).size() != 4) continue;
                    lr++;
                    lock_guard<mutex> g(mu);
                    if (lm < best) { best = lm; bestid = id; bestA.store(lm); }
                }
            }
        }
        lock_guard<mutex> g(mu);
        nrig += lr;
    };
    unsigned nth = max(1u, thread::hardware_concurrency());
    vector<thread> th;
    for (unsigned t = 0; t < nth; t++) th.emplace_back(work);
    for (auto& x : th) x.join();
    printf("(c) min over rigid V = span(delta_0, s, t, u) of lambda_min(M_V): %.6f  (log_4(1/.) = %.4f; %ld improving rigid hits)\n",
           best, best < 1 ? log(1 / best) / log(4.0) : 0.0, nrig);
    for (int i : bestid) show(i);
    return 0;
}
