// Round 22: junk-relaxed rank of T^{(x)m}, exact test for rank <= 3 (C++ port of junkrank.py).
// Target: t(x) = w^{|x|} on U = {x : |x| not in W}; dictionary = all m-qubit stabilizer states restricted to U,
// deduplicated projectively. r<=1: t || d. r<=2: collisions of q(d) = d - <e1,d> e1.
// r<=3: d1 over S_m-orbit representatives, collisions of q projected off q(d1); every hit re-verified by least squares.
// Build: clang++ -O3 -march=native -std=c++17 -pthread junkrank.cpp -o junkrank
// Run:   ./junkrank m w1 [w2 ...]     (W = {w1, w2, ...}; use "-" for W = {})
#include <algorithm>
#include <array>
#include <atomic>
#include <chrono>
#include <complex>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <mutex>
#include <numeric>
#include <set>
#include <string>
#include <thread>
#include <unordered_map>
#include <vector>

using cd = std::complex<double>;
using Code = std::vector<uint8_t>;  // 0 -> 0, c in 1..4 -> i^(c-1)

static int M, NN;

static void enum_stabilizers(std::vector<Code>& out) {
    int n = M;
    for (int k = 0; k <= n; k++) {
        std::vector<int> piv(k);
        // iterate pivot sets
        std::vector<int> sel(n, 0);
        std::fill(sel.begin(), sel.begin() + k, 1);
        std::sort(sel.begin(), sel.end());
        do {
            piv.clear();
            for (int i = 0; i < n; i++) if (sel[i]) piv.push_back(i);
            std::vector<std::vector<int>> fr(k);
            int nfree = 0;
            for (int a = 0; a < k; a++) {
                for (int j = piv[a] + 1; j < n; j++)
                    if (!sel[j]) fr[a].push_back(j);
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
                for (int y = 1; y < (1 << k); y++) {
                    int low = __builtin_ctz(y);
                    span[y] = span[y ^ (1 << low)] ^ G[low];
                }
                for (int sh = 0; sh < (1 << nonpiv.size()); sh++) {
                    int x0 = 0;
                    for (size_t t = 0; t < nonpiv.size(); t++) if (sh >> t & 1) x0 |= 1 << nonpiv[t];
                    long nc = 1L << (2 * k);
                    for (long c = 0; c < nc; c++) {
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

// least-squares residual of t in span of cols
static double residual(const std::vector<cd>& t, const std::vector<std::vector<cd>>& cols) {
    // Gram-Schmidt
    std::vector<std::vector<cd>> B;
    for (auto c : cols) {
        for (auto& b : B) {
            cd p = 0;
            for (size_t u = 0; u < c.size(); u++) p += std::conj(b[u]) * c[u];
            for (size_t u = 0; u < c.size(); u++) c[u] -= p * b[u];
        }
        double nr = 0;
        for (auto& z : c) nr += std::norm(z);
        nr = std::sqrt(nr);
        if (nr < 1e-9) continue;
        for (auto& z : c) z /= nr;
        B.push_back(c);
    }
    auto r = t;
    for (auto& b : B) {
        cd p = 0;
        for (size_t u = 0; u < r.size(); u++) p += std::conj(b[u]) * r[u];
        for (size_t u = 0; u < r.size(); u++) r[u] -= p * b[u];
    }
    double nr = 0;
    for (auto& z : r) nr += std::norm(z);
    return std::sqrt(nr);
}

// projective hash of a complex vector; returns false if (near) zero
static bool pkey(const cd* q, int L, uint64_t& h, std::vector<int64_t>* full = nullptr) {
    int f = -1;
    for (int u = 0; u < L; u++) if (std::abs(q[u]) > 1e-6) { f = u; break; }
    if (f < 0) return false;
    cd inv = 1.0 / q[f];
    h = 1469598103934665603ULL;
    if (full) full->clear();
    for (int u = 0; u < L; u++) {
        cd z = q[u] * inv;
        int64_t a = llround(z.real() * 1e6), b = llround(z.imag() * 1e6);
        h = (h ^ (uint64_t)a) * 1099511628211ULL;
        h = (h ^ (uint64_t)b) * 1099511628211ULL;
        if (full) { full->push_back(a); full->push_back(b); }
    }
    return true;
}

int main(int argc, char** argv) {
    if (argc < 3) { fprintf(stderr, "usage: junkrank m w1 [w2 ...] | junkrank m -\n"); return 1; }
    M = atoi(argv[1]);
    NN = 1 << M;
    std::set<int> W;
    for (int a = 2; a < argc; a++) if (std::string(argv[a]) != "-") W.insert(atoi(argv[a]));
    auto T0 = std::chrono::steady_clock::now();
    auto el = [&]() { return std::chrono::duration<double>(std::chrono::steady_clock::now() - T0).count(); };

    std::vector<Code> S;
    enum_stabilizers(S);
    printf("m=%d: %zu stabilizer states (%.1fs)\n", M, S.size(), el());
    fflush(stdout);

    std::vector<int> U;
    for (int x = 0; x < NN; x++) if (!W.count(__builtin_popcount(x))) U.push_back(x);
    int L = U.size();
    std::vector<int> posU(NN, -1);
    for (int j = 0; j < L; j++) posU[U[j]] = j;

    // restrict + canon + dedupe
    std::vector<Code> D;
    {
        std::vector<Code> R;
        R.reserve(S.size());
        for (auto& s : S) {
            Code v(L);
            bool nz = false;
            for (int j = 0; j < L; j++) { v[j] = s[U[j]]; nz |= v[j] != 0; }
            if (!nz) continue;
            canon(v);
            R.push_back(std::move(v));
        }
        std::vector<Code>().swap(S);
        std::sort(R.begin(), R.end());
        R.erase(std::unique(R.begin(), R.end()), R.end());
        D.swap(R);
    }
    size_t N = D.size();
    printf("W={");
    for (int w : W) printf(" %d", w);
    printf(" }: |U|=%d, dictionary %zu (%.1fs)\n", L, N, el());
    fflush(stdout);

    const cd w8 = std::polar(1.0, M_PI / 4);
    std::vector<cd> t(L);
    for (int j = 0; j < L; j++) t[j] = std::pow(w8, __builtin_popcount(U[j]));
    double tn = 0;
    for (auto& z : t) tn += std::norm(z);
    std::vector<cd> e1(L);
    for (int j = 0; j < L; j++) e1[j] = t[j] / std::sqrt(tn);

    std::vector<cd> Dc(N * L), Q(N * L);
    for (size_t i = 0; i < N; i++)
        for (int j = 0; j < L; j++) Dc[i * L + j] = LUT[D[i][j]];
    auto col = [&](size_t i) { return std::vector<cd>(Dc.begin() + i * L, Dc.begin() + (i + 1) * L); };

    // r = 1
    for (size_t i = 0; i < N; i++) {
        if (residual(t, {col(i)}) < 1e-8) { printf("RANK 1: %zu\n", i); return 0; }
    }
    for (size_t i = 0; i < N; i++) {
        cd p = 0;
        for (int j = 0; j < L; j++) p += std::conj(e1[j]) * Dc[i * L + j];
        for (int j = 0; j < L; j++) Q[i * L + j] = Dc[i * L + j] - p * e1[j];
    }
    // r = 2
    {
        std::vector<std::pair<uint64_t, uint32_t>> keys;
        keys.reserve(N);
        for (size_t i = 0; i < N; i++) {
            uint64_t h;
            if (pkey(&Q[i * L], L, h)) keys.push_back({h, (uint32_t)i});
        }
        std::sort(keys.begin(), keys.end());
        for (size_t a = 0; a + 1 < keys.size(); a++) {
            for (size_t b = a + 1; b < keys.size() && keys[b].first == keys[a].first; b++) {
                if (residual(t, {col(keys[a].second), col(keys[b].second)}) < 1e-8) {
                    printf("RANK 2: %u %u\n", keys[a].second, keys[b].second);
                    return 0;
                }
            }
        }
        printf("rank > 2 (%.1fs)\n", el());
        fflush(stdout);
    }

    // S_m orbit representatives
    std::vector<std::vector<int>> perms;
    {
        std::vector<int> p(M);
        std::iota(p.begin(), p.end(), 0);
        do {
            std::vector<int> pm(L);
            for (int j = 0; j < L; j++) {
                int x = U[j], y = 0;
                for (int i = 0; i < M; i++) if (x >> i & 1) y |= 1 << p[i];
                pm[j] = posU[y];
            }
            perms.push_back(pm);
        } while (std::next_permutation(p.begin(), p.end()));
    }
    std::vector<uint32_t> reps;
    {
        std::vector<char> seen(N, 0);
        for (size_t i = 0; i < N; i++) {
            if (seen[i]) continue;
            reps.push_back(i);
            for (auto& pm : perms) {
                Code img(L);
                for (int j = 0; j < L; j++) img[pm[j]] = D[i][j];
                canon(img);
                auto it = std::lower_bound(D.begin(), D.end(), img);
                if (it != D.end() && *it == img) seen[it - D.begin()] = 1;
            }
        }
    }
    printf("%zu orbit representatives (%.1fs)\n", reps.size(), el());
    fflush(stdout);

    // r = 3
    unsigned nth = std::max(1u, std::thread::hardware_concurrency());
    std::atomic<size_t> next{0}, done{0};
    std::atomic<bool> found{false};
    std::mutex mu;
    auto worker = [&]() {
        std::vector<std::pair<uint64_t, uint32_t>> keys;
        keys.reserve(N);
        std::vector<cd> e2(L), buf(L);
        std::vector<int64_t> fa, fb;
        while (!found) {
            size_t r = next++;
            if (r >= reps.size()) break;
            size_t i = reps[r];
            double nq = 0;
            for (int j = 0; j < L; j++) nq += std::norm(Q[i * L + j]);
            nq = std::sqrt(nq);
            if (nq < 1e-9) continue;
            for (int j = 0; j < L; j++) e2[j] = Q[i * L + j] / nq;
            keys.clear();
            for (size_t k = 0; k < N; k++) {
                const cd* q = &Q[k * L];
                cd p = 0;
                for (int j = 0; j < L; j++) p += std::conj(e2[j]) * q[j];
                for (int j = 0; j < L; j++) buf[j] = q[j] - p * e2[j];
                uint64_t h;
                if (pkey(buf.data(), L, h)) keys.push_back({h, (uint32_t)k});
            }
            std::sort(keys.begin(), keys.end());
            for (size_t a = 0; a + 1 < keys.size() && !found; a++) {
                for (size_t b = a + 1; b < keys.size() && keys[b].first == keys[a].first; b++) {
                    if (residual(t, {col(i), col(keys[a].second), col(keys[b].second)}) < 1e-8) {
                        std::lock_guard<std::mutex> g(mu);
                        if (!found) {
                            found = true;
                            printf("RANK 3: %zu %u %u\n", i, keys[a].second, keys[b].second);
                            for (auto idx : {(uint32_t)i, keys[a].second, keys[b].second}) {
                                printf("  d =");
                                for (int j = 0; j < L; j++) printf(" %d", D[idx][j]);
                                printf("\n");
                            }
                        }
                        break;
                    }
                }
            }
            size_t d = ++done;
            if (d % 500 == 0) {
                std::lock_guard<std::mutex> g(mu);
                printf("  %zu/%zu reps (%.1fs)\n", d, reps.size(), el());
                fflush(stdout);
            }
        }
    };
    std::vector<std::thread> th;
    for (unsigned k = 0; k < nth; k++) th.emplace_back(worker);
    for (auto& x : th) x.join();
    if (!found) printf("rank > 3 (%.1fs)\n", el());
    return 0;
}
