// Round 23 agent 01, request from route 05: the rigid 3-dim stabilizer-spanned subspace with
// lambda_min(G) = 0.3169873 (paper prop:layerexclusion; round7/26-verification.md sec 24).
// Enumerate all 1080 three-qubit stabilizer states, all triples with lambda_min(G) = 0.3169873 whose
// span is rigid (contains exactly 3 stabilizer rays), and for each the integral Gram
// M = D^{-1} G D^{-1}, D = diag(2^{-d_l/2}) (05-junk-k5.md sec 3.2). Report the dimension patterns
// and min / max of lambda_min(M) over all presentations in the 3-qubit dictionary.
// Build: clang++ -O3 -std=c++17 rigid3.cpp -o rigid3
#include <algorithm>
#include <cmath>
#include <complex>
#include <cstdio>
#include <map>
#include <vector>
using namespace std;
using cd = complex<double>;
const int n = 3, NN = 8;
struct St { vector<cd> v; int d; int x0; vector<int> G; vector<int> ph; };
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
                            St s; s.v.assign(NN, 0); s.d = k; s.x0 = x0; s.G = G; s.ph.assign(NN, -1);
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
// eigenvalues of a 3x3 Hermitian matrix via Jacobi on the 6x6 real embedding
static vector<double> eig3(cd A[3][3]) {
    double R[6][6];
    for (int i = 0; i < 3; i++) for (int j = 0; j < 3; j++) {
        R[i][j] = A[i][j].real(); R[i + 3][j + 3] = A[i][j].real();
        R[i][j + 3] = -A[i][j].imag(); R[i + 3][j] = A[i][j].imag();
    }
    for (int sweep = 0; sweep < 100; sweep++) {
        double off = 0;
        for (int p = 0; p < 6; p++) for (int q = p + 1; q < 6; q++) off += R[p][q] * R[p][q];
        if (off < 1e-26) break;
        for (int p = 0; p < 6; p++) for (int q = p + 1; q < 6; q++) {
            if (fabs(R[p][q]) < 1e-300) continue;
            double th = 0.5 * atan2(2 * R[p][q], R[q][q] - R[p][p]);
            double c = cos(th), s = sin(th);
            for (int k = 0; k < 6; k++) { double a = R[k][p], b = R[k][q]; R[k][p] = c * a - s * b; R[k][q] = s * a + c * b; }
            for (int k = 0; k < 6; k++) { double a = R[p][k], b = R[q][k]; R[p][k] = c * a - s * b; R[q][k] = s * a + c * b; }
        }
    }
    vector<double> e(6);
    for (int i = 0; i < 6; i++) e[i] = R[i][i];
    sort(e.begin(), e.end());
    return {e[0], e[2], e[4]};  // each eigenvalue appears twice
}
// number of stabilizer rays in span of three vectors
static int rays_in_span(const vector<cd>& a, const vector<cd>& b, const vector<cd>& c) {
    vector<vector<cd>> B;
    for (auto v : {a, b, c}) {
        for (auto& u : B) { cd p = ip(u, v); for (int x = 0; x < NN; x++) v[x] -= p * u[x]; }
        double nr = 0; for (auto z : v) nr += norm(z);
        nr = sqrt(nr); for (auto& z : v) z /= nr;
        B.push_back(v);
    }
    int cnt = 0;
    for (auto& s : S) {
        double pr = 0;
        for (auto& u : B) pr += norm(ip(u, s.v));
        if (pr > 1 - 1e-9) cnt++;
    }
    return cnt;
}
int main() {
    enumerate();
    int R = S.size();
    printf("stabilizer states: %d\n", R);
    const double target = (3 - sqrt(3.0)) / 4;
    map<vector<int>, pair<double, double>> pat;  // sorted dims -> (min, max) lambda_min(M)
    map<vector<int>, long> patcount;
    long ntri = 0, nrigid = 0;
    double gmin = 1e9, gmax = -1;
    int ex[3] = {-1, -1, -1};
    int exmax[3] = {-1, -1, -1};
    vector<vector<cd>> Gm(R, vector<cd>(R));
    for (int i = 0; i < R; i++) for (int j = 0; j < R; j++) Gm[i][j] = ip(S[i].v, S[j].v);
    // the Gram matrix is Clifford-invariant, so every presentation of the rigid V has all three
    // overlaps of modulus 2^{-3/2} (round7/26 sec 24); filter on that
    const double sc3 = pow(2.0, -1.5);
    vector<vector<char>> ok(R, vector<char>(R, 0));
    for (int i = 0; i < R; i++) for (int j = 0; j < R; j++) ok[i][j] = fabs(abs(Gm[i][j]) - sc3) < 1e-9;
    for (int i = 0; i < R; i++) for (int j = i + 1; j < R; j++) {
        if (!ok[i][j]) continue;
        for (int k = j + 1; k < R; k++) {
            if (!ok[i][k] || !ok[j][k]) continue;
            int id[3] = {i, j, k};
            cd G[3][3];
            for (int a = 0; a < 3; a++) for (int b = 0; b < 3; b++) G[a][b] = Gm[id[a]][id[b]];
            double lm = eig3(G)[0];
            if (fabs(lm - target) > 1e-7) continue;
            ntri++;
            if (rays_in_span(S[i].v, S[j].v, S[k].v) != 3) continue;
            nrigid++;
            cd Mx[3][3];
            for (int a = 0; a < 3; a++) for (int b = 0; b < 3; b++) Mx[a][b] = G[a][b] * pow(2.0, 0.5 * (S[id[a]].d + S[id[b]].d));
            double mm = eig3(Mx)[0];
            vector<int> dims = {S[i].d, S[j].d, S[k].d};
            sort(dims.begin(), dims.end());
            if (!pat.count(dims)) pat[dims] = {mm, mm};
            pat[dims].first = min(pat[dims].first, mm);
            pat[dims].second = max(pat[dims].second, mm);
            patcount[dims]++;
            if (mm < gmin) { gmin = mm; ex[0] = i; ex[1] = j; ex[2] = k; }
            if (mm > gmax) { gmax = mm; exmax[0] = i; exmax[1] = j; exmax[2] = k; }
        }
    }
    printf("triples with lambda_min(G) = (3-sqrt3)/4 = %.10f: %ld, rigid: %ld\n", target, ntri, nrigid);
    for (auto& [d, mm] : pat)
        printf("  dims (%d,%d,%d): %ld triples, lambda_min(M) in [%.6f, %.6f]\n", d[0], d[1], d[2], patcount[d], mm.first, mm.second);
    printf("overall lambda_min(M): min %.10f  max %.10f\n", gmin, gmax);
    printf("  beta_mu = log_3(1/min) = %.6f\n", log(1 / gmin) / log(3.0));
    auto show = [&](int* e) {
        for (int a = 0; a < 3; a++) {
            const St& s = S[e[a]];
            printf("   state %d: d=%d x0=%d G={", a, s.d, s.x0);
            for (int g : s.G) printf(" %d", g);
            printf(" } amplitudes (x: i^ph):");
            for (int x = 0; x < NN; x++) if (s.ph[x] >= 0) printf(" %d:%d", x, s.ph[x]);
            printf("\n");
        }
        printf("   |G| offdiag: %.6f %.6f %.6f\n", abs(Gm[e[0]][e[1]]), abs(Gm[e[0]][e[2]]), abs(Gm[e[1]][e[2]]));
    };
    printf(" minimiser of lambda_min(M):\n"); show(ex);
    printf(" maximiser of lambda_min(M):\n"); show(exmax);
    return 0;
}
