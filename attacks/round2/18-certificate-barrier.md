# The certificate barrier: bounded-rank dual certificates cap at quadratic

Written 7 Sept 2026, in answer to "can the observation that coefficient-free methods cap at quadratic be made rigorous?". Labels: **Proved** / **Numerical** / **Open**. Script: `scripts/check_certificate_barrier.py` (all stabilizer states enumerated for $n\le4$).

## (i) What "coefficient-free" means

A lower bound $\chi(\psi)>s$ is the statement $\psi\notin\operatorname{span}(S)$ for every family $S$ of $s$ stabilizer states. By linear algebra, $\psi\notin\operatorname{span}(S)$ iff there is a **dual certificate** $W\in\mathbb C^{D}$ ($D=2^n$) with $W\perp S$ and $\langle W,\psi\rangle\ne0$. Coefficients never appear; what distinguishes methods is *which certificates they can produce*. The coefficient-free arguments in these notes all produce certificates that are stabilizer states or short combinations of them: the flattening bound (note 14), the isotropic-subspace bound (note 14, Prop. 3), the dual-certificate criterion with an arbitrary twist $P$ (note 16, Prop. 2), and the common-corank programme built on it. So the right formalisation is: **a method is coefficient-free of order $r$ if its certificates have stabilizer rank $\le r$.** The theorem below says such methods cannot prove anything beyond $\tfrac r2n^2$.

Notation: $\operatorname{Stab}_n$ the stabilizer states (one per ray), $N_n=\lvert\operatorname{Stab}_n\rvert=2^n\prod_{j=1}^n(2^j+1)$, so $\log_2N_n=\tfrac{n(n+1)}2+n+\log_2\prod_j(1+2^{-j})\le\tfrac{n^2}2+\tfrac{3n}2+1.3$.

## (ii) Results

**Lemma 1 (no vector is orthogonal to half of the stabilizer states). Proved.** For every nonzero $W\in\mathbb C^{D}$,
$$\Pr_{s\sim\operatorname{Stab}_n}\big[\langle W,s\rangle=0\big]\ \le\ \frac{D-1}{2D}\ <\ \frac12 .$$

*Proof.* Normalise $\lVert W\rVert=1$ and put $X=\lvert\langle W,s\rangle\rvert^2\ge0$. Stabilizer states form a complex projective $2$-design, so $\mathbb EX=1/D$ and $\mathbb EX^2=2/(D(D+1))$ (the Haar values). By Cauchy–Schwarz, $\Pr[X>0]\ge(\mathbb EX)^2/\mathbb EX^2=(D+1)/(2D)$. $\square$

Numerically (`check_certificate_barrier.py`) the orthogonal fraction for a stabilizer $W$ (the same for all $W$ by Clifford transitivity) is $0.167,0.250,0.292,0.313$ for $n=1,\dots,4$, against the bound $0.25,0.375,0.4375,0.469$; for $\lvert T\rangle^{\otimes n}$ it is $\le0.034$, for generic $W$ it is $0$.

**Theorem 2 (certificate barrier). Proved.** Let $r\ge1$ and let $s$ satisfy
$$\binom{N_n}{r}\binom{s}{r-1}\Big(\frac{D-1}{2D}\Big)^{s-r+1}<1,$$
which holds as soon as $s\ge r\log_2N_n+(r-1)\log_2\frac{es}{r-1}+r$, i.e. for $s\ge\tfrac r2n^2(1+o(1))$. Then there exist $s$ stabilizer states $s_1,\dots,s_s$ such that **no nonzero vector of stabilizer rank $\le r$ is orthogonal to all of them.**

*Proof.* Take $s_1,\dots,s_s$ i.i.d. uniform in $\operatorname{Stab}_n$. Every vector of rank $\le r$ lies in the span of some $r$ linearly independent stabilizer states $w_1,\dots,w_r$; fix such a tuple and let $M\in\mathbb C^{s\times r}$, $M_{ji}=\langle w_i,s_j\rangle$, with i.i.d. rows $m_j$. A nonzero $W=\sum_i\bar a_iw_i$ is orthogonal to all $s_j$ iff $Ma=0$ iff $\operatorname{rank}M<r$. For any proper subspace $U\subsetneq\mathbb C^r$ choose a hyperplane $H=a^\perp\supseteq U$; then $\Pr[m_j\in U]\le\Pr[m_j\in H]=\Pr[\langle W_a,s_j\rangle=0]\le\frac{D-1}{2D}$ by Lemma 1, since $W_a=\sum\bar a_iw_i\ne0$. If $\operatorname{rank}M<r$, then $m_j\in\operatorname{span}(m_1,\dots,m_{j-1})$, a proper subspace, for at least $s-r+1$ indices $j$; conditioning sequentially, the probability that this happens on a prescribed set of indices is $\le(\frac{D-1}{2D})^{s-r+1}$, and there are $\sum_{k\le r-1}\binom sk\le(es/(r-1))^{r-1}$ ways to choose the complementary set of at most $r-1$ indices (this is the $\binom{s}{r-1}$ factor in the displayed condition, up to the stated explicit form). A union bound over the $\le\binom{N_n}r$ tuples gives expected number of bad tuples $<1$, so some realisation has none. $\square$

**Corollary 3 (what it forbids). Proved.** Let $\psi$ be any state. No argument that establishes $\psi\notin\operatorname{span}(S)$ by exhibiting a certificate of stabilizer rank $\le r$ can prove $\chi(\psi)>s$ for $s$ as in Theorem 2: on the family of Theorem 2 either $\psi\in\operatorname{span}(S)$ (and then $\chi(\psi)\le s$) or the required certificate does not exist. In particular:
- stabilizer-state certificates ($r=1$) prove at most $\chi(\psi)\le\big\lceil\log_2N_n/\log_2\tfrac{2D}{D-1}\big\rceil=\tfrac{n^2}2+\tfrac{3n}2+O(1)$;
- a super-quadratic bound $\chi(\lvert T\rangle^{\otimes n})\ge n^{2+\epsilon}$ needs certificates of stabilizer rank $\ge2n^{\epsilon}(1-o(1))$: **the dual witness must itself carry growing magic.**

**Proposition 4 (the full-support version; note 16 is quadratic-capped). Proved.** Let $\phi_1,\dots,\phi_s$ be i.i.d. uniform full-support quadratic phases $i^{\ell\cdot x+2q(x)}$ ($\ell\in\mathbb Z_4^n$, $q$ a quadratic form). For $s\ge1.28\log_2N_n\approx0.64\,n^2$, with positive probability no stabilizer state $W$ with $W(0)\ne0$ is orthogonal to all $\phi_j$. Hence Proposition 2 of note 16 (any $A$, any $P$), and with it the common-corank programme, cannot prove $\operatorname{fs}(\lvert0^n\rangle)>0.64\,n^2(1+o(1))$.

*Proof.* For $W=\mathbf 1_{a+A}i^{b}$ with $\dim A=d$, Lemma 1 of note 16 gives $\Pr[\langle W,\phi\rangle\ne0\mid B]=2^{-\operatorname{corank}((B-P)\rvert_A)}$ over the uniform linear part, where $B$ is the form of $\phi$ (uniform symmetric with uniform diagonal) and $P$ that of $W$. The restriction of a uniform symmetric matrix to $A$ is uniform symmetric on $A$, so $\Pr[\langle W,\phi\rangle\ne0]\ge\Pr[\text{uniform symmetric }d\times d\text{ over }\mathbb F_2\text{ nonsingular}]\ge\prod_{j\ge1}(1-2^{1-2j})>0.419$ (MacWilliams), giving $\Pr[\langle W,\phi\rangle=0]\le0.581$ uniformly in $W$; the union bound over $\le N_n$ certificates gives the claim when $N_n\,0.581^{s}<1$. $\square$

The heuristic threshold of note 16, $s\approx n^2/\log^2n$, lies below $0.64n^2$; the two are consistent, and the cap is now a theorem rather than a heuristic.

## (iii) Numerics ($n\le4$, all $N_n$ stabilizer states)

Let $s^\ast(n)$ be the least $s$ for which some family of $s$ stabilizer states has *no* stabilizer state in its orthogonal complement (so rank-$1$ certificates cannot prove $\chi(\psi)>s^\ast(n)$ for any $\psi$ outside that span).

| $n$ | $\log_2N_n$ | Theorem 2 bound ($r=1$) | first certificate-free *random* family | best structured family | exact |
|---|---|---|---|---|---|
| 1 | 2.6 | 2 | 2 | 2 | $s^\ast=2$ |
| 2 | 5.9 | 5 | 3 | 3 | $s^\ast=3$ |
| 3 | 10.1 | 9 | 5 | 4 | $s^\ast=4$ |
| 4 | 15.2 | 14 | 8 | 7 | $s^\ast\le7$ (lower bound not computed) |

Random families become certificate-free at $s\approx\log_2N_n/2$, i.e. $\approx n^2/4$, and are certificate-free with probability $1$ by the Theorem 2 bound ($s=14$ at $n=4$: $200/200$ trials). Greedy and randomised-greedy search ($300$ restarts at $n=4$) never went below $7$. For the target $\lvert T\rangle^{\otimes n}$ and for the full-support problem no incompleteness is visible at $n\le4$: every pair of stabilizer states admits a $T$-certificate at $n=3$, and the greedy families without certificate all have size $\ge\chi(\lvert T\rangle^{\otimes n})$ or $\ge\operatorname{fs}_n$. This is expected: the barrier is asymptotic.

## (iv) Scope, and what escapes

1. **Covered.** Every argument in notes 14–17 whose last step is "here is a stabilizer state (or a bounded combination) orthogonal to all terms and not to the target": flattening, isotropic subspaces, twisted certificates, common corank. All are capped at $\tfrac r2n^2$ by Corollary 3, at $0.64n^2$ for the full-support problem by Proposition 4.
2. **Companion barrier.** The other quadratic cap on record, Theorem D of round-1 route 6 (first-moment/counting arguments cap at $O(k^2/\log^2k)$), is the same fact seen from the primal side: a stabilizer state carries $\approx n^2/2$ bits, and both counting and certificate-avoidance are governed by $\log_2N_n$.
3. **Not covered.** (a) Certificates of stabilizer rank $r\ge n^{\epsilon}$; this is the honest content of "coefficient-free caps at quadratic": to go further, the dual object must be magic. (b) Methods that never exhibit a certificate: invariants $\Phi$ with $\Phi(\text{rank}\le s)$ constrained (Gowers norms, flattening ranks, fidelity–rank, entropy). These are capped separately (route 10: linear flattenings at $(6/5)^n$, analytic invariants reduce to $\delta_k$; route 6: counting), but not by this theorem. (c) Approximate rank: the same proof works for "$\lvert\langle W,s_j\rangle\rvert\le\eta$" certificates after discretising $W$, with $\log(1/\eta)$ losses; not written out.
4. **Open: is $s^\ast(n)$ linear or quadratic?** The exact values $2,3,4$ and the bound $s^\ast(4)\le7$ grow faster than $n+1$ but are below $n^2/4$. If $s^\ast(n)=O(n)$, stabilizer-state certificates could not even reproduce the known $\tilde\Omega(n^2)$ bound; if $s^\ast(n)=\Theta(n^2)$, a certificate proof of the quadratic bound for exact rank is not excluded. Either answer is informative; a lower bound $s^\ast(n)\ge cn^2$ would need a construction of a stabilizer state orthogonal to any $cn^2$ given ones.

## (v) Verdict

**Proved:** a lower bound on stabilizer rank certified by a vector of stabilizer rank $r$ is at most $\tfrac r2n^2(1+o(1))$, for every target state; stabilizer-state certificates cap at $\tfrac{n^2}2+O(n)$, and at $0.64n^2$ for the full-support/AND problem. This closes the coefficient-free programme of notes 14–17 as a route to super-quadratic bounds and states precisely what a super-quadratic proof must contain: a dual witness with stabilizer rank $\ge n^{\epsilon}$, or an invariant that is not a certificate.
