// Exact stabilizer-ray scans over Gaussian-integer vectors against the sorted five-qubit
// (or smaller) dictionary of stabdict.py: the same normalization (entries e with e conj(p)
// in {0, |p|^2, i|p|^2, -|p|^2, -i|p|^2} for the first nonzero entry p), the same 3-bit code
// packing (entries 0..15 in lo, 16..31 in hi) and the same hash, with an exact (hi, lo)
// comparison after the binary search. Compile:
//   c++ -O3 -march=native -shared -fPIC -std=c++17 -o librayscan.so rayscan.cpp
// Entry points (C ABI; arrays are int64 unless stated):
//   is_ray(K, N, re, im, dict_h, dict_hi, dict_lo, dict_size, out_bool)
//   scan_pairs(N, tre, tim, A_K, Are, Aim, B_K, Bre, Bim, dict..., max_out, out_i, out_j)
//     -> number of (i, j) with target - A[i] - B[j] a stabilizer ray (first max_out written)
//   scan_triples(N, tre, tim, F2, F3, F4 ..., max_out, out_i2, out_i3, out_i4)
//     -> number of (i2, i3, i4) with target - F2[i2] - F3[i3] - F4[i4] a stabilizer ray
#include <cstdint>
#include <cstdlib>
#include <algorithm>

extern "C" {

static inline uint64_t hash_pair(uint64_t hi, uint64_t lo) {
    return (hi * 0x9E3779B97F4A7C15ULL + lo * 0xC2B2AE3D27D4EB4FULL) + (hi ^ (lo >> 7));
}

// returns 1 if (re, im) (length N <= 32) is a nonzero stabilizer ray
static inline int ray_test(int N, const int64_t* re, const int64_t* im,
                           const uint64_t* dh, const uint64_t* dhi, const uint64_t* dlo, int64_t dsize) {
    int f = -1;
    for (int x = 0; x < N; ++x) if (re[x] != 0 || im[x] != 0) { f = x; break; }
    if (f < 0) return 0;
    int64_t pr = re[f], pi = im[f];
    int64_t n2 = pr * pr + pi * pi;
    uint64_t hi = 0, lo = 0;
    for (int x = 0; x < N; ++x) {
        int64_t er = re[x], ei = im[x];
        uint64_t code;
        if (er == 0 && ei == 0) code = 0;
        else {
            int64_t qr = er * pr + ei * pi;      // Re(e conj p)
            int64_t qi = ei * pr - er * pi;      // Im(e conj p)
            if (qr == n2 && qi == 0) code = 1;
            else if (qr == 0 && qi == n2) code = 2;
            else if (qr == -n2 && qi == 0) code = 3;
            else if (qr == 0 && qi == -n2) code = 4;
            else return 0;
        }
        if (x < 16) lo |= code << (3 * x); else hi |= code << (3 * (x - 16));
    }
    uint64_t h = hash_pair(hi, lo);
    const uint64_t* pos = std::lower_bound(dh, dh + dsize, h);
    for (int off = 0; off < 4 && pos + off < dh + dsize; ++off) {
        int64_t idx = (pos + off) - dh;
        if (dh[idx] != h) break;
        if (dhi[idx] == hi && dlo[idx] == lo) return 1;
    }
    return 0;
}

void is_ray(int64_t K, int N, const int64_t* re, const int64_t* im,
            const uint64_t* dh, const uint64_t* dhi, const uint64_t* dlo, int64_t dsize, uint8_t* out) {
    for (int64_t k = 0; k < K; ++k)
        out[k] = (uint8_t) ray_test(N, re + k * N, im + k * N, dh, dhi, dlo, dsize);
}

int64_t scan_pairs(int N, const int64_t* tre, const int64_t* tim,
                   int64_t AK, const int64_t* Are, const int64_t* Aim,
                   int64_t BK, const int64_t* Bre, const int64_t* Bim,
                   const uint64_t* dh, const uint64_t* dhi, const uint64_t* dlo, int64_t dsize,
                   int64_t max_out, int64_t* out_i, int64_t* out_j) {
    int64_t cnt = 0;
    int64_t rre[32], rim[32], sre[32], sim[32];
    for (int64_t i = 0; i < AK; ++i) {
        for (int x = 0; x < N; ++x) { sre[x] = tre[x] - Are[i * N + x]; sim[x] = tim[x] - Aim[i * N + x]; }
        for (int64_t j = 0; j < BK; ++j) {
            for (int x = 0; x < N; ++x) { rre[x] = sre[x] - Bre[j * N + x]; rim[x] = sim[x] - Bim[j * N + x]; }
            if (ray_test(N, rre, rim, dh, dhi, dlo, dsize)) {
                if (cnt < max_out) { out_i[cnt] = i; out_j[cnt] = j; }
                ++cnt;
            }
        }
    }
    return cnt;
}

int64_t scan_triples(int N, const int64_t* tre, const int64_t* tim,
                     int64_t K2, const int64_t* F2re, const int64_t* F2im,
                     int64_t K3, const int64_t* F3re, const int64_t* F3im,
                     int64_t K4, const int64_t* F4re, const int64_t* F4im,
                     const uint64_t* dh, const uint64_t* dhi, const uint64_t* dlo, int64_t dsize,
                     int64_t max_out, int64_t* o2, int64_t* o3, int64_t* o4) {
    int64_t cnt = 0;
    int64_t t2re[32], t2im[32], t3re[32], t3im[32], rre[32], rim[32];
    for (int64_t i2 = 0; i2 < K2; ++i2) {
        for (int x = 0; x < N; ++x) { t2re[x] = tre[x] - F2re[i2 * N + x]; t2im[x] = tim[x] - F2im[i2 * N + x]; }
        for (int64_t i3 = 0; i3 < K3; ++i3) {
            for (int x = 0; x < N; ++x) { t3re[x] = t2re[x] - F3re[i3 * N + x]; t3im[x] = t2im[x] - F3im[i3 * N + x]; }
            for (int64_t i4 = 0; i4 < K4; ++i4) {
                for (int x = 0; x < N; ++x) { rre[x] = t3re[x] - F4re[i4 * N + x]; rim[x] = t3im[x] - F4im[i4 * N + x]; }
                if (ray_test(N, rre, rim, dh, dhi, dlo, dsize)) {
                    if (cnt < max_out) { o2[cnt] = i2; o3[cnt] = i3; o4[cnt] = i4; }
                    ++cnt;
                }
            }
        }
    }
    return cnt;
}


// One-parameter proportionality scan (case B2 without invisible terms). Rows of the left
// table: pairs (uL[i], dL[i]); rows of the right table: (uR[j], dR[j]). Reports every (i, j)
// with u = uL[i] + uR[j] proportional to d = dL[i] + dR[j], d != 0, u != 0 (exact: cross
// multiplication at the first nonzero entry of d). Gaussian integers as (re, im) int64.
int64_t scan_prop(int N, int64_t LK, const int64_t* uLre, const int64_t* uLim, const int64_t* dLre, const int64_t* dLim,
                  int64_t RK, const int64_t* uRre, const int64_t* uRim, const int64_t* dRre, const int64_t* dRim,
                  int64_t max_out, int64_t* out_i, int64_t* out_j) {
    int64_t cnt = 0;
    int64_t ure[32], uim[32], dre[32], dim[32];
    for (int64_t i = 0; i < LK; ++i) {
        const int64_t* a_re = uLre + i * N; const int64_t* a_im = uLim + i * N;
        const int64_t* b_re = dLre + i * N; const int64_t* b_im = dLim + i * N;
        for (int64_t j = 0; j < RK; ++j) {
            const int64_t* c_re = uRre + j * N; const int64_t* c_im = uRim + j * N;
            const int64_t* e_re = dRre + j * N; const int64_t* e_im = dRim + j * N;
            int f = -1;
            for (int x = 0; x < N; ++x) {
                dre[x] = b_re[x] + e_re[x]; dim[x] = b_im[x] + e_im[x];
                if (f < 0 && (dre[x] != 0 || dim[x] != 0)) f = x;
            }
            if (f < 0) continue;
            int64_t pr = dre[f], pi = dim[f];
            int64_t ur0 = a_re[f] + c_re[f], ui0 = a_im[f] + c_im[f];
            bool ok = true, nz = false;
            for (int x = 0; x < N && ok; ++x) {
                ure[x] = a_re[x] + c_re[x]; uim[x] = a_im[x] + c_im[x];
                if (ure[x] != 0 || uim[x] != 0) nz = true;
                // u[x] * d[f] == u[f] * d[x]
                int64_t l_re = ure[x] * pr - uim[x] * pi, l_im = ure[x] * pi + uim[x] * pr;
                int64_t r_re = ur0 * dre[x] - ui0 * dim[x], r_im = ur0 * dim[x] + ui0 * dre[x];
                if (l_re != r_re || l_im != r_im) ok = false;
            }
            if (ok && nz) {
                if (cnt < max_out) { out_i[cnt] = i; out_j[cnt] = j; }
                ++cnt;
            }
        }
    }
    return cnt;
}

}
