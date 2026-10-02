// Round 22: heuristic search for junk-relaxed decompositions of T^{(x)m} with r terms.
// Exchange descent: for each position p, replace s_p by the dictionary element minimising the residual of
// t in span(others + d) (exact best over the full restricted dictionary), until no move helps.
// Iterated local search: perturb one random term, re-descend; restarts. Every success re-verified.
// Build: clang++ -O3 -march=native -std=c++17 -pthread junksearch.cpp -o junksearch
// Run:   ./junksearch m r seconds w1 [w2 ...]   ("-" for W = {})
#include <algorithm>
#include <atomic>
#include <chrono>
#include <complex>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <mutex>
#include <random>
#include <set>
#include <string>
#include <thread>
#include <vector>

using cd = std::complex<double>;
using Code = std::vector<uint8_t>;
static int M, NN;

static void enum_stabilizers(std::vector<Code>& out) {
    int n = M;
    for (int k = 0; k <= n; k++) {
        std::vector<int> sel(n, 0);
        std::fill(sel.begin(), sel.begin() + k, 1);
        std::sort(sel.begin(), sel.end());
        do {
            std::vector<int> piv;
            for (int i = 0; i < n; i++) if (sel[i]) piv.push_back(i);
            std::vector<std::vector<int>> fr(k);
            int nfree = 0;
            for (int a = 0; a < k; a++) {
                for (int j = piv[a] + 1; j < n; j++) if (!sel[j]) fr[a].push_back(j);
                nfree += fr[a].size();
            }
            std::vector<int> nonpiv;
            for (int j = 0; j < n; j++) if (!sel[j]) nonpiv.push_back(j);
            std::vector<std::pair<int, int>> pairs;
            for (int a = 0; a < k; a++) for (int b = a + 1; b < k; b++) pairs.push_back({a, b});
            for (long bits = 0; bits < (1L << nfree); bits++) {
                std::vector<int> G(k);
                long bb = bits;
                for (int a = 0; a < k; a++) {
                    int v = 1 << piv[a];
                    for (int j : fr[a]) { if (bb & 1) v |= 1 << j; bb >>= 1; }
                    G[a] = v;
                }
                std::vector<int> span(1 << k, 0);
                for (int y = 1; y < (1 << k); y++) { int low = __builtin_ctz(y); span[y] = span[y ^ (1 << low)] ^ G[low]; }
                for (int sh = 0; sh < (1 << nonpiv.size()); sh++) {
                    int x0 = 0;
                    for (size_t t = 0; t < nonpiv.size(); t++) if (sh >> t & 1) x0 |= 1 << nonpiv[t];
                    for (long c = 0; c < (1L << (2 * k)); c++)
                        for (long qb = 0; qb < (1L << pairs.size()); qb++) {
                            Code v(NN, 0);
                            for (int y = 0; y < (1 << k); y++) {
                                int e = 0;
                                for (int a = 0; a < k; a++) if (y >> a & 1) e += (c >> (2 * a)) & 3;
                                for (size_t t = 0; t < pairs.size(); t++)
                                    if ((qb >> t & 1) && (y >> pairs[t].first & 1) && (y >> pairs[t].second & 1)) e += 2;
                                v[x0 ^ span[y]] = 1 + (e & 3);
                            }
                            out.push_back(std::move(v));
                        }
                }
            }
        } while (std::next_permutation(sel.begin(), sel.end()));
    }
}
static void canon(Code& v) {
    int f = -1;
    for (auto c : v) if (c) { f = c - 1; break; }
    if (f < 0) return;
    for (auto& c : v) if (c) c = 1 + ((c - 1 - f) & 3);
}
static const cd LUT[5] = {cd(0, 0), cd(1, 0), cd(0, 1), cd(-1, 0), cd(0, -1)};

// solve min ||A c - t|| for small column count via normal equations (Gaussian elimination)
static std::vector<cd> lstsq(const std::vector<std::vector<cd>>& A, const std::vector<cd>& t) {
    int k = A.size(), L = t.size();
    std::vector<std::vector<cd>> G(k, std::vector<cd>(k + 1));
    for (int a = 0; a < k; a++) {
        for (int b = 0; b < k; b++) {
            cd s = 0;
            for (int u = 0; u < L; u++) s += std::conj(A[a][u]) * A[b][u];
            G[a][b] = s;
        }
        cd s = 0;
        for (int u = 0; u < L; u++) s += std::conj(A[a][u]) * t[u];
        G[a][k] = s;
    }
    for (int c = 0; c < k; c++) {
        int p = c;
        for (int a = c + 1; a < k; a++) if (std::abs(G[a][c]) > std::abs(G[p][c])) p = a;
        std::swap(G[c], G[p]);
        for (int a = 0; a < k; a++) {
            if (a == c) continue;
            cd f = G[a][c] / G[c][c];
            for (int b = c; b <= k; b++) G[a][b] -= f * G[c][b];
        }
    }
    std::vector<cd> x(k);
    for (int a = 0; a < k; a++) x[a] = G[a][k] / G[a][a];
    return x;
}

int main(int argc, char** argv) {
    // optional collect mode: junksearch -c OUTFILE m r seconds w...
    const char* collect = nullptr;
    if (argc > 2 && std::string(argv[1]) == "-c") { collect = argv[2]; argv += 2; argc -= 2; }
    if (argc < 5) { fprintf(stderr, "usage: junksearch [-c out] m r seconds w1 [w2 ...] | -\n"); return 1; }
    M = atoi(argv[1]); NN = 1 << M;
    int R = atoi(argv[2]);
    double secs = atof(argv[3]);
    std::set<int> W;
    for (int a = 4; a < argc; a++) if (std::string(argv[a]) != "-") W.insert(atoi(argv[a]));
    auto T0 = std::chrono::steady_clock::now();
    auto el = [&]() { return std::chrono::duration<double>(std::chrono::steady_clock::now() - T0).count(); };

    std::vector<Code> S;
    enum_stabilizers(S);
    std::vector<int> U;
    for (int x = 0; x < NN; x++) if (!W.count(__builtin_popcount(x))) U.push_back(x);
    int L = U.size();
    std::vector<Code> D;
    for (auto& s : S) {
        Code v(L); bool nz = false;
        for (int j = 0; j < L; j++) { v[j] = s[U[j]]; nz |= v[j] != 0; }
        if (!nz) continue;
        canon(v); D.push_back(std::move(v));
    }
    std::sort(D.begin(), D.end());
    D.erase(std::unique(D.begin(), D.end()), D.end());
    size_t N = D.size();
    // extensions: for each restricted dictionary element, the values on the junk coordinates of every
    // full stabilizer state restricting to it, scaled so that its U-part equals the canonical element
    std::vector<int> Wc;
    for (int x = 0; x < NN; x++) if (W.count(__builtin_popcount(x))) Wc.push_back(x);
    std::vector<std::vector<Code>> ext;
    std::vector<std::vector<uint8_t>> extf;
    if (collect) {
        ext.resize(N); extf.resize(N);
        for (auto& s : S) {
            Code v(L); bool nz = false;
            for (int j = 0; j < L; j++) { v[j] = s[U[j]]; nz |= v[j] != 0; }
            if (!nz) continue;
            int f = 0;
            for (auto c : v) if (c) { f = c - 1; break; }
            canon(v);
            size_t k = std::lower_bound(D.begin(), D.end(), v) - D.begin();
            Code jv(Wc.size());
            for (size_t a = 0; a < Wc.size(); a++) jv[a] = s[Wc[a]];
            ext[k].push_back(jv); extf[k].push_back(f);
        }
    }
    std::vector<Code>().swap(S);
    FILE* out = collect ? fopen(collect, "a") : nullptr;
    std::set<std::vector<uint32_t>> seen_sol;
    long nsol = 0;
    std::vector<cd> Dc(N * L);
    std::vector<uint8_t> Dcode(N * L);
    for (size_t i = 0; i < N; i++)
        for (int j = 0; j < L; j++) Dcode[i * L + j] = D[i][j];
    std::vector<double> dn(N);
    for (size_t i = 0; i < N; i++) {
        double s = 0;
        for (int j = 0; j < L; j++) { Dc[i * L + j] = LUT[D[i][j]]; s += std::norm(Dc[i * L + j]); }
        dn[i] = s;
    }
    const cd w8 = std::polar(1.0, M_PI / 4);
    std::vector<cd> t(L);
    for (int j = 0; j < L; j++) t[j] = std::pow(w8, __builtin_popcount(U[j]));
    double tn2 = 0;
    for (auto& z : t) tn2 += std::norm(z);
    printf("m=%d r=%d W={", M, R);
    for (int w : W) printf(" %d", w);
    printf(" }: |U|=%d dictionary %zu (%.1fs)\n", L, N, el());
    fflush(stdout);

    // orthonormal basis of span of given rows; returns residual^2 of t
    auto basis = [&](const std::vector<uint32_t>& idx, std::vector<std::vector<cd>>& B) {
        B.clear();
        for (auto i : idx) {
            std::vector<cd> c(Dc.begin() + i * L, Dc.begin() + (i + 1) * L);
            for (auto& b : B) {
                cd p = 0;
                for (int u = 0; u < L; u++) p += std::conj(b[u]) * c[u];
                for (int u = 0; u < L; u++) c[u] -= p * b[u];
            }
            double nr = 0;
            for (auto& z : c) nr += std::norm(z);
            if (nr < 1e-18) continue;
            nr = std::sqrt(nr);
            for (auto& z : c) z /= nr;
            B.push_back(c);
        }
        std::vector<cd> r = t;
        for (auto& b : B) {
            cd p = 0;
            for (int u = 0; u < L; u++) p += std::conj(b[u]) * r[u];
            for (int u = 0; u < L; u++) r[u] -= p * b[u];
        }
        double s = 0;
        for (auto& z : r) s += std::norm(z);
        return std::make_pair(s, r);
    };

    std::atomic<bool> found{false};
    std::atomic<long> descents{0};
    std::mutex mu;
    double best_global = 1e9;
    unsigned nth = std::max(1u, std::thread::hardware_concurrency());
    auto worker = [&](unsigned seed) {
        std::mt19937_64 rng(seed * 7919 + 17);
        std::vector<std::vector<cd>> B;
        std::vector<cd> tab;
        std::vector<uint32_t> cur(R);
        while (!found && el() < secs) {
            for (auto& c : cur) c = rng() % N;
            double curres = basis(cur, B).first;
            int stale = 0;
            while (!found && stale < 30 && el() < secs) {
                // descent
                bool improved = true;
                while (improved && !found) {
                    improved = false;
                    for (int p = 0; p < R; p++) {
                        std::vector<uint32_t> oth;
                        for (int q = 0; q < R; q++) if (q != p) oth.push_back(cur[q]);
                        auto [res0, r] = basis(oth, B);
                        int nb = B.size();
                        double best = curres; size_t bi = cur[p];
                        // lookup tables: entries of d are LUT[code], so inner products are table sums over codes
                        // tab[0][u][c] = conj(LUT[c]) * r[u];  tab[1+b][u][c] = conj(B_b[u]) * LUT[c]
                        tab.assign((size_t)(nb + 1) * L * 5, cd(0, 0));
                        for (int u = 0; u < L; u++)
                            for (int c = 1; c < 5; c++) {
                                tab[(size_t)u * 5 + c] = std::conj(LUT[c]) * r[u];
                                for (int b = 0; b < nb; b++)
                                    tab[((size_t)(1 + b) * L + u) * 5 + c] = std::conj(B[b][u]) * LUT[c];
                            }
                        for (size_t k = 0; k < N; k++) {
                            const uint8_t* d = &Dcode[k * L];
                            cd dr = 0; double proj = 0;
                            for (int u = 0; u < L; u++) dr += tab[(size_t)u * 5 + d[u]];
                            for (int b = 0; b < nb; b++) {
                                cd p2 = 0;
                                const cd* tb = &tab[(size_t)(1 + b) * L * 5];
                                for (int u = 0; u < L; u++) p2 += tb[(size_t)u * 5 + d[u]];
                                proj += std::norm(p2);
                            }
                            double pd = dn[k] - proj;
                            if (pd < 1e-12) continue;
                            double nr = res0 - std::norm(dr) / pd;
                            if (nr < best - 1e-12) { best = nr; bi = k; }
                        }
                        if (bi != cur[p]) { cur[p] = bi; curres = best; improved = true; }
                    }
                }
                descents++;
                double rel = curres / tn2;
                {
                    std::lock_guard<std::mutex> g(mu);
                    if (rel < best_global) {
                        best_global = rel;
                        printf("  best rel residual %.3e (%.1fs, %ld descents)\n", rel, el(), (long)descents);
                        fflush(stdout);
                    }
                }
                if (rel < 1e-20 && collect) {
                    std::lock_guard<std::mutex> g(mu);
                    auto key = cur;
                    std::sort(key.begin(), key.end());
                    if (seen_sol.insert(key).second) {
                        std::vector<std::vector<cd>> A;
                        for (auto i : key) A.emplace_back(Dc.begin() + i * L, Dc.begin() + (i + 1) * L);
                        auto c = lstsq(A, t);
                        fprintf(out, "SOL %ld\n", nsol++);
                        for (int a = 0; a < R; a++) {
                            fprintf(out, "TERM %u %.17g %.17g %zu\n", key[a], c[a].real(), c[a].imag(), ext[key[a]].size());
                            fprintf(out, "U");
                            for (int j = 0; j < L; j++) fprintf(out, " %d", D[key[a]][j]);
                            fprintf(out, "\n");
                            for (size_t e = 0; e < ext[key[a]].size(); e++) {
                                fprintf(out, "E %d", extf[key[a]][e]);
                                for (auto z : ext[key[a]][e]) fprintf(out, " %d", z);
                                fprintf(out, "\n");
                            }
                        }
                        fflush(out);
                        if (nsol % 20 == 0) { printf("  %ld distinct solutions (%.0fs)\n", nsol, el()); fflush(stdout); }
                    }
                    break;  // restart
                }
                if (rel < 1e-20) {
                    std::lock_guard<std::mutex> g(mu);
                    if (!found) {
                        found = true;
                        printf("FOUND rank %d:\n", R);
                        for (auto i : cur) {
                            printf("  d =");
                            for (int j = 0; j < L; j++) printf(" %d", D[i][j]);
                            printf("\n");
                        }
                    }
                    break;
                }
                // perturb one or two random terms
                auto save = cur; double saveres = curres;
                int np = 1 + rng() % 2;
                for (int z = 0; z < np; z++) cur[rng() % R] = rng() % N;
                curres = basis(cur, B).first;
                (void)save; (void)saveres;
                stale++;
            }
        }
    };
    std::vector<std::thread> th;
    for (unsigned k = 0; k < nth; k++) th.emplace_back(worker, k + 1);
    for (auto& x : th) x.join();
    if (collect) { printf("collected %ld distinct solutions in %.0fs (%ld descents)\n", nsol, el(), (long)descents); fclose(out); }
    else if (!found) printf("not found in %.0fs (%ld descents, best rel residual %.3e)\n", el(), (long)descents, best_global);
    return 0;
}
