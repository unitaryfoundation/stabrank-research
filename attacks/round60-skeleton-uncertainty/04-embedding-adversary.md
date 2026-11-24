# Line 04: Is skeleton uncertainty easier than QUP? (embedding adversary)

Status: DONE (2026-11-23). Skeleton uncertainty (SUP) is not easier than QUP in any support-only form. In class form it is "AND × tower rank", so its only gain over QUP is a tower-rank bound. QUP embeds into every skeleton sum as an exact slice. The reverse embedding loses at most one exponent per block. No exponent gain, no adversary. The obstruction is slice concentration SC (S39524 ⇒ S0023 by S39525), which contains the AND bound beyond quadratic. Cards S39520–S39526.

Ids: S39520–S39559. Cards in `cards-04/`.

## 0 Inputs read

- `attacks/round60-skeleton-uncertainty/00-brief.md` (in full); `attacks/round59-bk-star/README.md` (Outcome and line records). `01-formulation.md` was still a skeleton when read, so SUP is formalised here in the two forms used below (§1.0).
- `ledger/README.md`, `ledger/TEMPLATE.md`, `ledger/INDEX.md` (rows S0001–S0031, S2100–S2402, S3346, S3764, S4029, S4474–S4489, S37974–S39268).
- Cards read in full: S2300, S2301, S2303 (Sinha–Lovitz engine and AND bound), S38251 (forced structure of a stall), S38253 (the cap), S38330 (normal form over a block), S38333 (per-block uncertainty), S39220 (support code), S39264 (UTG on $T$-powers), S4483 ($\mathrm{fs}\le\sum Q(\mathrm{codim})$), S4484 (direct-sum barrier).
- Not read: `writeup/dicke-proxy/`, `attacks/dicke-program/` (forbidden); `writeup/qup2.tex` (only its statement via S2303 is used).

Notation used throughout (all from the cards above):
- $a(N):=\mathrm{fs}(|0^N\rangle)$, the least number of $\mathbb Z_4$-quadratic phases on $\mathbb F_2^N$ with sum $\delta_0$ (S2303(3)); $a(0)=1$, $a(1)=2$, $a$ is nondecreasing (restriction to a coordinate hyperplane) and submultiplicative ($a(N_1+N_2)\le a(N_1)a(N_2)$, products of phases on disjoint variables); $a(N)\le Q(N)\le7^{\lceil N/6\rceil}$ (S4483, S4532) and $a(N)\ge N^2/(288\log_2N+O(1))$ (S2303).
- For an affine space $V$ over $\mathbb F_2$ and $g:V\to\mathbb C$, $\mathrm{fs}_V(g)$ is the least number of $\mathbb Z_4$-quadratic phases on $V$ summing to $g$. A stabilizer function on $V$ whose support is a flat of codimension $c$ in $V$ costs at most $a(c)$ (S4483: $\mathbf 1_A=\delta_0\circ L$, phases extend).
- Blocks $C_1,\dots,C_J$ of $m\ge3$ qubits, $O\subseteq\mathbb F_2^m$ the odd strings, $E\subseteq\mathbb F_2^{m-1}$ the even strings, $\dim O=m-1$, $\dim E=m-2$. $F_J(m):=\mathrm{fs}_{O^J}(W_m^{\otimes J}|_{O^J})$.
- "QUP$_\gamma$": $a(N)\ge(N/C)^{1/\gamma}$ for all $N$ (AND form; S39521 shows it is the general support form).

<!-- INPUTS-END -->

## 1 Claims

### 1.0 What "skeleton uncertainty" can mean here (definitions, no claim)

Two readings of the brief's SUP$_\gamma$ (absolute form) are compared with QUP$_\gamma$:
- **Support-only SUP$_\gamma$:** every nonzero sum $g$ of $s$ $\mathbb Z_4$-quadratic phases on $O^J$ with $|\mathrm{supp}\,g|\le m^J$ has $J(m-1)-\log_2|\mathrm{supp}\,g|\le Cs^\gamma$. Its hypothesis is the support size of the target only.
- **Class SUP$_\gamma$:** the same bound only for the sums that decompositions of $W_m^{\otimes J}$ produce (full-phase decompositions: $F_J(m)\ge(J(m-1-\log_2m)/C)^{1/\gamma}$; stabilizer-term decompositions: the cost-weighted count $\sum_ta(c_t)$ in place of $s$, $c_t$ the codimension of the term on the relevant domain, which is line 02's $K_{\rm eff}$).
An "embedding at polynomial cost" is a map from QUP instances (sums with small support, in particular $\delta_0$) to class instances that multiplies the phase count by $m^{O(1)}$ (for a fixed height $J$); it is exponent-preserving if the factor is $m^{o(1)}$.

### 1.1 The AND instance is an exact slice of every skeleton sum (S39520, PROVED)

Let $T$ decompose $W_m^{\otimes J}\otimes\Psi$ ($\Psi\ne0$ on $R$, $R=\emptyset$ allowed). Parity-project every block (Pauli projector $\frac12(I-Z^{\otimes C_b})$ fixes the target and sends each term to $0$ or a stabilizer state), so every term has odd $C_b$-support. Choose one qubit $q_b$ per block and a stabilizer bra $f$ on $R$ with $\langle f|\Psi\rangle\ne0$, and set $\Sigma=\bigotimes_b\langle1|_{q_b}\otimes\langle f|_R$.
- $\Sigma(W_m^{\otimes J}\otimes\Psi)=\langle f|\Psi\rangle\,|0^{m-1}\rangle^{\otimes J}$, because $\langle1|_qW_m=|0^{m-1}\rangle$.
- Each $\Sigma t$ is $0$ or a stabilizer state on the $J(m-1)$ remaining qubits, supported in $E^J$ (fixing the bit $q_b$ to 1 in an odd string leaves an even string). So it is a $\mathbb Z_4$-quadratic phase on a flat of codimension $c'_t$ in $E^J\cong\mathbb F_2^{J(m-2)}$.
- Hence $a(J(m-2))\le\sum_{t:\Sigma t\ne0}a(c'_t)$, and $|T|\ge a(J(m-2))/\max_ta(c'_t)$.
- For $R=\emptyset$, $c'_t\le c_t:=\mathrm{codim}_{O^J}\mathrm{supp}\,t$ (intersecting a flat with $\{x_{q_b}=1\ \forall b\}$ does not raise its codimension). For $R\ne\emptyset$ the pairing with $f$ adds at most $r_t$ (S38330(b)).
- Near-fullness survives the slice: a term with support code $(\mathbb F_2^{S}\oplus B)\cap O$, $q_b\in S$ (S39220), has slice codimension $|M|-\dim B\le|M|$ in that block. Complete terms slice to full phases.

So the point indicator on $J(m-2)$ bits, i.e. QUP's hardest instance, sits inside every skeleton sum at cost 1. This is the direction QUP $\Rightarrow$ SUP. At $J=1$ it is the AND form of S38333(a).

### 1.2 Support-only SUP is QUP (S39521, PROVED)

Point reduction: if $g\ne0$ is a sum of $s$ $\mathbb Z_4$-quadratic phases on $\mathbb F_2^n$ and $S=|\mathrm{supp}\,g|$, then $a(n-\lceil\log_2S\rceil)\le s$.
- Proof. Fix $x_0\in\mathrm{supp}\,g$ and let $L$ be a uniform linear subspace of codimension $c=\lceil\log_2S\rceil$. For $y\ne x_0$ in the support, $\Pr[y-x_0\in L]=\frac{2^{n-c}-1}{2^n-1}<2^{-c}$. The union bound over $S-1<2^c$ points gives an $L$ with $(x_0+L)\cap\mathrm{supp}\,g=\{x_0\}$.
- Restricted to $x_0+L\cong\mathbb F_2^{n-c}$, the $s$ phases stay $\mathbb Z_4$-quadratic (the mod-4 lift of an $\mathbb F_2$-linear substitution is linear plus twice a quadratic), and their sum is $g(x_0)\delta_{x_0}$.
- Converse: $\delta_0$ has support 1, so a support bound applied to it is a bound on $a$.

Consequences (PROVED):
- QUP$_\gamma$ in AND form $\Leftrightarrow$ QUP$_\gamma$ in support form, up to the additive $1$ in the codimension.
- Support-only SUP$_\gamma$ on $O^J$ (any $m,J$) $\Leftrightarrow$ QUP$_\gamma$. The domain $O^J$ is an affine space of dimension $J(m-1)$, and the hard instance $\delta_0$ has support $1\le m^J$.
- So **a skeleton uncertainty principle that is easier than QUP must use more than the support size of the target**: the values of $W_m^{\otimes J}$, or the class of the terms. Sinha–Lovitz (S2303) is support-only (peak to mean), so every improvement of its exponent that keeps that form is an AND bound.

### 1.3 Creation sandwich: the class part of SUP is tower rank (S39522, PROVED)

For all $m\ge3$, $J\ge1$:
$$\max\{\chi(W_m^{\otimes J}),\ a(J(m-2))\}\ \le\ F_J(m)\ \le\ \chi(W_m^{\otimes J})\,a(J(m-1))\ \le\ 2^J\chi(W_m^{\otimes J})\,a(J(m-2)).$$
- Left, first term: a $\mathbb Z_4$-quadratic phase on the flat $O^J\subseteq\mathbb F_2^{mJ}$ is a stabilizer state on $mJ$ qubits.
- Left, second term: S39520 with all $c'_t=0$.
- Right: parity-project an optimal decomposition and price each term by S4483 ($a$ of its codimension in $O^J$, at most $a(J(m-1))$); then $a(J(m-1))\le a(J)\,a(J(m-2))\le2^Ja(J(m-2))$.

Readings (PROVED, each a line from the display):
- Define the **creation ratio** $\rho_J(m):=F_J(m)/a(J(m-2))$. Then $\max\{1,\chi/a\}\le\rho_J(m)\le2^J\chi(W_m^{\otimes J})$. The target $W_m^{\otimes J}=\prod_b(I+\sum_{i<m}X_{b,i}X_{b,m})\,|0^{m-1}1\rangle^{\otimes J}$ is the AND point pushed through $J$ "W-creation" operators. Equivalently, $W_m^{\otimes J}|_{O^J}$ is the unique function whose $m^J$ slices $\{x_{q_b}=1\ \forall b\}$ are all $\delta_0$. That simultaneity is the property skeleton sums have and general phase sums lack, and $\rho_J$ is its whole value.
- Any lower bound $\rho_J(m)\ge g$ gives $\chi(W_m^{\otimes J})\ge2^{-J}g$. This is S4484's direct-sum barrier transplanted to the tower: a gain of class SUP over QUP is a tower-rank lower bound.
- Class SUP in phase-count form at level $L$ ($F_J(m)\ge L$) gives $\chi(W_m^{\otimes J})\,a(J(m-2))\ge2^{-J}L$. It is implied by QUP at level $L$ (no loss) and by $\chi(W_m^{\otimes J})\ge L$, and it implies only the product bound. With $L=n^e$ and $J$ fixed it gives, for each $m$, $\chi(W_m^{\otimes J})\ge2^{-J/2}n^{e/2}$ or $a(J(m-2))\ge2^{-J/2}n^{e/2}$. So it can reach the goal scale or AND beyond quadratic only for $e>4$, and even then only as a disjunction for each $m$.

### 1.4 Verdict on the embedding (PROVED, with the exponent bookkeeping)

- **Polynomial-cost embedding exists at fixed height, but it is not exponent-preserving.** From S39522 and $\chi(W_m^{\otimes J})\le\lceil m/2\rceil^J$, $F_J(m)\le(2\lceil m/2\rceil)^Ja(J(m-2))\le(m+1)^Ja(J(m-2))$. If class SUP holds at height $J$ with exponent $e$ ($F_J(m)\ge cm^e$), then $a(N)\ge c'N^{e-J}$ on $N=J(m-2)$, hence for all large $N$ by monotonicity. Conversely QUP with exponent $e$ gives class SUP with exponent $e$ at every height. The embedding loses at most one unit of exponent per block (the W-creation cost $\lceil m/2\rceil$ per block), and no smaller loss is known.
- **At the exponents the goal needs, the embedding transfers nothing.** The absolute route needs exponent $e>2$ at some fixed $J\ge1$ (S38018), which gives AND exponent $>2-J\le1$, weaker than S2303. The window $e\in(2,2+J]$ is exactly where class SUP could be true while QUP fails.
- **It is exponent-preserving iff the creation ratio is subpolynomial** (Question S39526). Readings of that question:
  - If $\chi(W_m^{\otimes J})\ge m^{A+\eta}$ at some fixed $J$ while $a(N)\le N^{A}$, then $\rho_J\ge m^{\eta-o(1)}$ and SUP is strictly easier than QUP.
  - If $\rho_J(m)\le m^{o(1)}$ and the product law $\chi(W_m^{\otimes J})\ge m^{J-o(1)}$ holds at fixed $J$, then $a(N)\ge N^{J-o(1)}$ for every $J$, i.e. AND is superpolynomial.
  - Neither side is known; the answer couples AND to tower growth.
- **Conclusion.** Support-only SUP is QUP (direction 2, PROVED). The skeleton class adds the factor $\rho_J\le2^J\chi$, and every phase-count SUP bound in excess of the AND bound certifies $\chi(W_m^{\otimes J})\ge2^{-J}\times$(the excess) (PROVED). Reading (interpretive): skeleton uncertainty is easier than QUP only through a tower-rank lower bound, which is the original problem. So at the level of phase counts, direction 1 has no lever independent of direction 2 and of tower growth.

### 1.5 Adversaries: explicit skeleton sums at the Sinha–Lovitz scale (PROVED negative)

- A full-phase decomposition of $W_m^{\otimes J}|_{O^J}$ with $s$ phases and support deficit $J(m-1-\log_2m)\le c\sqrt s$, i.e. $s\le(J(m-1-\log_2m)/c)^2$, is by S39520 a decomposition of $\delta_0$ on $J(m-2)$ bits with $s$ phases. Such a sum would show $a(N)=O(N^2)$ and refute QUP$_\gamma$ for every $\gamma<\frac12$. The best known upper bound is $a(N)\le7^{\lceil N/6\rceil}$. So **an explicit Sinha–Lovitz-tight skeleton sum is strictly harder to build than an explicit quadratic AND decomposition**, and none is constructed here.
- Stabilizer-term version: a decomposition with $K$ terms and slice costs $a(c'_t)\le L$ needs $K\ge a(J(m-2))/L$. A tight stall-class adversary therefore needs both a quadratic AND decomposition and slice costs $L=O(1)$. Product decompositions are the opposite extreme ($c'_t=J(m-2)$ for the term through the slicing point).
- (Calibration, SKETCH.) The $GL_m$ family $t_\pi$ of S38253(i) and the $\mathbb Z_q$-gons are calibration only. $t_\pi$ has $C$-support $\mathbb F_2^m$, so its parity projection is complete on $C$, and it slices to a graph of codimension about $m$ across the cut. Its slice cost is $a(\Theta(m))$, so it is no cheap AND carrier.

### 1.6 Sinha–Lovitz clusters inside a stall (S39523, PROVED; barrier reading SKETCH)

Question from the brief: does the stall structure exclude the clusters of S2300(3) (at least $r$ terms inside one stabilizer code of dimension $\le(2K)^{4r-6}$), or can stall sums carry them?

Lemma. Let $T$ decompose $W_m\otimes\Psi$ with excess $\Delta=|T|-\chi(\Psi)$, and let $\mathcal C$ be a stabilizer code of dimension $D$ containing a term $t_0\in T$ with $n_{t_0}=|S_{t_0}|>D$. Then there are $j\ne k$ in $S_{t_0}$ such that at most $5\Delta$ terms of $T$ lie in $\mathcal C$ and contain $e_j,e_k$ in their $C$-support. In particular, if $D<m$ then $\mathcal C$ contains at most $5\Delta$ terms complete on $C$.
- Proof. Let $H$ be the signed stabilizer group of $\mathcal C$, so $H\subseteq G_{t}$ for every $t\in\mathcal C$, with index $[G_{t}:H]=D$.
- The $X$-parts on $C$ of $G_{t_0}$ form the direction space of $P_{t_0}$, which contains the even vectors $E_{S}$ supported on $S=S_{t_0}$. The image $V$ of $H$ meets $E_S$ in a subgroup of index $\le D$.
- The units of $S$ are pairwise congruent modulo $E_S$, so they fall into at most $[E_S:V\cap E_S]\le D<|S|$ classes modulo $V\cap E_S$. Two of them collide: $e_j+e_k\in V$, i.e. some $h=\omega Z^uX^{e_j+e_k}\otimes h_R\in H$.
- For $t\in T\cap\mathcal C$ with $e_j,e_k\in P_t$, apply $\langle e_k|_C$ to $ht=t$: $t_{e_k}=\omega(-1)^{u_k}h_Rt_{e_j}$, both slices nonzero. So all these terms share the twist $h_R$ between slices $j$ and $k$, and S38251(d) bounds their number by $5\Delta$.

Barrier reading (SKETCH):
- Incoherence bites only on clusters in codes of dimension below $m$.
- The clusters of S2300(3) have dimension up to $(2K)^{4r-6}$ with $K\ge\chi(\Psi)\ge m^{4/3}$ in the window, and the elimination S2301(1) loses its factor 2 on $(I-P)|v\rangle$ whatever $D$ is.
- So stall incoherence neither excludes Sinha–Lovitz clusters at the scale they are used nor changes the factor 2 in $b_t=D+2b_{t-r}$. That factor is line 03's target.

### 1.7 Relative form (remarks)

- (PROVED) The single-block slice $\langle1|_{q}\otimes I_R$ maps any decomposition of $W_m\otimes\Psi$ with $|T|$ terms to one of $|0^{m-1}\rangle\otimes\Psi$ with at most $|T|$ terms whose $C$-parts live on $E$ with codimension at most the number of missing units (S39220). So a support-only relative SUP on the new block ("$h\otimes\Psi$ with $|\mathrm{supp}\,h|\le m$ needs $(1+\delta)\chi(\Psi)$ near-full terms") contains the statement for $h=\delta_0$, an "AND absorption" law. Without the near-full restriction that law is false ($|0^{m-1}\rangle$ is one stabilizer state), so all of its content is in the term class.
- (SKETCH) A relative SUP that is uniform in $\Psi$ is at least UTG-strength on $T$-power bases, hence goal-strength (S39264). Nothing above makes it easier.

### 1.8 What the slice route needs to finish (S39524, S39525)

- (PROVED, S39525) **SC$_J(\epsilon)$ implies S0023.** SC$_J(\epsilon)$ (S39524) says: for every large $m$ some optimal decomposition of $W_m^{\otimes J}$ and some choice of one qubit per block have $\max_ta(c'_t)\le m^{-(2+\epsilon)}a(J(m-2))$. By S39520 this gives $\chi(W_m^{\otimes J})\ge m^{2+\epsilon}$ at fixed height $J$, hence S0023 by the height lemma S38018.
- (PROVED) SC contains AND beyond quadratic: some slice term is nonzero, its cost is $\ge1$, so $a(J(m-2))\ge m^{2+\epsilon}$. So SC is line 05's target together with a concentration property of optimal decompositions. It is never easier than either.
- (PROVED) SC$_1$ is false ($\chi(W_m)=\lceil m/2\rceil$).
- (PROVED; the exponential reading in its last sentence is SKETCH) Bounded slice codimension $c'_t\le c_0$ in an optimal decomposition at height $J$ forces $a(J(m-2))\le a(c_0)\lceil m/2\rceil^J$, i.e. AND polynomial of degree $\le J$. So if $a$ grows exponentially, SC needs optimal tower decompositions with slice codimensions growing like $J(m-2)-\Theta(\log m)$: slice supports of polynomial size, neither points (products) nor near-full.
- (SKETCH) Which regime optimal decompositions are in is unknown. Stalls make terms near-full per block (S38251), but the cross-block codimension (twists across cuts, as in $t_\pi$) is free. That is line 02's $K_{\rm eff}$ question, and SC is its exact form for the slice route.

### 1.9 Cards (all in `cards-04/`, ids S39520–S39526; S39527–S39559 unused)

| id | file | kind, status | label |
|---|---|---|---|
| S39520 | `S39520-slice-lemma-AND-is-an-exact-slice-of-every-W-tower-decomposition.md` | lemma, proved | PROVED |
| S39521 | `S39521-point-reduction-support-only-uncertainty-is-the-AND-bound.md` | theorem, proved | PROVED (standard; novelty not claimed) |
| S39522 | `S39522-creation-sandwich-full-support-rank-of-the-W-tower-between-max-and-product-of-chi-and-AND.md` | theorem, proved | PROVED |
| S39523 | `S39523-stall-incoherence-caps-clusters-only-in-stabilizer-codes-of-dimension-below-m.md` | lemma, proved | PROVED; reading SKETCH |
| S39524 | `S39524-Conj-SC-slice-concentration-of-an-optimal-W-tower-decomposition.md` | conjecture, stated | OPEN, restatement-checked |
| S39525 | `S39525-SC-implies-goal.md` | theorem (reduction S39524 ⇒ S0023), proved | PROVED |
| S39526 | `S39526-Q-EMB-is-the-creation-ratio-of-the-W-tower-subpolynomial.md` | question, stated | OPEN, restatement-checked |

Nothing here is NORM-BASED except through S2303 (which S39520–S39522 use only as the definition of $\mathrm{fs}(|0^N\rangle)$ and its known bounds). No 2-adic depth, no numerics.

<!-- CLAIMS-END -->

## 2 Obstruction

**Answer to the line's question.**
- Skeleton uncertainty is **not easier than QUP in any support-only form**: those are QUP (S39521).
- In class form it is "AND × tower rank": $\max\{\chi,a\}\le F_J\le2^J\chi a$ (S39522). Its gain over AND is the creation ratio, whose lower bounds are tower-rank lower bounds (direct-sum barrier, as S4484).
- QUP embeds into skeleton sums as an exact slice (S39520), at cost 1 in the QUP $\Rightarrow$ SUP direction. The reverse embedding costs at most one exponent per block (S39522). At the exponents the goal needs it transfers nothing back to QUP.
- So direction 1 has no lever independent of direction 2 and of the tower-growth problem itself.
- Stall incoherence does not touch Sinha–Lovitz clusters at the scale they are used (S39523).
- No Sinha–Lovitz-tight skeleton sum can be built without a quadratic AND decomposition (§1.5).

**Smallest precise open statement that would finish along this route: SC$_J(\epsilon)$ (S39524), with S39525: SC $\Rightarrow$ S0023.** Restatement check (full list on the card):
- SC contains line 05's AND bound beyond quadratic, so it is never easier than direction 2.
- SC is not implied by the goal: it fails if AND is at most quadratic.
- SC is false at $J=1$; product decompositions violate it maximally.
- SC is not a rank law: it is not TG$'$, PBIL$_\eta$, CG$_\theta$, SG$_5$, UTG or IR$'_m$, but a structural property of one optimal decomposition plus an AND bound.
- SC escapes the cap S38253(ii) only by assuming AND beyond quadratic.
- SC is the conjunction "direction 2 ∧ slice concentration". The concentration half is line 02's cross-block codimension question in slice form.

**Deciding question:** EMB (S39526), whether the creation ratio is $m^{o(1)}$.
- Yes: the skeleton route is exactly the AND exponent.
- No: skeleton uncertainty is strictly easier than QUP, but only by a direct-sum (tower-rank) gain.
- Neither answer finishes by itself.

**What I could not do.**
- No skeleton-class sum beating QUP, and no explicit stall-class adversary. Both would need a quadratic AND decomposition or a refutation of UTG/TG$'$ (S39264).
- No lower bound on the creation ratio beyond $\chi/a$.
- No relative-form result beyond the slice (§1.7).

<!-- OBSTRUCTION-END -->

## Hand-back

Line 04 (embedding adversary), ids S39520–S39526 used, S39527–S39559 free. Cards in `attacks/round60-skeleton-uncertainty/cards-04/`. No ledger edits.

**Verdict.** Skeleton uncertainty is not easier than QUP in any support-only form, and in class form its extra content is tower rank. No exponent gain.

What is proved:
- **Slice lemma** (PROVED), `S39520-slice-lemma-AND-is-an-exact-slice-of-every-W-tower-decomposition.md`. One bra $\langle1|$ per block maps every parity-projected decomposition of $W_m^{\otimes J}\otimes\Psi$ onto a decomposition of $\delta_0$ on $J(m-2)$ bits: $\mathrm{fs}(|0^{J(m-2)}\rangle)\le\sum_t\mathrm{fs}(|0^{c'_t}\rangle)$. So QUP embeds in skeleton sums at cost 1.
- **Point reduction** (PROVED, standard), `S39521-point-reduction-support-only-uncertainty-is-the-AND-bound.md`. Support-only uncertainty, for skeleton sums or any sums, is the AND bound.
- **Creation sandwich** (PROVED), `S39522-creation-sandwich-full-support-rank-of-the-W-tower-between-max-and-product-of-chi-and-AND.md`. $\max\{\chi,a\}\le F_J(m)\le2^J\chi\,a$, with $a=\mathrm{fs}(|0^{J(m-2)}\rangle)$.
  - The reverse embedding loses at most one exponent per block and transfers nothing at the exponents the goal needs.
  - Any gain of skeleton uncertainty over AND is a tower-rank bound (S4484-type direct-sum barrier).
- **Cluster lemma** (PROVED; reading SKETCH), `S39523-stall-incoherence-caps-clusters-only-in-stabilizer-codes-of-dimension-below-m.md`. Stall incoherence caps clusters only in codes of dimension below $m$, so Sinha–Lovitz clusters and the factor 2 are untouched.
- **Adversaries** (PROVED negative, §1.5). A Sinha–Lovitz-tight skeleton sum would be a quadratic AND decomposition. None was constructed.

What is open:
- **Obstruction:** SC$_J(\epsilon)$, slice concentration (OPEN, restatement-checked), `S39524-Conj-SC-slice-concentration-of-an-optimal-W-tower-decomposition.md`.
  - Reduction (PROVED): `S39525-SC-implies-goal.md`, SC ⇒ S0023 via S38018.
  - SC contains AND beyond quadratic (line 05's target), so it is direction 2 plus a concentration property (line 02's question in slice form). It is false at $J=1$ and not implied by the goal.
- **Deciding question:** EMB (OPEN), `S39526-Q-EMB-is-the-creation-ratio-of-the-W-tower-subpolynomial.md`. Is the creation ratio $m^{o(1)}$? Yes means the route is exactly the AND exponent; no means the gain is only tower rank.

Recommendation: drop direction 1 as an independent route. Put the effort into line 05 (the AND exponent) and line 02/03 (conversion and elimination).

<!-- HANDBACK-END -->
