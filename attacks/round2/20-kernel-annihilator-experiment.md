# Experiment: low-rank annihilators of random stabilizer families and the $2$-adic structure of their overlap with $|T\rangle^{\otimes n}$

Written 7 Sept 2026, for Problem 12.3 of the paper draft (certifiable annihilators). Script `scripts/experiment_kernel_annihilators.py` (exact arithmetic in $\mathbb Z[\zeta_8]$, $\pi=1-\zeta_8$, $v_\pi(2)=4$). Labels: **Numerical**.

## Setup
Random families $S$ of $s$ stabilizer states on $n=4$ ($20$ families per $s$) and $n=5$ ($6$ per $s$, all $2\,423\,520$ states enumerated). Witnesses: rank $1$ (stabilizer states $\perp S$), rank $2$ (pairs with proportional overlap vectors, $W=\bar\lambda_2w_1-\bar\lambda_1w_2$), rank $3$ (sampled pairs, third state with overlap vector in their span; dependencies with $W=0$, i.e. linearly dependent stabilizer triples, excluded). For each $W$: exact $\langle W,T^{\otimes n}\rangle$, its $v_\pi$, the no-cancellation prediction $\min_i v_\pi(d_i\langle w_i,T\rangle)$, and whether $v_\pi\langle W,T\rangle$ is a function of the modulus/valuation pattern of the inputs.

## Results
| $n$ | $s$ | families with rank-1 witness | with rank-2 witness | rank-2 pairs | $\perp T$ among them | no-cancellation holds |
|---|---|---|---|---|---|---|
| 4 | 6 | 20/20 | 20/20 | 40020 | 0.7% | 85% |
| 4 | 8 | 19/20 | 20/20 | 39879 | 1.6% | 74% |
| 4 | 10 | 6/20 | 20/20 | 10072 | 1.8% | 79% |
| 4 | 12 | 1/20 | 17/20 | 989 | 0.8% | 64% |
| 5 | 10 | 6/6 | 6/6 | 12006 | 0.4% | 86% |
| 5 | 14 | 3/6 | 6/6 | 9539 | 0.5% | 64% |
| 5 | 18 | 0/6 | 4/6 | 15 | 0% | 40% |

Pattern determinism (valuation a function of the input moduli/valuations), among patterns seen $\ge5$ times: rank 2: 92%, 90%, 89%, 85% ($n=4$), 90%, 88% ($n=5$); rank 3: 33%, 25%, 0/4 ($n=4$), 2/6 ($n=5$).

## Reading
1. Rank-2 witnesses outlive rank-1 witnesses by a wide margin (at $n=5$, $s=18$: no stabilizer annihilator in any family, rank-2 witnesses in 4/6), consistent with the covering-number picture ($\log\mathrm{cov}_2\approx2\log N_n$).
2. Nearly every annihilator found is a genuine witness ($\langle W,T\rangle\ne0$ in $\ge98\%$): for random families, the hard part is finding an annihilator, not its overlap with the target.
3. Certification by structure fails in the strong sense: the no-cancellation rule fails in 15–60% of cases (leading $\pi$-adic digits cancel), increasingly with $s$ and with rank; the crude pattern determines the valuation for ~90% of rank-2 patterns but for a minority of rank-3 patterns. So the $2$-adic route would need finer invariants than moduli and termwise valuations, and its reliability decreases exactly in the direction (higher rank, larger $s$) a super-quadratic proof needs.
4. Not tested: adversarial (structured) families; $r\ge4$; whether the cancellation cases are governed by a computable second-order invariant.

**Verdict:** no structural certificate of $\langle W,T\rangle\ne0$ is visible in the data; Problem 12.3 remains a direction, and the experiment suggests the $2$-adic idea is not enough on its own.

## Follow-up (7 Sept, later): depth and structure of rank-2 witnesses
Scripts `scripts/experiment_rank2_depth.py`, `scripts/experiment_rank2_structure.py`.

- **Cancellation is automatic when valuations agree** (residue field $\mathbb F_2$), so the question is the excess $v_\pi\langle W,T\rangle-\min$. Its distribution is geometric with ratio $\approx1/2$ (excess $1,2,3,4,5$: $44/28/14/7/3\%$ at $n=4$, $56/28/8/5/1\%$ at $n=5$), exact zeros $0.4$–$3\%$.
- **Coarse structure does not determine the excess**: with the exact codes of $\lambda_1,\lambda_2$, support dimensions, $|\langle w_1|w_2\rangle|^2$ and termwise valuations as key, the excess is determined in $2\%$ ($s=8$) and $45\%$ ($s=10$) of frequently seen patterns at $n=4$; adding one $2$-adic digit of $t_{w_i}$ gives $\approx90\%$, tautologically. So certification requires the digits of the single-state overlaps $t_w=\langle w,T^{\otimes n}\rangle$, i.e. of cubic $\mu_8$-exponential sums on affine subspaces.
- **Single-state overlaps**: $v_\pi(2^nt_w)\ge2n-d$ ($d=\dim\operatorname{supp}w$), with equality for all full-support states ($n=4$: 16384/16384; $n=5$: 26148/26148 sampled) and for about half of the states with $d<n$; the rest have excess up to $\approx d$ or vanish.
- **Mechanism of rank-2 pairs**: $\approx70\%$ share their affine support exactly (random pairs: a few \%), of which only $\approx10\%$ are Pauli images; same support with different quadratic phases dominates.
- **Persistence at $n=5$**: rank-2 witnesses in $3/3,2/3,0/3,0/3,0/3$ families at $s=14,18,22,26,30$ (rank-1: $2/3,0,0,0,0$): threshold $\approx1.5\times$ the rank-1 threshold, well below the $\tfrac r2n^2$ ceiling.

**Verdict:** the $2$-adic certification idea reduces to exact valuations of cubic exponential sums, whose deviations from the generic value $2n-d$ behave like random units; no structural certificate. Recorded as negative evidence for Problem 12.3.
