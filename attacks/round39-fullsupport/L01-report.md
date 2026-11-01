# L01 report: anti-concentration and regularity

Full proofs: `L01-note.md`. Cards: `cards-L01/`, S4450 to S4459, all `proved`, unrefereed.

## Verdict

I did not prove density $2^{-s^{1/2-\epsilon}}$, nor $Q(n)\ge n^{2+\epsilon}$. A scale-gap argument alone does not beat $\sqrt s$, and I have an explicit configuration for that (S4457). I did find a mechanism beyond the uncertainty cap for one class of families, exact independence (S4451), and a subclass that beats $\sqrt s$ (S4452).

## Proved

- **S4450, coset Gram bound.** The rigorous scale gap: subspace $W$ of codimension $e$, clusters with centre forms, cost $e+\log_2\sum\Sigma_i$. The isotropic case gives $\mathcal B\le s2^e$, exactly $s^2$ on the tower, where the sum bound with a base in the family gives $5^m$. It is exact at $s=1,2$.
- **S4451, gluing.** $\mathcal B$ is the maximum of the leverage. Across a glue $\Phi_1\cup\alpha\Phi_2$ on independent blocks, $\mathcal B=\mathcal B_1+\mathcal B_2-1$. Across a tensor, $\mathcal B=\mathcal B_1\mathcal B_2$. So every tree family with rank-$2$ edges has $\mathcal B=3s-2$ exactly, with hull and radius up to $2(s-1)$.
- **S4452, separator bound.** A dual separator of dimension $e$ with $p$ parts gives $\log_2\mathcal B\le e+\log_2(p+1)+4\sqrt{t\log_2(2t)}$, $t\approx s/p$. With $e\le s^{1/2-\epsilon}$ and $p\ge s^{2\epsilon}$ this beats $\sqrt s$. It is a subclass theorem, one shot only.
- **S4453, tensor stability.** $s$ terms of a product of independent families have density at least $s^{-\kappa}$. So any sum of $s$ tower phases has density at least $s^{-2}$, for any $m$. Tight on $\delta_0$.
- **S4454, moved terms.** With $P$ a Pauli with $X$-part $y$, $h=g-Pg$ has at most $2\tau$ full-support phases, $\tau$ the moved terms, so density is controlled by $\tau$ alone, without flats. A private direction gives density at least $\frac14$. For $\delta_0$, every $y$ and base move $\tau$ terms with $\tau\log_2(4\tau)\ge(n-1)^2/32$.
- **S4455, barrier.** Stabilizer certificates, hence pure Pauli elimination, cannot prove anything beyond $t\approx\frac23n^2$: some family of that size has no certificate. The bad families need not span $\delta_0$.
- **S4456, threshold.** A dependent family of $s=2^m+1$ phases with all pairs orthogonal or of rank $\log_2(s-1)$. So the pairwise threshold is tight up to a factor $2$ in rank. The density conclusion survives there.
- **S4457, tight configuration.** The chain of sunflowers $\mathcal C(L,q)$: every use of S4450 has at most $2$ clusters and costs at least $(L-3)/2$, i.e. $\frac12\sqrt s-2$ bits at $L=q$, while the truth is $\mathcal B=3s-2$.
- **S4458, S4459.** Density at least $2^{-D}$ for real degree $D$, and density at least $\frac1{12}$ for Sidon-type high-rank families. Neither has a term in $s$.

## Failed, and where

1. **Rank filtration with gaps.** Killing $V_\rho$ costs up to $\rho d_\rho$, and the gap needed above is twice that. If $d_{\rho_0}\ge\sqrt s/\rho_0$ the first kill already costs $\sqrt s$. S4457 is the exact form: near-orthogonality between touching clusters fails by an additive constant at every scale.
2. **The block step of S4394.** Improving the terminal case changes nothing. The bottleneck is $D$, a test state inside a code of $m\approx\sqrt t$ logical qubits, and bounding that is the original problem at the balanced point.
3. **Littlewood-Offord.** It needs a direction fixing almost all terms. The tower has $\tau\ge s/2$ for every direction and base.
4. **$\lambda_{\min}$.** It vanishes at four terms, and only gives $\mathcal B\le s/\lambda_{\min}$. I used leverage instead.
5. **Recursive gluing.** S4452 does not iterate: a restricted family is not controlled by the family, and restriction can raise cut rank.

## Tight configurations

| Step | Configuration |
|---|---|
| Isotropic bound | tower, $\mathcal B=s^2$ |
| Density exponent $2$ | tower, $\delta_0$ |
| Pair threshold | S4456 |
| Scale-gap cost | $\mathcal C(L,q)$ |
| Two-point recursion stalls | tower, $\tau\ge s/2$ |

## Warning

All of this is in the computational basis, so by Fact 7 it bounds $\mathrm{fs}$ and not $\chi$. S4455 is about one proof form only. The remark in Section 6 on degree-$d$ certificates is a heuristic.

## Single most promising next step

Prove a robust gluing lemma: replace exact block independence in S4451 by approximate independence, on a chain that wraps around a bounded dimension. Test case: $\{\pi_1\cdots\pi_i\}_{i\le L}$ with sunflowers attached, $\pi_i$ rank-$2$ in general position, $L\gg n$, $s\approx n^2$. There the hull saturates, so neither S4451 nor S4452 applies, and S4457's obstruction applies to S4450. A polynomial bound for $\mathcal B$ on this family would need a tool that sees all three: independence, decay, and cycles. Its failure would give the first family with a real obstruction at $\sqrt s$.
