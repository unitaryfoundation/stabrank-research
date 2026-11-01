# Round 39: full-support rank of Dicke states beyond quadratic

Date 2026-10-31, branch `oganesson`. Brief: `00-brief.md`, whose Facts 5 and 6 turned out to be wrong, as its last section records. Eight lines, each with a report and a note: `L01-report.md` to `L08-report.md`. Sixteen referee batches: `referee-T01.md` to `referee-T16.md`. Working lists and card drafts were removed at close.

## Result

**A cubic bound for $\mathrm{fs}(D^n_3)$ was not proved, and neither was any $n^{2+\epsilon}$ bound at any $k$.** The best general lower bound is still $\Omega(n^2/\log n)$, which does not depend on $k$.

75 new cards are refereed: 63 Correct, 10 Minor and 2 repaired before sealing, S4451 and S4457. Two proposed cards were left out: S4459, whose hypothesis is vacuous, and S4521, which S4481 beats at even $n$. Question card S4531 is open. Question card S4530 was refuted the same day, see the correction below.

| | before | after |
|---|---|---|
| cards | 1769 | 1846 |
| tainted | 0 | 0 |
| effective refereed | 1117 | 1184 |

## Correction made after the round

The round missed S0039. Its $E(h)$ is the $Q(n)$ of this round, and the evidence file for $E(6)\le7$ had been pruned, so the agents never saw it. S4532 now states and rechecks it: seven real phases span $\delta_0$ on six bits. So the tower is not optimal. $E(6t)\le7^t$ gives exponent $0.468$ per bit, and no bound of the form $K_V\le s^2$ holds. Line L08's statement that nothing beats $2^{\lceil n/2\rceil}$ is wrong, and S4530 is refuted. S0069 is closed: S3444 already makes $E$ superlinear.

## Why the question is harder than it looks

- **The quadratic bound has nothing to do with $k=2$.** It comes from $\mathrm{fs}(|0^n\rangle)$. Pinning gives $Q(n-k)\le\mathrm{fs}(D^n_k)$.
- **Layers are cheap.** Every symmetric function lies in one real span of size at most $2^{(n+1)/2}$ for odd $n$ and $3\cdot2^{n/2-1}$ for even $n$ (S4481, independently S4520). This beats the trivial bound near $k=n/2$. For fixed $k$ the trivial bound $\binom nkE(n)$ with S4532 is smaller, about $2^{0.468n}$ up to polynomial factors, so S4481 does not rule out a polynomial gain over $Q$ at fixed $k$.
- **A direct-sum gain is as hard as the goal.** If $\mathrm{fs}(D^n_k)\ge gQ(n)$ then $\chi(D^n_k)\ge g$, and $\delta_0$ has a decomposition with $O(2^{n/2}/g)$ terms (S4484).
- **Peak count is not the mechanism.** A random half of the middle layer costs about $2^n$ up to polynomial factors, while the full layer costs about $2^{n/2}$ (S4486, S4481).
- **$\mathrm{fs}(D^n_k)$ does not bound $\chi(D^n_k)$.** The quantity tied to $\chi$ is the minimum over $B$ of fs of $F_{B,k}$.

## Barriers proved

- **Annihilator and certificate tests stop at order $n^2$.** S4455, S4476, S4517.
- **Cayley flattenings cannot beat $n^2$.** S4511, S4512, S4514. Rank subadditivity proves at most $\mathrm{fs}\ge2$. The effective-depth clause of S4513 is void by `referee-T13.md`.
- **$\lambda_{\min}$ is the wrong quantity.** S4461 has $\lambda_{\min}\le2^{-(s-1)}$ on a Sidon spectrum with peak exactly $s$. S4462 is the matching lower bound.
- **The log law fails for a basis.** S4471 has a gap in the 2-adic chain, and S4472 has basis exponent above $2\lceil\log_2M\rceil$. S2107 does not imply exponential $Q$; S4473 gives the correct hypothesis.
- **Peak arguments on the Walsh side stop far below $n^{2+\epsilon}$ for $k\le5$.** S4504, S4506.

## New positive results

- **Upper bounds.** S4480, S4481, S4482, S4483, S4520, and the norm-form decomposition S4492 of $\delta_0$, which has all pairwise rank distances $n$.
- **Exact and small values.** $Q=2,2,4,4$ for $n\le4$ (S4485, S4522). $Q(5)\ge5$ and the real rank at $n=5$ is at least 6 (S4523, S4524). Complex $\mathrm{fs}(|0^n\rangle)\ge\lceil n/2\rceil+1$ (S4518).
- **Exponential bounds for subclasses.** Classes near an $m$-dimensional space (S4491), small group rank (S4475), the group generated (S4497), orbit-closed decompositions, about $2^{0.81n}$ (S4496), product phases (S4498).
- **Anatomy.** S4499 says what any decomposition of a layer with $s<n^3$ must look like. S4494 is a two-parameter QUP in classes.
- **Exact peak calculus.** S4451, S4453, S4460, S4464, with exact values on trees, products and down-sets. S4452 beats $\sqrt s$ on families with a small separator.
- **A cubic bound in a subclass, for the true rank.** S4509: a Walsh decomposition with pairwise rank distance at least $2\log_2(2s)$ has $s>\frac1{2F(D^n_k)}$. At $k=3$, $n\ge10$ this is $s>\frac4{225}\binom n3$ for every $B$.
- **Transfer.** S4500 to S4503: the minimum over $B$ in S4260 can run over a universal family, or be replaced by a generic $B$, or by one fixed $B_0$ at a loss of about $n^3/6$. S4507, S4508 are exact at $k=1$ and small $k=2$.

## What failed

- Scale-gap regularity: separation falls short of the sum of cluster costs at every scale. S4457 is the tight configuration.
- Littlewood-Offord: on the tower every direction moves at least half the terms.
- Additive recursions: false at $(4,0)$, and with $k-1$ false at $(2,1)$, $(4,1)$.
- BSG and PFR: they lose a factor $r+1$ in $n$ when collapsing onto an isotropic subspace.
- Growth of the 2-adic chain at each step: false by S4471.

## Next steps

- **The exponent.** Prove any $K_V\le2^{s^{1/2-\epsilon}}$. That gives $Q(n)\ge n^{2+\epsilon'}$, hence $\mathrm{fs}(D^n_k)\ge n^{2+\epsilon'}$ for every fixed $k$. This is S0067 at $\epsilon<\frac12$. The analogous bound on extent gives S0023 directly.
- **Robust gluing.** The test family is a chain wrapping around bounded dimension with sunflowers attached, in `L01-report.md`.
- **The true rank.** A random bilinear form $u^TAv$ in $\pm1$ variables: is it a sum of $O(m)$ quadratic phases? A bound $m^{1+\epsilon}$ gives S1125. Note Proposition 10.1 of `L06-note.md` handles low cross rank, and S3421 handles maximally entangled terms. Nothing is known in between. S4509 suggests pushing the rank-separated case down to smaller separation.
- **Small computations.** The real rank of $\delta_0$ on 5 bits, and $r(6)$ of `L07-report.md`. These are small enough for a box.
- **S4531.** Decide $\mathrm{cov}(n)\ge cn^2$.

## Notes

Note files keep some stale readings of Facts 5 and 6, such as `L04-note.md` Section 2 and `L07-note.md` line 109. Cards outrank them. $Q(n)$ here is $\mathrm{fs}(|0^n\rangle)$ with $\mathbb Z_4$ phases, while S2303 uses $Q(n)$ for the real rank.
