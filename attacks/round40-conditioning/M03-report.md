# M03 report: iterating the cluster savings

Line M03 of round 40. Proofs: `M03-note.md`. Cards: `cards-M03/`, S4560 to S4569, `status: proved`, unrefereed.

## Verdict

**The test family is decided, and it is not an obstruction.** The chain with sunflowers has $s\le\mathcal B\le6s-4$ and $\lambda_{\min}\ge\frac1{2(q+3)}$, with $L\gg n$ allowed, up to $s\approx2^{n/15}$ (S4567, S4568). The tool is one line: compare the Gram matrix with the exact tree kernel.

**A form that iterates exists on a wide class.** Lists Gram-close to any subset of a product of conditioned alphabets have $\log_2\mathcal B\le\frac12\log_2^2s+O(\log s)$ (S4564, S4569). Separators add in $L$ with no accumulation over depth (S4562, S4563).

**$\log_2\mathcal B(s)\le s^{1/2-\epsilon}$ in general was not proved.** The remaining enemy is identified in "What failed".

## Proved

- **S4560, comparison and truncation.** If $\|G-G^0\|\le\theta\lambda_{\min}(G^0)$ then $G\succeq(1-\theta)G^0$. So $\lambda_{\min}$ and $K$ depend, up to a factor $2$, only on pairs of rank at most about $2\log_2(sL)$. No scale gap, no clusters. Dimension and saturation of the hull do not appear above that scale.
- **S4561, averaging.** The Gram matrix is an average over any partition. So adding independent variables never lowers $\lambda_{\min}$ (Schur), and at most $s-1$ coordinates of a product family matter.
- **S4562, robust gluing.** For a separator $A$ of any size, in Hilbert space, with no variables: $L\le L_1+L_2$ and $K=K_1+K_2-K_A$ when the conditional correlation $E$ vanishes, and both up to a factor $(1-\theta)^{-1}$ with $\theta=(L_1+L_2)\|E\|$. This is the lemma asked for in `L01-report.md`, and it extends S4451(1).
- **S4563, iterated gluing.** On a gluing tree with $N$ leaves and defect at most $(4N^2L_0)^{-1}$, $L\le(2N-1)L_0$. The threshold does not depend on depth. Steps add, because $L$ is carried up and not a peak bound.
- **S4564, free lists.** For every $S\subseteq\prod_i[a_i]$ with conditioned alphabets, whatever the number of blocks: $\lambda_{\min}\ge2^{-O(a\log^2s)}$. For $(1,p_i)$, $\log_2\lambda_{\min}^{-1}\le\frac12\log_2^2s+2.09\log_2s$. So on these spans $\lambda^*(V)$ of the brief is far above $2^{-s^c}$. Mechanism: peel a coordinate, $L(S)\le L(\bar S)+\gamma L(S')$, where $S'$ has at most half of the terms, and at most $s-1$ coordinates cost anything.
- **S4565, span form.** The peak recursion survives dependent alphabets, keeping a factor $m$: $\mathcal B\le(1+(\beta-1)m)^h$. Exact on the tower at each step.
- **S4566, down-sets.** $\mathrm{tr}\,G^{-1}=\sum_{U\in\Delta}\prod_{i\in U}\gamma_i\le s^{\log_2(1+\gamma)}$. Exponent below $1.42$ at means $\frac12$.
- **S4567, S4568, the test family.** The tree kernel has explicit inverse $Q_{uu}=1+\frac13\deg u$, $Q_{uv}=-\frac23$, so $\lambda_{\min}\ge(1+\Delta)^{-1}$. General position at depth $D\approx\log_2(s\Delta)$ is enough, and random forms have it once $n\gtrsim6D+2\log_2s$.
- **S4569, locally free class.** Any $s$ products of rank-$2$ phases, any exponent set, any number of generators, with general position at depth about $\frac12\log_2^2s$: $\log_2\mathcal B\le\frac12\log_2^2s+2.24\log_2s+1$. A decomposition of $\delta_0$ with $s<2^{\sqrt{2n}-4}$ differs from every free list in some Gram entry by more than $(2s\ell(s))^{-1}$. So any polynomial decomposition of $\delta_0$ carries relations no block system sees.

## How this answers L01

L01 expected the family to need a tool seeing independence, decay and cycles. Lemma S4560 does: independence is the model $G^0$, decay is $2^{-d}$, cycles longer than $D$ fall in the tail. S4457 stays true, but it is a statement about clusters. Here no clusters are formed. The scale-gap cost in S4450 came from asking separation between clusters, not from the family.

## What failed, and where

1. **General iteration.** Additive recursion is fine, but its progress is bounded. For a Pauli fixing $a$ terms, $K(s,n)\le K(s,n-1)+K(s-a,n)$, which solves to about $\binom{n+s/a}{s/a}$. A rank-$r$ cluster has a common fixing direction only for $(q-1)r<n$, so $a\approx n/r$. At $s=n^2$ this is no better than $2^n$. So the barrier at $\sqrt s$ has a one-line form: **a direction fixes at most $n/r$ terms of a rank-$r$ cluster**. Block structure beats it because a coordinate fixes half of the terms at each stage.
2. **Iterating S4465 directly.** A sunflower survives $(1-\tau_w)$ only with a second centre $\pi\chi$, and block additivity is lost on that summand. Cost $q^2$ per sunflower, multiplicative: $\sqrt s\log s$ again.
3. **Polynomial bound on free lists.** The natural compression inequality $K_S\le K_{S_0\cup S_1}+3K_{S_0\cap S_1}$ would give $K_S\le s^2$ for every $S$. I could not prove it, and the obvious map fails (note 7.5). So the loss $s^{O(\log s)}$ may be an artifact. By S4453, density has exponent $2$.
4. **Shared linear factors.** Rank-$2$ phases with a common factor are not free. The chain $(-1)^{x_kx_{k+1}}$ has $G_{jk}=2^{-\lceil|j-k|/2\rceil}$, not a Hamming kernel. It is still conditioned, $L\le3.6$ by its Toeplitz symbol, and sunflowers glue on, so that family is polynomial too. But the method there is ad hoc. One block with a large alphabet makes $\gamma\approx a/\lambda_0$ useless in S4564.
5. **Lists.** $\lambda_{\min}$ of a list needs nonsingular alphabets: S4461(2) has $L\ge4^{(s-1)/3}$ with one relation per block. S4565 survives there but keeps $m$. A peak potential $K^\infty$ does not help, since $L\le K^\infty\le sL$.
6. **"No separator".** I found no gain from assuming a list has no separator. The tower is such a list.

## Tight configurations

| Step | Configuration |
|---|---|
| S4560(1) | $s=2$, $G^0=I$, exact for all $\theta$ |
| $L\le1+\Delta$ | edge, $\lambda_{\min}=\frac12$ |
| $N\le3s-2$ | every tree, $K$ at the all-$(-1)$ edge pattern |
| Peeling span form | tower, $K=4^m$ |
| Singular alphabet needed | S4461(2) |
| Sum $L_1+L_2$ | not tight: path on 3 vertices, $4$ against $2.457$ |

## Checks

$s=1,2$ and zero targets in every statement. Gadget S4532: comparison (note Section 1), glue of two copies $K(0)=127$, alphabets $a=7$, $\gamma<71$, tensor exponent of $\lambda_{\min}^{-1}$ equal to $1.19$. The failure of $K_V\le s^2$ on S4532 does not touch the compression inequality of item 3 above: that concerns binary alphabets $(1,p_i)$, and the gadget is a seven-letter alphabet on one block.

## Warning

All of this bounds $\mathcal B$ in the computational basis, so $\mathrm{fs}$ and not $\chi$. S4564 and S4569 are subclass theorems. They say nothing on a list with near-relations in non-product position, and the decompositions of $\delta_0$ that matter are such lists by S4569(2). None of it contradicts S4532, whose $s,n$ lie outside the range of that clause.

## Next step

The first real obstruction is no longer long chains or saturation. It is bounded near-relations placed so that no block system or separator isolates them. The test: a chain in which each block carries the relation of S4461 together with a shared factor, so that neither S4564 nor S4565 with small $m$ applies, re-based as in S4461 or by line M01. Decide $\lambda^*(V)$ there. In parallel, prove the compression inequality of note 7.5: it would make free lists polynomial, hence every locally free list polynomial, which is what the Dicke line needs.
