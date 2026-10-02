// Exact "psi in span of <= k dictionary rows" search: DFS over k-2 fixed rows with incremental Gram-Schmidt, final two by
// collinearity of residuals modulo psi (sort on a random projection).  Candidates are printed; verify exactly in Python.
// usage: rs file.bin k [part nparts] [alist.txt]   file.bin: int32 N, int32 d, then N*d complex128 rows, then d complex128 psi.
// Optional forced prefix: env FORCED="i j ..." rows that are always included (fixed first, not counted in DFS order).
#include <complex>
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <algorithm>
#include <random>
#include <ctime>
typedef std::complex<double> cd; using namespace std;
int N, d, K; vector<cd> A, PSI, RV; const double EPS = 1e-8, CT = 1e-7;
long long leaves = 0, cands = 0; int maxhits = 20, hits = 0; time_t T0;
vector<int> fixedv;
static inline double nrm(const cd* v) { double s = 0; for (int i = 0; i < d; i++) s += norm(v[i]); return sqrt(s); }
static inline cd dotc(const cd* b, const cd* v) { cd s = 0; for (int i = 0; i < d; i++) s += conj(b[i]) * v[i]; return s; }
void report(const vector<int>& idx) { printf("CAND"); for (int i : idx) printf(" %d", i); printf("\n"); fflush(stdout); hits++; if (hits >= maxhits) { printf("maxhits reached\n"); exit(0); } }
// R: residual rows for indices start..N-1 (stored at full index), r: psi residual. nfix = number still to fix.
void leaf(const vector<cd>& R, const vector<cd>& r, int start) {
    leaves++;
    double nr = nrm(r.data());
    if (nr < EPS) { report(fixedv); return; }
    vector<cd> rh(d); for (int i = 0; i < d; i++) rh[i] = r[i] / nr;
    int M = N - start; if (M <= 0) return;
    static vector<cd> Q; static vector<double> key; static vector<int> ord; Q.resize((size_t)M * d); key.assign(M, -1); ord.clear();
    for (int a = 0; a < M; a++) {
        const cd* v = &R[(size_t)(start + a) * d]; cd c = dotc(rh.data(), v); cd* q = &Q[(size_t)a * d]; double s = 0;
        for (int i = 0; i < d; i++) { q[i] = v[i] - c * rh[i]; s += norm(q[i]); }
        s = sqrt(s);
        if (s < EPS) { if (nrm(v) > EPS) { vector<int> idx = fixedv; idx.push_back(start + a); report(idx); } continue; }
        cd h = 0; for (int i = 0; i < d; i++) { q[i] /= s; h += q[i] * RV[i]; }
        key[a] = abs(h); ord.push_back(a);
    }
    sort(ord.begin(), ord.end(), [&](int x, int y) { return key[x] < key[y]; });
    for (size_t e = 0; e + 1 < ord.size(); e++)
        for (size_t f = e + 1; f < ord.size() && key[ord[f]] - key[ord[e]] < CT; f++) {
            cands++;
            cd ip = dotc(&Q[(size_t)ord[e] * d], &Q[(size_t)ord[f] * d]);
            if (fabs(abs(ip) - 1) < CT) {
                // genuine check: r in span(R_a, R_b)?
                const cd* u = &R[(size_t)(start + ord[e]) * d]; const cd* w = &R[(size_t)(start + ord[f]) * d];
                vector<cd> b1(d), b2(d), rr(d); double s1 = nrm(u); for (int i = 0; i < d; i++) b1[i] = u[i] / s1;
                cd c12 = dotc(b1.data(), w); for (int i = 0; i < d; i++) b2[i] = w[i] - c12 * b1[i]; double s2 = nrm(b2.data());
                if (s2 < EPS) continue; for (int i = 0; i < d; i++) b2[i] /= s2;
                cd c1 = dotc(b1.data(), r.data()), c2 = dotc(b2.data(), r.data()); for (int i = 0; i < d; i++) rr[i] = r[i] - c1 * b1[i] - c2 * b2[i];
                if (nrm(rr.data()) > 1e-7) continue; vector<int> idx = fixedv; idx.push_back(start + min(ord[e], ord[f])); idx.push_back(start + max(ord[e], ord[f])); report(idx); }
        }
}
int PART = 0, NPARTS = 1; int topdepth = -1;
void dfs(const vector<cd>& R, const vector<cd>& r, int start, int nfix, int depth) {
    if (nfix == 0) { leaf(R, r, start); return; }
    vector<cd> R2((size_t)N * d), r2(d), b(d);
    for (int f = start; f <= N - nfix - 2 + 0; f++) {
        if (depth == 0 && (f % NPARTS) != PART) continue;
        const cd* v = &R[(size_t)f * d]; double s = nrm(v); if (s < EPS) continue;
        for (int i = 0; i < d; i++) b[i] = v[i] / s;
        cd c = dotc(b.data(), r.data()); for (int i = 0; i < d; i++) r2[i] = r[i] - c * b[i];
        for (int a = f + 1; a < N; a++) { const cd* u = &R[(size_t)a * d]; cd cc = dotc(b.data(), u); cd* w = &R2[(size_t)a * d]; for (int i = 0; i < d; i++) w[i] = u[i] - cc * b[i]; }
        fixedv.push_back(f); dfs(R2, r2, f + 1, nfix - 1, depth + 1); fixedv.pop_back();
        if (depth == 0) { fprintf(stderr, "  first=%d done, leaves=%lld cands=%lld (%lds)\n", f, leaves, cands, (long)(time(0) - T0)); }
    }
}
int main(int argc, char** argv) {
    T0 = time(0); FILE* fp = fopen(argv[1], "rb"); K = atoi(argv[2]); if (argc > 4) { PART = atoi(argv[3]); NPARTS = atoi(argv[4]); }
    fread(&N, 4, 1, fp); fread(&d, 4, 1, fp); A.resize((size_t)N * d); PSI.resize(d); fread(A.data(), sizeof(cd), (size_t)N * d, fp); fread(PSI.data(), sizeof(cd), d, fp); fclose(fp);
    mt19937_64 g(12345); normal_distribution<double> nd; RV.resize(d); for (auto& x : RV) x = cd(nd(g), nd(g));
    if (getenv("MAXHITS")) maxhits = atoi(getenv("MAXHITS"));
    vector<cd> R = A, r = PSI;
    fprintf(stderr, "N=%d d=%d k=%d part %d/%d\n", N, d, K, PART, NPARTS);
    if (K < 2) { fprintf(stderr, "use k>=2\n"); return 1; }
    dfs(R, r, 0, K - 2, 0);
    printf("DONE k=%d part %d/%d leaves=%lld cands=%lld hits=%d time=%lds\n", K, PART, NPARTS, leaves, cands, hits, (long)(time(0) - T0));
}
