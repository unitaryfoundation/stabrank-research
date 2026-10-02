# The stabilizer rank of $D^n_2$: state of the art after round 21

Compiled 2026-09-26 from `REPORT.md` and the route files of `attacks/round21-D2/`. $D^n_2=\mathbf 1_{\Lambda_2}$, $\Lambda_2=\{x\in\mathbb F_2^n:\lvert x\rvert=2\}$, equivalently the graph state $\Psi_{K_n}$. $\chi$ is the exact stabilizer rank, $N=\binom n2$, and $\gamma(a,b)=\chi(W_a\otimes W_b)$.

**Labels.**
- **Refereed**: passed an independent referee (route 15 for the $n=7$ chain, route 33 for the phase-2 results, route 11 for route 5's rank-3 theorem), possibly with the referee's fixes.
- **Plausible**: full hand proof by one agent, not independently refereed. "(coord.)" marks items the coordinator re-derived by hand, which is a check but not a referee.
- **Conjecture**: stated, with evidence only.
- **Refuted**: shown false by an explicit counterexample.

Every item below cites its source file; statuses are copied, never upgraded.

## 1. Exact values and bounds

| $n$ | $\chi(D^n_2)$ | status and source |
|---|---|---|
| 4 | 2 | known before round 21. Two optimal forms: the sieve and $\mathbf 1_V-\mathbf 1_{\{0,1^4\}}$ (route 6, Plausible (coord.)) |
| 5 | 2 | known. The sieve pair $\tfrac12(\mathbf 1_V\mp(-1)^{e_2}\mathbf 1_V)$ |
| 6 | 3 | known. **Unique** optimal decomposition: sieve pair plus $-\delta_{1^6}$ (`01` Thm 7, **Refereed** with two fixes in `33` §8) |
| 7 | 5 or 6 | $\ge5$: **Refereed** (`15`, no gaps; chain `01` Thm 6, `12`, `14`, `03` Thm 4.1). $\le6$: construction (route 4, Plausible) |
| 8 | 5 or 6 | $\ge5$ by restriction from $n=7$. $\le6$: rank-3 merge tile plus $K_{2,6}$ (`01`, Plausible (coord.)). Agent conjecture: 6 (`16`) |

**General lower bounds.**
- $\chi(D^n_2)\ge\lceil(n-1)/2\rceil$, via the $W_{n-1}$ slice. Known before round 21.
- Relative recursion $\chi(D^{n+3}_2)\ge\chi(D^n_2)+1$ (`07` Thm 3.3, Plausible; Case 3 checked by the coordinator). Rate $1/3$, so it improves no number today; it propagates future small values.
- Common-support rank of $K_n$ is $\ge n/3$ (`18` Cor 2.3, **Refereed**).

**Structural facts about $n=7$** (all **Refereed** in `15`):
- no term of a 4-term decomposition has support $V_{\rm even}(7)$;
- every hyperplane section of $K_7$ has rank $\ge3$;
- no weighted $K_7$ with all 21 weights nonzero has rank 3 (`13` Thm 4.1; this one is Plausible, coordinator-checked in outline).

**Small graph tiles.** $f(r)$ is the maximum number of edges of a rank-$r$ graph tile.
- $f(1),f(2),f(3)=4,10,16$. The value $f(3)=16$ is `05` Thm 7.1, **Refereed** by route 11 with one fix.
- $f(4)\ge20$, $f(5)\ge30$ (Plausible).
- Every graph with $\ge17$ edges has $\chi\ge4$.

**$W\otimes W$** (`03`, `09`, `25`).
- $\gamma(3,3)=3$ and $\gamma(3,4)=\gamma(4,4)=4$ by hand (Refereed in `15` via `03` Thm 4.1).
- $\gamma(3,6)\le5$ (Plausible (coord.)). This refutes $\gamma(3,b)=b$.
- $K_{3,3}$ recursion $\gamma(3s,3t)\le2st+\gamma(s,t)$, with fixed point $1/4$ (**Refereed**, `33` §4).
- Reduction: the exponent of $\chi(D^n_2)$ equals the exponent of $\gamma(m,m)$ (known before round 21).

**Rank of $W_5$ at 3.** Exactly 197 rank-3 decompositions (**Refereed** correction in `33` §8; `01` Thm 8's count of 157 was Refuted). The moduli lie in $\{1,\tfrac12\}$.

## 2. Upper bounds and the tile record $120/19$

**Tiling theorem** (before round 21). $c^\ast:=\lim\chi(D^n_2)/n^2=\inf_G\chi(\Psi_G)/(2\lvert E(G)\rvert)$. So a tile of efficiency $\mathrm{eff}=\lvert E\rvert/\chi$ gives $c^\ast\le1/(2\,\mathrm{eff})$. Before round 21 the record was efficiency $16/3$ ($K_6$ plus a pendant edge).

**The basic gadget: the $K_6$ sieve.** On $A=V_{\rm even}(S)$ with $\lvert S\rvert=6$,
$$\tfrac12\big(\mathbf 1_A-(-1)^{e_2}\mathbf 1_A\big)=\mathbf 1_{K_6(S)}+\delta_{1_S}.$$
Two terms give 15 edges plus one **junk point** $1_S$. The whole game is to cancel junk cheaply.

**Efficiency 6** (route 4, Plausible (coord.)). Take two $K_6$ blocks meeting in $\le1$ vertex: two sieve pairs plus the single line term $\delta_{1_{S_1}}+\delta_{1_{S_2}}$. That is 5 terms for 30 edges. Consequences:
- $c^\ast\le1/12$, and $\chi(D^n_2)\le\lceil n(n-1)/12\rceil$ when an $S(2,6,n)$ exists;
- refutes `conj:eff` of the Dicke paper.

**Record, efficiency $120/19$** (route 22, Plausible (coord.)). Take $\Gamma=L(K_{2,2,2,2})$: 24 vertices, 120 edges, decomposed into 8 edge-disjoint $K_6$'s ($K_6$ stars $B_a$) meeting pairwise in $\le1$ vertex.
- Eight sieve pairs (16 terms) give $\Psi_\Gamma+\sum_a\delta_{1_{B_a}}$.
- The affine relations among the 8 junk points are the cuts $\delta(U)$, so the only relation is $U=[8]$. The junk is therefore affinely $\Xi_6=\{0,e_1,\dots,e_6,1^6\}$.
- $\Xi_6$ has rank $\le3$: a sieve on a 5-flat plus one 2-flat with phase $(1,1,1,-1)$.
- Total: 19 terms, 120 edges. So $c^\ast\le19/240\approx0.0792$ and $\chi(D^n_2)\le\tfrac{19}{120}\binom n2+o(n^2)$ (via Wilson).

**Why $120/19$ is optimal in its class** (routes 26, 36).
- *Cluster inequality* (`26` Thm 2.2/Cor 2.3, **Refereed**). A cluster (terms on one support flat) of $\le2$ terms has $e_K\le6\lvert K\rvert+3j_K$ ($j_K$ = its junk points), with equality only for the $K_6$ sieve. So if no flat carries $\ge3$ terms, $\lvert E\rvert\le6r+3J_{\rm res}$. It rests on route 4's slack lemma $e\le12+3j$, re-derived independently in `33` §2.
- *General form* (`26` Thm 7.1, Plausible): $\lvert E\rvert\le6r+\sum_K\varepsilon_K$ with $\varepsilon_K\le\min(3j_K,\binom{d_K+1}2)$. Checked against $120/19$: $\sum\varepsilon_K=24\ge6$.
- *Junk-rank lower bound* (`36` Thm 1.2, Plausible): $\chi(\text{junk})\ge\lceil(t-\tau_2(R))/2\rceil$, where $R$ is the relation code and $\tau_2$ meets every relation twice. So $\chi\ge\lceil t/2\rceil-\dim R$, exact for disjointly generated relations.
- *Efficiency inequality* (`36` Thm 4.1, Plausible): each independent junk relation buys at most 6 edges beyond efficiency 6. It is sharp at the record: $120-6\cdot19=6$. **So $120/19$ is optimal among $K_6$ packings with disjointly generated relation codes.**
- Other data (Plausible): the line-graph family $30h/(5h-2)$ is exact; the petal family has efficiency $180/29$; the Veronese ($PG(3,2)$ minus a spread) tile gives at most $45/7$.
- The supremum of the $K_6$-packing mechanism lies in $[120/19,15/2)$. The upper end would be approached iff dense relation codes have junk rank $\lceil(t-\tau_2)/2\rceil$ (`36` Q5.2; $GQ(3,5)$ is a candidate).

**Small-$n$ upper table** (route 4, Plausible): $n=4..16$ gives $2,2,3,6,6,8,11,13,14,18,21,26,28$.

**Refuted formulas.**
- $\chi(D^n_2)=\lceil n(n-1)/12\rceil$ (route 4) predicts 4 at $n=7$, so it is refuted by $\chi(D^7_2)\ge5$.
- $c^\ast=1/12$ (route 4) is refuted by the $120/19$ tile.

## 3. Lower-bound techniques and their caps

Best unconditional lower bound: **$\lceil(n-1)/2\rceil$**, plus exact small values. The best upper bound is quadratic, $\tfrac{19}{240}n^2$. Every technique tried is capped as follows.

| technique | what it gives | cap / barrier | status of cap |
|---|---|---|---|
| Projection–separation (Lemma A, A$^+$), single kills | $\lceil(n-1)/2\rceil$ | $n/2+O(1)$: matched terms ($\lvert\Phi^+\rangle^{\otimes n/2}$ plus CZ), GHZ$_4\otimes\lvert0\rangle$ (`02` Thms 3.2, 8.2) | Plausible |
| Group kills, T-rich terms (`07` Thm 4.3) | rate $\tfrac12-O(\log\tau/\tau)$ | killer commutation $a_i^{\mathsf T}(\beta_i+\beta_j)a_j=0$ (Witt index) | Plausible |
| Cherry kill, $\delta_0$-class (`21` Lemmas 1.1, 2.1, Thm 3.1) | $f(m)\ge2+f(m-3)$ when classes cross | residual: laminar decompositions (`21` Thm 5.1) | kill **Refereed**; residual open |
| Contraction/one-Pauli kills (`23` Lemmas 1.1, 1.2) | 2 kills for 3 vertices (close pairs) | pure-$Z$ pairs are unkillable (`23` Prop 10.1) | **Refereed** (lemmas) |
| Coverage / support dimension (`06` §4, $e(d)$ in `23`) | quadratic for bounded-dimension terms | useless for high-dimensional terms | $e(d)$ **Refereed** |
| Fidelity / Gram (`23` Thm 5.1, 7.4) | $r\ge\lambda_{\min}\tfrac{32}{225}N$ | ill-conditioned pure-$Z$ clusters; path gadget (`23` Prop 12.1) | Plausible |
| Flattenings, local invariants, algebraic complexity (`10`) | $\le$ tensor rank (linear) | border rank of $D^n_2$ is 1 (`10` Prop 2.2) | Plausible (coord.) |
| Arithmetic: Galois, 2-adic, Gram integrality (`06`) | nothing super-linear | $\mathrm{rk}_{\mathbb Q(i)}=1$; denominators kill the shadow | Plausible |
| $\pi$-adic degree, odd-coset theorem (`19`) | $\mu\ge0.268n$ or $\Omega(n^2)$ junk-like terms | ultrametric, hence hitting-set bounds (linear) | odd-coset **Refereed** |
| Archimedean sizes (`30`) | covering, extent, depth coverage | explicit fake with $n/2+3$ terms passes all (`30` Thm 5.1) | Plausible |
| Restrictions, random restrictions, rigidity (`24`, `27`) | constants | common-subspace barrier; not even slope $>1/2$ | Plausible |
| Kneser/matrix method (`31` Thm 5.1) | inertia bounds for partitions | fails exactly for stabilizer phases: weights $\le4$ see only the rank-2 sieve | Plausible |
| Direct sums DS($\kappa$) (`02` §7) | slope $>1/2$ from one small value | $\kappa\ge2$ needed: $\chi(2K_3)=2$ | Plausible (coord.) |
| Mod-4 blindness (`32`), mod-4 wall (`29` Cor 2.4) | constants | big terms meet everything | wall **Refereed** (only-if direction) |
| Common-support terms (`18` Thm 2.1) | common-support tile $\le\tfrac92k^2$ edges | only for common support | **Refereed** |
| Local normal forms (`28`) | — | equivalent to the quadratic conjecture | Plausible |

**Two unifying diagnoses.**
- Every per-term, ultrametric or restriction-based invariant is capped at slope $1/2$ by the Bell-pairing subspace.
- Every quadratic mechanism must charge for **junk cancellation at weights $\ge6$**: the sieve self-similarity of routes 22, 26, 29, 31, 32.

## 4. Conditional results

**4.1 Slope $2/3$ via SCNC** (routes 23 and 21).
- *Three-way split* (`23` Thm 7.2; case split **Refereed**, `33` §6). Every optimal decomposition gives one of: (R1) $+1$ per vertex; (R2) 2 kills for 3 vertices; (R3/R4) $\Omega(n^2/\log^2n)$; or a residual.
- *Residual sharpened* (`23` Part II–III, Plausible):
  - after Bell kills in the class $D^m_2+\gamma\delta_0$, every close pair is pure-$Z$, meaning its common stabilizers are all $Z$-type;
  - graph-like clusters (points and lines) cannot be residual (`23` Cor 13.3);
  - a residual needs a cluster of dimension $O(\sqrt m)$ with $\lambda_{\min}<r^22^{-0.87\sqrt m}$ (`23` Thm 13.4).
- *Stacking the cherry kill* (`21` Thm 7.3, Plausible) adds that the residual must also be **laminar**.
- **SCNC (Stabilizer Condition Number Conjecture, `23` §13).** An independent family of $s$ stabilizer states, no pair of which shares a stabilizer with nonzero $X$-part, has $\lambda_{\min}\ge s^{-O(1)}$. Paths attain $s^{-2}$ (`23` Prop 12.1). SCNC $\Rightarrow\chi(D^n_2)\ge\tfrac23n-O(n^{2/3})$. **Conjecture.**
- Refuted along the way: the local no-cancellation Conjecture 8.4 of `23`, including its corrected form (path gadget, Plausible).

**4.2 Slope $\tfrac12+\epsilon$ via laminar decompositions** (`21` Thm 5.1; the reduction is **Refereed**).
- $f(m)\ge\min\{2+f(m-3),\lambda(m)\}$, where $\lambda$ is the length of the shortest laminar decomposition.
- **Conjecture L:** $\lambda(m)\ge(\tfrac12+\epsilon)m-C$.
- Proved facts about the laminar case (Plausible):
  - Hessian families (all terms of dimension $>2\log_2(2r)+2$) fall into (R2) or the quadratic branch (`21` Prop 8.1);
  - GHZ$_4$-only decompositions have slope 1;
  - matched terms with $\ge2$ pairings are never laminar.

**4.3 Quadratic via junk accounting** (route 26).
- **Conj 3.4:** in locally minimal decompositions with clusters of $\le2$ terms, $J_{\rm res}=O(r)$.
- **Conj 7.2:** $\sum_K\varepsilon_K=O(r)$ in locally minimal decompositions.
- Either one, with the Refereed cluster inequality or Thm 7.1, gives $\binom n2\le(6+C)r$, i.e. $c^\ast\ge1/(12+2C)>0$. **Conjecture.**
- Its pointwise form (`32`): a flat serving $m$ weight-6 points pays $\Omega(m)$. All junk routes (22, 26, 29, 32) converge on this question.
- Related open questions (Conjecture): route 18's $P(n)=\Omega(n^2)$ and $B(m,m)=\Omega(m^2)$ (Graham–Pollak type, route 31) would settle the cancellation-free case.

**4.4 Bipartite constant $c^{\ast\ast}=1/4$** (`25` Conj 1.1). $\chi(\Psi_G)\ge\lvert E\rvert/4$ for bipartite $G$, equivalently $\gamma(a,b)\gtrsim ab/4$. It implies $c^\ast\ge1/16$ through the $W\otimes W$ reduction. It is met exactly at $(2,2t)$, $(3,3)$, $(4,4)$, $(3,6)$, $(6,6)$, $(9,9)$, and the $K_{3,3}$ recursion has fixed point exactly $1/4$. **Conjecture.** Partial result (`25` 7.2, 8.2, Plausible): at $a=3$, $r\ge\lceil b/2\rceil+\tfrac3{14}N_0+\tfrac1{14}N_1$, and near-optimal decompositions are mostly maximally entangled across the cut.

**4.5 Odd-flat hitting number $h(n,2)$** (routes 19, 30, 34, 35).
- $h(n,K)$ is the least number of (support, depth $\le K$) pairs such that every flat $F$ with $\lvert F\cap\Lambda_2\rvert$ odd meets some support in a nonempty flat of dimension $\le$ its depth. Known: $\Omega(n/K)\le h\le O(n^2)$.
- If $h(n,2)$ is super-linear and some optimal decomposition has depth $\le2$ (**D$_\exists(2)$, Conjecture**), then $\chi(D^n_2)$ is super-linear. All known decompositions have depth $\le2$.
- `35` Prop 8.1 (Plausible) removes the depth hypothesis: $\chi\ge\lvert\mathrm{Deep}_K\rvert+h(n,K)$ over the odd flats avoiding the deep supports. This needs a *robust* $h$.
- `35` Thm 4.1 (Plausible (coord.)): local minimality alone does not bound depth. Sieve products have depth $2\log_2r$.

**4.6 Direct sums** (`02` Thm 7.4, Plausible). DS($\kappa$), i.e. $\chi(D^a\oplus D^b)\ge\chi(D^a)+\chi(D^b)-\kappa$, together with one value $\chi(D^s_2)\ge\lfloor s/2\rfloor+\kappa+1$, gives slope $>1/2$. We know $\kappa\ge2$. $s=8$ is already excluded, since $\chi(D^8_2)\le6$.

## 5. Corrections to earlier papers and claims

**Dicke paper (`writeup/dicke/main.tex`).**
1. **`lem:hulldim` is wrong** (routes 9 and 5, Plausible (coord.)). Its multi-component formula gives 5 for $2K_3$, but the hull dimension is 4. Correct statement: $d=v-c-[G\text{ bipartite}]$. The rank-2 theorem uses only $v\le d+c+1$, which still holds.
2. **`eq:rank2shape` is incomplete** (route 5, Plausible (coord.)). It misses quadrics with $Q\vert_R\ne0$, whose level sets have $2^{d-1}$ points; example $K_{2,4}=W_2\otimes W_4$ (8 edges, rank 2). The bound of 10 edges at rank 2 is unaffected. Route 9's rank-2 structure lemma (Plausible) gives a hand replacement for the computer step of `prop:rank2general`.
3. **`conj:eff` is refuted** (route 4, Plausible (coord.)): efficiency 6, then $120/19$ (route 22).
4. **"The sieve is the unique optimum for $n\le6$" is false at $n=4$** (route 6, Plausible (coord.)): $D^4_2=\mathbf 1_V-\mathbf 1_{\{0,1^4\}}$. Uniqueness does hold at $n=5$ (route 1 (G2), Plausible) and $n=6$ (`01` Thm 7, **Refereed** with fixes).

**Round-21 internal corrections.**
- Round 4-D's computer-dependent exclusion of rank 3 at $n=7$ is superseded by four hand proofs of $\chi(D^7_2)\ge4$ and by the refereed $\ge5$.
- $\mathbf 1_{\Lambda_2}\ne e_2\bmod2$ on $V_{\rm even}$ for $n\ge6$ (`19`, Plausible (coord.)).
- **Refuted:**
  - point stability $\chi(D^M+u\delta_p)\ge\chi(D^M)$: $D^6_2+\delta_{1^6}$ has rank 2 (`07`, Plausible (coord.));
  - DS(1) and wedge additivity with $C=0$: $\chi(2K_3)=2$ (coordinator);
  - $\gamma(3,b)=b$: $\gamma(3,6)\le5$ (route 25);
  - `29` Thm 2.3, "if" direction (`33` §3): the correct criterion for $\omega^{\lvert x\rvert}$ to be a stabilizer phase on $x_0+U$ is that pairwise **and triple** intersections are even (triorthogonality). The "only if" direction, which the mod-4 wall uses, stands;
  - `01` Thm 8's count of 157 rank-3 decompositions of $W_5$: the correct count is 197 (`33` §8). The downstream results are unaffected;
  - the local no-cancellation Conjecture 8.4 of `23` (path gadget).
- Cosmetic: route 19's $\mu$ should read $\sum_l\max(0,\min(\kappa_l+1,\dim A_l))$ (`33` §5).

## 6. Open problems that would decide the formula (ranked)

Where things stand: $\lceil(n-1)/2\rceil\le\chi(D^n_2)\le\tfrac{19}{240}n^2+o(n^2)$. The **order of growth** (linear vs quadratic) is open. The ranking is by how much each problem would decide.

1. **Is $c^\ast>0$? The junk-cost question.** In a locally minimal decomposition, does cancelling the junk of high-dimensional sieves cost $\Omega(\text{junk})$ terms?
   - Formulations: `26` Conj 3.4 / 7.2, `32`'s pointwise form, `36` Q5.2 in the packing class.
   - A "yes" gives $\chi(D^n_2)=\Theta(n^2)$ (§4.3).
   - The deciding test case: can a locally minimal decomposition contain a sieve of unbounded dimension? (`26`; compare `26` Prop 8.1 on the full $V_{\rm even}(n)$ sieve and Q8.3, $\chi(g_n)\ge\chi(D^n_2)-1$ for $n\ge8$.)
2. **Bipartite constant $c^{\ast\ast}=1/4$** (§4.4). This is the cleanest quadratic target. It is a statement about $W_a\otimes W_b$ only, and every known construction matches it. Next case: $\gamma(3,5)$, and route 25's Lemma MX (a $B$-local stabilizer merge for maximally entangled terms).
3. **The value of $c^\ast$ from above.** Is $120/19$ the supremum of efficiencies?
   - Within $K_6$ packings, the supremum lies in $[120/19,15/2)$ and hinges on the junk rank of dense relation codes (`36` Q5.2; $GQ(3,5)$ is a record iff its junk rank is $\le23$).
   - Beyond $K_6$ packings, a new cancellation mechanism would be needed ("sieve of sieves", which the mod-4 wall blocks locally, `29`).
4. **SCNC** (§4.1). It is a finite statement about stabilizer Gram matrices. It would give slope $2/3$, the first bound beyond $n/2$. Combined with laminarity (`21`), the residual is very constrained.
5. **Conjecture L** (§4.2), i.e. laminar decompositions. It is weaker than SCNC and would give slope $\tfrac12+\epsilon$.
6. **$h(n,2)$ and depth** (§4.5). Is the robust odd-flat hitting number super-linear? And D$_\exists(2)$: does some optimal decomposition of $D^n_2$ have depth $\le2$? The sieve-product multiplicativity question M$_2$ (`35`) decides whether depth can be forced at all.
7. **Small cases.** $\chi(D^7_2)\in\{5,6\}$ and $\chi(D^8_2)\in\{5,6\}$. At $n=7$ the moduli argument fails at rank 5, and what remains is a large finite gluing problem (`01` Part 8–9). Route 1's agent conjectures 6. A value of 6 at $n=7$ would also feed the relative recursion `07` Thm 3.3.
8. **Graham–Pollak-type partition problems** $P(n)$, $B(m,m)$, $R_4(n)$ (`18`, `31`). Phase-free versions of the cancellation-free case. A quadratic answer is necessary, not sufficient, for $c^\ast>0$.

**Summary of the landscape.**
- Upper bounds improved twice in round 21: efficiency 6, then $120/19$.
- Lower bounds improved only at small $n$ ($\chi(D^7_2)\ge5$, Refereed).
- The asymptotic lower bound is still $\approx n/2$, but every known obstruction to beating it has been mapped: single-kill caps, commutation caps, ultrametric caps.
- Three conditional routes to slope $>1/2$ are now reduced to sharply defined statements: SCNC (target-free, about Gram matrices), Conjecture L (laminar decompositions), and robust $h(n,2)$ (pure $\mathbb F_2$ incidence).
- One route to quadratic is reduced to the junk-cost question.
