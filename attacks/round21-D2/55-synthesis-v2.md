# The stabilizer rank of $D^n_2$: synthesis v2 (after round 21, routes 1–54)

Compiled 2026-09-26 from `REPORT.md`, `41-synthesis.md` (v1) and the route files. It supersedes v1. $D^n_2=\mathbf 1_{\Lambda_2}$ is the graph state $\Psi_{K_n}$, $N=\binom n2$, $\gamma(a,b)=\chi(W_a\otimes W_b)$.

**Labels.** Statuses are copied from `REPORT.md` and never upgraded.
- **Refereed**: passed an independent referee route. Referees: 11, 15, 33, 37/50 (second reader), 39, 43, 46, 47, 49.
- **Verified**: re-derived by the coordinator.
- **Plausible**: one agent's hand proof.
- **Conjecture**, **Refuted**.

Where a referee restricted or corrected a claim, the restricted form is given.

## 0. One-paragraph state of play

$\lceil(n-1)/2\rceil\le\chi(D^n_2)\le\tfrac{19}{240}n^2+O(n)$ for all $n$. The upper bound is Refereed (route 43, via Wilson). The order of growth is open.
- Small values are exact up to $n=6$. $\chi(D^7_2)\in\{5,6\}$, with the lower bound read by two independent referees.
- Every unconditional lower-bound technique tried is capped at slope $\le1/2$, with the cap proved or diagnosed.
- Slope $2/3$ is conditional on one projection statement (PC). Its two stronger predecessors (W) and (W₅) are Refuted by explicit ill-conditioned chains.
- The quadratic question ($c^\ast>0$) reduces to one junk-cost question, which recurs in every route that touches it.

## 1. Exact values and small $n$

| $n$ | $\chi(D^n_2)$ | status and source |
|---|---|---|
| 4 | 2 | known; two optimal forms (sieve, and $\mathbf 1_V-\mathbf 1_{\{0,1^4\}}$; route 6, Verified) |
| 5 | 2 | known; the sieve pair, unique (route 1 (G2), Plausible) |
| 6 | 3 | known; **unique** decomposition sieve pair $-\delta_{1^6}$ (`01` Thm 7, **Refereed** with two fixes in `33` §8) |
| 7 | 5 or 6 | $\ge5$ **Refereed by two readers** (below); $\le6$ construction (route 4, Plausible). Route 45's agent conjectures 6 (moderate) |
| 8 | 5 or 6 | $\ge5$ by restriction; $\le6$ (`01`, Verified). Agent conjecture 6 (`16`) |

**$\chi(D^7_2)\ge5$ (Refereed).**
- **Chain:** all supports have dimension $\ge3$ (`01` Prop 5.2 + $\gamma(3,4)=4$); no support is $V_{\rm even}(7)$ (`12` Thms 6.1, 7.2, 8.3, 9.2); no 5-dimensional support (`12` Thms 12.1, 22.1, 23.1; `14` Thm 4.2); dimensions $\le4$ by the moduli argument (`01` Thm 6).
- **Route 15** found no errors, then (Verdict 3) a real gap in `12` Thm 6.1: the scale $\lambda$ was not necessarily a unit. It closed the gap with per-piece parity classes.
- **Route 50 (second reader):** the fix (Lemma 3.2 of the consolidated `37-d7-proof.md`, 60 piece tables) is **correct**, as are Props 4.3 and 4.5, with wording fixes. **Fully verified by two independent readers.**
- `37` is the self-contained consolidated proof. The moduli argument also covers 5-dimensional $\{x_i=0\}$ and $X_{ik}$ supports.

**Towards 5 vs 6 at $n=7$** (route 45; Plausible unless marked).
- A parity lemma (two-quadric products plus one term give $\ge6$). Three of four slot configurations for $\Pi$ are excluded. No exact $K_5,K_6,K_7$ sieve pair can appear.
- $\chi(K_7\setminus e)\in\{4,5\}$; $\chi(K_7\setminus e)=4$ would give $\chi(D^7_2)=5$.
- **$\chi(\varphi_0)=4$ (Verified)**, $\varphi_0=\tfrac12D^5_2\otimes\lvert0\rangle+W_5\otimes\lvert1\rangle$, via four quarter-coefficient terms (junk $\Xi_4$ cleaned by 2 terms). So route 1's Thm 2 bound ($\ge4$) is tight, and the shortcut "$\chi(\varphi_0)=5\Rightarrow\chi(K_7\setminus e)=5$" is closed. Any proof of $\chi(D^7_2)\ge6$ must see the missing-edge coset.
- The moduli argument fails at rank 5 (moduli $(1,1,1,\tfrac12,\tfrac12)$ possible). What remains is a large finite gluing problem (parked).

**Other exact data.**
- $f(1),f(2),f(3)=4,10,16$ ($f(3)$: `05` Thm 7.1, **Refereed** by route 11); $f(4)\ge20$, $f(5)\ge30$.
- $W_5$ has exactly 197 rank-3 decompositions (**Refereed** correction, `33` §8; `01` Thm 8's 157 Refuted), with moduli in $\{1,\tfrac12\}$.
- No weighted $K_7$ with all weights nonzero has rank 3 (`13` Thm 4.1, Plausible, coordinator-checked in outline).
- $\chi(K_{1,1,m})=\lceil m/2\rceil+1$ (Verified-plausible).

## 2. Upper bounds: the $120/19$ record and the limits of its mechanism

**Gadget.** On $A=V_{\rm even}(S)$, $\lvert S\rvert=6$: $\tfrac12(\mathbf 1_A-(-1)^{e_2}\mathbf 1_A)=\mathbf 1_{K_6(S)}+\delta_{1_S}$. Two terms give 15 edges plus one junk point. Tiling theorem: $c^\ast=\inf_G\chi(\Psi_G)/(2\lvert E(G)\rvert)$.

**Record, efficiency $120/19$ (route 22, Verified; **Refereed by route 43, all items correct**).**
- $\Gamma=L(K_{2,2,2,2})$ splits into 8 edge-disjoint $K_6$'s meeting pairwise in $\le1$ vertex. That gives 16 sieve terms plus junk affinely $\Xi_6=\{0,e_1,\dots,e_6,1^6\}$, and $\chi(\Xi_6)\le3$: 19 terms, 120 edges.
- Wilson admissibility holds ($n\equiv1\bmod240$), so **$\chi(D^n_2)\le\tfrac{19}{240}n^2+O(n)$ for all $n$.** $c^\ast\le19/240\approx0.0792$.
- It refutes $c^\ast=1/12$ and $\chi=\lceil n(n-1)/12\rceil$ (also refuted at $n=7$).
- Route 43 also passed: route 22 Thm 9.1 and Entries 10–11 ($\eta=18$), Lemma 13.1; route 36 Thms 1.2–2.3, 4.1; route 26 Thm 7.1, Props 8.1, 9.1; route 35 Prop 1.1, Thm 2.1, Props 7.2, 8.1.

**Why the mechanism is capped near $120/19$.**
- **Cluster inequality** (`26` Thm 2.2/Cor 2.3, **Refereed** by 33): a $\le2$-term cluster has $e_K\le6\lvert K\rvert+3j_K$, with equality only for the $K_6$ sieve. The general form $\lvert E\rvert\le6r+\sum_K\varepsilon_K$ (`26` Thm 7.1) is **Refereed** by 43.
- **Junk-rank bound** (`36` Thm 1.2, **Refereed** by 43): $\chi(\text{junk})\ge\lceil(t-\tau_2(R))/2\rceil$.
- **Efficiency inequality** (`36` Thm 4.1, **Refereed** by 43): each independent junk relation buys $\le6$ edges beyond efficiency 6, sharp at the record. Per route 43, the optimality corollary holds only *within the class* "sieve pairs plus junk decomposition, no fresh edges": **$120/19$ is optimal there with disjointly generated relation codes.**
- **Dense junk** (`38`):
  - junk of a $K_6$ packing = the 6-uniform hypergraph tile of its blocks (self-similarity);
  - junk slack lemma $e_K\le2\lvert K\rvert+j_K$ (`36` §6.2, **Refereed** by 46);
  - **tight-piece theorem** (`38` Lemma 3.1/Thm 3.2, **Refereed** by 46): zero-slack junk decompositions need $r\ge3t/8$ however dense the code. Beating $120/19$ requires "slack pieces";
  - implication (A) is Refereed (46); (B) must be restricted to $K_6$ tiles without fresh edges (46, gap-fixable). **Conjecture 38.1:** junk rank $\ge t/3$, which caps the class at $45/7$.
- **Veronese tile ruled out.** $PG(3,2)$ minus a spread (15 blocks, 225 edges): $\chi(Y)\ge6$ (`44` Thm 3.1, **Refereed by route 49**). So the tile has efficiency $\le6.25<120/19$, and **route 36's Q5.2 (exactness of the restriction bound) is false** with $Y$ as the counterexample. $\chi(Y)\in\{6,7\}$ is undecided (parked).
- Also: $GQ(3,5)$ gives efficiency about $6.15$, not a record (`22` Part 3, Plausible). Recursion Lemma 13.1 (Refereed): cut designs give $\mathrm{eff}\ge15/(2+1/\mathrm{eff}(G))$, and girth $\ge7$ stops it after one level. Tutte–Coxeter gives at best $6.25$. $\chi(\Pi_7),\chi(\mathrm{Ver}_{16})\in\{5,6\}$ are open.
- **Barrier** (`22` Part 4, Plausible): for $GQ(q,q)$ incidence graphs, proving $\chi\ge(3/8-\epsilon)m$ would give $\chi\ge cv^{4/3}$ for an explicit 0/1 state. **Capping the sieve mechanism at $120/19$ is the original problem one level down.**

**Other upper data** (Plausible): small table $n=4..16$: $2,2,3,6,6,8,11,13,14,18,21,26,28$. $\gamma(3,6)\le5$ (Verified). $K_{3,3}$ recursion $\gamma(3s,3t)\le2st+\gamma(s,t)$ (**Refereed**, 33), with fixed point $1/4$.

## 3. Unconditional lower-bound techniques and their caps

Best unconditional bound: **$\lceil(n-1)/2\rceil$** (the $W_{n-1}$ slice), plus the exact small values. Also: relative recursion $\chi(D^{n+3}_2)\ge\chi(D^n_2)+1$ (`07` Thm 3.3, Plausible), and common-support rank of $K_n\ge n/3$ (`18` Cor 2.3, **Refereed**).

| technique (route) | gives | cap / barrier | status |
|---|---|---|---|
| Projection–separation, single kills (1, 2) | $\lceil(n-1)/2\rceil$ | $n/2+O(1)$: matched terms, GHZ$_4\otimes\lvert0\rangle$ | Plausible |
| Group kills (7), cherry and cross kills (21) | rate $\tfrac12$; $+2$ per 3 vertices when classes cross | residual: laminar / pair-block decompositions | cherry Thm **Refereed** (33) |
| Contraction, one-Pauli kills (23) | 2 kills per 3 vertices on close pairs | pure-$Z$ pairs unkillable | lemmas **Refereed** (33) |
| Coverage, $e(d)$ (6, 23) | quadratic for bounded-dimension terms | useless for high-dimensional terms | $e(d)$ **Refereed** |
| Fidelity/Gram (23) | $r\ge\lambda_{\min}\tfrac{32}{225}N$ | ill-conditioned clusters (§4) | Plausible |
| Flattenings, algebraic complexity (10) | $\le$ tensor rank | border rank of $D$ is 1 | Plausible (coord.) |
| Arithmetic, Galois, 2-adic (6) | nothing | $\mathrm{rk}_{\mathbb Q(i)}=1$; denominators | Plausible |
| $\pi$-adic degree, odd-coset theorem (19) | $\mu\ge0.268n$ or $\Omega(n^2)$ junk-like terms | ultrametric, so hitting-set bounds, linear | odd-coset **Refereed** (33) |
| Archimedean sizes (30) | covering, extent, depth coverage | explicit fake with $n/2+3$ terms passes all | Plausible |
| Odd-flat hitting $h(n,K)$ (34) | $h\ge\Omega(n/K)$ | fractional $h^\ast\le3.47n$ (**Refereed**, 46): integrality needed; reduces to coding Question IC; parked | Plausible |
| Restrictions, random restrictions, rigidity (24, 27) | constants | common-subspace barrier | Plausible |
| Kneser / inertia (31) | $\Omega(n^2)$ for phase-free partitions with $p_3=O(n)$ (Thm 8.2, **Refereed**, 46) | quadratic phases act by congruence; the sieve supplies all negative inertia (Thm 9.1, **Verified** identity) | see text |
| Mod-4 wall and blindness (29, 32) | constants | big terms meet everything | wall "only if" **Refereed** (33) |
| Common-support terms (18) | $\le\tfrac92k^2$ edges | only for common support | **Refereed** |
| Fourth moment $\mathsf M(\psi)$ (48) | $\mathsf M(D^n_2)\approx91/N^2$ | for 0/1 targets equivalent to the edge bound; in general implies exponential $T$-rank | Plausible |
| Direct sums DS($\kappa$) (2) | slope $>\tfrac12$ from one value | $\kappa\ge2$ ($\chi(2K_3)=2$) | Plausible (coord.) |

**Unifying diagnoses.**
- (a) Per-term, ultrametric and restriction invariants are capped at slope $\tfrac12$ by the Bell-pairing subspace.
- (b) Any stabilizer lower bound must be non-congruence-invariant and must see weights $\ge6$ (`31` Thm 5.1, 9.1).
- (c) Every quadratic mechanism must charge for junk cancellation at weights $\ge6$.
- (d) Any method must use phase quantisation (route 10).

**Depth** (`35`, Plausible). Local minimality does not bound depth (sieve products have depth $2\log_2r$; Verified). $K=2$ cannot be lowered ($n=5,6$). D$_\exists(2)$, "some optimal decomposition has depth $\le2$", is a Conjecture. Prop 8.1 (**Refereed**, 43): $\chi\ge\lvert\mathrm{Deep}_K\rvert+h(n,K;\text{avoiding deep supports})$. Its robust form fails as stated (`34` Prop 1.2, **Refereed**, 46): three deep supports $\{x_j=0\}\cap V$ leave no odd flat.

## 4. The conditional chain to slope $2/3$: (W) → (W₅) → (W₆)/(PC)

**Framework** (route 23; three-way split **Refereed** in `33` §6). Every optimal decomposition gives one of:
- (R1) $+1$ per vertex;
- (R2) 2 kills per 3 vertices;
- a quadratic branch ($\ge\tfrac{16}{225}N$, or $\Omega(n^2/\log^2n)$);
- a **residual**: close, low-dimensional clusters whose span captures a large projection ($\mu'>\tfrac14$) of the far terms.

Residuals need super-polynomial ill-conditioning among terms of dimension $O(\sqrt m)$ (Thm 13.4, Plausible). Point/line clusters are never residual (Cor 13.3, Plausible). The tiling decomposition has $\lambda_{\min}\ge0.6875$ (route 39).

**Step 1: (W), and SCNC.**
- Route 39 **Refereed** the implication *(W) $\Rightarrow\chi(D^n_2)\ge\tfrac23n-O(\log n)$*, via a reset trick $\chi(D^m_2+\gamma\delta_0)\ge\chi(D^m_2)-1$. It also fixed route 21 §7.2 ($\lvert\gamma\rvert$ is bounded by $n$, not $m$).
- **(W) and the SCNC are Refuted** by the **dyadic chain** (route 23 Part IV, coordinator-checked): $\delta_0$ with nested flats $\hat s_j=2^{-j/2}(-1)^{\ell_j}\mathbf 1_{A_j}$. It is independent, all non-orthogonal pairs are pure-$Z$, and $\lambda_{\min}\approx2^{-t}$.

**Step 2: R5 and (W₅).**
- Move R5 (Plausible): a Pauli with nonzero $X$-part stabilising $\ge2$ terms with the same sign kills them all at rate $\ge2/3$, compatible with the reset. The implication "(W₅) $\Rightarrow\tfrac23n-O(\log n)$" is **Refereed** (46).
- **(W₅) is Refuted** by the **Fibonacci plane chain** (route 40, **Refereed by route 47**). Planes $P_k=\{z_k,z_{k+1},z_{k+2},s_k\}$ with $z_k=z_{k+1}+z_{k+2}+s_k$ and seed points give $m=2N+2$ states of dimension $\le2$, no pair sharing a nonzero-$X$ stabilizer, and $\lambda_{\min}=O(2^{-0.528m})$.
- Lines alone are polynomially conditioned. The planes' private points create the off-unit-circle root.
- **Interlacing obstruction** (47, Proved): no hypothesis on $\lambda_{\min}$ of *whole clusters* can work.

**Step 3: (W₆), a sufficient form (sufficiency Proved by route 47).**
- Split each cluster at $h=a-\lceil\log_2r\rceil$. Require the Schur complement of the high terms (projected off the low span) to have $\lambda_{\min}\ge1/r$. Then $\mu'<\tfrac14$ and $\chi(D^n_2)\ge\tfrac23n-O(\log n)$.
- The high block is automatically well conditioned, and leakage is excluded for $d\ge h+\log_2m+1$. **Open: the band $d\in(h,h+\log_2m]$.**

**Step 3': (PC), the projection conjecture** (route 40 Part 2; route 23 Parts V–VII; all Plausible).
- (PC): far states have total squared projection $\le\mathrm{poly}(\lvert\mathcal C\rvert,\lvert F\rvert)\,\theta^2$ onto the span of any cluster satisfying the (W₅) sharing conditions.
- **Thm 23.1:** (PC) $\Rightarrow\chi(D^n_2)\ge\tfrac23n-O(\log n)$. Thm 22.1 (two-level projection form) is equivalent in effect to (W₆).
- **(PC) proved in regimes** (Cor 24.3): all cluster terms high; all low (every Fibonacci chain); low supports covering $\le\tfrac14$ of the high mass; low part polynomially conditioned. The single open question is capture in a band of width about $\log r$ above the split.

**Tools and partial results for the band.**
- **Depth lemma** (`40` Lemma 19.1, Plausible): for pivoted families, $\lambda_{\min}\ge M^{-1}(K2^{\Delta/2}+1)^{-2\lceil M/g\rceil}2^{-d_{\max}}$, with arbitrary phases; sharp in form on Fibonacci.
- R5-free flats share stabilizers along $\le1$ line (Prop 20.1). **Conj 17.3 is false as a count** (Kerdock families are harmless, Prop 20.2). The ring-chain Sketch is closed (Thm 16.2: $N\le4\sqrt{a_{\min}}$, polynomial conditioning).
- **SCNC is true in dimension $\le1$** (`42` Thm 3.1, Plausible): $\lambda_{\min}\ge1/(4(s+1)^2)$, sharp, via magnetic Laplacians. Dimension 2 is exactly where recurrences appear.
- Fattening costs $2^{(w-r)/2}$ per coset (`42` Thm 4.1): the Fibonacci chain thickened by $w\ge7$ is well conditioned.
- **Gap theorem** (`42` Thm 5.2): an empty dimension window $(\delta,\delta+2\log_2(4\lvert\mathcal C\rvert)]$ implies (PC). **Staircase characterisation** (Cor 5.3): a counterexample must be a "dimension staircase" with members in every window up to about $K\log\lvert\mathcal C\rvert$. Moduli are always well behaved (Prop 1.1), so ill-conditioning sits in the phases.
- **Componentwise determinant localisation** (`23` Lemma 26.1, Thm 26.2): $\det G_X=\kappa(X)2^{-\sum d}$ with $\kappa$ an integer Cauchy–Binet volume (Fibonacci has $\kappa=1$). The Gram matrix and Schur complement split exactly over components of the non-orthogonality graph. Components with $O(\sqrt m/\log m)$ band terms never capture.
- **What a (PC) counterexample must be** (40, 42, 23): one large, connected, covering, private-part-free component, arranged as a dimension staircase, with a super-polynomially small Schur complement. It must also be either the open odd-parity triple-sharing configuration or a pivot-free, sharing-free ill-conditioned family. **None is known.**
- **Open conjectures:** Conj 6.3 (staircase lemma: high terms projected off the lower span have $\lambda_{\min}\ge s^{-O(1)}$ in R5-free W₅ families), which would give (PC); Conj 15.1 (shared-direction lemma).

**Second path: route 21, via (PC$_L$)** (Part III, Plausible, not refereed).
- Cross kill (Thm 10.2): two terms with different nontrivial classes at a common vertex, nested included, give $f(m)\ge2+f(m-3)$. It strictly strengthens the cherry kill.
- The residual is block-coherent. Coverage gives $r\ge(m-1)/s$, so **pair-blocks are the critical case**, and near-tight pair-block decompositions are mostly high-dimensional and well conditioned (Prop 12.2).
- Lemma 13.1 reduces them to **(PC$_L$)**: (PC) for only $O(\sqrt\epsilon m)$ bad directions. Current estimates lose $\sqrt{\lvert L\rvert}$.
- Earlier: Thm 5.1 (**Refereed**, 33), $f(m)\ge\min\{2+f(m-3),\lambda(m)\}$ with $\lambda$ the shortest laminar decomposition. Conjecture L, $\lambda(m)\ge(\tfrac12+\epsilon)m$, would give slope $\tfrac12+\epsilon$.

## 5. $W\otimes W$ (routes 3, 9, 20, 25, 51)

The exponent of $\chi(D^n_2)$ equals that of $\gamma(m,m)$. The bounds are $\gamma(a,b)\le\lceil a/2\rceil\lceil b/2\rceil$ and $\gamma(a,b)\ge\lfloor(a-1)/2\rfloor+\lfloor(b-1)/2\rfloor+1$.

- **Exact:** $\gamma(3,3)=3$; $\gamma(3,4)=\gamma(4,4)=4$ (`03` Thm 4.1, **Refereed** via route 15).
- **$\gamma(3,5)\in\{4,5\}$** (route 20, Plausible; parked). $\gamma_{\rm prod}(3,5)=5$ (Thm 4.7). The row lemma is closed for (F1)/(F2); what remains is a finite check of several dozen residual cases (R1′), (R2). The (F1)/(F2) class has slope $\tfrac12$, so this is a finite-size method.
- **$\gamma(3,6)\le5$** (Verified): it refutes $\gamma(3,b)=b$.
- **Product class** (route 25, Plausible): product decompositions with independent factors need $\lceil a/2\rceil\lceil b/2\rceil$ (Lemma 5.1, **Refereed**, 33). At $a=3$, all product decompositions need $\ge\tfrac{14}{11}\lceil b/2\rceil$; all decompositions need $r\ge\lceil b/2\rceil+\tfrac3{14}N_0+\tfrac1{14}N_1$. Near-optimal ones are maximally entangled across the cut except for $O(\epsilon b)$ terms (Cor 8.2). **Barrier 6.4:** one-sided contraction caps at $b+1$.
- **Shadow dichotomy** (`51` Thm 2.1, **Verified**, all decompositions): for every $T\ge2$, either $r\ge ab/(4(T-1))$, or at least $b/4$ terms have $A$-shadows of size $\ge T$ and at least $a/4$ have $B$-shadows of size $\ge T$.
- **Junk-rank bound** (`51` Thm 3.1, Plausible, product class): $r\ge\lceil a/2\rceil\lceil\lceil b/2\rceil/(\rho_A+1)\rceil$, with $\rho_A$ the junk-pattern rank. Bounded junk rank gives $r\ge ab/(4(\rho+1))$. Every known construction is certified $\Omega(ab)$ (one $K_{3,3}$ level, $\rho\le3$) or $\Omega(ab/\log a)$ (the full recursion). A sub-quadratic mechanism needs unboundedly many independent junk patterns, absent from all constructions. Gap: a junk-cost lemma for grid-generated factors.
- **Conjecture $c^{\ast\ast}=1/4$** (`25` Conj 1.1): $\chi(\Psi_G)\ge\lvert E\rvert/4$ for bipartite $G$. It implies $c^\ast\ge1/16$, and it is met exactly at $(2,2t),(3,3),(4,4),(3,6),(6,6),(9,9)$.
- **Missing Lemma MX / row lemma:** $\chi(\lvert0\rangle h+\lvert1\rangle g_4)\ge4$ for $h=g_4+cQ'g_4\not\propto g_4$. It would give $\gamma(3,b)\ge(\tfrac12+\epsilon)b$.
- Barrier (`03` Prop 6.2): one-sided multiplicativity would give exponential $\chi(g_2^{\otimes n})$, so super-additivity must use both factors.

## 6. The quadratic question: junk cost

- **Iterating a sieve is circular:** $\chi(J_1)=\chi(D^n_2)\pm2$ (`29`, Verified). The full $V_{\rm even}(n)$ sieve lies in an optimal decomposition iff $\chi(g_n)=\chi(D^n_2)-2$ (`26` Prop 8.1, **Refereed**, 43). This holds at $n=5,6$, and at $n=7$ iff $\chi(D^7_2)=6$.
- **Local mod-4 wall** (`29` Cor 2.4 "only if", **Refereed**; the "if" direction of Thm 2.3 is Refuted and needs triorthogonality): on flats whose edge graph has a degree-$\ge3$ vertex, one term cannot tell weight 2 from weight 6. Quantitative form: `26` Prop 9.1 (**Refereed**).
- **Targets (Conjecture):** `26` Conj 3.4 ($J_{\rm res}=O(r)$ in locally minimal decompositions) and Conj 7.2 ($\sum\varepsilon_K=O(r)$). Either one gives $c^\ast>0$. Pointwise form (`32`): a flat serving $m$ weight-6 points pays $\Omega(m)$. Also route 6's $\sigma(r)=O(r)$, and routes 18/31's $P(n),B(m,m)=\Omega(n^2)$ (cancellation-free case; necessary, not sufficient).
- **Self-similarity everywhere:**
  - the junk of $K_6$ packings is a 6-uniform tile (38);
  - capping $120/19$ is $\chi\ge(3/8-\epsilon)m$ on $GQ(q,q)$ (22);
  - the fourth moment reduces to the edge bound (48);
  - $W\otimes W$ needs unbounded junk-pattern rank (51).

## 7. Corrections and refutations since v1

**Refuted:**
- (W) and the SCNC (dyadic chain);
- (W₅) (Fibonacci plane chain, Refereed);
- whole-cluster $\lambda_{\min}$ hypotheses (interlacing obstruction);
- `40` Conj 17.3 as a count;
- route 36's Q5.2 (Veronese $Y$);
- route 35's robust odd-flat form as stated;
- the local no-cancellation Conj 8.4 of `23` (path gadget);
- $\gamma(3,b)=b$;
- $\chi(D^n_2)=\lceil n(n-1)/12\rceil$ and $c^\ast=1/12$;
- DS(1) ($\chi(2K_3)=2$);
- point stability;
- `29` Thm 2.3 "if" direction;
- `01` Thm 8's count (197, not 157).

**Restricted by referees:**
- `36` Cor 2.4 holds within the no-fresh-edge sieve class;
- `38` §4(B) holds for $K_6$ tiles without fresh edges;
- `31` Thm 9.1 positive-inertia half is a Sketch for general $k$;
- route 19's $\mu$ reads $\sum_l\max(0,\min(\kappa_l+1,\dim A_l))$;
- `12` Thm 6.1 needed the per-piece parity fix (closed, second-read).

**Dicke paper** (`writeup/dicke/main.tex`):
- `lem:hulldim` is wrong ($d=v-c-[\text{bipartite}]$);
- `eq:rank2shape` is incomplete;
- `conj:eff` is refuted;
- "sieve unique for $n\le6$" is false at $n=4$;
- $\mathbf 1_{\Lambda_2}\ne e_2\bmod2$ on $V$ for $n\ge6$ (`19`).

## 8. Ranked open statements

Each item is an exact statement. Its effect is stated, and its status copied.

**(i) Slope $>1/2$** (currently $\lceil(n-1)/2\rceil$).
1. **Staircase lemma** (`42` Conj 6.3): in R5-free, W₅-type families, high terms projected off the lower span have $\lambda_{\min}\ge s^{-O(1)}$. It gives (PC), hence $\tfrac23n-O(\log n)$ by `23` Thm 23.1 (Plausible). Equivalently, close the (W₆) band $d\in(h,h+\log_2m]$ (route 47). Enough: exclude one large, connected, covering, private-part-free staircase component (`23` Thm 26.2 + `42` Cor 5.3).
2. **(PC$_L$)** (route 21 Part III): (PC) for $O(\sqrt\epsilon m)$ bad directions only. With cross kills it gives slope $\tfrac12+\epsilon$ for pair-block decompositions. Blocks of size $\ge3$ with Hessian families remain.
3. **Conjecture L** (`21`): laminar decompositions need $\lambda(m)\ge(\tfrac12+\epsilon)m$. With `21` Thm 5.1 (Refereed) this gives slope $\tfrac12+\epsilon$.
4. **Lemma MX / row lemma** (routes 20, 25): gives $\gamma(3,b)\ge(\tfrac12+\epsilon)b$; the first case is $\gamma(3,5)=5$ (finite check).
5. **DS($\kappa$) plus a value** $\chi(D^s_2)\ge\lfloor s/2\rfloor+\kappa+1$ with $\kappa\ge2$ (`02` Thm 7.4). This needs $s\ge9$.

**(ii) $c^\ast>0$ (quadratic).**
1. **Junk cost:** `26` Conj 3.4 or 7.2 in locally minimal decompositions. The deciding test is whether a locally minimal decomposition can contain a sieve of unbounded dimension, i.e. `26` Q8.3: is $\chi(g_n)\ge\chi(D^n_2)-1$ for $n\ge8$?
2. **$c^{\ast\ast}=1/4$** (`25` Conj 1.1), equivalently a junk-cost lemma for grid-generated factors in `51` Thm 3.1 (bounded $\rho$ already gives $\Omega(ab)$ in the product class). It gives $c^\ast\ge1/16$.
3. **$\sigma(r)=O(r)$** (`06` Conj 7.2), value-independent.
4. Necessary but not sufficient: **$P(n),B(m,m)=\Omega(n^2)$** (routes 18, 31); $R_4(n)=\Omega(n^2)$ (`31` Q4.5).
5. Conditional on D$_\exists(2)$: super-linear **$h(n,2)$**, which needs Question IC super-constant plus scale-privacy (route 34, parked).

**(iii) $\chi(D^7_2)\in\{5,6\}$.**
1. **$\chi(K_7\setminus e)=4$?** If yes, $\chi(D^7_2)=5$ (route 45). Proofs of $\ge5$ must see the missing-edge coset, since $\chi(\varphi_0)=4$.
2. Otherwise the remaining $\Pi$ slot configurations (the rest of IV, V, VI) or $\chi(\Pi\pm\delta_0)=4$ give 5. Proving 6 means excluding them, a finite gluing problem where the moduli argument fails at rank 5.
3. Side values that would follow: $\chi(D^8_2)$, and whether the $V_{\rm even}(7)$ sieve is optimal (`26` Prop 8.1: iff $\chi(D^7_2)=6$).

**(iv) $c^\ast=19/240$?**
1. **Upper side:** is there a tile of efficiency $>120/19$?
   - Within $K_6$ packings the supremum lies in $[120/19,15/2)$; `38` Conj 38.1 (junk rank $\ge t/3$) caps it at $45/7$.
   - The concrete tests are $\chi(\Pi_7),\chi(\mathrm{Ver}_{16})\in\{5,6\}$ and $\chi(Y)\in\{6,7\}$, none of which can beat the record now.
   - Also: a girth-$\ge7$ graph with $\chi<3m/8$ and a cut design (`22` Q7); route 9's Conj 6.1 would cap the cut-design recursion at exactly $120/19$.
   - Beyond $K_6$ packings a new cancellation mechanism is needed; the mod-4 wall blocks the local ones.
2. **Lower side:** a matching lower bound is the whole problem. Even $c^\ast\ge1/16$ (via (ii)2) would leave a factor of $1.27$.

**Landscape.** Lower bound $\approx n/2$ unconditionally, $\tfrac23n$ conditional on one Gram-projection statement for dimension staircases. Upper bound $\tfrac{19}{240}n^2$, Refereed. The single recurring obstruction to a quadratic lower bound is the cost of cancelling weight-$\ge6$ junk: in $K_6$ packings, in $W\otimes W$ grids, in $GQ(q,q)$ tiles, and in the fourth moment.

