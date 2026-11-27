# Wave 2 synthesis and the capture profile

2026-11-26. Coordinator note. Continues `03`. Nothing here is refereed; results of lines 10 to 13 are quoted from their files and still need a referee.

## 0. Status

$\chi_\delta(T^{\otimes n})\ge n^{2+\epsilon}$ at constant $\delta$ is **not proved**. Wave 2 closed four routes and left one sharp statement: a polynomial approximate rank forces the capture of $T^{\otimes n}$ by stabilizer spans to be collective to an almost exponential degree (Theorem 3.2). Proving that this cannot happen is now the whole problem.

## 1. What wave 2 found (unrefereed)

- **Line 13, the right invariant.** With $\varrho_n=\min_W\dim W/\mathrm{cap}_W(T^{\otimes n})$ over stabilizer spans: $(1-\delta^2)\varrho_n\le\chi_\delta(T^{\otimes n})\le2\delta^{-2}\varrho_n$ for all $\delta\in(0,1)$. The upper bound is partial symmetrisation of a span of small capture by a random subgroup of the Clifford symmetries $C^h$. So the goal is $\mathrm{cap}_W(T^{\otimes n})\le\dim W\cdot n^{-2-\epsilon}$ for every stabilizer span, and no construction beating sparsification was found.
- **Line 12, the witness does not matter.** The tiny-error target TE (S41583) holds for $T$ if and only if the same statement holds for the tensor powers of one state of any kind; it holds generically or nowhere. No countermodel at every exponential radius; every explicitly known spectral point is robust at some exponential radius and has no gap.
- **Line 10, restricted TE and the limits of integrality.** TE holds, with error at least $\sin(\pi/8)^m$, for families killed by a product stabilizer bra: low phase rank, bounded-degree graph states, many tensor factors. For bent-like full-support terms no product bra works. Stabilizer families can be exponentially ill conditioned (a point mass within $3^{-\Omega(R)}$ of the span of $R$ others), so the Cramer cost in S41585 is sharp and the conditioning route ($\lambda_{\min}$ of stabilizer Gram matrices) is closed.
- **Line 11, distillation does not reduce rank by counting.** All branches of the instrument are one stabilizer map composed with the symmetries $C^{x_0}$; random families lose $O(\log n)$ terms in every branch and merge none.

## 2. The capture profile

$f_n(R)=\max\{\mathrm{cap}_W(T^{\otimes n}):W\text{ spanned by at most }R\text{ stabilizer states on }n\text{ qubits}\}$, nondecreasing in $R$; $R_1(n)=\min\{R:f_n(R)\ge\frac12\}=\chi_{1/\sqrt2}(T^{\otimes n})$. $F=\cos^2(\pi/8)=2^{-0.2284}$.

Properties (PROVED; proofs below or cited).

- (P1, rank–fidelity, [[S2305]]) $f_n(R)\le2^{12\sqrt{R\log_2(2R)}}F^n$. Hence $f_n(R)\le2^{-n/10}$ for $R\le R_0(n):=\lfloor n^2/(17600\log_2n)\rfloor$, $n$ large.
- (P2, symmetrisation, line 13 Theorem 6.1) $R_1(n)\le4R/f_n(R)$ for every $R$; so $f_n(R)\le4R/R_1(n)$.
- (P3, padding and measuring) $F\,f_n(R)\le f_{n+1}(R)\le f_n(R)$.
- (P4, capture boost) for $n=15k$: $f_k(R)\ge f_n(R)/(2f_n(R)+56/n^2)$.

*Proof of (P3).* Tensor an optimal span with $|+\rangle$: capture is multiplied by $|\langle+|T\rangle|^2=F$. For the other side measure the last qubit in the $Z$ basis: with $v=P_WT^{\otimes n+1}$ and $L_b=\langle b|\otimes1$, $\sum_b\langle L_bT^{\otimes n+1},L_bv\rangle=\|v\|^2$, so by Cauchy–Schwarz some branch has $\mathrm{cap}_{L_bW}(T^{\otimes n})\ge\|v\|^2$. $\square$

*Proof of (P4).* Let $W$ be optimal for $f_n(R)$, $p=\mathrm{cap}_W(T^{\otimes n})$, $p'=\mathrm{cap}_W((ZT)^{\otimes n})$. Then $p'\le p$, since $Z^{\otimes n}W$ captures $T^{\otimes n}$ with $p'$. Let $v=P_WT^{\otimes n}/\sqrt p=\sum_Se_ST_S$: $e_\emptyset=\sqrt p$ and $|e_{[n]}|^2\le p'$ (Cauchy–Schwarz for $\langle T_{[n]},P_WT_\emptyset\rangle$). In the instrument of `03`, $\sum_{\vec c}|\langle\tau^{\otimes k},K_{\vec c}v\rangle|^2=\sum_{S\in\mathcal U_\emptyset}|e_S|^2=p+r_0$ (Parseval over the syndromes; $\mathcal U_\emptyset$ the surviving patterns that are mapped to $\tau^{\otimes k}$, $r_0$ the part of $\mathrm{Rest}$ on them) and $\sum_{\vec c}\|K_{\vec c}v\|^2=p+|e_{[n]}|^2+\|\mathrm{Rest}\|^2$, with $\|\mathrm{Rest}\|^2\le56/n^2$ for a suitable permutation. Some branch has ratio at least the ratio of the sums, which is at least $p/(p+p'+56/n^2)$, and $K_{\vec c}W$ is spanned by at most $R$ stabilizer states; $|\langle\tau^{\otimes k},w\rangle|^2/\|w\|^2$ is a lower bound for its capture of $\tau^{\otimes k}$, and conjugation turns $\tau$ into $T$. $\square$

So capture $56/n^2$ on $n$ qubits becomes capture $\frac13$ on $n/15$ qubits with the same number of states.

## 3. Polynomial rank forces collective capture

**Lemma 3.1 (splitting).** Let $W=W_I+W_J$ with $W_I,W_J$ spanned by sub-families, $v=P_WT^{\otimes n}$, $p=\|v\|^2$, and $v=v_I+v_J$ with $v_I\in W_I$, $v_J\in W_J$. Then $\max(\mathrm{cap}_{W_I},\mathrm{cap}_{W_J})\ge p^2/(\|v_I\|+\|v_J\|)^2$. If moreover $W_I\cap W_J=0$ (as for the two halves of a linearly independent family), this is at least $\frac12(1-\cos\theta)\,p$, where $\theta$ is the Friedrichs angle between $W_I$ and $W_J$. (Hypothesis added after referee `30`: without it the decomposition is not unique and the second bound fails.)

*Proof.* $p=\langle v,T\rangle=\langle v_I,T\rangle+\langle v_J,T\rangle\le\|v_I\|\sqrt{\mathrm{cap}_I}+\|v_J\|\sqrt{\mathrm{cap}_J}$. And $\|v\|^2\ge(1-\cos\theta)(\|v_I\|^2+\|v_J\|^2)\ge\frac12(1-\cos\theta)(\|v_I\|+\|v_J\|)^2$. $\square$

**Theorem 3.2 (halving ratio).** Let $K\ge2$. If $f_n(\lceil R/2\rceil)\ge f_n(R)/K$ for all $R_0(n)<R\le R_1(n)$, then $R_1(n)\ge\frac12(R_0(n)-1)\,2^{(n/10-1)/\log_2K}$. Consequently, if $R_1(n)\le n^{2+\epsilon}$ for some large $n$, there is $R\in(R_0(n),R_1(n)]$ with
$$f_n(R)\ >\ 2^{\,n/(20\epsilon\log_2n)}\ f_n(\lceil R/2\rceil).$$

*Proof.* Halve from $R_1$ until the dimension is at most $R_0$: after $j$ steps the capture is at least $\frac12K^{-j}$ and at most $2^{-n/10}$ by (P1), so $j\ge(n/10-1)/\log_2K$, while $R_1\ge2^{j-1}R_0$. For the second statement take $K=2^{n/(20\epsilon\log_2n)}$: the first would give $R_1\ge\frac12R_0n^{2\epsilon}(1-o(1))>n^{2+\epsilon}$. $\square$

**Corollary 3.3 (what a counterexample looks like).** Let $n\ge n_0(\epsilon)$. If $\chi_{1/\sqrt2}(T^{\otimes n})\le n^{2+\epsilon}$, there is a linearly independent family of $R\le n^{2+\epsilon}$ stabilizer states, optimal for its size, such that with $v=\sum_ic_is_i$ the projection of $T^{\otimes n}$ on its span and $\kappa=2^{n/(40\epsilon\log_2n)}$:
1. every sub-family of at most $\lceil R/2\rceil$ states captures less than $\kappa^{-2}$ of what the family captures;
2. for every split of the family into two parts of size at most $\lceil R/2\rceil$, the partial sums satisfy $\|v_I\|+\|v_J\|>\kappa\|v\|$, and the two spans meet at a Friedrichs angle with $1-\cos\theta<2\kappa^{-2}$;
3. for every partition of the terms into groups of at most $R_0(n)$ terms, the group sums satisfy $\sum_g\|v_g\|\ge\|v\|^2\,2^{n/20}$.

*Proof.* (1) is Theorem 3.2, (2) is Lemma 3.1. (3): $\|v\|^2=\sum_g\langle v_g,T\rangle\le\sum_g\|v_g\|\,2^{-n/20}$ by (P1). $\square$

In words: the projection of $T^{\otimes n}$ on the span of a stabilizer family of size at most $n^{2+\epsilon}$ would have to be an ill-conditioned direction of that family: a vector of the span that is almost orthogonal to every member and invisible to every half of the family. The capture $f_n(R)$ of this family is not shown to be a constant; it is only shown to exceed that of every half by the factor $\kappa^2$. $n_0(\epsilon)$ is large (about $2^{230}$ for $\epsilon=0.1$), because of the constant in $R_0(n)$. Item (3) with groups of size one is the known extent bound $\|c\|_1\ge\xi^{n/2}$.

**The same statement through error reduction.** If $f_n(\lceil R/2\rceil)\ge f_n(R)/K$ only for captures between $56/n^2$ and $\frac12$, then by (P4) $R_1(n)\ge\frac12(n^2/112)^{1/\log_2K}R_{1/3}(n/15)$, and $R_{1/3}(n/15)\ge R_1(n/15)/12$ by (P2). A halving ratio $K\le n^{1/7}$ on that range gives a gain per level that tends to $2^{13}/12\approx15^{2.41}$ and exceeds $15^2$ once $\log_2n>30$. In efficiency form: if some span of capture at most $p_*$ has $\dim/\mathrm{cap}\le A\varrho_n$ with $3Ap_*<15^{-(2+\epsilon)}$, then $\varrho_n\ge15^{2+\epsilon}\varrho_{n/15}$. So the approximate rank is superquadratic unless, for infinitely many $n$, every span with capture below a small constant is less efficient than the best span by a large constant factor.

## 4. What the known operations cannot decide

Symmetrisation goes up in capture at constant efficiency. Padding, measuring, tensoring and error reduction change $n$. None goes down in capture at constant efficiency, and (P1) to (P4) are consistent with a profile that is $2^{-\Omega(n)}$ below $R_1(n)/C$ and linear above. A proof needs a **thinning** statement for stabilizer spans; a counterexample needs a family as in Corollary 3.3. Line 10's gadget shows that the required ill conditioning ($\lambda_{\min}\le R\,F^n$) is available already with $O(n)$ stabilizer states, so conditioning alone excludes nothing; the open point is whether the ill-conditioned direction can be a product magic state. By [[S2305]] it cannot for $R\le R_0(n)$.

## 5. Targets for wave 3

- **HR (halving ratio).** For $R_0(n)<R\le R_1(n)$: $f_n(\lceil R/2\rceil)\ge f_n(R)\,2^{-o(n/\log n)}$. Implies the goal by Theorem 3.2. The trivial bound is $2^{-0.23n}$.
- **TE for bent-like families** (line 10's uncovered case).
- Referee: `03` (S41580, S41581, S41585), this note, line 13 Theorem 6.1, line 12 Theorem 2.11, line 10 Theorem 3.1 and Propositions 6.1, 6.3.
