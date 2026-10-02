# Route 30: adding archimedean information to the 2-adic method

Agent log, 2026-09-26 (the route-19 agent continuing). Pure reasoning, no computation. Labels: **Proved** / **Sketch** / **Conjecture** / **False**. Notation from `19-degree-method.md`: terms $c_ls_l$, $s_l=i^{q_l}\mathbf 1_{A_l}$, $a_l=\dim A_l$, depth $\kappa_l=-v_\pi(c_l)$, $\pi=1+i$, $H=\{l:a_l\le\kappa_l\}$, $\mu=\sum_l\min(\kappa_l+1,a_l)$.

## Plan
1. Product formula: how $\lvert c_l\rvert$ and $\kappa_l$ are tied. The hope "denominators force large coefficients" runs backwards; fix the direction.
2. Size inequalities that are actually available: weighted covering (coherence), extent form, depth coverage at edges, light versus heavy terms. Test them on the sieve, $K_6$, the $16/3$ tile and the efficiency-6 tile.
3. The quantised class $\kappa\in\{0,2\}$: structure lemma.
4. Conjecture D (denominator depth) in the light of sizes: a merge-chain example, and why sizes cannot bound depth.
5. Combine with the odd-coset theorem. Barrier: an explicit $n/2+O(1)$ fake passes every inequality in the list.

## 1. Product formula: size and depth are reciprocal

**Lemma 1.1 (Proved).** For $c\in\mathbb Q(i)^\times$,
$$\lvert c\rvert^2=2^{-\kappa(c)}\,\rho(c),$$
where $\rho(c)=\prod_{\mathfrak p\nmid2}N\mathfrak p^{v_{\mathfrak p}(c)}$ is a positive rational with odd numerator and odd denominator. Moreover $\rho(c)=1$ and $c\in\mathbb Z[i,\tfrac12]$ iff $c=i^m\pi^{-\kappa}$. Call such coefficients **monomial**.
*Proof.* $\lvert c\rvert^2=N(c)=\prod_{\mathfrak p}N\mathfrak p^{v_{\mathfrak p}(c)}$, with $N(\pi)=2$. If $\rho=1$ and there is no odd denominator, then $c\pi^{\kappa}\in\mathbb Z[i]$ has norm 1, so it is a unit. $\square$

All constructions in the repo are monomial. The coefficients are $\pm1$ and $\pm\tfrac12=\pm i\pi^{-2}$ (since $\pi^2=2i$), so $\kappa\in\{0,2\}$ and $\rho=1$.

**Consequence (Proved).** Gauss sums $\langle\tau,s\rangle$ are also monomials $i^m\pi^v$ (route 19, Gauss fact; $\mathbb Z[i]^\times=\langle i\rangle$). So in a monomial decomposition every scalar identity $\langle\tau,\mathbf 1_E\rangle=\sum_lc_l\langle\tau,s_l\rangle$ is an identity among monomials $z_l=i^{m_l}\pi^{w_l}$ with
$$\lvert z_l\rvert_\infty=2^{w_l/2},\qquad\lvert z_l\rvert_\pi=2^{-w_l/2}.$$
Archimedean size is the reciprocal of 2-adic size, term by term.

**Correction of the hope.** A deep coefficient ($\kappa$ large) is archimedean-*small*, $\lvert c\rvert=2^{-\kappa/2}\sqrt\rho$, unless odd primes sit in its numerator. A term's $\ell^2$ mass is
$$\lVert c_ls_l\rVert^2=2^{a_l-\kappa_l}\rho_l.$$
"Large coefficients on large supports" means large $a_l-\kappa_l$, not large $\kappa_l$.

**Light and heavy (Proved, monomial case).** $l\in H$ ($a_l\le\kappa_l$) iff the term's mass is $\le1$. So route 19's Cor 5.3 reads: *either there are $\Omega(n^2)$ light terms (mass $\le1$ each), or $\sum_l\min(\kappa_l+1,a_l)\ge(2-\sqrt3)n-o(n)$.* Also, a heavy term meeting a flat $F$ in dimension $\ge\kappa_l+1$ (as in the odd-coset proof) carries mass $\ge2^{\kappa_l+1}2^{-\kappa_l}=2$ on $F$, whatever its depth. **Depth and dimension trade one for one in mass as well as in weight.**

## 2. The size inequalities, and tests

**Prop 2.1 (weighted covering; Proved).** For every decomposition of $\mathbf 1_E$,
$$\lvert E\rvert=\sum_lc_l\langle\mathbf 1_E,s_l\rangle\ \le\ \sum_l\lvert c_l\rvert\,\lvert\langle\mathbf 1_E,s_l\rangle\rvert\ \le\ \sum_l2^{-\kappa_l/2}\sqrt{\rho_l}\,\lvert E\cap A_l\rvert.$$
Equality throughout holds iff every term is **coherent**: $c_ls_l(x)=\lvert c_l\rvert>0$ for all $x\in E\cap A_l$. Coherence forces $E\cap A_l$ into a single phase-level set of $q_l$, i.e. a quadric level set inside a hyperplane of $A_l$ (or inside $A_l$).
In a coherent decomposition every edge $x$ satisfies $\sum_{l\ni x}\lvert c_l\rvert=1$: a partition of unity by positive terms.

**Prop 2.2 (extent form; Proved).** Using $\lvert\langle\mathbf 1_E,s\rangle\rvert^2\le F(D^n_2)\,2^{a}\lvert E\rvert$ with $F=\tfrac{225}{32}\binom n2^{-1}$, for $E=\Lambda_2$:
$$\sum_l2^{(a_l-\kappa_l)/2}\sqrt{\rho_l}\ \ge\ \sqrt{32/225}\,\binom n2\approx0.377\binom n2.$$
This is the extent bound $\xi(D^n_2)\gtrsim1/F\approx0.071n^2$ written in $(a,\kappa)$. For a general edge set $E$, use $\lvert\langle\mathbf 1_E,s\rangle\rvert^2\le e(a)^2\le\tfrac{225}{32}2^a$ (checked for $a\le6$, and $e(a)^2/2^a$ decreases for $a\ge5$). This gives $\sum_l2^{(a_l-\kappa_l)/2}\sqrt{\rho_l}\ge0.377\lvert E\rvert$; the tests below use this version. A light term contributes $\le2^{-a/2}\binom{a+1}2\le2.66$ (maximum at $a=5$) to the covering sum of 2.1, so the light terms alone cover $\le2.66\lvert H\rvert$ edges.

**Lemma 2.3 (depth coverage; Proved).** If $\rho_l\le1$ for all $l$ (e.g. monomial), then every edge $x$ has $\sum_{l\ni x}2^{-\kappa_l/2}\ge1$. An edge covered only by terms of depth $\ge K$ lies in $\ge2^{K/2}$ supports.
*Proof.* $1=\lvert\sum_{l\ni x}c_ls_l(x)\rvert\le\sum\lvert c_l\rvert$. $\square$

**Tests (hand checks).**

| decomposition | covering 2.1 (lhs $=\lvert E\rvert$ vs rhs) | extent 2.2 | coherent? |
|---|---|---|---|
| $K_5$ sieve, $\tfrac12\mathbf 1_V-\tfrac12(-1)^{e_2}\mathbf 1_V$ | $10$ vs $5+5$: **tight** | $2\cdot2^{1}=4\ge3.77$ | yes |
| $K_6$: sieve $-\,\delta_{1_S}$ | $15$ vs $7.5+7.5+0$: tight | $2\cdot2^{1.5}+1=6.66\ge5.66$ | yes (the point is not an edge) |
| $16/3$ tile: sieve $+(\delta_{e_6+e_7}-\delta_{1_S})$ | $16$ vs $15+1$: tight | $5.66+\sqrt2=7.07\ge6.03$ | yes |
| efficiency-6 tile: 2 sieve pairs $-(\delta_{1_{S_1}}+\delta_{1_{S_2}})$ | $30$ vs $4\cdot7.5+0$: tight | $4\cdot2.83+1.41=12.7\ge11.3$ | yes |

**Every known construction is coherent and near-extremal for the extent.** The light/heavy split on them:
- the $K_6$ junk point is light (mass 1);
- the junk lines have $a=1$, $\kappa=0$, so they are heavy (mass 2);
- sieve terms are heavy (mass $2^{a-2}$).

"Light" is therefore not the same as "junk": junk lines are heavy but cover no edges.

## 3. The quantised class $\kappa\in\{0,2\}$ (moduli $1,\tfrac12$)

**Lemma 3.1 (Proved).** Let a decomposition be monomial and coherent with all $\kappa_l\in\{0,2\}$. Then every edge is covered **either by exactly one integral term, or by exactly two half terms, and by no other term.** Non-edges are unconstrained.
*Proof.* Coherence gives $\sum_{l\ni x}\lvert c_l\rvert=1$ with each summand in $\{1,\tfrac12\}$. $\square$

So $E$ is partitioned into pieces:
- $P_l=\{x\in E\cap A_l:\ x\text{ integrally covered}\}$, one per integral term;
- $P_{lm}$, one per half pair that covers an edge together.

Every piece lies in a quadric level set inside a flat (coherence). This is exactly the "sieve-packing class" of route 4. Route 4's slack lemma ($e\le12+3j$ for a single quadric level set with $j$ junk points) is the statement that controls piece sizes there. **In this class the archimedean and 2-adic data together reduce the problem to route 4/22's junk question.** They say nothing about it beyond what route 4 has. Only the depth structure (one integral term or two halves) is new, and it holds in all the known tiles.

Also (Proved): coherent monomial terms that touch edges have **even** depth. A positive real value $c_ls_l(x)=\lvert c_l\rvert$ needs $\arg(\pi^{-\kappa})=-\kappa\cdot45^\circ$ to be a multiple of $90^\circ$. So in coherent monomial decompositions the edge partition of unity is dyadic: $\sum_{l\ni x}2^{-\kappa_l/2}=1$ with $\kappa_l/2\in\mathbb Z$.

## 4. Conjecture D and sizes

The request was to prove $\kappa_l=O(\log r)$ first. Sizes cannot do it. Here is why.

**Example 4.1 (merge chain; hand check).** On $\mathbb F_2^d$, $K$ even, take the $K/2+1$ terms
$$t_0=\pi^{-K},\quad t_1=-\pi^{-K}(-1)^{x_1},\quad t_j=-2^{j-1}\pi^{-K}[x_1=\dots=x_{j-1}=1](-1)^{x_j}\quad(2\le j\le K/2).$$
- By induction $t_0+\dots+t_j=2^j\pi^{-K}\mathbf 1_{\{x_1=\dots=x_j=1\}}$, using $1-(-1)^{x}=2x$. So the total is $2^{K/2}\pi^{-K}\mathbf 1_F=\text{unit}\cdot\mathbf 1_F$, a $\{0,1\}$-vector up to a unit.
- The terms are linearly independent (triangular in the coordinates $x_j$).
- Their depths are $K,K,K-2,\dots,2$. So **independent monomial terms reach depth $2(r-1)$**, far above $2\log_2r$.
- The depth-coverage inequality 2.3 is exactly tight at every point of $F$: the sizes $2^{-K/2},2^{-K/2},2^{1-K/2},\dots,2^{-1}$ sum to 1. **Sizes are consistent with any depth.** Each "merge" halves the support, doubles the size and lowers the depth by 2, in step with the product formula.

**Prop 4.2 (chain collapse; Proved).** In a minimal decomposition, no set of $\ge2$ terms sums to a scalar multiple of a single stabilizer state (replace them by it). So the chain of 4.1 cannot occur whole in a minimal decomposition. Whether truncated or branched chains can occur, leaving residues that other terms absorb, is exactly Conjecture D. It is a question about **minimality**, not about sizes or valuations.

**Status.**
- Independent terms: $\kappa\le2$ for $r=2$ (route 19, 4.1c). $\kappa=2(r-1)$ is attained (4.1), and Example 4.2 of route 19 ($r=3$, $\kappa=3$) fits under it. **Conjecture D$'$:** $\kappa_{\max}\le2(r-1)$ for independent terms with $\pi$-integral sum; this is the "each merge costs a term" bound.
- Minimal decompositions of $\mathbf 1_E$: **Conjecture D** ($\kappa=O(\log r)$) stays open, supported only by the fact that all constructions have $\kappa\le2$.
- Even D$'$ is too weak to help: with the odd-coset theorem it gives only $r(2r-1)\ge\mu\ge0.268n$, i.e. $r\gtrsim0.37\sqrt n$.

## 5. Combining with the odd-coset theorem, and the barrier

Combined statement (Proved; monomial case). Let $r$ be the rank, $H$ the light terms, and $B$ the heavy terms. Then:
- (i) $\sum_{l\in B}(\kappa_l+1)\ \ge\ (2-\sqrt3)n-o(n)-\sum_{l\in H}a_l$, unless $\lvert H\rvert=\Omega(n^2)$ (odd cosets);
- (ii) $\sum_{l\in B}2^{-\kappa_l/2}\lvert\langle\mathbf 1_E,s_l\rangle\rvert\ \ge\ \binom n2-2.66\lvert H\rvert$ (covering);
- (iii) $\sum_{l\in B}2^{(a_l-\kappa_l)/2}\ \ge\ 0.377\binom n2-\lvert H\rvert$ (extent);
- (iv) $\sum_{l\ni x}2^{-\kappa_l/2}\ge1$ at every edge (depth coverage);
- (v) pointwise parity, and the weight lemma at top weight (route 19).

**Every item is a per-term size or valuation budget. None counts terms.** One heavy term with large $a_l-\kappa_l$ pays for (ii) and (iii) at once, and one unit of (i) costs one term.

**Theorem 5.1 (barrier; Proved by explicit fake).** Let $n\equiv2\pmod4$ and $V$ the even-weight subspace. Consider the $n/2+O(1)$ monomial terms:
- the $K_n$ sieve pair $t_\pm=\tfrac12\mathbf 1_V$, $-\tfrac12(-1)^{e_2}\mathbf 1_V$ ($\kappa=2$, $a=n-1$);
- terms $b_k=\mathbf 1_V$ with $\kappa=0$, for $k=4,\dots,n/2$ (supports $V$; a weight-2 direction $e_{2k-1}+e_{2k}$ is available);
- the point $\delta_0$ ($\kappa=0$, light).

This configuration satisfies (i)–(v) for $E=\Lambda_2$, yet it is not a decomposition of $D^n_2$. So no argument built from (i)–(v) proves more than $\chi(D^n_2)\ge n/2+O(1)$.

*Check.*
- (ii), (iii): the sieve pair alone is coherent on all edges and gives $\tfrac12\binom n2+\tfrac12\binom n2$. The extent sum is $2\cdot2^{(n-3)/2}$, which is huge.
- (iv): every edge carries the two halves.
- (v), pointwise parity: on $V$ the depth is 2 with exactly two depth-2 terms (even); off $V$ there are no terms and no edges.
- (v), top weight: $\deg_\pi\mathbf 1_{\Lambda_2}=n$ and the top symbol is $X^{[n]}$. It comes from $\delta_0$ alone (weight $n$, $\omega=X_1\cdots X_n$). The sieve terms have weight $3$ and the $b_k$ weight $1$.
- (i): choose $W_\pm=\langle e_1+e_2,e_3+e_4,e_5+e_6\rangle\subseteq\mathrm{dir}V$ for the sieve pair and $W_k=\langle e_{2k-1}+e_{2k}\rangle$ for $b_k$. Then $U=U_{\rm pair}$, which has at most one odd coset (route 19, 6.3). That coset is $U_{\rm pair}\ni0$, holding $n/2$ edges (an odd number), and it contains the light term $\delta_0$.

**Caveat (Proved).** The fake does **not** satisfy route 19's odd-flat lemma for *all* flats. An odd 3-flat $F\subseteq V$ with $0\notin F$ meets every fake support in dimension $3$ or not at all. So the full family of odd-flat constraints (route 19 §6.4, only sketched there as linear) is the one ultrametric ingredient this barrier does not cover.

The actual identity fails. The sieve pair equals $\mathbf 1_{\Lambda_2\cup\Lambda_6\cup\Lambda_{10}\cup\cdots}$, and the junk $\Lambda_6\cup\Lambda_{10}\cup\cdots$ is untouched. **The junk is invisible to (i)–(v)** because it is cancellation among non-edges, and every item above is either evaluated on edges or is a parity/valuation count. $\square$

**Where archimedean information would have to enter.** The only size statement that sees cancellation on non-edges is the energy identity expanded in pairs: $\sum_{l,m}c_l\bar c_m\langle s_m,s_l\rangle_F=\lvert E\cap F\rvert$ for every flat $F$, i.e. the Gram system on each flat. In the fake, $F=V$ gives mass $\lVert t_++t_-\rVert^2=\lvert\Lambda_2\cup\Lambda_6\cup\cdots\rvert$ instead of $\binom n2$. That is detected, but only by knowing *which* vector the terms sum to, i.e. by the Gram matrix. Turning "the junk $\Lambda_6\cup\cdots$ costs many terms" into a count is route 4/22's self-similarity question: the weight-6 layer is a harder copy of the same problem. A target-independent lower bound on $\lambda_{\min}$ of the normalised Gram matrix is excluded (round 7). Integrality gives nothing better than $\det\hat G\ge2^{-\frac12\max_\sigma\sum_kk(s_k,s_{\sigma k})}$. That is the same exponential weakness as route 6 Cap 6.3, now with the overlap exponents $k$ in place of dimensions.

## 6. Fourier side and energy on flats (short)

- **Prop 6.1 (Proved).** (ii) and (iii) are Clifford-invariant: they are inner products with the target. So passing to the Hadamard basis (target $2^{-n/2}K_2(\lvert u\rvert)$, terms with flat Fourier modulus on affine sets) gives *the same* inequalities.
- The basis-dependent items (i), (iv) and (v) become pointwise 2-adic statements about $K_2(w)=\tfrac12((n-2w)^2-n)$. Route 6 showed these take $O(\log n)$ valuation values, so they are capped at $O(\log\log n)$.
- Energy on a flat $F$, $\sum_{x\in F}\lvert f(x)\rvert^2=\lvert E\cap F\rvert$, is automatic for the true $f$. Its content lives only in the pair expansion, i.e. in the Gram system restricted to $F$ (§5, last paragraph).

**Open question Q (the one lever left).** Let $h(n,K)$ be the least size of a configuration $\{(A_l,\kappa_l)\}$, $\kappa_l\le K$, such that every flat $F$ with $\lvert F\cap\Lambda_2\rvert$ odd meets some $A_l$ in a nonempty flat of dimension $\le\kappa_l$ (route 19, Lemma 2.1(i)).
- Known: $\Omega(n/K)\le h(n,K)\le O(n^2)$. The lower bound is the odd-coset theorem; the upper bound comes from real decompositions.
- The fake of Theorem 5.1 fails this family.
- If $h(n,2)$ were super-linear, then every decomposition with depths $\le2$, which includes every construction known, would be super-linear.
- The natural adversary (route 19, §6.4) only proves linear: a single family of $\Theta(n/K)$ supports of dimension in $[2\log n,0.74n]$ could serve all scales. But I have not constructed a linear configuration that meets the whole family. So $h(n,K)$ is genuinely undecided.

## Summary

**Verdict: archimedean size information does not beat $n/2$ in any per-term form.** For monomial coefficients (all known constructions) it is *reciprocal* to the 2-adic information, by the product formula. The one ultrametric ingredient not yet capped is the full odd-flat family (question Q).

**Proved.**
- 1.1, product formula: $\lvert c_l\rvert^2=2^{-\kappa_l}\rho_l$ with $\rho_l$ an odd-norm factor. Monomial coefficients $i^m\pi^{-\kappa}$ have archimedean size $=$ (2-adic size)$^{-1}$, and every test identity is a sum of monomials. **The hope runs backwards**: depth makes coefficients *small*. Term mass is $2^{a_l-\kappa_l}$, so route 19's junk-like set $H$ is exactly the set of **light terms** (mass $\le1$). Heavy terms meeting a flat in $\ge\kappa_l+1$ dimensions carry mass $\ge2$ there.
- 2.1–2.3:
  - weighted covering $\lvert E\rvert\le\sum_l2^{-\kappa_l/2}\sqrt{\rho_l}\,\lvert E\cap A_l\rvert$, with equality iff every term is **coherent** (positive on its edges);
  - extent form $\sum_l2^{(a_l-\kappa_l)/2}\ge0.377\lvert E\rvert$;
  - depth coverage $\sum_{l\ni x}2^{-\kappa_l/2}\ge1$ at every edge.
- **Tests:** the sieve, $K_6$, the $16/3$ tile and the efficiency-6 tile are all *coherent* (covering tight) and satisfy the extent form with small slack.
- 3.1: in the coherent class with $\kappa\in\{0,2\}$, each edge is covered by exactly one integral term or exactly two half terms. Touching terms have even depth, and the edge partition of unity is dyadic. This reduces that class to route 4/22's piece-size/junk question.
- 4.1–4.2, merge chain: independent monomial terms reach depth $2(r-1)$ (they sum to a flat indicator), and the depth-coverage inequality is exactly tight on it. So **Conjecture D is a statement about minimality, not about sizes**. Chains collapse in minimal decompositions.
- **5.1, barrier:** for $n\equiv2\pmod4$, the $n/2+O(1)$ fake (the $K_n$ sieve pair, $\sim n/2$ integral $\mathbf 1_V$ terms, and $\delta_0$) satisfies the whole combined list: odd-coset budget, covering, extent, depth coverage, pointwise parity and top-weight symbol. It misses only the non-edge junk $\Lambda_6\cup\Lambda_{10}\cup\cdots$, which only the Gram system (pair energies) sees. That is the round-7 cap.
- 6.1: covering and extent are Clifford-invariant, so the Fourier/Krawtchouk side adds nothing to them. The basis-dependent parts are pointwise-capped (route 6).

**Conjectures / open.**
- D$'$: $\kappa\le2(r-1)$ for independent terms. Too weak to matter: with odd cosets it gives $r\gtrsim0.37\sqrt n$.
- D: $\kappa=O(\log r)$ for minimal decompositions. Open.
- **Q:** is the odd-flat hitting number $h(n,2)$ super-linear? Here $h(n,K)$ is the least number of $(A_l,\kappa_l\le K)$ such that every odd flat meets some $A_l$ in a nonempty flat of dimension $\le\kappa_l$.
  - If yes, every decomposition with depths $\le2$ (all known ones) is super-linear.
  - Known: $\Omega(n/K)\le h\le O(n^2)$.
  - The fake of 5.1 fails this family (odd 3-flats in $V$ avoiding $0$). A binary-tree covering by flats costs $2^{n-K}$, and no linear configuration is known.

**Most promising next step:** decide $h(n,2)$. It is a pure $\mathbb F_2$ incidence problem (flats versus odd flats of $\Lambda_2$), free of phases and coefficients. Combined with a proof that optimal decompositions of $D^n_2$ have depth $\le2$ (or bounded), a super-linear $h$ would give the first super-linear bound.

