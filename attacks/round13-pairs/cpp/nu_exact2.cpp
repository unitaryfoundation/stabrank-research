// nu_exact: exact decision of nu(A) <= k (A a sum of at most k units) for k <= 4, by
//   cheap set (exact, recursive)  ->  vocabulary of units whose agreement subgroup lies in the cheap set
//   ->  exact search for A in the span of k vocabulary rays (collision of projected rays).
// Symmetry: elements of Aut(T^n) = S_n x <C_i> x <K> that fix the chain of projections are transported into the
// current picture and used for orbit representatives of the cheap set and of v_1 (sound for any subset).
//
// usage: nu_exact n k            decide nu(T^n) <= k with the full symmetry group
//        nu_exact n k classes    for every class (Q,sigma) of signed n-qubit Paulis decide nu(Pi_{-sigma Q}T^n) <= k-1
//                                exactly (with Stab(Q) symmetry), report the true cheap set and its vocabulary size
//        nu_exact n k class NAME same for one class (NAME like +IIIIZZ)
//        nu_exact n k top NAME... skip the class computations: take the listed classes as the TRUE ones (from recorded verdicts)
//        nu_exact 7 5 zwitness   explicit 4-unit witness for the class +IIIZZZZ: (odd part of T^4 = 2 stabilizer states) (x) (T^3 = 2 units),
//                                each product checked to be a unit in the 6-qubit picture and the span checked exactly
// data: $RANK_DATA_DIR/{E.bin, units2.bin, units3.bin, units4.bin}
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <cmath>
#include <complex>
#include <vector>
#include <string>
#include <algorithm>
#include <unordered_set>
#include <unordered_map>
#include <chrono>
#include <random>
using namespace std;
typedef complex<double> cd;
typedef uint32_t u32;
typedef uint64_t u64;
static const double SQ2 = sqrt(2.0);
static string DATA;
static const cd W = polar(1.0, M_PI / 4), WB = conj(W);
static const cd LAMS[4] = {cd(1, 0), cd(0, 1), cd(-1, 0), cd(0, -1)};
static auto T0 = chrono::steady_clock::now();
static double secs() { return chrono::duration<double>(chrono::steady_clock::now() - T0).count(); }
// in-process memory cap (NU_CAP_MB, default 4000): current footprint via mach; exit code 3 and a MEMORY CAP line on stdout
#include <mach/mach.h>
static double CAP_MB = 4000;
static double mem_mb() { task_vm_info_data_t info; mach_msg_type_number_t cnt = TASK_VM_INFO_COUNT; if (task_info(mach_task_self(), TASK_VM_INFO, (task_info_t)&info, &cnt) != KERN_SUCCESS) return 0; return info.phys_footprint / 1048576.0; }
static void mem_guard(const char* where, double extra_mb = 0) {
    double m = mem_mb();
    if (m + extra_mb > CAP_MB) { printf("MEMORY CAP: %.0f MB in use + %.0f MB requested > %.0f MB at %s  [%.0fs]\n", m, extra_mb, CAP_MB, where, secs()); fflush(stdout); exit(3); }
}

// ---------------------------------------------------------------- Paulis
struct SP { u32 x, z; int s; };
static inline int pc(u32 v) { return __builtin_popcount(v); }
static inline bool commute(u32 x1, u32 z1, u32 x2, u32 z2) { return ((pc(x1 & z2) + pc(z1 & x2)) & 1) == 0; }
static inline SP smul(const SP& p, const SP& q) {
    int e = (pc(p.x & p.z) + pc(q.x & q.z) + 2 * pc(p.z & q.x) - pc((p.x ^ q.x) & (p.z ^ q.z)));
    e = ((e % 4) + 4) % 4;
    if (e & 1) { fprintf(stderr, "smul: non-commuting\n"); exit(1); }
    return SP{p.x ^ q.x, p.z ^ q.z, p.s * q.s * (e == 0 ? 1 : -1)};
}
static inline u32 sidx(int n, const SP& p) { return ((((p.x << n) | p.z)) << 1) | (p.s < 0 ? 1u : 0u); }
static inline SP from_sidx(int n, u32 i) { u32 xz = i >> 1; return SP{xz >> n, xz & ((1u << n) - 1), (i & 1) ? -1 : 1}; }
static string pname(int n, u32 x, u32 z) { string s; for (int i = 0; i < n; i++) { int b = n - 1 - i; s += "IXZY"[((x >> b) & 1) + 2 * ((z >> b) & 1)]; } return s; }
static bool parse_pauli(const string& s, int n, SP& p) {
    if ((int)s.size() != n + 1) return false;
    p.s = s[0] == '-' ? -1 : 1; p.x = p.z = 0;
    for (int i = 0; i < n; i++) { char c = s[i + 1]; int b = n - 1 - i; if (c == 'X' || c == 'Y') p.x |= 1u << b; if (c == 'Z' || c == 'Y') p.z |= 1u << b; }
    return true;
}

// ---------------------------------------------------------------- Clifford U_Q (as in rank4lib.clifford_to_Zlast)
struct Recipe { int n; vector<int> supp; vector<int> gate; int swap_a, swap_b; };
static Recipe recipe(int n, u32 x, u32 z) {
    Recipe r; r.n = n; r.gate.assign(n, 0);
    for (int i = 0; i < n; i++) { int b = n - 1 - i; int xi = (x >> b) & 1, zi = (z >> b) & 1; if (xi || zi) { r.supp.push_back(i); r.gate[i] = zi && !xi ? 0 : (xi && !zi ? 1 : 2); } }
    r.swap_a = r.supp.back(); r.swap_b = n - 1; return r;
}
static inline u32 permute_index(const Recipe& r, u32 y) {
    int n = r.n;
    for (size_t j = 0; j + 1 < r.supp.size(); j++) { int c = n - 1 - r.supp[j], t = n - 1 - r.supp[j + 1]; if ((y >> c) & 1) y ^= (1u << t); }
    if (r.swap_a != r.swap_b) { int a = n - 1 - r.swap_a, b = n - 1 - r.swap_b; u32 va = (y >> a) & 1, vb = (y >> b) & 1; if (va != vb) y ^= (1u << a) | (1u << b); }
    return y;
}
static inline u32 permute_index_inv(const Recipe& r, u32 y) {   // inverse permutation
    int n = r.n;
    if (r.swap_a != r.swap_b) { int a = n - 1 - r.swap_a, b = n - 1 - r.swap_b; u32 va = (y >> a) & 1, vb = (y >> b) & 1; if (va != vb) y ^= (1u << a) | (1u << b); }
    for (size_t j = r.supp.size() - 1; j >= 1; j--) { int c = n - 1 - r.supp[j - 1], t = n - 1 - r.supp[j]; if ((y >> c) & 1) y ^= (1u << t); }
    return y;
}
static void apply_locals(const Recipe& r, cd* v, bool inverse) {
    int n = r.n; u32 d = 1u << n;
    for (int i : r.supp) {
        int g = r.gate[i]; if (g == 0) continue; int b = n - 1 - i;
        for (u32 y = 0; y < d; y++) if (!((y >> b) & 1)) {
            u32 y1 = y | (1u << b); cd v0 = v[y], v1 = v[y1];
            if (g == 1) { v[y] = (v0 + v1) / SQ2; v[y1] = (v0 - v1) / SQ2; }
            else if (!inverse) { v[y] = (v0 - cd(0, 1) * v1) / SQ2; v[y1] = (v0 + cd(0, 1) * v1) / SQ2; }      // H S^dag
            else { v[y] = (v0 + v1) / SQ2; v[y1] = (cd(0, 1) * v0 - cd(0, 1) * v1) / SQ2; }                        // S H
        }
    }
}
// A = eps-slice of U_Q psi
static void project(const cd* psi, int n, u32 x, u32 z, int eps, cd* A) {
    Recipe r = recipe(n, x, z); u32 d = 1u << n;
    vector<cd> t(psi, psi + d), t2(d);
    apply_locals(r, t.data(), false);
    for (u32 y = 0; y < d; y++) t2[permute_index(r, y)] = t[y];
    u32 beta = eps == 1 ? 0 : 1;
    for (u32 y = 0; y < d; y++) if ((y & 1) == beta) A[y >> 1] = t2[y];
}
// psi = U_Q^dag (A (x) |beta>)
static void unproject(const cd* A, int n, u32 x, u32 z, int eps, cd* psi) {
    Recipe r = recipe(n, x, z); u32 d = 1u << n;
    vector<cd> t2(d, cd(0, 0)), t(d);
    u32 beta = eps == 1 ? 0 : 1;
    for (u32 y = 0; y < d; y++) if ((y & 1) == beta) t2[y] = A[y >> 1];
    for (u32 y = 0; y < d; y++) t[y] = t2[permute_index(r, y)];
    apply_locals(r, t.data(), true);
    memcpy(psi, t.data(), d * sizeof(cd));
}
static SP conj_pauli(const Recipe& r, SP p) {
    int n = r.n;
    for (int i : r.supp) {
        int g = r.gate[i]; if (g == 0) continue; int b = n - 1 - i; int xi = (p.x >> b) & 1, zi = (p.z >> b) & 1;
        if (!xi && !zi) continue; int nx, nz;
        if (g == 1) { nx = zi; nz = xi; if (xi && zi) p.s = -p.s; }
        else { if (xi && !zi) { nx = 1; nz = 1; } else if (xi && zi) { nx = 0; nz = 1; } else { nx = 1; nz = 0; } }
        p.x = (p.x & ~(1u << b)) | (u32(nx) << b); p.z = (p.z & ~(1u << b)) | (u32(nz) << b);
    }
    int e = pc(p.x & p.z);
    for (size_t j = 0; j + 1 < r.supp.size(); j++) { int c = n - 1 - r.supp[j], t = n - 1 - r.supp[j + 1]; u32 xc = (p.x >> c) & 1, zt = (p.z >> t) & 1; p.x ^= xc << t; p.z ^= zt << c; }
    if (r.swap_a != r.swap_b) { int a = n - 1 - r.swap_a, b = n - 1 - r.swap_b; u32 xa = (p.x >> a) & 1, xb = (p.x >> b) & 1; if (xa != xb) p.x ^= (1u << a) | (1u << b); u32 za = (p.z >> a) & 1, zb = (p.z >> b) & 1; if (za != zb) p.z ^= (1u << a) | (1u << b); }
    int de = ((e - pc(p.x & p.z)) % 4 + 4) % 4; if (de & 1) { fprintf(stderr, "conj_pauli odd phase\n"); exit(1); }
    if (de == 2) p.s = -p.s; return p;
}
static SP conj_pauli_inv(const Recipe& r, SP p) {   // conjugation by U^dag
    int n = r.n; int e = pc(p.x & p.z);
    if (r.swap_a != r.swap_b) { int a = n - 1 - r.swap_a, b = n - 1 - r.swap_b; u32 xa = (p.x >> a) & 1, xb = (p.x >> b) & 1; if (xa != xb) p.x ^= (1u << a) | (1u << b); u32 za = (p.z >> a) & 1, zb = (p.z >> b) & 1; if (za != zb) p.z ^= (1u << a) | (1u << b); }
    for (size_t j = r.supp.size() - 1; j >= 1; j--) { int c = n - 1 - r.supp[j - 1], t = n - 1 - r.supp[j]; u32 xc = (p.x >> c) & 1, zt = (p.z >> t) & 1; p.x ^= xc << t; p.z ^= zt << c; }
    int de = ((e - pc(p.x & p.z)) % 4 + 4) % 4; if (de & 1) { fprintf(stderr, "conj_pauli_inv odd phase\n"); exit(1); }
    if (de == 2) p.s = -p.s;
    for (int i : r.supp) {
        int g = r.gate[i]; if (g == 0) continue; int b = n - 1 - i; int xi = (p.x >> b) & 1, zi = (p.z >> b) & 1;
        if (!xi && !zi) continue; int nx, nz;
        if (g == 1) { nx = zi; nz = xi; if (xi && zi) p.s = -p.s; }
        else { if (xi && !zi) { nx = 0; nz = 1; } else if (xi && zi) { nx = 1; nz = 0; } else { nx = 1; nz = 1; } }   // S H: X->Z, Y->X, Z->Y
        p.x = (p.x & ~(1u << b)) | (u32(nx) << b); p.z = (p.z & ~(1u << b)) | (u32(nz) << b);
    }
    return p;
}
// picture Pauli of p (n qubits, commuting with Q) in the eps-eigenspace of Q; and the lift back
static SP quotient_pauli(int n, u32 qx, u32 qz, int eps, SP p) {
    Recipe r = recipe(n, qx, qz);
    SP q = conj_pauli(r, SP{qx, qz, 1}); if (q.x != 0 || q.z != 1 || q.s != 1) { fprintf(stderr, "U Q U^dag != Z_last\n"); exit(1); }
    SP im = conj_pauli(r, p); if (im.x & 1) { fprintf(stderr, "quotient: anticommutes\n"); exit(1); }
    int s = im.s; if (im.z & 1) { if (eps == -1) s = -s; im.z &= ~1u; }
    return SP{im.x >> 1, im.z >> 1, s};
}
static SP lift_pauli(int n, u32 qx, u32 qz, SP p1) {   // (n-1)-qubit picture Pauli -> n-qubit Pauli (P' (x) I conjugated by U^dag)
    Recipe r = recipe(n, qx, qz);
    return conj_pauli_inv(r, SP{p1.x << 1, p1.z << 1, p1.s});
}

// ---------------------------------------------------------------- unit tables
static vector<cd> E;
static bool snap_key(const cd* v, int d, uint8_t* key) {
    int nz = -1; for (int i = 0; i < d; i++) if (abs(v[i]) > 1e-8) { nz = i; break; }
    if (nz < 0) { key[0] = 255; return true; }
    cd a = v[nz];
    for (int i = 0; i < d; i++) { cd c = v[i] / a; int best = -1; double bd = 1e9; for (size_t j = 0; j < E.size(); j++) { double dd = abs(c - E[j]); if (dd < bd) { bd = dd; best = (int)j; } } if (bd > 1e-6) return false; key[i] = (uint8_t)best; }
    return true;
}
struct KeyHash { size_t operator()(const u64& k) const { return k * 0x9E3779B97F4A7C15ull; } };
static unordered_set<u64, KeyHash> UT[5];
static u64 pack(const uint8_t* key, int d) {
    if (d <= 8) { u64 k = 0; for (int i = 0; i < d; i++) k = (k << 6) | key[i]; return k; }
    u64 h = 1469598103934665603ull; for (int i = 0; i < d; i++) { h ^= key[i]; h *= 1099511628211ull; } return h;
}
static void load_tables() {
    FILE* f = fopen((DATA + "E.bin").c_str(), "rb"); if (!f) { fprintf(stderr, "no E.bin\n"); exit(1); }
    cd buf[256]; size_t m = fread(buf, sizeof(cd), 256, f); fclose(f); E.assign(buf, buf + m);
    for (int n = 2; n <= 4; n++) {
        FILE* g = fopen((DATA + "units" + to_string(n) + ".bin").c_str(), "rb"); if (!g) { fprintf(stderr, "no units%d.bin\n", n); exit(1); }
        int d = 1 << n; vector<uint8_t> row(d);
        while (fread(row.data(), 1, d, g) == (size_t)d) UT[n].insert(pack(row.data(), d));
        fclose(g);
    }
}
static bool is_unit(const cd* v, int n) {
    if (n > 4) { fprintf(stderr, "is_unit: no table for n=%d\n", n); exit(1); }
    uint8_t key[16]; int d = 1 << n; if (!snap_key(v, d, key)) return false; if (key[0] == 255) return true; return UT[n].count(pack(key, d)) > 0;
}

// ---------------------------------------------------------------- subgroups inside an allowed set
struct Group { vector<SP> gens; vector<SP> elems; };
struct GroupEnum {
    int n; const vector<uint8_t>* allowed; vector<u32> list; vector<Group> out; int dmin, dmax;
    void rec(vector<SP>& group, vector<SP>& gens, size_t start, int d) {
        if (d >= dmin) { out.push_back(Group{gens, group}); if ((out.size() & 4095) == 0) mem_guard("group enumeration"); }
        if (d == dmax) return;
        for (size_t i = start; i < list.size(); i++) {
            SP g = from_sidx(n, list[i]); bool ok = true, ing = false;
            for (const SP& h : group) if (h.x == g.x && h.z == g.z) { ing = true; break; }
            if (ing) continue;
            vector<SP> nw;
            for (const SP& h : group) {
                if (!commute(g.x, g.z, h.x, h.z)) { ok = false; break; }
                if (h.x == 0 && h.z == 0) continue;
                SP r = smul(h, g); u32 ri = sidx(n, r);
                if (!(*allowed)[ri] || ri < list[i]) { ok = false; break; }
                nw.push_back(r);
            }
            if (!ok) continue;
            size_t sz = group.size(); group.push_back(g); for (const SP& r : nw) group.push_back(r); gens.push_back(g);
            rec(group, gens, i + 1, d + 1);
            group.resize(sz); gens.pop_back();
        }
    }
    vector<Group> run(int n_, int dmin_, int dmax_, const vector<uint8_t>& allowed_) {
        n = n_; dmin = dmin_; dmax = dmax_; allowed = &allowed_; list.clear(); out.clear();
        for (u32 i = 0; i < allowed_.size(); i++) if (allowed_[i] && (i >> 1) != 0) list.push_back(i);
        vector<SP> group{SP{0, 0, 1}}, gens; rec(group, gens, 0, 0); return std::move(out);
    }
};

// ---------------------------------------------------------------- stabilizer states and units
static mt19937_64 RNG(12345);
static void pauli_apply(int n, const SP& p, const cd* v, cd* out) {
    u32 d = 1u << n; cd ph = pow(cd(0, 1), pc(p.x & p.z)) * (double)p.s;
    for (u32 y = 0; y < d; y++) { int sg = (pc(p.z & y) & 1) ? -1 : 1; out[y ^ p.x] = ph * (double)sg * v[y]; }
}
static vector<cd> state_from_gens(int n, const vector<SP>& gens) {
    u32 d = 1u << n; vector<cd> v(d), t(d);
    normal_distribution<double> N01; for (u32 y = 0; y < d; y++) v[y] = cd(N01(RNG), N01(RNG));
    for (const SP& g : gens) { pauli_apply(n, g, v.data(), t.data()); for (u32 y = 0; y < d; y++) v[y] += t[y]; }
    int nz = -1; for (u32 y = 0; y < d; y++) if (abs(v[y]) > 1e-6) { nz = y; break; }
    if (nz < 0) { fprintf(stderr, "state_from_gens: zero\n"); exit(1); }
    cd a = v[nz];
    for (u32 y = 0; y < d; y++) { cd c = v[y] / a; cd r(round(c.real()), round(c.imag())); if (abs(c - r) > 1e-6) { fprintf(stderr, "state_from_gens: not {0,+-1,+-i}\n"); exit(1); } v[y] = r; }
    return v;
}
struct Unit { vector<cd> v; bool pair; vector<SP> gens; SP ext; int lam; };
static vector<Unit> vocabulary(int n, const vector<uint8_t>& cheap) {
    GroupEnum ge; vector<Group> groups = ge.run(n, n - 1, n, cheap);
    vector<Unit> V; unordered_set<u64, KeyHash> seen;
    size_t gi = 0;
    for (Group& G : groups) {
        if ((++gi & 255) == 0) mem_guard("vocabulary");
        if (G.elems.size() == (1u << n)) {
            Unit u; u.v = state_from_gens(n, G.gens); u.pair = false; u.gens = G.gens; u.ext = SP{0, 0, 1}; u.lam = 0;
            uint8_t key[128]; if (!snap_key(u.v.data(), 1 << n, key)) { fprintf(stderr, "vocab snap fail\n"); exit(1); }
            u64 k = pack(key, 1 << n); if (seen.insert(k).second) V.push_back(u);
        } else {
            // the 3 Lagrangians containing G: cosets of G in its centraliser
            vector<pair<u32, u32>> reps; u32 np = 1u << n;
            for (u32 x = 0; x < np; x++) for (u32 z = 0; z < np; z++) {
                bool in = false; for (const SP& h : G.elems) if (h.x == x && h.z == z) { in = true; break; }
                if (in) continue;
                bool com = true; for (const SP& g : G.gens) if (!commute(x, z, g.x, g.z)) { com = false; break; }
                if (!com) continue;
                pair<u32, u32> mn{x, z}; for (const SP& h : G.elems) mn = min(mn, pair<u32, u32>{x ^ h.x, z ^ h.z});
                if (mn == pair<u32, u32>{x, z}) reps.push_back(mn);
            }
            if (reps.size() != 3) { fprintf(stderr, "lagrangian extensions != 3\n"); exit(1); }
            for (auto& e : reps) {
                vector<SP> gt = G.gens; gt.push_back(SP{e.first, e.second, 1}); vector<cd> t = state_from_gens(n, gt);
                vector<SP> gu = G.gens; gu.push_back(SP{e.first, e.second, -1}); vector<cd> u = state_from_gens(n, gu);
                for (int l = 0; l < 4; l++) {
                    Unit un; un.v.resize(1u << n); for (u32 y = 0; y < (1u << n); y++) un.v[y] = t[y] + WB * LAMS[l] * u[y];
                    un.pair = true; un.gens = G.gens; un.ext = SP{e.first, e.second, 1}; un.lam = l;
                    uint8_t key[128]; if (!snap_key(un.v.data(), 1 << n, key)) { fprintf(stderr, "vocab snap fail\n"); exit(1); }
                    u64 k = pack(key, 1 << n); if (seen.insert(k).second) V.push_back(un);
                }
            }
        }
    }
    return V;
}

// ---------------------------------------------------------------- symmetry, transported into a picture
struct GElem { uint8_t perm[8]; uint8_t cmask; uint8_t k; };
static SP act(int n, const GElem& g, SP p) {
    u32 x = 0, z = 0; int s = p.s;
    for (int i = 0; i < n; i++) { int b = n - 1 - i; u32 xi = (p.x >> b) & 1, zi = (p.z >> b) & 1; int ci = (g.cmask >> i) & 1; if (ci && !xi && zi) s = -s; if ((ci ^ g.k) && xi) zi ^= 1; int b2 = n - 1 - g.perm[i]; x |= xi << b2; z |= zi << b2; }
    return SP{x, z, s};
}
// action on vectors: locals C = X S^dag (matrix [[0,-i],[1,0]]) on masked qubits, K = S^{(x)n} o conj, then permutation
static void act_vec(int n, const GElem& g, const cd* v, cd* out) {
    u32 d = 1u << n; vector<cd> t(v, v + d);
    if (g.k) { for (u32 y = 0; y < d; y++) t[y] = conj(t[y]) * pow(cd(0, 1), pc(y)); }     // conj then S on every qubit: |y> -> i^{|y|}
    for (int i = 0; i < n; i++) if ((g.cmask >> i) & 1) {
        int b = n - 1 - i;
        for (u32 y = 0; y < d; y++) if (!((y >> b) & 1)) { u32 y1 = y | (1u << b); cd v0 = t[y], v1 = t[y1]; t[y] = cd(0, -1) * v1; t[y1] = v0; }   // C|0>=|1>, C|1>=-i|0>
    }
    for (u32 y = 0; y < d; y++) { u32 y2 = 0; for (int i = 0; i < n; i++) { int b = n - 1 - i, b2 = n - 1 - g.perm[i]; y2 |= ((y >> b) & 1) << b2; } out[y2] = t[y]; }
}
static vector<GElem> full_group(int n) {
    vector<GElem> G; vector<int> perm(n); for (int i = 0; i < n; i++) perm[i] = i;
    do { for (int c = 0; c < (1 << n); c++) for (int k = 0; k < 2; k++) { GElem g; for (int i = 0; i < n; i++) g.perm[i] = perm[i]; g.cmask = c; g.k = k; G.push_back(g); } } while (next_permutation(perm.begin(), perm.end()));
    return G;
}
struct Chain { int n; vector<SP> Q; vector<int> eps; };   // projections from the top: Q[0] on n qubits, eps sign, then Q[1] on n-1, ...
struct Sym {
    int n; Chain chain; vector<GElem> elems;      // elements of Aut(T^n) fixing every (Q_j, eps_j) (as signed Paulis)
    int m() const { return n - (int)chain.Q.size(); }
    // picture -> top: lift a picture signed Pauli through the chain
    SP to_top(SP p) const { for (int j = (int)chain.Q.size() - 1; j >= 0; j--) p = lift_pauli(n - j, chain.Q[j].x, chain.Q[j].z, p); return p; }
    SP to_pic(SP p) const { for (size_t j = 0; j < chain.Q.size(); j++) p = quotient_pauli(n - j, chain.Q[j].x, chain.Q[j].z, chain.eps[j], p); return p; }
    SP act_pic(const GElem& g, SP p) const { return to_pic(act(n, g, to_top(p))); }
    void act_pic_vec(const GElem& g, const cd* v, cd* out) const {
        int mm = m(); vector<cd> cur(v, v + (1u << mm));
        for (int j = (int)chain.Q.size() - 1; j >= 0; j--) { vector<cd> up(1u << (n - j)); unproject(cur.data(), n - j, chain.Q[j].x, chain.Q[j].z, chain.eps[j], up.data()); cur.swap(up); }
        vector<cd> im(1u << n); act_vec(n, g, cur.data(), im.data()); cur.swap(im);
        for (size_t j = 0; j < chain.Q.size(); j++) { vector<cd> dn(1u << (n - j - 1)); project(cur.data(), n - j, chain.Q[j].x, chain.Q[j].z, chain.eps[j], dn.data()); cur.swap(dn); }
        memcpy(out, cur.data(), (1u << mm) * sizeof(cd));
    }
};
static vector<GElem> pick_gens(const vector<GElem>& St, size_t maxg = 40) {
    if (St.size() <= maxg) return St;
    vector<GElem> g; for (size_t i = 0; i < maxg; i++) g.push_back(St[RNG() % St.size()]); return g;
}

// ---------------------------------------------------------------- linear algebra helpers
static void unit_ray(vector<cd>& w) {   // unit norm, phase by the first entry within 1e-6 of the maximal modulus
    double nr = 0; for (cd& c : w) nr += norm(c); nr = sqrt(nr); if (nr < 1e-12) return;
    double mx = 0; for (cd& c : w) mx = max(mx, abs(c)); int am = -1; for (size_t i = 0; i < w.size(); i++) if (abs(w[i]) >= mx - 1e-6) { am = i; break; }
    cd ph = w[am] / abs(w[am]); for (cd& c : w) c = c / ph / nr;
}
static double lstsq_resid(const vector<const cd*>& cols, const cd* psi, int d, vector<cd>& coef) {
    int k = cols.size(); vector<cd> G(k * k), b(k);
    for (int i = 0; i < k; i++) { for (int j = 0; j < k; j++) { cd s = 0; for (int y = 0; y < d; y++) s += conj(cols[i][y]) * cols[j][y]; G[i * k + j] = s; } cd s = 0; for (int y = 0; y < d; y++) s += conj(cols[i][y]) * psi[y]; b[i] = s; }
    // solve G c = b by Gaussian elimination with pivoting
    vector<cd> A(G); coef.assign(k, 0); vector<cd> rhs(b);
    for (int c = 0; c < k; c++) {
        int piv = c; for (int r = c + 1; r < k; r++) if (abs(A[r * k + c]) > abs(A[piv * k + c])) piv = r;
        if (abs(A[piv * k + c]) < 1e-12) return 1e9;
        if (piv != c) { for (int j = 0; j < k; j++) swap(A[c * k + j], A[piv * k + j]); swap(rhs[c], rhs[piv]); }
        for (int r = 0; r < k; r++) if (r != c) { cd f = A[r * k + c] / A[c * k + c]; for (int j = 0; j < k; j++) A[r * k + j] -= f * A[c * k + j]; rhs[r] -= f * rhs[c]; }
    }
    for (int c = 0; c < k; c++) coef[c] = rhs[c] / A[c * k + c];
    double res = 0; for (int y = 0; y < d; y++) { cd s = psi[y]; for (int i = 0; i < k; i++) s -= coef[i] * cols[i][y]; res += norm(s); }
    return sqrt(res);
}

// ---------------------------------------------------------------- the exact decision
static bool is_unit_struct(const cd* A, int m);
struct Solution { vector<int> idx; vector<cd> coef; };
static u64 LEAF = 0;
struct Solver {
    vector<vector<cd>>* export_vecs = nullptr;   // if set, receives the unit vectors of the first solution of the next nu_le call
    int verbose = 0;
    // near-duplicate rays among rows (unit-normalised); returns candidate pairs
    static vector<pair<int, int>> dup_pairs(const vector<vector<cd>>& rows, const vector<int>& ok) {
        static vector<double> rvec; size_t dim = rows.empty() ? 0 : rows[0].size() * 2;
        if (rvec.size() < dim) { rvec.resize(dim); normal_distribution<double> N01; double nr = 0; for (double& r : rvec) { r = N01(RNG); nr += r * r; } nr = sqrt(nr); for (double& r : rvec) r /= nr; }
        vector<pair<double, int>> keys; keys.reserve(ok.size());
        for (int i : ok) { double s = 0; const vector<cd>& w = rows[i]; for (size_t y = 0; y < w.size(); y++) s += rvec[2 * y] * w[y].real() + rvec[2 * y + 1] * w[y].imag(); keys.push_back({s, i}); }
        sort(keys.begin(), keys.end());
        vector<pair<int, int>> res;
        for (size_t a = 0; a < keys.size(); a++) for (size_t b = a + 1; b < keys.size() && keys[b].first - keys[a].first < 1e-5; b++) {
            const vector<cd>& wa = rows[keys[a].second]; const vector<cd>& wb = rows[keys[b].second]; double dd = 0;
            for (size_t y = 0; y < wa.size(); y++) dd += norm(wa[y] - wb[y]);
            if (dd < 1e-10) res.push_back({keys[a].second, keys[b].second});
        }
        return res;
    }
    // is psi in the span of k rays of V?  reps: candidate indices for v_1 (orbit representatives); all: found solutions (first only unless all_solutions)
    bool span_search(const cd* psi, int d, const vector<Unit>& V, int k, const vector<int>& reps, vector<Solution>& sols, bool all_solutions) {
        int N = V.size(); if (N == 0) return false;
        mem_guard("span search", (k >= 4 ? 4.0 : 3.0) * N * (d * 16.0 + 32) / 1048576.0);
        vector<cd> ps(psi, psi + d); double pn = 0; for (cd& c : ps) pn += norm(c); pn = sqrt(pn); for (cd& c : ps) c /= pn;
        // W0[i] = M v_i (v_i unit-normalised), M = I - ps ps^dag
        vector<vector<cd>> W0(N, vector<cd>(d)); vector<double> vn(N);
        for (int i = 0; i < N; i++) { double nr = 0; for (int y = 0; y < d; y++) nr += norm(V[i].v[y]); vn[i] = sqrt(nr); cd ip = 0; for (int y = 0; y < d; y++) ip += conj(ps[y]) * V[i].v[y] / vn[i]; for (int y = 0; y < d; y++) W0[i][y] = V[i].v[y] / vn[i] - ps[y] * ip; }
        auto try_sol = [&](vector<int> idx) -> bool {
            sort(idx.begin(), idx.end()); idx.erase(unique(idx.begin(), idx.end()), idx.end());
            vector<const cd*> cols; for (int i : idx) cols.push_back(V[i].v.data());
            vector<cd> coef; double r = lstsq_resid(cols, psi, d, coef);
            if (r < 1e-6) { sols.push_back(Solution{idx, coef}); return true; }
            return false;
        };
        auto zero_rows = [&](const vector<vector<cd>>& rows, vector<int>& zero, vector<int>& ok) { zero.clear(); ok.clear(); for (int i = 0; i < N; i++) { double nr = 0; for (int y = 0; y < d; y++) nr += norm(rows[i][y]); if (nr < 1e-12) zero.push_back(i); else ok.push_back(i); } };
        bool found = false;
        if (k == 1) { vector<int> zero, ok; zero_rows(W0, zero, ok); for (int i : zero) { if (try_sol({i})) { found = true; if (!all_solutions) return true; } } return found; }
        if (k == 2) {
            vector<int> zero, ok; zero_rows(W0, zero, ok);
            for (int i : zero) { if (try_sol({i})) { found = true; if (!all_solutions) return true; } }
            vector<vector<cd>> R(W0); for (int i : ok) unit_ray(R[i]);
            for (auto& pr : dup_pairs(R, ok)) { if (try_sol({pr.first, pr.second})) { found = true; if (!all_solutions) return true; } }
            return found;
        }
        // k = 3, 4: v_1 over reps
        for (size_t ri = 0; ri < reps.size(); ri++) {
            int j1 = reps[ri]; vector<cd> w1 = W0[j1]; double n1 = 0; for (cd& c : w1) n1 += norm(c); n1 = sqrt(n1);
            if (n1 < 1e-6) { if (try_sol({j1})) { found = true; if (!all_solutions) return true; } continue; }
            for (cd& c : w1) c /= n1;
            vector<vector<cd>> W1(N, vector<cd>(d));
            for (int i = 0; i < N; i++) { cd ip = 0; for (int y = 0; y < d; y++) ip += conj(w1[y]) * W0[i][y]; for (int y = 0; y < d; y++) W1[i][y] = W0[i][y] - w1[y] * ip; }
            if (k == 3) {
                vector<int> zero, ok; zero_rows(W1, zero, ok);
                for (int i : zero) if (i != j1) { if (try_sol({j1, i})) { found = true; if (!all_solutions) return true; } }
                vector<vector<cd>> R(W1); for (int i : ok) unit_ray(R[i]);
                for (auto& pr : dup_pairs(R, ok)) { if (try_sol({j1, pr.first, pr.second})) { found = true; if (!all_solutions) return true; } }
            } else {
                for (int j2 = 0; j2 < N; j2++) {
                    if (j2 == j1) continue;
                    vector<cd> w2 = W1[j2]; double n2 = 0; for (cd& c : w2) n2 += norm(c); n2 = sqrt(n2);
                    if (n2 < 1e-6) { if (try_sol({j1, j2})) { found = true; if (!all_solutions) return true; } continue; }
                    for (cd& c : w2) c /= n2;
                    vector<vector<cd>> W2(N, vector<cd>(d));
                    for (int i = 0; i < N; i++) { cd ip = 0; for (int y = 0; y < d; y++) ip += conj(w2[y]) * W1[i][y]; for (int y = 0; y < d; y++) W2[i][y] = W1[i][y] - w2[y] * ip; }
                    vector<int> zero, ok; zero_rows(W2, zero, ok);
                    for (int i : zero) if (i != j1 && i != j2) { if (try_sol({j1, j2, i})) { found = true; if (!all_solutions) return true; } }
                    for (int i : ok) unit_ray(W2[i]);
                    for (auto& pr : dup_pairs(W2, ok)) { if (try_sol({j1, j2, pr.first, pr.second})) { found = true; if (!all_solutions) return true; } }
                }
            }
            if (verbose >= 2 && (ri + 1) % 20 == 0) fprintf(stderr, "    v1 %zu/%zu (%.0fs)\n", ri + 1, reps.size(), secs());
        }
        return found;
    }
    // exact cheap set of A (m qubits) for k units; sym may be null
    vector<uint8_t> cheap_set(const cd* A, int m, int k, const Sym* sym) {
        u32 NS = 2u << (2 * m); vector<uint8_t> cheap(NS, 0); vector<int8_t> done(NS, 0);
        vector<GElem> gens; if (sym) gens = pick_gens(sym->elems);
        vector<cd> Ap(1u << (m - 1));
        for (u32 i = 2; i < NS; i++) {
            if (done[i]) continue;
            SP p = from_sidx(m, i);
            project(A, m, p.x, p.z, -p.s, Ap.data());
            bool c = nu_le(Ap.data(), m - 1, k - 1, nullptr, nullptr);
            // orbit under the generators (BFS)
            vector<u32> orb{i}; done[i] = 1; size_t h = 0;
            while (h < orb.size()) { SP q = from_sidx(m, orb[h++]); for (const GElem& g : gens) { u32 j = sidx(m, sym->act_pic(g, q)); if (!done[j]) { done[j] = 1; orb.push_back(j); } } }
            if (c) for (u32 j : orb) cheap[j] = 1;
        }
        return cheap;
    }
    vector<int> orbit_reps(const vector<Unit>& V, int m, const Sym* sym) {
        int N = V.size(); vector<int> reps;
        if (!sym) { for (int i = 0; i < N; i++) reps.push_back(i); return reps; }
        unordered_map<u64, int> kidx; int d = 1 << m;
        for (int i = 0; i < N; i++) { uint8_t key[128]; if (!snap_key(V[i].v.data(), d, key)) { fprintf(stderr, "orbit_reps snap\n"); exit(1); } kidx[pack(key, d)] = i; }
        vector<int> parent(N); for (int i = 0; i < N; i++) parent[i] = i;
        auto find = [&](int a) { while (parent[a] != a) { parent[a] = parent[parent[a]]; a = parent[a]; } return a; };
        vector<GElem> gens = pick_gens(sym->elems); vector<cd> im(d); int missing = 0;
        for (const GElem& g : gens) for (int i = 0; i < N; i++) {
            sym->act_pic_vec(g, V[i].v.data(), im.data()); uint8_t key[128];
            if (!snap_key(im.data(), d, key)) { missing++; continue; }
            auto it = kidx.find(pack(key, d)); if (it == kidx.end()) { missing++; continue; }
            int ra = find(i), rb = find(it->second); if (ra != rb) parent[ra] = rb;
        }
        if (missing) { fprintf(stderr, "WARNING: vocabulary not closed under symmetry (%d misses) -> all v1\n", missing); for (int i = 0; i < N; i++) reps.push_back(i); return reps; }
        for (int i = 0; i < N; i++) if (find(i) == i) reps.push_back(i);
        return reps;
    }
    // main entry.  sols (optional) receives solutions.
    bool nu_le(const cd* A, int m, int k, const Sym* sym, vector<Solution>* sols, bool all_solutions = false) {
        u32 d = 1u << m; double nr = 0; for (u32 i = 0; i < d; i++) nr += norm(A[i]);
        if (nr < 1e-18) return true;
        if (k == 1) { LEAF++; return m <= 4 ? is_unit(A, m) : is_unit_struct(A, m); }   // tables exist for m <= 4 only
        if (is_unit_struct(A, m)) return true;
        // shortcut 1 (one-sided, rigorous): if a signed Pauli P fixes A then A = U_P^dag (A' (x) |beta>) and units (x) |beta> are
        // units, so nu(A) <= nu(A').  Only a TRUE is used; on false fall through to the general search.
        if (m >= 2) {
            u32 NSs = 2u << (2 * m); vector<cd> t(d);
            for (u32 i = 2; i < NSs; i++) {
                SP p = from_sidx(m, i); pauli_apply(m, p, A, t.data());
                double df = 0; for (u32 y = 0; y < d; y++) df += norm(t[y] - A[y]);
                if (df > 1e-16 * nr) continue;
                vector<cd> Ap(d >> 1); project(A, m, p.x, p.z, p.s, Ap.data());
                bool r = nu_le(Ap.data(), m - 1, k, nullptr, nullptr);
                if (verbose && sym) fprintf(stderr, "  [m=%d k=%d] stabilised by %c%s -> reduced to m=%d: %s (%.0fs)\n", m, k, p.s > 0 ? '+' : '-', pname(m, p.x, p.z).c_str(), m - 1, r ? "TRUE" : "false", secs());
                if (r) return true;
                break;
            }
        }
        vector<uint8_t> cheap = cheap_set(A, m, k, sym);
        long nc = 0; for (uint8_t c : cheap) nc += c;
        // shortcut 2: if at least half of the signed Paulis are cheap, nu(A) <= k-1 is likely, and then the k-vocabulary is
        // (nearly) every unit on m qubits (memory blow-up).  nu <= k-1 implies nu <= k, so test that first.
        if (k >= 3 && 2 * nc >= (long)cheap.size() - 2) {
            bool r = nu_le(A, m, k - 1, sym, nullptr);
            if (verbose && sym) fprintf(stderr, "  [m=%d k=%d] cheap %ld of %zu -> tried k-1: %s (%.0fs)\n", m, k, nc, cheap.size() - 2, r ? "TRUE" : "false", secs());
            if (r) return true;
        }
        vector<Unit> V = vocabulary(m, cheap);
        vector<int> reps = orbit_reps(V, m, sym);
        if (verbose && sym) { long ns = 0; for (auto& u : V) ns += !u.pair; fprintf(stderr, "  [m=%d k=%d] cheap %ld, vocabulary %zu (%ld singletons), v1 reps %zu (%.0fs)\n", m, k, nc, V.size(), ns, reps.size(), secs()); }
        vector<Solution> loc; bool r = span_search(A, d, V, k, reps, loc, all_solutions);
        if (export_vecs && r && !loc.empty()) { export_vecs->clear(); for (int i : loc[0].idx) export_vecs->push_back(V[i].v); }
        if (sols) { for (auto& s : loc) { Solution t; t.coef = s.coef; for (int i : s.idx) t.idx.push_back(i); sols->push_back(t); } }
        if (sols && r && verbose && sym) { for (auto& s : loc) { fprintf(stderr, "    solution:"); for (size_t i = 0; i < s.idx.size(); i++) { const Unit& u = V[s.idx[i]]; fprintf(stderr, " %s%s", u.pair ? "pair" : "single", ""); fprintf(stderr, "[gens"); for (auto& g : u.gens) fprintf(stderr, " %c%s", g.s > 0 ? '+' : '-', pname(m, g.x, g.z).c_str()); if (u.pair) fprintf(stderr, " | ext %s lam i^%d", pname(m, u.ext.x, u.ext.z).c_str(), u.lam); fprintf(stderr, "] c=(%.4f,%.4f)", s.coef[i].real(), s.coef[i].imag()); } fprintf(stderr, "\n"); } }
        return r;
    }
};

// structural unit test for m <= 7 (no table): stabilizer state via Pauli counting; pair via t = (1 - conj(w) lam P) A
static bool is_stab_struct(const cd* A, int m) {
    u32 d = 1u << m; int nz = -1; for (u32 y = 0; y < d; y++) if (abs(A[y]) > 1e-8) { nz = y; break; }
    if (nz < 0) return false;
    vector<cd> v(d); cd a = A[nz];
    for (u32 y = 0; y < d; y++) { cd c = A[y] / a; cd r(round(c.real()), round(c.imag())); if (abs(c - r) > 1e-6 || abs(r) > 1.5) return false; v[y] = r; }
    int cnt = 0; vector<cd> t(d); u32 np = 1u << m;
    for (u32 x = 0; x < np; x++) for (u32 z = 0; z < np; z++) {
        pauli_apply(m, SP{x, z, 1}, v.data(), t.data());
        bool p = true, q = true; for (u32 y = 0; y < d; y++) { if (abs(t[y] - v[y]) > 1e-6) p = false; if (abs(t[y] + v[y]) > 1e-6) q = false; if (!p && !q) break; }
        if (p || q) cnt++;
    }
    return cnt == (int)d;
}
static bool is_unit_struct(const cd* A, int m) {
    u32 d = 1u << m; uint8_t key[128];
    if (!snap_key(A, d, key)) return false;            // entries of a unit's canonical form lie in E
    if (key[0] == 255) return true;
    if (m <= 4) return UT[m].count(pack(key, d)) > 0;
    if (is_stab_struct(A, m)) return true;
    vector<cd> t(d), pa(d); u32 np = 1u << m;
    for (u32 x = 0; x < np; x++) for (u32 z = 0; z < np; z++) {
        if (x == 0 && z == 0) continue;
        pauli_apply(m, SP{x, z, 1}, A, pa.data());
        for (int l = 0; l < 4; l++) {
            cd f = WB * LAMS[l]; for (u32 y = 0; y < d; y++) t[y] = A[y] - f * pa[y];
            if (!is_stab_struct(t.data(), m)) continue;
            // check A = c (t + f P t)
            vector<cd> pt(d); pauli_apply(m, SP{x, z, 1}, t.data(), pt.data());
            for (u32 y = 0; y < d; y++) pt[y] = t[y] + f * pt[y];
            vector<const cd*> cols{pt.data()}; vector<cd> coef; if (lstsq_resid(cols, A, d, coef) < 1e-6 * sqrt(d)) return true;
        }
    }
    return false;
}

static vector<cd> Tn(int n) { vector<cd> v(1u << n); for (u32 x = 0; x < (1u << n); x++) v[x] = pow(W, pc(x)) / sqrt((double)(1u << n)); return v; }

int main(int argc, char** argv) {
    if (argc < 3) { fprintf(stderr, "usage: nu_exact n k [classes | class NAME]\n"); return 1; }
    int n = atoi(argv[1]), k = atoi(argv[2]); string mode = argc > 3 ? argv[3] : ""; string only = argc > 4 ? argv[4] : "";
    const char* dd = getenv("RANK_DATA_DIR"); DATA = dd ? string(dd) + "/" : "./";
    if (const char* cm = getenv("NU_CAP_MB")) CAP_MB = atof(cm);
    load_tables();
    vector<cd> psi = Tn(n);
    vector<GElem> G = full_group(n);
    {   // self-test: every group element fixes T^n up to phase, and act/act_vec are consistent on eigen-equations
        u32 d = 1u << n; vector<cd> im(d), t(d);
        for (int trial = 0; trial < 50; trial++) {
            const GElem& g = G[RNG() % G.size()];
            act_vec(n, g, psi.data(), im.data()); cd ip = 0; for (u32 y = 0; y < d; y++) ip += conj(im[y]) * psi[y];
            if (fabs(abs(ip) - 1) > 1e-9) { fprintf(stderr, "self-test: group element does not fix T^n\n"); return 1; }
            vector<SP> gens; for (int i = 0; i < n; i++) gens.push_back(SP{0, 1u << i, (RNG() & 1) ? 1 : -1});
            vector<cd> s = state_from_gens(n, gens);
            for (int step = 0; step < 3; step++) {
                const GElem& h = G[RNG() % G.size()];
                act_vec(n, h, s.data(), im.data());
                for (SP& q : gens) { q = act(n, h, q); pauli_apply(n, q, im.data(), t.data()); for (u32 y = 0; y < d; y++) if (abs(t[y] - im[y]) > 1e-8) { fprintf(stderr, "self-test: act/act_vec inconsistent\n"); return 1; } }
                s = im;
            }
        }
        fprintf(stderr, "self-test ok (%zu group elements)\n", G.size());
    }
    Solver S; S.verbose = 1;
    if (mode == "zwitness") {
        if (n != 7) { fprintf(stderr, "zwitness: n = 7 only\n"); return 1; }
        SP Q; parse_pauli("+IIIZZZZ", 7, Q);
        vector<cd> AQ(64); project(psi.data(), 7, Q.x, Q.z, -Q.s, AQ.data());
        // T^3 = c1 u1 + c2 u2 (first three qubits = high bits)
        vector<cd> T3 = Tn(3); vector<vector<cd>> U; vector<Solution> sols; S.export_vecs = &U;
        bool r3 = S.nu_le(T3.data(), 3, 2, nullptr, &sols); S.export_vecs = nullptr;
        printf("nu(T^3) <= 2: %s (%zu units)\n", r3 ? "TRUE" : "false", U.size()); if (!r3) return 1;
        // odd-weight part of T^4 on the last four qubits = a s1 + b s2 with stabilizer states s1, s2 (chi = 2; found by an exact
        // collision search over all 36720 4-qubit stabilizer states, written to $RANK_DATA_DIR/oddT4_stab2.bin); re-verified here
        vector<cd> T4 = Tn(4), B(16, cd(0, 0)); for (u32 y = 0; y < 16; y++) if (pc(y) & 1) B[y] = T4[y];
        vector<vector<cd>> Bs(2, vector<cd>(16)); { FILE* g = fopen((DATA + "oddT4_stab2.bin").c_str(), "rb"); if (!g || fread(Bs[0].data(), sizeof(cd), 16, g) != 16 || fread(Bs[1].data(), sizeof(cd), 16, g) != 16) { fprintf(stderr, "missing oddT4_stab2.bin\n"); return 1; } fclose(g); }
        for (int b = 0; b < 2; b++) { bool st = is_stab_struct(Bs[b].data(), 4); printf("  s%d is a 4-qubit stabilizer ray: %s\n", b + 1, st ? "yes" : "NO"); if (!st) return 1; }
        { vector<const cd*> c2{Bs[0].data(), Bs[1].data()}; vector<cd> cf; double r2 = lstsq_resid(c2, B.data(), 16, cf); printf("  residual of odd(T^4) against s1, s2: %.2e\n", r2); if (r2 > 1e-9) return 1; }
        vector<vector<cd>> cols6; bool allu = true;
        for (auto& u : U) for (auto& bvec : Bs) {
            vector<cd> v7(128); for (u32 a = 0; a < 8; a++) for (u32 y = 0; y < 16; y++) v7[(a << 4) | y] = u[a] * bvec[y];
            // v7 lies in the (-Q.s)-eigenspace of Q, so the slice is lossless
            vector<cd> chk(128); pauli_apply(7, SP{Q.x, Q.z, 1}, v7.data(), chk.data()); double df = 0; for (u32 y = 0; y < 128; y++) df += norm(chk[y] - (double)(-Q.s) * v7[y]);
            vector<cd> v6(64); project(v7.data(), 7, Q.x, Q.z, -Q.s, v6.data());
            bool iu = is_unit_struct(v6.data(), 6); printf("  product %zu: eigenspace defect %.1e, unit in the 6-qubit picture: %s\n", cols6.size(), df, iu ? "yes" : "NO"); allu = allu && iu && df < 1e-20;
            cols6.push_back(v6);
        }
        vector<const cd*> cols; for (auto& c : cols6) cols.push_back(c.data()); vector<cd> coef; double res = lstsq_resid(cols, AQ.data(), 64, coef);
        printf("residual of A_Q against the 4 product units: %.2e\n", res);
        printf("WITNESS class +IIIZZZZ: nu(projection) <= 4: %s\n", (allu && res < 1e-9) ? "TRUE" : "NOT VERIFIED");
        return 0;
    }
    if (mode.empty()) {
        Sym sym; sym.n = n; sym.chain.n = n; sym.elems = G;
        vector<Solution> sols;
        bool r = S.nu_le(psi.data(), n, k, &sym, &sols);
        printf("RESULT: nu(T^%d) <= %d is %s  [%.0fs, leaves %llu]\n", n, k, r ? "TRUE" : "FALSE", secs(), (unsigned long long)LEAF);
        return 0;
    }
    // classes of signed n-qubit Paulis
    vector<GElem> gens;
    for (int i = 0; i + 1 < n; i++) { GElem g{}; for (int j = 0; j < n; j++) g.perm[j] = j; g.perm[i] = i + 1; g.perm[i + 1] = i; gens.push_back(g); }
    for (int i = 0; i < n; i++) { GElem g{}; for (int j = 0; j < n; j++) g.perm[j] = j; g.cmask = 1 << i; gens.push_back(g); }
    { GElem g{}; for (int j = 0; j < n; j++) g.perm[j] = j; g.k = 1; gens.push_back(g); }
    u32 NS = 2u << (2 * n); vector<int> cls(NS, -1); vector<vector<u32>> classes;
    for (u32 i = 2; i < NS; i++) { if (cls[i] >= 0) continue; int id = classes.size(); classes.push_back({}); vector<u32> fr{i}; cls[i] = id;
        while (!fr.empty()) { u32 c = fr.back(); fr.pop_back(); classes[id].push_back(c); for (const GElem& g : gens) { u32 j = sidx(n, act(n, g, from_sidx(n, c))); if (cls[j] < 0) { cls[j] = id; fr.push_back(j); } } } }
    printf("nu(T^%d) <= %d: exact cheapness of the %zu classes (nu(projection) <= %d)\n", n, k, classes.size(), k - 1); fflush(stdout);
    vector<uint8_t> cheap_top(NS, 0);
    vector<string> top_true; if (mode == "top") { for (int i = 4; i < argc; i++) top_true.push_back(argv[i]); only.clear(); }
    for (size_t ci = 0; ci < classes.size(); ci++) {
        SP Q = from_sidx(n, classes[ci][0]); string nm = string(Q.s > 0 ? "+" : "-") + pname(n, Q.x, Q.z);
        if (mode == "top") { bool t = find(top_true.begin(), top_true.end(), nm) != top_true.end(); if (t) { for (u32 c : classes[ci]) cheap_top[c] = 1; printf("  TRUE class %s (orbit %zu)\n", nm.c_str(), classes[ci].size()); } continue; }
        if (!only.empty() && only != nm) continue;
        Sym sym; sym.n = n; sym.chain.n = n; sym.chain.Q.push_back(Q); sym.chain.eps.push_back(-Q.s);
        for (const GElem& g : G) { SP r = act(n, g, Q); if (r.x == Q.x && r.z == Q.z && r.s == Q.s) sym.elems.push_back(g); }
        vector<cd> AQ(1u << (n - 1)); project(psi.data(), n, Q.x, Q.z, -Q.s, AQ.data());
        double t0 = secs(); vector<Solution> sols;
        bool r = S.nu_le(AQ.data(), n - 1, k - 1, &sym, &sols);
        printf("class %s (orbit %zu, |Stab| %zu): nu(projection) <= %d: %s   [%.0fs]\n", nm.c_str(), classes[ci].size(), sym.elems.size(), k - 1, r ? "TRUE" : "false", secs() - t0); fflush(stdout);
        if (r) for (u32 c : classes[ci]) cheap_top[c] = 1;
    }
    if (!only.empty()) return 0;
    long nc = 0; for (uint8_t c : cheap_top) nc += c;
    printf("true cheap set: %ld signed Paulis\n", nc);
    vector<Unit> V = vocabulary(n, cheap_top);
    if (const char* dump = getenv("NU_DUMP")) { FILE* f = fopen((string(dump) + ".cheap").c_str(), "wb"); fwrite(cheap_top.data(), 1, cheap_top.size(), f); fclose(f); }   // cheap set, uint8 [2 * 4^n] indexed by sidx
    if (const char* dump = getenv("NU_DUMP")) {   // vocabulary vectors (complex128 [N, 2^n]) and a text description per ray
        FILE* f = fopen((string(dump) + ".bin").c_str(), "wb"); FILE* t = fopen((string(dump) + ".txt").c_str(), "w");
        for (auto& u : V) { fwrite(u.v.data(), sizeof(cd), u.v.size(), f); fprintf(t, "%s", u.pair ? "pair" : "single"); for (auto& g : u.gens) fprintf(t, " %c%s", g.s > 0 ? '+' : '-', pname(n, g.x, g.z).c_str()); if (u.pair) fprintf(t, " | %s %d", pname(n, u.ext.x, u.ext.z).c_str(), u.lam); fprintf(t, "\n"); }
        fclose(f); fclose(t);
    }
    long ns = 0; for (auto& u : V) ns += !u.pair;
    printf("top vocabulary: %zu rays (%ld singletons)  [%.0fs]\n", V.size(), ns, secs());
    if (V.empty()) { printf("RESULT: nu(T^%d) <= %d is FALSE (empty vocabulary)\n", n, k); return 0; }
    if (k <= 4) {
        Sym sym; sym.n = n; sym.chain.n = n; sym.elems = G; vector<int> reps = S.orbit_reps(V, n, &sym); vector<Solution> sols;
        printf("top search: %zu v1 reps\n", reps.size()); fflush(stdout);
        bool r = S.span_search(psi.data(), 1 << n, V, k, reps, sols, false);
        printf("RESULT: nu(T^%d) <= %d is %s  [%.0fs]\n", n, k, r ? "TRUE" : "FALSE", secs());
    } else printf("RESULT: top-level search for k=%d not implemented; vocabulary saved size above\n", k);
    return 0;
}
