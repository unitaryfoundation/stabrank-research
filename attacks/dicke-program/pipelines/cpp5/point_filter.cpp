// First-point filter for the rank-5 stages B and C (NOTES.md 8.15): the slice
// equation at one point of F_2^3 for r terms with option tables and a
// coefficient family with kappa = 0, 1, or 2 parameters, decided exactly
// modulo p = 65521 over all 65^r option combinations, returning the number of
// solutions (up to a cap) and the first few combos. A cover with no solution
// at the point carries no decomposition (a necessary condition over Q(i)
// reduces to F_p); the Python matchers decide the survivors.
//
//   int point_filter(int r, int kappa, const int32_t* opts /* r*65*16, mod p */,
//                    const int32_t* d0 /* r */, const int32_t* K /* r*kappa */,
//                    const int32_t* rhs /* 16 */, int64_t cap, uint64_t seed,
//                    int32_t* combos_out /* cap*r */, int64_t* n_out);
//
// Method. Terms are split into a left side (the two with the largest option
// counts... all 65 here) and a right side; for every side the partial sums
// u_S = sum d0_i w_i (left side minus rhs) and v_{S,j} = sum K_ij w_i are
// formed, projected on three random functionals. kappa = 0: hash join on the
// functional triple of u (u_L = -u_R). kappa = 1: u || v on the functionals,
// i.e. the three 2 x 2 minors of (f(u), f(v)) vanish; the minors are bilinear
// in the sides, so for every left entry the right entries are scanned with a
// few multiply-adds each. kappa = 2: the 3 x 3 determinant of (f(u), f(v1),
// f(v2)) vanishes, expanded by Laplace into left and right features (the
// generic 20-feature product). Every candidate of the projected test is then
// decided on the full 16 coordinates mod p: u in span(v_1, .., v_kappa) by
// elimination. Returns 0 on success, 1 on a bad argument.
#include <cstdint>
#include <cstring>
#include <random>
#include <vector>
#include <unordered_map>
#include <algorithm>

namespace {
constexpr int64_t P = 65521;
constexpr int DIM = 16;
constexpr int NOPT = 65;

inline int64_t md(int64_t x) { x %= P; return x < 0 ? x + P : x; }

int64_t inv_mod(int64_t a) {
    a = md(a);
    int64_t res = 1, e = P - 2, b = a;
    while (e) { if (e & 1) res = res * b % P; b = b * b % P; e >>= 1; }
    return res;
}

// exact test on the full coordinates: u in span(v_1..v_k) mod p
bool in_span(const int64_t* u, const int64_t* v, int k) {
    // v is k x DIM; Gaussian elimination on [v; u]
    int64_t M[3][DIM];
    for (int j = 0; j < k; ++j) for (int c = 0; c < DIM; ++c) M[j][c] = md(v[j * DIM + c]);
    int64_t uu[DIM];
    for (int c = 0; c < DIM; ++c) uu[c] = md(u[c]);
    int rank = 0;
    for (int c = 0; c < DIM && rank < k; ++c) {
        int piv = -1;
        for (int j = rank; j < k; ++j) if (M[j][c]) { piv = j; break; }
        if (piv < 0) continue;
        if (piv != rank) for (int cc = 0; cc < DIM; ++cc) std::swap(M[piv][cc], M[rank][cc]);
        int64_t iv = inv_mod(M[rank][c]);
        for (int cc = 0; cc < DIM; ++cc) M[rank][cc] = M[rank][cc] * iv % P;
        for (int j = 0; j < k; ++j) if (j != rank && M[j][c]) {
            int64_t f = M[j][c];
            for (int cc = 0; cc < DIM; ++cc) M[j][cc] = md(M[j][cc] - f * M[rank][cc]);
        }
        // eliminate from u
        if (uu[c]) { int64_t f = uu[c]; for (int cc = 0; cc < DIM; ++cc) uu[cc] = md(uu[cc] - f * M[rank][cc]); }
        ++rank;
    }
    for (int c = 0; c < DIM; ++c) if (uu[c]) return false;
    return true;
}

struct Side {
    std::vector<int> terms;
    int64_t n = 1;
    std::vector<int64_t> fu;      // n x 3
    std::vector<int64_t> fv;      // n x 3 x kappa
};

}  // namespace

extern "C" int point_filter(int r, int kappa, const int32_t* opts, const int32_t* d0, const int32_t* K,
                            const int32_t* rhs, int64_t cap, uint64_t seed, int32_t* combos_out, int64_t* n_out) {
    if (r < 2 || r > 6 || kappa < 0 || kappa > 2) return 1;
    std::mt19937_64 rng(seed);
    int64_t f[3][DIM];
    for (int a = 0; a < 3; ++a) for (int c = 0; c < DIM; ++c) f[a][c] = 1 + (int64_t)(rng() % (P - 1));
    // per term and option: functional values of d0_i w and K_ij w
    // fu_t[o][a], fv_t[o][a][j]
    std::vector<int64_t> fu_t((size_t)r * NOPT * 3), fv_t((size_t)r * NOPT * 3 * (kappa ? kappa : 1));
    for (int i = 0; i < r; ++i) for (int o = 0; o < NOPT; ++o) {
        const int32_t* w = opts + ((size_t)i * NOPT + o) * DIM;
        for (int a = 0; a < 3; ++a) {
            int64_t s = 0;
            for (int c = 0; c < DIM; ++c) s = (s + f[a][c] * w[c]) % P;
            fu_t[((size_t)i * NOPT + o) * 3 + a] = s * md(d0[i]) % P;
            for (int j = 0; j < kappa; ++j)
                fv_t[(((size_t)i * NOPT + o) * 3 + a) * kappa + j] = s * md(K[i * kappa + j]) % P;
        }
    }
    int64_t frhs[3];
    for (int a = 0; a < 3; ++a) { int64_t s = 0; for (int c = 0; c < DIM; ++c) s = (s + f[a][c] * rhs[c]) % P; frhs[a] = s; }
    // sides: left = terms 0..1, right = the rest (r - 2 terms)
    Side L, R;
    for (int i = 0; i < r; ++i) (i < 2 ? L : R).terms.push_back(i);
    auto build = [&](Side& S, bool left) {
        S.n = 1;
        for (int i : S.terms) S.n *= NOPT;
        S.fu.assign((size_t)S.n * 3, 0);
        if (kappa) S.fv.assign((size_t)S.n * 3 * kappa, 0);
        std::vector<int> idx(S.terms.size(), 0);
        for (int64_t e = 0; e < S.n; ++e) {
            int64_t q = e;
            for (int t = (int)S.terms.size() - 1; t >= 0; --t) { idx[t] = (int)(q % NOPT); q /= NOPT; }
            for (int a = 0; a < 3; ++a) {
                int64_t s = left ? md(-frhs[a]) : 0;
                for (size_t t = 0; t < S.terms.size(); ++t)
                    s = (s + fu_t[((size_t)S.terms[t] * NOPT + idx[t]) * 3 + a]) % P;
                S.fu[(size_t)e * 3 + a] = s;
                for (int j = 0; j < kappa; ++j) {
                    int64_t v = 0;
                    for (size_t t = 0; t < S.terms.size(); ++t)
                        v = (v + fv_t[(((size_t)S.terms[t] * NOPT + idx[t]) * 3 + a) * kappa + j]) % P;
                    S.fv[((size_t)e * 3 + a) * kappa + j] = v;
                }
            }
        }
    };
    build(L, true);
    build(R, false);
    // candidate decision on the full coordinates
    std::vector<int64_t> u(DIM), v((size_t)DIM * (kappa ? kappa : 1));
    int64_t found = 0;
    auto decide = [&](int64_t eL, int64_t eR) {
        int combo[6];
        int64_t q = eL;
        for (int t = (int)L.terms.size() - 1; t >= 0; --t) { combo[L.terms[t]] = (int)(q % NOPT); q /= NOPT; }
        q = eR;
        for (int t = (int)R.terms.size() - 1; t >= 0; --t) { combo[R.terms[t]] = (int)(q % NOPT); q /= NOPT; }
        for (int c = 0; c < DIM; ++c) { u[c] = md(-rhs[c]); for (int j = 0; j < kappa; ++j) v[j * DIM + c] = 0; }
        for (int i = 0; i < r; ++i) {
            const int32_t* w = opts + ((size_t)i * NOPT + combo[i]) * DIM;
            for (int c = 0; c < DIM; ++c) {
                u[c] = md(u[c] + (int64_t)md(d0[i]) * w[c]);
                for (int j = 0; j < kappa; ++j) v[j * DIM + c] = md(v[j * DIM + c] + (int64_t)md(K[i * kappa + j]) * w[c]);
            }
        }
        bool ok;
        if (kappa == 0) { ok = true; for (int c = 0; c < DIM; ++c) if (u[c]) { ok = false; break; } }
        else ok = in_span(u.data(), v.data(), kappa);
        if (ok) {
            if (found < cap) for (int i = 0; i < r; ++i) combos_out[found * r + i] = combo[i];
            ++found;
        }
    };
    if (kappa == 0) {
        // hash join on the right triples: need fu_L = -fu_R
        std::unordered_map<uint64_t, std::vector<int64_t>> table;
        table.reserve((size_t)R.n * 2);
        for (int64_t e = 0; e < R.n; ++e) {
            uint64_t key = (uint64_t)md(-R.fu[e * 3]) * P * P + (uint64_t)md(-R.fu[e * 3 + 1]) * P + (uint64_t)md(-R.fu[e * 3 + 2]);
            table[key].push_back(e);
        }
        for (int64_t a = 0; a < L.n; ++a) {
            uint64_t key = (uint64_t)L.fu[a * 3] * P * P + (uint64_t)L.fu[a * 3 + 1] * P + (uint64_t)L.fu[a * 3 + 2];
            auto it = table.find(key);
            if (it == table.end()) continue;
            for (int64_t b : it->second) decide(a, b);
        }
    } else if (kappa == 1) {
        // cross(fu, fv) = 0 with fu = fu_L + fu_R, fv = fv_L + fv_R (3 bilinear equations)
        for (int64_t a = 0; a < L.n; ++a) {
            const int64_t uL0 = L.fu[a * 3], uL1 = L.fu[a * 3 + 1], uL2 = L.fu[a * 3 + 2];
            const int64_t vL0 = L.fv[a * 3], vL1 = L.fv[a * 3 + 1], vL2 = L.fv[a * 3 + 2];
            const int64_t* ru = R.fu.data();
            const int64_t* rv = R.fv.data();
            for (int64_t b = 0; b < R.n; ++b, ru += 3, rv += 3) {
                const int64_t u0 = uL0 + ru[0], u1 = uL1 + ru[1], u2 = uL2 + ru[2];
                const int64_t v0 = vL0 + rv[0], v1 = vL1 + rv[1], v2 = vL2 + rv[2];
                if ((u0 * v1 - u1 * v0) % P) continue;
                if ((u0 * v2 - u2 * v0) % P) continue;
                if ((u1 * v2 - u2 * v1) % P) continue;
                decide(a, b);
            }
        }
    } else {
        // det(fu, fv1, fv2) = 0: Laplace expansion along the first column of the 3 x 3 matrix
        // columns (u, v1, v2); det = sum_a u_a * C_a with C_a the cofactor of (v1, v2) rows != a.
        // u_a = uL_a + uR_a and C_a bilinear in (vL, vR): expand C_a = M_a(vL+vR) = M_a(vL) + M_a(vR) + cross terms.
        // Simplest exact route: evaluate directly per pair (9 multiplies).
        for (int64_t a = 0; a < L.n; ++a) {
            const int64_t* lu = &L.fu[a * 3];
            const int64_t* lv = &L.fv[a * 6];
            const int64_t* ru = R.fu.data();
            const int64_t* rv = R.fv.data();
            for (int64_t b = 0; b < R.n; ++b, ru += 3, rv += 6) {
                const int64_t u0 = (lu[0] + ru[0]) % P, u1 = (lu[1] + ru[1]) % P, u2 = (lu[2] + ru[2]) % P;
                const int64_t p0 = (lv[0] + rv[0]) % P, p1 = (lv[2] + rv[2]) % P, p2 = (lv[4] + rv[4]) % P;   // v1 components
                const int64_t q0 = (lv[1] + rv[1]) % P, q1 = (lv[3] + rv[3]) % P, q2 = (lv[5] + rv[5]) % P;   // v2 components
                const int64_t c0 = (p1 * q2 - p2 * q1) % P, c1 = (p2 * q0 - p0 * q2) % P, c2 = (p0 * q1 - p1 * q0) % P;
                if ((u0 * c0 + u1 * c1 + u2 * c2) % P) continue;
                decide(a, b);
            }
        }
    }
    *n_out = found;
    return 0;
}
