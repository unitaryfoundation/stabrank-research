// nu_chain: refute nu(T^n) <= k by the unit-projection lemma run as a chain of necessary conditions.
//
// adm(A, m, 1)  :  A is 0 or a unit ray (exact lookup, m <= 4).
// adm(A, m, j)  :  the set C = {(Q,sigma) term-side : adm(Pi_{-sigma Q} A, m-1, j-1)} contains a signed isotropic
//                  subgroup of dimension m-1 (an agreement subgroup; a singleton's Lagrangian contains one).
// nu(A) <= j  =>  adm(A, m, j).   So: if not adm(T^n, n, k) then nu(T^n) >= k+1.
//
// Top level uses the symmetry classes of signed n-qubit Paulis under Aut(T^n) = S_n x <C_i> x <K>; the level below
// uses the stabiliser of the class representative acting on the cosets Q^perp / <Q>.  Below that no symmetry.
//
// Projections use the same Clifford U_Q = SWAP . CNOT-chain . locals as rank4lib.clifford_to_Zlast (so the
// (m-1)-qubit picture is the one in which the unit tables were built; units are Clifford-invariant anyway).
//
// usage: nu_chain n k [class_filter]      data files in $RANK_DATA_DIR (E.bin, units{2,3,4}.bin)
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
#include <chrono>
using namespace std;
typedef complex<double> cd;
typedef uint32_t u32;
typedef uint64_t u64;

static const double SQ2 = sqrt(2.0);
static string DATA;

// ---------------------------------------------------------------- Paulis
struct SP { u32 x, z; int s; };  // signed Hermitian Pauli i^{|x&z|} X^x Z^z, sign s = +-1
static inline int pc(u32 v) { return __builtin_popcount(v); }
static inline bool commute(u32 x1, u32 z1, u32 x2, u32 z2) { return ((pc(x1 & z2) + pc(z1 & x2)) & 1) == 0; }
// product of signed Hermitian Paulis p q = i^e r ; requires commuting (e even); returns signed r
static inline SP smul(const SP& p, const SP& q) {
    int e = (pc(p.x & p.z) + pc(q.x & q.z) + 2 * pc(p.z & q.x) - pc((p.x ^ q.x) & (p.z ^ q.z))) & 3;
    // e is taken mod 4 with possible negative: fix
    e = ((e % 4) + 4) % 4;
    if (e & 1) { fprintf(stderr, "smul: non-commuting product\n"); exit(1); }
    return SP{p.x ^ q.x, p.z ^ q.z, p.s * q.s * (e == 0 ? 1 : -1)};
}
static inline u32 sidx(int n, const SP& p) { return ((((p.x << n) | p.z)) << 1) | (p.s < 0 ? 1u : 0u); }
static inline SP from_sidx(int n, u32 i) { u32 xz = i >> 1; return SP{xz >> n, xz & ((1u << n) - 1), (i & 1) ? -1 : 1}; }
static string pname(int n, u32 x, u32 z) {
    string s;
    for (int i = 0; i < n; i++) { int b = n - 1 - i; int xi = (x >> b) & 1, zi = (z >> b) & 1; s += "IXZY"[xi + 2 * zi]; }
    return s;
}

// ---------------------------------------------------------------- Clifford U_Q and projection
// recipe for (x,z) on n qubits: locals per qubit (0 none, 1 H, 2 H S^dag), CNOT chain over the support, final swap.
struct Recipe { int n; vector<int> supp; vector<int> gate; int swap_a, swap_b; };
static Recipe recipe(int n, u32 x, u32 z) {
    Recipe r; r.n = n; r.gate.assign(n, 0);
    for (int i = 0; i < n; i++) {
        int b = n - 1 - i; int xi = (x >> b) & 1, zi = (z >> b) & 1;
        if (xi || zi) { r.supp.push_back(i); r.gate[i] = zi && !xi ? 0 : (xi && !zi ? 1 : 2); }
    }
    int last = r.supp.back();
    r.swap_a = last; r.swap_b = n - 1;
    return r;
}
static inline u32 permute_index(const Recipe& r, u32 y) {
    int n = r.n;
    for (size_t j = 0; j + 1 < r.supp.size(); j++) {           // CNOT(supp[j] -> supp[j+1])
        int c = n - 1 - r.supp[j], t = n - 1 - r.supp[j + 1];
        if ((y >> c) & 1) y ^= (1u << t);
    }
    if (r.swap_a != r.swap_b) {                                   // SWAP(last, n-1)
        int a = n - 1 - r.swap_a, b = n - 1 - r.swap_b;
        u32 va = (y >> a) & 1, vb = (y >> b) & 1;
        if (va != vb) y ^= (1u << a) | (1u << b);
    }
    return y;
}
// A = eps-slice of U_Q psi   (psi on n qubits -> A on n-1 qubits). U_Q Q U_Q^dag = +Z_last (checked in conj_pauli).
static void project(const cd* psi, int n, u32 x, u32 z, int eps, cd* A, cd* tmp /*2^n*/, cd* tmp2 /*2^n*/) {
    Recipe r = recipe(n, x, z);
    u32 d = 1u << n;
    memcpy(tmp, psi, d * sizeof(cd));
    for (int i : r.supp) {
        int g = r.gate[i]; if (g == 0) continue;
        int b = n - 1 - i;
        for (u32 y = 0; y < d; y++) if (!((y >> b) & 1)) {
            u32 y1 = y | (1u << b);
            cd v0 = tmp[y], v1 = tmp[y1];
            if (g == 1) { tmp[y] = (v0 + v1) / SQ2; tmp[y1] = (v0 - v1) / SQ2; }
            else        { tmp[y] = (v0 - cd(0, 1) * v1) / SQ2; tmp[y1] = (v0 + cd(0, 1) * v1) / SQ2; }  // H S^dag
        }
    }
    for (u32 y = 0; y < d; y++) tmp2[permute_index(r, y)] = tmp[y];
    u32 beta = eps == 1 ? 0 : 1;
    for (u32 y = 0; y < d; y++) if ((y & 1) == beta) A[y >> 1] = tmp2[y];
}
// image of a signed Pauli under conjugation by U_Q (symbolic).  Returns signed Pauli on n qubits.
static SP conj_pauli(const Recipe& r, SP p) {
    int n = r.n;
    for (int i : r.supp) {
        int g = r.gate[i]; if (g == 0) continue;
        int b = n - 1 - i; int xi = (p.x >> b) & 1, zi = (p.z >> b) & 1;
        if (!xi && !zi) continue;
        int nx, nz;
        if (g == 1) { nx = zi; nz = xi; if (xi && zi) p.s = -p.s; }                     // H: X<->Z, Y->-Y
        else { if (xi && !zi) { nx = 1; nz = 1; } else if (xi && zi) { nx = 0; nz = 1; } else { nx = 1; nz = 0; } } // HS^dag: X->Y->Z->X
        p.x = (p.x & ~(1u << b)) | (u32(nx) << b); p.z = (p.z & ~(1u << b)) | (u32(nz) << b);
    }
    int e = pc(p.x & p.z);   // phase bookkeeping for X^x Z^z under CNOT/SWAP
    for (size_t j = 0; j + 1 < r.supp.size(); j++) {
        int c = n - 1 - r.supp[j], t = n - 1 - r.supp[j + 1];
        u32 xc = (p.x >> c) & 1, zt = (p.z >> t) & 1;
        p.x ^= xc << t; p.z ^= zt << c;
    }
    if (r.swap_a != r.swap_b) {
        int a = n - 1 - r.swap_a, b = n - 1 - r.swap_b;
        u32 xa = (p.x >> a) & 1, xb = (p.x >> b) & 1; if (xa != xb) p.x ^= (1u << a) | (1u << b);
        u32 za = (p.z >> a) & 1, zb = (p.z >> b) & 1; if (za != zb) p.z ^= (1u << a) | (1u << b);
    }
    int e2 = pc(p.x & p.z);
    int de = ((e - e2) % 4 + 4) % 4;
    if (de & 1) { fprintf(stderr, "conj_pauli: odd phase\n"); exit(1); }
    if (de == 2) p.s = -p.s;
    return p;
}
// signed Pauli in the (n-1)-qubit picture of the eps-eigenspace of Q, for a signed p commuting with Q
static SP quotient_pauli(int n, u32 qx, u32 qz, int eps, SP p) {
    Recipe r = recipe(n, qx, qz);
    SP q = conj_pauli(r, SP{qx, qz, 1});
    if (q.x != 0 || q.z != 1 || q.s != 1) { fprintf(stderr, "U_Q Q U_Q^dag != +Z_last\n"); exit(1); }
    SP im = conj_pauli(r, p);
    if (im.x & 1) { fprintf(stderr, "quotient_pauli: image anticommutes with Z_last\n"); exit(1); }
    int s = im.s;
    if (im.z & 1) { if (eps == -1) s = -s; im.z &= ~1u; }   // Z_last acts as (-1)^beta = eps on the slice
    return SP{im.x >> 1, im.z >> 1, s};
}

// ---------------------------------------------------------------- exact unit tables
static vector<cd> E;
struct Snap { double re, im; int idx; };
static bool snap_key(const cd* v, int d, uint8_t* key) {   // false if v is provably not a unit ray; zero -> key[0]=255
    int nz = -1;
    for (int i = 0; i < d; i++) if (abs(v[i]) > 1e-8) { nz = i; break; }
    if (nz < 0) { key[0] = 255; return true; }
    cd a = v[nz];
    for (int i = 0; i < d; i++) {
        cd c = v[i] / a;
        int best = -1; double bd = 1e9;
        for (size_t j = 0; j < E.size(); j++) { double dd = abs(c - E[j]); if (dd < bd) { bd = dd; best = (int)j; } }
        if (bd > 1e-6) return false;
        key[i] = (uint8_t)best;
    }
    return true;
}
struct KeyHash { size_t operator()(const u64& k) const { return k * 0x9E3779B97F4A7C15ull; } };
static unordered_set<u64, KeyHash> UT[5];   // n -> set of packed keys (6 bits per entry; n=4: 96 bits -> hashed to 64)
static u64 pack(const uint8_t* key, int d) {
    if (d <= 8) { u64 k = 0; for (int i = 0; i < d; i++) k = (k << 6) | key[i]; return k; }
    u64 h = 1469598103934665603ull;             // FNV-1a over 16 bytes (collision probability negligible; a false
    for (int i = 0; i < d; i++) { h ^= key[i]; h *= 1099511628211ull; }   // positive only enlarges cheap sets)
    return h;
}
static void load_tables() {
    FILE* f = fopen((DATA + "E.bin").c_str(), "rb"); if (!f) { fprintf(stderr, "no E.bin\n"); exit(1); }
    cd buf[256]; size_t m = fread(buf, sizeof(cd), 256, f); fclose(f); E.assign(buf, buf + m);
    for (int n = 2; n <= 4; n++) {
        FILE* g = fopen((DATA + "units" + to_string(n) + ".bin").c_str(), "rb"); if (!g) { fprintf(stderr, "no units%d.bin\n", n); exit(1); }
        int d = 1 << n; vector<uint8_t> row(d); size_t cnt = 0;
        while (fread(row.data(), 1, d, g) == (size_t)d) { UT[n].insert(pack(row.data(), d)); cnt++; }
        fclose(g);
        fprintf(stderr, "units n=%d: %zu keys (%zu distinct)\n", n, cnt, UT[n].size());
    }
}
static bool is_unit(const cd* v, int n) {
    uint8_t key[16]; int d = 1 << n;
    if (!snap_key(v, d, key)) return false;
    if (key[0] == 255) return true;
    return UT[n].count(pack(key, d)) > 0;
}

// ---------------------------------------------------------------- signed isotropic subgroup inside an allowed set
// allowed: bitset over signed n-qubit Paulis (index sidx). Looks for a subgroup of dimension dim (all non-identity
// elements allowed), canonical augmentation (each subgroup once).  Returns true on first success.
struct GroupSearch {
    int n, dim; const vector<uint8_t>* allowed; vector<u32> list;
    bool rec(vector<SP>& group, size_t start, int d) {
        if (d == dim) return true;
        for (size_t i = start; i < list.size(); i++) {
            SP g = from_sidx(n, list[i]);
            bool ok = true; bool ing = false;
            for (const SP& h : group) if (h.x == g.x && h.z == g.z) { ing = true; break; }
            if (ing) continue;
            vector<SP> nw; nw.reserve(group.size());
            for (const SP& h : group) {
                if (!commute(g.x, g.z, h.x, h.z)) { ok = false; break; }
                if (h.x == 0 && h.z == 0) continue;
                SP r = smul(h, g); u32 ri = sidx(n, r);
                if (!(*allowed)[ri] || ri < list[i]) { ok = false; break; }
                nw.push_back(r);
            }
            if (!ok) continue;
            size_t sz = group.size();
            group.push_back(g); for (const SP& r : nw) group.push_back(r);
            if (rec(group, i + 1, d + 1)) return true;
            group.resize(sz);
        }
        return false;
    }
    bool run(int n_, int dim_, const vector<uint8_t>& allowed_) {
        n = n_; dim = dim_; allowed = &allowed_; list.clear();
        for (u32 i = 0; i < allowed_.size(); i++) if (allowed_[i] && (i >> 1) != 0) list.push_back(i);
        vector<SP> group; group.push_back(SP{0, 0, 1});
        return rec(group, 0, 0);
    }
};
static bool has_subgroup(int n, int dim, const vector<uint8_t>& allowed) { GroupSearch gs; return gs.run(n, dim, allowed); }

// ---------------------------------------------------------------- the chain (no symmetry)
static u64 LEAVES = 0;
static bool adm(const cd* A, int m, int k, vector<vector<cd>>& scratch) {
    u32 d = 1u << m; double nrm = 0; for (u32 i = 0; i < d; i++) nrm += norm(A[i]);
    if (nrm < 1e-18) return true;
    if (k == 1) { LEAVES++; return is_unit(A, m); }
    vector<uint8_t> cheap(2u << (2 * m), 0);
    vector<cd>& Ap = scratch[2 * m]; vector<cd>& t1 = scratch[2 * m + 1]; vector<cd> t2(d);
    Ap.resize(d / 2); t1.resize(d);
    u32 np = 1u << m;
    for (u32 x = 0; x < np; x++) for (u32 z = 0; z < np; z++) {
        if (x == 0 && z == 0) continue;
        for (int s = 1; s >= -1; s -= 2) {
            project(A, m, x, z, -s, Ap.data(), t1.data(), t2.data());
            if (adm(Ap.data(), m - 1, k - 1, scratch)) cheap[sidx(m, SP{x, z, s})] = 1;
        }
    }
    return has_subgroup(m, m - 1, cheap);
}

// ---------------------------------------------------------------- symmetry group of T^n on signed Paulis
struct GElem { uint8_t perm[8]; uint8_t cmask; uint8_t k; };
static SP act(int n, const GElem& g, SP p) {
    u32 x = 0, z = 0; int s = p.s;
    for (int i = 0; i < n; i++) {
        int b = n - 1 - i; u32 xi = (p.x >> b) & 1, zi = (p.z >> b) & 1;
        int ci = (g.cmask >> i) & 1;
        if (ci && !xi && zi) s = -s;              // C_i: Z -> -Z
        if ((ci ^ g.k) && xi) zi ^= 1;            // C_i and K: X <-> Y
        int b2 = n - 1 - g.perm[i];
        x |= xi << b2; z |= zi << b2;
    }
    return SP{x, z, s};
}
static vector<GElem> full_group(int n) {
    vector<GElem> G; vector<int> perm(n); for (int i = 0; i < n; i++) perm[i] = i;
    do {
        for (int c = 0; c < (1 << n); c++) for (int k = 0; k < 2; k++) {
            GElem g; for (int i = 0; i < n; i++) g.perm[i] = perm[i]; g.cmask = c; g.k = k; G.push_back(g);
        }
    } while (next_permutation(perm.begin(), perm.end()));
    return G;
}

static vector<cd> Tn(int n) {
    vector<cd> v(1u << n); cd w = polar(1.0, M_PI / 4);
    for (u32 x = 0; x < (1u << n); x++) v[x] = pow(w, pc(x)) / sqrt((double)(1u << n));
    return v;
}

int main(int argc, char** argv) {
    if (argc < 3) { fprintf(stderr, "usage: nu_chain n k [class_filter]\n"); return 1; }
    int n = atoi(argv[1]), k = atoi(argv[2]);
    string filter = argc > 3 ? argv[3] : "";
    const char* dd = getenv("RANK_DATA_DIR"); DATA = dd ? string(dd) + "/" : "./";
    load_tables();
    auto T0 = chrono::steady_clock::now();
    auto secs = [&]() { return chrono::duration<double>(chrono::steady_clock::now() - T0).count(); };
    vector<cd> psi = Tn(n);
    vector<vector<cd>> scratch(2 * (n + 1));
    // classes of signed n-qubit Paulis under the generators
    vector<GElem> gens;
    for (int i = 0; i + 1 < n; i++) { GElem g{}; for (int j = 0; j < n; j++) g.perm[j] = j; g.perm[i] = i + 1; g.perm[i + 1] = i; g.cmask = 0; g.k = 0; gens.push_back(g); }
    for (int i = 0; i < n; i++) { GElem g{}; for (int j = 0; j < n; j++) g.perm[j] = j; g.cmask = 1 << i; g.k = 0; gens.push_back(g); }
    { GElem g{}; for (int j = 0; j < n; j++) g.perm[j] = j; g.cmask = 0; g.k = 1; gens.push_back(g); }
    u32 NS = 2u << (2 * n);
    vector<int> cls(NS, -1); vector<vector<u32>> classes;
    for (u32 i = 2; i < NS; i++) {
        if (cls[i] >= 0) continue;
        int id = classes.size(); classes.push_back({}); vector<u32> fr{i}; cls[i] = id;
        while (!fr.empty()) {
            u32 c = fr.back(); fr.pop_back(); classes[id].push_back(c);
            for (const GElem& g : gens) { u32 j = sidx(n, act(n, g, from_sidx(n, c))); if (cls[j] < 0) { cls[j] = id; fr.push_back(j); } }
        }
    }
    printf("nu(T^%d) <= %d ?  %zu classes of signed %d-qubit Paulis\n", n, k, classes.size(), n); fflush(stdout);
    vector<GElem> G = full_group(n);
    fprintf(stderr, "full group: %zu elements\n", G.size());
    vector<uint8_t> cheap_top(NS, 0);
    int ncheap_classes = 0;
    for (size_t ci = 0; ci < classes.size(); ci++) {
        SP Q = from_sidx(n, classes[ci][0]);
        string nm = pname(n, Q.x, Q.z);
        if (!filter.empty() && filter != nm) continue;
        // A_Q = Pi_{-sigma Q} T^n in the (n-1)-qubit picture
        vector<cd> AQ(1u << (n - 1)), t1(1u << n), t2(1u << n);
        project(psi.data(), n, Q.x, Q.z, -Q.s, AQ.data(), t1.data(), t2.data());
        bool cheap;
        long n_reps = 0, n_cheap_cosets = 0, n_cosets = 0;
        if (k == 2) {
            cheap = adm(AQ.data(), n - 1, 1, scratch);
        } else {
            // stabiliser of (Q, sigma)
            vector<GElem> St; for (const GElem& g : G) { SP r = act(n, g, Q); if (r.x == Q.x && r.z == Q.z && r.s == Q.s) St.push_back(g); }
            // cosets: term-side (Q1,s1) with Q1 in Q^perp \ {I,Q}, modulo multiplication by (Q,-sigma)
            SP Qm{Q.x, Q.z, -Q.s};
            auto canon = [&](SP p) -> u32 { u32 a = sidx(n, p); u32 b = sidx(n, smul(p, Qm)); return min(a, b); };
            vector<int> visited(NS, 0);          // 0 unvisited, 1 not cheap, 2 cheap
            int m = n - 1; u32 NS1 = 2u << (2 * m);
            vector<uint8_t> cheap1(NS1, 0);
            Recipe rQ = recipe(n, Q.x, Q.z);
            for (u32 i = 2; i < NS; i++) {
                SP p = from_sidx(n, i);
                if ((p.x == Q.x && p.z == Q.z) || !commute(p.x, p.z, Q.x, Q.z)) continue;
                if (canon(p) != i || visited[i]) continue;
                n_reps++;
                SP q = quotient_pauli(n, Q.x, Q.z, -Q.s, p);
                { SP q2 = quotient_pauli(n, Q.x, Q.z, -Q.s, smul(p, Qm)); if (q2.x != q.x || q2.z != q.z || q2.s != q.s) { fprintf(stderr, "coset images differ\n"); return 1; } }
                vector<cd> A1(1u << (m - 1)), s1(1u << m), s2(1u << m);
                project(AQ.data(), m, q.x, q.z, -q.s, A1.data(), s1.data(), s2.data());
                bool c1 = adm(A1.data(), m - 1, k - 2, scratch);
                // mark the whole Stab-orbit
                long orb = 0;
                for (const GElem& g : St) {
                    u32 j = canon(act(n, g, p));
                    if (!visited[j]) {
                        visited[j] = c1 ? 2 : 1; orb++; n_cosets++;
                        SP qj = quotient_pauli(n, Q.x, Q.z, -Q.s, from_sidx(n, j));
                        if (c1) cheap1[sidx(m, qj)] = 1;
                    }
                }
                if (c1) n_cheap_cosets += orb;
            }
            cheap = has_subgroup(m, m - 1, cheap1);
        }
        printf("class %c%s (orbit %zu, |Stab| %s): level-1 cosets %ld in %ld orbits, cheap cosets %ld -> class cheap: %s   [%.0fs, leaves %llu]\n",
               Q.s > 0 ? '+' : '-', nm.c_str(), classes[ci].size(), k == 2 ? "-" : to_string(G.size() / classes[ci].size()).c_str(),
               n_cosets, n_reps, n_cheap_cosets, cheap ? "YES" : "no", secs(), (unsigned long long)LEAVES);
        fflush(stdout);
        if (cheap) { ncheap_classes++; for (u32 c : classes[ci]) cheap_top[c] = 1; }
    }
    if (!filter.empty()) return 0;
    long ncheap = 0; for (u32 i = 0; i < NS; i++) ncheap += cheap_top[i];
    bool top = has_subgroup(n, n - 1, cheap_top);
    printf("cheap classes: %d, cheap signed Paulis: %ld (an agreement subgroup needs %d)\n", ncheap_classes, ncheap, (1 << (n - 1)) - 1);
    printf("RESULT: nu(T^%d) <= %d is %s  [%.0fs, leaves %llu]\n", n, k, top ? "NOT REFUTED by the chain (admissible)" : "REFUTED: nu >= k+1", secs(), (unsigned long long)LEAVES);
    return 0;
}
