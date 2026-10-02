# Route 11 (round 19): boosting the two-step increment $\chi(n)\ge\chi(n-2)+1$

Round 19, pure math, no computation. Started 2026-09-19.

**Context.** $\chi(n)=\chi(T^{\otimes n})$. Known hand tool: projection bound (round 18 route 05, Thm 2.4) $\chi(\Pi_{\sigma Q}T^{\otimes n})\ge\chi(n-2)$ for $Q\notin\{I,Z^{\otimes n}\}$, hence $\chi(n)\ge\chi(n-2)+1$. Literature: the best known exact bound is already $\tilde\Omega(n^2)$ (Mehraban–Tahmasbi via $\chi\ge\chi_\delta$, see `LITERATURE.md` line 16). So a hand proof of $\chi(n)\ge cn\log n$ would be new only as a *method* (elementary, projection-based), not as a number; a growing increment $g(n)\gg n$ would be needed to beat MT.

**Plan.**
1. Reformulate the increment as a statement about the span $W$ of an optimal decomposition: $\dim(W\cap E_\sigma(Q))\le r-\chi(n-2)$ for all $Q\ne Z^{\otimes n}$.
2. Multi-kill: find a signed Pauli killing many terms. Pigeonhole over restricted families.
3. Multi-projection: project by a commuting group; lower-bound the rank of multiply projected $T^{\otimes n}$ via iterated gadgets.
4. Two-level / Galois pencil combinations.
5. Caps: prove what these methods cannot give.

## Entry 1 (2026-09-19): the multi-kill lemma, done rigorously

Notation. $T^{\otimes n}=\sum_{j\le r}c_js_j$ with $r=\chi(n)$, $W=\mathrm{span}(s_j)$ (so $\dim W=r$), $L_j$ the Lagrangian of $s_j$, and $\sigma_j(Q)\in\{\pm1\}$ with $Qs_j=\sigma_j(Q)s_j$ for $Q\in L_j$. As in round 18 route 06 Lemma 1.1, $\sigma_i\sigma_j$ restricted to $L_i\cap L_j$ is a homomorphism to $\{\pm1\}$ and does not depend on phase conventions. Write $e(n)=\chi(n)-\chi(n-2)$.

**Lemma 1.1 (level-$e$ separation, Proved).** Let $r=\chi(n-2)+e$. For every $Q\notin\{I,Z^{\otimes n}\}$ and each sign $\sigma$, $\dim(W\cap E_\sigma(Q))\le e$. In particular at most $e$ terms have $Qs_j=\sigma s_j$.

*Proof.* $\Pi_{-\sigma Q}W$ has dimension $r-\dim(W\cap E_\sigma(Q))$. It is spanned by stabilizer states and contains $\Pi_{-\sigma Q}T^{\otimes n}$, whose rank is $\ge\chi(n-2)$ (round 18 route 05, Thm 2.4). $\square$ (For $e=1$ this is route 06 Lemma 1.1.)

**Proposition 1.2 (shared-subspace multi-kill, Proved).** Suppose $m$ terms $s_1,\dots,s_m$ have Lagrangians that all contain one isotropic subspace $U$. If $\dim U\ge m+1$, or if $\dim U\ge m$ and $Z^{\otimes n}\notin U$, then
$$\chi(n)\ \ge\ \chi(n-2)+m .$$

*Proof.* The characters $\tau_j=\sigma_j\sigma_1\vert_U$ ($2\le j\le m$) are homomorphisms $U\to\{\pm1\}$. Their common kernel $K$ has codimension $\le m-1$ in $U$. Under either hypothesis $K$ contains some $Q\notin\{0,Z^{\otimes n}\}$: if $\dim K\ge2$, $K$ has $\ge3$ nonzero elements; if $\dim K=1$, then $\dim U=m$, so $Z^{\otimes n}\notin U$ by hypothesis. Then $\sigma_j(Q)=\sigma_1(Q)=:\sigma$ for all $j\le m$, so $\Pi_{-\sigma Q}$ kills $s_1,\dots,s_m$ and sends every other term to a stabilizer state or $0$. Hence $\chi(n-2)\le\chi(\Pi_{-\sigma Q}T^{\otimes n})\le r-m$. $\square$

**Corollary 1.3 (Pauli-orbit version, Proved; generalises route 20 Theorem A).** If an optimal decomposition of $T^{\otimes n}$ contains $m$ terms from one stabilizer basis $\mathcal B(s)$, then $\chi(n)\ge\chi(n-2)+\min(m,n-1)$. (Take $U=L_s$ with $\dim U=n$. Apply 1.2 to $\min(m,n-1)$ of the terms.) Theorem A is the case $m=2$.

**Corollary 1.4 (a fixed Pauli in many Lagrangians, Proved).** For $Q\notin\{I,Z^{\otimes n}\}$ let $k_Q=\#\{j:Q\in L_j\}$. Then $\chi(n)\ge\chi(n-2)+\lceil k_Q/2\rceil$. (Use the majority sign.)

**Corollary 1.5 (weight-1 dichotomy, Proved).** If some term has a weight-1 stabilizer, then $\chi(n)\ge\chi(n-1)+1$, because $\Pi_{\pm P_i}T^{\otimes n}\cong\ket p\otimes T^{\otimes(n-1)}$. More generally, if $m$ terms are fixed by the same signed weight-1 Pauli, then $\chi(n)\ge\chi(n-1)+m$. Consequently, **if $\chi(n-1)\ge\chi(n-2)+1$ and $e(n)=1$, then no term of any optimal decomposition has a weight-1 stabilizer.** Every term is then of type (iii) in each of the $3n$ one-qubit slices (note Lemma `fibre`), and each slice gives two $r$-term decompositions of $T^{\otimes(n-1)}$ linked termwise by Paulis (as in route 06, 2.4(iii)).

**Reading.** The multi-kill lemma turns the growth problem into a *clustering* problem. The increment at $n$ is at least the size of the largest group of terms whose Lagrangians share a subspace of dimension $\ge$ (group size $+1$). Product-structured decompositions (QPG gluings, tensor products of smaller optimal decompositions) cluster massively: two glued terms that agree on a block share that block's whole local Lagrangian. So 1.2 is consistent with the true growth. A decomposition close to the linear lower bound must be **anti-clustered**: at level $e$, no $e+1$ terms share a subspace of dimension $e+2$.

## Entry 2 (2026-09-19): why sharing cannot be forced cheaply (caps), and a reduction

**Proposition 2.1 (the pigeonhole cap, Proved).** Let $F$ be any set of non-identity Paulis. Then some Lagrangian $L$ has $\lvert L\cap F\rvert\le\lvert F\rvert\,\frac{2^n-1}{4^n-1}$. Hence, if the only information used is "each $L_j$ meets $F$ in at least $f$ points", pigeonhole yields at best $\max_{Q\in F}k_Q\ge rf/\lvert F\rvert$. Since $f$ must hold for every Lagrangian, $f\le\lvert F\rvert(2^n-1)/(4^n-1)$, so this guarantee is $<r/2^n$. That is below 1 whenever $r<2^n$.

*Proof.* $\mathrm{Sp}(2n,\mathbb F_2)$ is transitive on nonzero vectors and on Lagrangians. So every nonzero point lies in the same number of Lagrangians, and the average of $\lvert L\cap F\rvert$ over all Lagrangians is $\lvert F\rvert(2^n-1)/(4^n-1)$. $\square$

So any target-independent family of checks (all Paulis, bounded weight, $ZZ$/$XX$ types, supports inside a set $S$, and so on) gives nothing: the $r(2^n-1)$ incidences spread over about $4^n$ points.

**Proposition 2.2 (configurations defeat Lagrangian combinatorics, Proved).** For every $n$ and every $r\le2^n+1$ there are $r$ stabilizer states whose Lagrangians pairwise intersect in $\{0\}$. Take one state from each of $r$ bases of a complete set of mutually unbiased stabilizer bases; equivalently, use a symplectic spread of $\mathbb F_2^{2n}$ (Wootters–Fields). For these states no non-identity Pauli lies in two Lagrangians. So every signed Pauli kills at most one of them, and Prop 1.2 and Cor 1.3–1.4 give nothing.

*Consequence.* $\chi(n)\le2^{0.3963n+O(1)}\ll2^n+1$, so an argument that uses only the Lagrangians and signs of the terms, together with the per-Pauli projection bound, can never prove $e(n)\ge2$. A proof of $e(n)\ge2$ must use the fact that the terms span $T^{\otimes n}$: the Galois condition $\mathrm{cat}_n,D_n\in W$, the fibre structure, or cheapness data. This is the precise form of the obstacle the brief anticipated.

**Proposition 2.3 (cheap-set reduction, Proved).** Let $C^{(e)}_n$ be the set of Paulis $Q\notin\{I,Z^{\otimes n}\}$ with $\min_\sigma\chi(\Pi_{\sigma Q}T^{\otimes n})\le\chi(n-2)+e-1$. If $\chi(n)=\chi(n-2)+e$, then
$$\big(\chi(n-2)+e\big)\,(2^n-2)\ \le\ 2e\,\lvert C^{(e)}_n\rvert .$$

*Proof.* Every non-identity element $Q\ne Z^{\otimes n}$ of every $L_j$ is a check whose projection kills $s_j$. That projection has rank $\le r-1$, so $Q\in C^{(e)}_n$. Each $L_j$ contributes $\ge2^n-2$ such elements. By Lemma 1.1 each $Q$ lies in at most $e$ Lagrangians with each sign, so in at most $2e$ in total. $\square$

So $e(n)\ge2$ whenever $\lvert C^{(1)}_n\rvert<\tfrac12(\chi(n-2)+1)(2^n-2)$. In words, whenever fewer than about $\chi(n-2)2^{n-1}$ Paulis are *tight-cheap*, meaning their projection of $T^{\otimes n}$ has rank exactly $\chi(n-2)$. Super-linear growth by this route would need $\lvert C^{(e)}_n\rvert\le4^n/2^{(1-o(1))n}$ for $e$ growing, so an exponentially sparse cheap set. This is how $\chi(\mathrm{cat}_7)=6$ was proved (the vocabulary argument), but at level $e$ it is **circular in general**. Showing that a Pauli is *not* in $C^{(e)}_n$ means proving $\chi(\Pi_{\sigma Q}T^{\otimes n})\ge\chi(n-2)+e$, a lower bound of the same strength for a state of the same size. Every hand gadget (route 05 Thm 2.4, Lemma 3.1, the singlet) lands exactly on a Clifford image of $T^{\otimes(n-2)}$, so it never certifies $Q\notin C^{(1)}_n$. (Heuristic: for weight-1 $Q$, $Q\notin C^{(1)}_n$ iff $\chi(n-1)>\chi(n-2)$. This is the only class decidable from known values.)

**Proposition 2.4 (conditional growth from the Galois pencil, Proved, trivial).** If $\chi(m)=2c_m$ for $m=n$ and $m=n-2$ (Conjecture P of round 16 at both), then $e(n)=2(c_n-c_{n-2})\ge2$ by Theorem `catstep`. Unconditionally, $e(n)\ge c_n+1-\chi(n-2)\ge c_n+1-2c_{n-2}$. This is useless whenever $c_n<2c_{n-2}$, i.e. always asymptotically.

**The cat analogue (Proved, same proof).** Prop 1.2 holds for $\mathrm{cat}_m$ with $c_{m-2}$ in place of $\chi(n-2)$, restricted to $U$ generated by Lemma K types (1)–(3) (route 07 Thm S is the case "shared single check").

## Entry 3 (2026-09-19): what the literature already gives, and correcting the target

- Mehraban–Tahmasbi (STOC'24, Thm 3.1) give $\chi_\delta(T^{\otimes m})=\Omega(m^2/\mathrm{polylog}\,m)$ for every $m$, and $\chi\ge\chi_\delta$ (`LITERATURE.md` l.16, l.90). Hence **$\chi(n)\ge cn\log n$ is not new**: it already follows. Also, since $\chi(n)=\chi(n\bmod2)+\sum_{k\le n/2}e(n-2k+2)$, $e(n)\ge n/\mathrm{polylog}\,n$ for infinitely many $n$. So "$e(n)\ge2$ infinitely often" is known. Only **pointwise** statements are open: $e(n)\ge2$ for *all* large $n$, or $e(n)\ge g(n)$ for all $n$ with $g\to\infty$. A clean elementary proof of $\Omega(n\log n)$ would be new only as a method.
- To beat MT numerically, the projection method would need $\sum e\gg n^2$, i.e. average increment $\gg n$. By Prop 2.3 that needs cheap sets of density $\le n^{-1}2^{-n}\chi(n-2)$ proved by non-circular means. No such means is known.

## Verdict

- **Proved.**
  - Lemma 1.1 (level-$e$ separation).
  - **Prop 1.2, the multi-kill lemma:** $m$ terms whose Lagrangians share an isotropic $U$ with $\dim U\ge m+1$ (or $\ge m$ with $Z^{\otimes n}\notin U$) force $\chi(n)\ge\chi(n-2)+m$.
  - Corollaries 1.3–1.5: Pauli orbits give $+\min(m,n-1)$, generalising route 20 Theorem A; the weight-1 dichotomy.
  - Caps 2.1 and 2.2. Pigeonhole over any fixed Pauli family forces no sharing for $r<2^n$. MUB/spread configurations show that no Lagrangian-combinatorial argument gives $e(n)\ge2$.
  - Reduction 2.3: $e(n)\ge2$ if the tight-cheap set has size $<\tfrac12(\chi(n-2)+1)(2^n-2)$.
  - Conditional 2.4 (Conjecture P implies $e\ge2$ at even $n$).
- **Not achieved.** No unconditional $e(n)\ge2$ for all large $n$, and no growing increment. Obstruction: forced sharing needs target-specific information (Prop 2.2), and the only available target-specific information is cheapness, which is circular at the same level (2.3). This matches round 18 route 06's meta-obstruction.
- **Correction to the brief.** $\chi(n)\ge cn\log n$ is not new: MT already gives $\tilde\Omega(n^2)$ for exact rank, and $e(n)$ is unbounded along a subsequence.
- **Confidence.** Lemma 1.1, Prop 1.2, Cor 1.3–1.5 and Props 2.1, 2.3, 2.4: 95%. Prop 2.2: 95% (standard existence of spreads). That the multi-kill route yields unconditional super-linear growth without new projection lower bounds: under 5%.
