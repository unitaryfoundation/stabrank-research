# Symbol table for `main.tex` (Dicke proxy paper), 2026-10-04

Built during the notation and clarity pass. Line numbers refer to
`main.tex` after that pass (commit on main of 2026-10-04); "scope"
says where a locally defined symbol is live. Conventions adopted are
listed first, then the table, then the collisions resolved and the
reuses left in place.

## Conventions adopted

- Vectors and states: bare letters, not kets. Named vectors are bare
  (`\psi`, `\phi_z`, `T`, `\ccz`, `\delta_{n,k}`, `d_{n,k}`, `w_n`,
  `u_{n,\beta}`, `v_{n,\beta}`, `s`, `t`, `g_n`); the ket is reserved
  for computational basis vectors `\ket{x}`, `\ket{0^n}`, `\ket{e_i}`,
  and the unnormalized `\ket{+} = \ket{0} + \ket{1}`. The state `T`
  is never written `\ket{T}`.
- Identity: `\I` (`\mathbb{1}`) everywhere; no bare `I`.
- Linear maps and channels: capital Latin for operators and gates (`X`,
  `Z`, `H`, `S`, `Q`, `P`, `C`, `V`, `A_p`, `J_p`, `M_n`), capital
  Greek only for postselected maps and projectors (`\Pi`, `\Theta`,
  `\Xi`, `\Phi`, `M_n`); no capital Greek names a vector, state,
  set, or scalar (`\Lambda` for a set of strings and `\Omega`, `\Theta`
  in asymptotics excepted; little `\omega(\cdot)` in the asymptotic
  sense occurs in the introduction and cor:transfer beside `\omega =
  e^{i\pi/4}`, left as standard).
- Complex Euclidean spaces: `\complex^{\F_2^n}`, `\Sym_n`, calligraphic
  only for finite collections (`\mathcal{D}`, `\mathcal{S}_n`,
  `\mathcal{L}_s`, `\mathcal{M}_{m,d}`, `\mathcal{F}_m`,
  `\mathcal{W}(m)`, `\mathcal{W}_r`, `\mathcal{K}`, `\Paulis_n`,
  `\hyp`).
- Stabilizer state: nonzero vector fixed up to phase by `2^n` Paulis,
  scalar multiples included (Appendix A). "Stabilizer ray" is gone.
- Decomposition, term, optimal, minimal: as in Appendix A; "stabilizer
  decomposition" only in the abstract and the first sentence of the
  introduction.
- Layer = the weight-`k` set `\Lam{n}{k}` or the Dicke level `k`;
  weight = Hamming weight `|x|`. Rank = stabilizer rank throughout.
- Hadamard `H = (X+Z)/\sqrt 2`, normalized (Appendix A, once).
- The `T` gate is always `T_a` with a qubit label; bare `T` is the
  state. `\op{CNOT}(a, g)` has control `a`, target `g`.
- Bits are `\beta \in \{0,1\}`; signs are `\epsilon \in \{\pm 1\}`;
  growth constants in proofs are `K, \alpha > 0`; the packing slack
  is `\eta > 0`.

## Table

| symbol | meaning | defined (line) | scope |
|---|---|---|---|
| `\chi(\psi)` | stabilizer rank | 114 (intro), 1315 (eq:chi) | global |
| `T`, `\omega` | magic state `\ket0 + \omega\ket1`, `\omega = e^{i\pi/4}` | 119, 291 | global |
| `d_{n,k}` (`\dk`), `\delta_{n,k}` | Dicke state, unnormalized layer indicator | 137, 280, 1422 | global |
| `w_n` (`\wst`) | `W` state `d_{n,1}` | 140 | global |
| `h(n)` | number of ones in the binary expansion of `n` | 178, 291 | global |
| `S(m)`, `S(U)` | spanning number of `\Sym_m`, of a subspace `U` | 157, 1518 | global |
| `c_{\mathrm{sym}}` | exponent of `S(m)` | 299 (eq:csym) | global |
| `\phi_z` | `\ket0 + z\ket1` | 293, 1441 | global; `z` indeterminate in 2.2 and App. C (513) |
| `c_\psi`, `c_T` | rank exponent of `\psi^{\otimes m}` | 302, 1533 (eq:cpsi) | global |
| `\Sym_n` | symmetric subspace | 294, 1436 | global |
| `y_{p,\beta}` | slot vectors of eq:slots | 518 | 2.2, App. C |
| `A_p` | map `\complex^2 \to \Sym_5`, `A_p\ket\beta = y_{p,\beta}` | 528 | 2.2, App. C |
| `J_p` | `J_1 = X`, `J_2 = XZ`, `J_3 = Z` | 530 | 2.2, App. C |
| `V` | isometry `\ket\beta \mapsto \ket{\beta^5}` | 530 | 2.2, App. C |
| `M_n` | product of all `CZ_{ij}` | 534, 1292 | global |
| `H` | Hadamard gate, normalized | 534, 1292 | global |
| `\hyp`, `E(\hyp)`, `\chi(\hyp)`, `\eff_k` | hypergraph, edge set, rank of its edge indicator, efficiency | 661-669 | 2.3, App. D |
| `e_i`, `e_F` | unit string, indicator string of a set of positions | 658-660, 1214 | global |
| `K^{(k)}_v`, `K_n`, `K_{a,b}` | complete hypergraph, complete graph, complete bipartite graph | 672, 787 | 2.3, 2.5, App. D, F |
| `c^*_k` | layer constant | 683 (eq:layerconst) | global |
| `G`, `\chi(G)` | graph, rank of its edge indicator | 787 | 2.5, App. F |
| `\gamma(a,b)`, `c^{**}` | rank of `w_a \otimes w_b`, its normalized infimum | 792 (eq:gamma) | global |
| `c^*` | `c^*_2 / 2` | 803 (eq:tiling) | 2.5, 3, App. F |
| `S`, `x_S`, `e_S`, `A`, `\tau_A` | vertex set `\{2..7\}`, restriction, its string, flat, phased indicator | 813-817 | thm:tile16 |
| `L`, `R`, `f_j`, `\Lambda`, `\psi_{a,b}` | sides, unit strings on `R`, support set, target | 877-885 | 2.5, App. F |
| `\mathcal{D}` | decomposition (a finite set of stabilizer states) | 1327 | global |
| `\F_2^n`, `\complex^{\F_2^n}`, `\ket x` | strings, `n`-qubit space, basis | 1208 | global |
| `\ind{A}` | indicator vector of a set of strings | 1212 | global |
| `0^n`, `1^n`, `|x|`, `\ip{z}{x}` | constant strings, weight, `\F_2` inner product | 1214-1217 | global |
| `[\mathsf P]` | Iverson bracket | 1219 | global |
| `X^a Z^z`, `X`-part `a`, `Z`-part `z` | Pauli operators | 1225 (eq:pauli) | global |
| `\theta X^a Z^z` | Hermitian Pauli, `\theta \in \{\pm1,\pm i\}` | 1232 | global |
| `d, W, x_0, q, l` | canonical-form data | 1242 (eq:canonical) | App. A, B (ccz) |
| `A`, `A_0` | support and direction space of a stabilizer state | 1251 | App. A, E |
| `r(y)` | `\integer_4` phase function | 1256 (eq:phase) | App. A, B |
| `N_n`, `\Stab_n` | number of stabilizer states up to phase; fixed set of unit representatives | 1268 | global |
| `\mathcal{L}_s` | Lagrangian of `s`, pairs `(a,z)` | 1278 | global |
| `S`, `CZ_{ij}`, `\op{CNOT}(a,g)`, `P_\pi`, `T_a` | gates | 1292-1303 | global |
| `\kappa` | complex conjugation | 1306 | App. A, E, G |
| `\Pi^\epsilon_Q` | Pauli projector, `\epsilon \in \{\pm 1\}` | 1360 | global |
| restriction to `\{x_p = \beta\}` | slice with coordinate deleted | 1362 | global |
| postselected map | composition of Cliffords, stabilizer tensor factors, Pauli projectors, restrictions | 1397 | global |
| `\Lam{n}{k}` | weight-`k` layer | 1420 | global |
| `E_{n,\beta}`, `u_{n,\beta}`, `v_{n,\beta}` | parity class, its indicator, image under `S^{\otimes n}` | 1447-1455 (eq:uv) | global |
| `\ket +` | `\ket0 + \ket1`, unnormalized | 1463, 1742 | global |
| slices `a, b` of `t` | `t = \ket0 \otimes a + \ket1 \otimes b` | 1472 (eq:slices) | global |
| `t_{n,k}`, `\mathcal{R}_{n,k}` | residue-class indicator, residue set | 1482-1489 | prop:sym |
| `f(a,b)` | `ab(a^4 - b^4)` | 1734 (eq:f) | App. B |
| `\ccz` | CCZ state | 1743 (eq:ccz) | App. B |
| `\Theta`, `\Xi`, `\Phi`, `\Phi_k` | postselected maps of the converse | 1787, 1817, 1833, 1871 | App. B |
| `q = 2^d`, letters, blocks `x_j` | alphabet size, elements of `\F_2^d` | 1938-1942 | App. B.2 |
| `\mu(x)`, `\mathcal{M}_{m,d}`, `L_\mu`, `\delta_\mu`, `\psi^\mu` | letter count, count vectors, generalized Dicke sets and indicators | 1944-1958 | App. B.2 |
| `\Sym_m(\complex^q)` | block-symmetric subspace | 1956 | App. B.2 |
| `t(m,d)` | `T`-count `4(2^d-1)(m-h(m))` | 1968 | App. B.2 |
| `\pi_U`, `p_U(\mu)` | parity bit of `U`, parity column, parity weight of a count | 2011-2016 | lem:parity, thm:upper-d |
| `R_U`, `G(x)`, `\tau`, `\tau'` | parity register, garbage values, fixed stabilizer states | 2041, 1646 | proofs of transfer |
| `\Paulis_n` | Hermitian Pauli strings | 2102 | App. B.2 |
| `D`, `D_3`, `\Pi^{(3)}`, `W_\sigma` | `2^n`, dimension of the symmetric cube, its projector, factor permutations | 2145-2149 | App. B.2 |
| `\nu_n`, `p_a`, `p_b`, `p_{ab}` | moment constant and the three inner products | 2165-2167 | lem:moments, lem:reduction |
| `\sigma_p(z)`, `\sigma_{p,n}` | coefficient polynomials of eq:fiveblock and their coefficients | thm:lift proof | App. C |
| `C_1, C_2, C_3` | Clifford unitaries realizing `A_p` | lem:fiveblock proof | App. C |
| `\mathcal{W}_r` | spans of `r`-subsets of `\Stab_m` | thm:spanning proof | App. C |
| `\eta` | packing slack | App. D, layerconst proof | App. D |
| `g_n` | `\delta_{n,0} + \delta_{n,1}` | 2704, 3611 | App. D, F |
| `U`, `U_m` | CNOT circuits folding parity into the last qubit | lem:oddhyper, 3614 | App. D, F |
| `\bar a`, `\theta`, `\lambda` | `X`-part without last bit, fourth roots of unity | lem:xsparse | App. D |
| `\mathcal{F}_m`, `\chi_{\mathcal{F}}(m)` | weighted `W` class, its minimum rank | 2841 | thm:W proof |
| `b^{(j)}` | pair vector `\ket{01}+\ket{10}` on qubits `2j-1, 2j` | 2894 | App. E |
| `A`, `\tau_A`, `p_i`, `t_{ij}` | flat, phased indicator, weight-6 strings, plane vectors at `(8,2)` | 2950-2959 | App. E |
| `u, v` slices, `\mu_j`, `P_j`, `C_P` | slice data of lem:slice, controlled Pauli | 3018-3080 | App. E, G |
| `\mathcal{S}_n` | dictionary of `N_n` non-parallel stabilizer states | 3112 | App. E, F, G |
| `\rho(s)` | residue map | 3150 | prop:exact |
| `G_5`, `J_5`, `D_5`, `\mathcal{D}'` | symmetry groups of `w_5`, base decompositions | 3118, 3195, 3202 | prop:exact |
| `r_A, w_A, \delta_A, e_A`, and `r_B, w_B, \delta_B, f_B` | block vectors | 3448-3452 | App. F |
| `G_\phi` | Pauli symmetry group | 3493 | App. F |
| `\mathcal{W}(m)`, `\chi_{\mathcal{W}}(m)`, `\beta(m)` | block class, its minimum rank, additive target | 3539-3541 | thm:wproduct proof |
| `\op{Fib}(w,Q,\epsilon)`, `\op{Two}(v)`, `\mathcal{K}` | fiber, two-term search, index-2 subgroup | 3627, 3704, lem:fiber proof | App. F.4 |
| `\mathcal{B}`, `\mathcal{V}`, `\bar{v}` | $(r-2)$-subset of terms, `\Span(\mathcal{B} \cup \{\phi\})`, image modulo it | lem:quotient | App. F.4 (lem:quotient) |
| `p = 10^9 + 9`, `p' = 2\,013\,265\,921` | primes of the modular candidate generation (quotient enumeration; gamma(3,4) census) | lem:quotient paragraph; item 3 proof | App. F.4 |
| visible term | term of a sliced decomposition whose restriction to the slice is nonzero | item 3 proof (first use), item 4 | App. F.4 |
| `V`, `\xi_0, \xi_1, \xi_2`, `w'` | Clifford `H_2 (H S^\dagger)_5`, `V(g_2 \otimes g_3)` and its slices along qubits 5 and 2, `(1-i)\ket{00} + \ket{01} + \ket{10}` | item 4 proof, eq:base34 | App. F.4 (3,4) list |
| `S_3 \times S_4`, `S_4 \times S_4` | symmetric groups of qubit permutations (plain `S_n`, as `S_3` in App. B.2); gates always carry a qubit label (`S_a`) | item 4 proof | App. F.4 |
| `u, d, S, x_0, \alpha` | parametrization data of lem:param | 3715 | lem:param, prop:search |
| `s_y`, `F_j`, `P_\tau`, `\mu_\tau`, `z_\tau` | slices along three qubits and their transport | App. G (2) | App. G |
| `J_4`, `\lambda_k`, `D_g` | symmetry group of order 384 and its lift | 4034-4040 | App. G |
| `c`-separable, `b'`, `a_0` | separability notion | Section 3 | Section 3 |

## Collisions resolved

| before | after | why |
|---|---|---|
| `e_1, e_2, e_3` slot vectors vs unit strings `e_j` | `y_{p,0}, y_{p,1}` (lowercase Latin, as Watrous uses for vectors; `y` as a generic string letter stays) | same symbol, both global |
| `L_p` Paulis vs `L_n` dictionary (`L_3` ambiguous) vs `L` side vs `L_\mu` | `J_p`; dictionary `\mathcal{S}_n` | `L_3` meant two things |
| `K_5` CZ product vs `K_6` complete graph | `M_n` for the CZ product | both in Section 2 |
| `H` hypergraph vs `H` Hadamard | `\hyp` | both in Section 2 |
| `H` hyperplane (lem:oddhyper) | `E_{n,1}` | already defined in Appendix A |
| `H` subgroup (lem:fiber), `H_5`, `N_5` group vs `N_5` count, `G` group vs `G` graph | `\mathcal{K}`, `J_5`, `D_5`, `J_4` | `N_5 = 2\,423\,520` and the group `N_5` met in Appendix F |
| `V` isometry vs `V` direction space | `A_0` | Appendix E reused `V` |
| `\tau` direction string vs `\tau_A` | `w` | both in Appendix E |
| `\epsilon` as bit, sign, and small real | `\beta` bit, `\epsilon` sign, `\alpha`/`\eta` reals | three meanings |
| `P_{n,\epsilon}` parity class vs Pauli `P` and `P_U` | `E_{n,\beta}`; `P_U(x)` becomes `\abs{\pi_U(x)}` | `P` is the Pauli letter |
| `\kappa_n` vs conjugation `\kappa`; `\kappa` scalar in prop:search | `\nu_n`; `\lambda` | |
| `g` overlap in lem:moments vs `g(x)`, `g_n` | `p_{ab}` | |
| `\mu(m)` min rank vs `\mu_j` fourth roots (same proof region) | `\chi_{\mathcal{F}}`, `\chi_{\mathcal{W}}` | |
| `\ind{S}`, `\ind{e}` strings vs `\ind{A}` vectors | `e_S`, `e_F` | one notation per concept |
| `f = e_1+e_2+e_8`, `f_p` polynomials vs `f(a,b)` | inlined; `\sigma_p` | |
| `z_n` vector vs `z` Z-part | inlined `\ket{0^n} + \ket{1^n}` | |
| `x` indeterminate vs `x` string | `z` | |
| `s` vertex count vs `s` stabilizer state | `v` | |
| `T_c, T_a` states in lem:round vs `T_a` gate | `T \otimes T \otimes T` | |
| `S = \{1,2,3\}` in Appendix G vs `S` gate | removed | |
| `\mathcal{T}` vs `\mathcal{D}` decomposition | `\mathcal{D}` | |
| `(u,v)` vs `(a,z)` Lagrangian pairs; `X^a Z^b`, `X^u Z^v` | `(a,z)`, `X^a Z^z`, `X^u Z^z` | |
| `C, \epsilon` growth constants vs Clifford `C` | `K, \alpha` | |

## Reuses left in place (distinct scopes, noted)

`a, b` (amplitudes in App. B; slices; side sizes in 2.5/F; `a, q` in
thm:lift), `A` (sets of several kinds), `S` (gate, spanning number,
vertex set in thm:tile16, support union in lem:param), `d` (qubit
count; vector in lem:param), `f_j` (strings on `R`) vs `f(a,b)`,
`\theta` and `\lambda` (unit scalars), `\mu` (letter count in App. B;
fourth roots in E, F, G), `\nu` (`\nu_n` in B; group element in E),
`U` (subspace in 2.2; index set in lem:parity; circuit in D, F), `t`
(vectors; `t(m,d)`; `t_{n,k}`; `t_{ij}`), `l` (canonical phase vector;
index), `i` (imaginary unit; index), `\omega` (eighth root; little-o
asymptotics), `\beta` (bit; `\beta(m)` in F), `G` (graph; `G(x)`
garbage; `G_5`, `G_\phi`), `W` (canonical matrix; `W_\sigma`), `D`
(`2^n`; `D_5`; `D_g`).
