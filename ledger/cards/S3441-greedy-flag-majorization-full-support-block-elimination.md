---
id: S3441
title: Chained greedy flag majorization and multi-step full-support block elimination
kind: theorem
status: refuted
referees: []
priority: high
tags: [quadratic-uncertainty-principle, full-support-stabilizer-rank, flag-majorization, block-elimination, clifford-l1]
uses: [S2360, S2380, S2382, S2384, S3440]
proofs: [attacks/round32-krypton/10-writeup-diagonal-clifford-and-intrinsic-qup.md, writeup/diagonal_clifford_intrinsic_qup.tex]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S2360
statement_sha: ede5f26c9584fecb
related: [S0001]
---

## Statement

Let $|v\rangle = \sum_{\ell=1}^k c_\ell |\phi_\ell\rangle \in (\mathbb{C}^2)^{\otimes n}$ be a superposition of $k$ full-support stabilizer states (`S0001`), where each $|\phi_\ell\rangle$ has computational-basis coordinates $\langle x|\phi_\ell\rangle = 2^{-n/2}i^{q_\ell(x)}$ for a binary quadratic form $q_\ell$ with polarization $B_\ell$ (`S2380`). Let $g_1,\dots,g_m \in H_{\phi_1}$ be $m$ independent commuting Pauli stabilizer generators of $|\phi_1\rangle$, and let $P_0 = P_{g_1}^+\cdots P_{g_m}^+$ and $\Pi_j = P_{g_j}^- P_{g_{j-1}}^+\cdots P_{g_1}^+$ ($1 \le j \le m$) be the telescoping flag projectors of `S2360` determined by a greedy permutation of $(g_1,\dots,g_m)$ ordering the flag weights $q_j = \|\Pi_j|v\rangle\|_2^2 / \|(I-P_0)|v\rangle\|_2^2$ in non-increasing order $q_1 \ge \cdots \ge q_m$. Let $D \ge 1$ and $b \ge 0$ be upper bounds such that $\Lambda_{\mathrm{fs}}(P_0|v\rangle)^2 \le D\|P_0|v\rangle\|_2^2$ and every branch projection $\Pi_j|v\rangle$ loses at least one full-support term with remaining terms having support codimension at most $t_*$ (`S3440`) and post-healing full-support extent $\Lambda_{\mathrm{fs}}(\Pi_j'|v'\rangle)^2 \le 2^{t_*} b\|\Pi_j|v\rangle\|_2^2$ (`S2382`). Then:
1. (**Flag-majorized orthogonal recurrence**) With $C_m = \sum_{j=1}^m 2^{-j/2}/\sqrt{j} < \sqrt{3+2\sqrt{2}} = \sqrt{2}+1$,
$$
\Lambda_{\mathrm{fs}}(|v\rangle)^2 \;\le\; \bigl(D + 2^{t_*} C_m^2 b\bigr)\||v\rangle\|_2^2 \;<\; \bigl(D + 2^{t_*}(3+2\sqrt{2})b\bigr)\||v\rangle\|_2^2.
$$
2. (**Regime II flag-majorized QUP exponent**) In the support-preserving case $t_* = 0$ (where no branch incurs a Regime III diagonal support defect), applying the cluster-local warning recurrence of `S2384` with $m=1$ inside clusters and $m=2$ on the $k-1$ inter-cluster steps gives $B(r,k) \le C_2^{2(k-1)} 2s \frac{(1+C_1^2)^{r-1}-1}{C_1^2} = \frac{4}{3} s (\frac{3}{2})^{r-1}(3+2\sqrt{2})^{k-1}$. Optimizing $r$ yields for all $s \ge 1$:
$$
\|g\|_\infty^2 \;\le\; \Lambda_{\mathrm{fs}}(|v_g\rangle)^2 \;\le\; 2^{C_{\mathrm{QUP}}^{\mathrm{flag+II}}\sqrt{s\log_2(2s)}}\,\|g\|_2^2, \qquad
C_{\mathrm{QUP}}^{\mathrm{flag+II}} = 4\sqrt{2\log_2(\sqrt{2}+1)} \approx 6.378848.
$$

## Proof

Write $p = \|P_0|v\rangle\|_2^2/\||v\rangle\|_2^2 \in [0,1]$, so $\|(I-P_0)|v\rangle\|_2^2 = (1-p)\||v\rangle\|_2^2$ and $\|\Pi_j|v\rangle\|_2^2 = (1-p)q_j\||v\rangle\|_2^2$. Since $P_0|\phi_1\rangle = |\phi_1\rangle$, we have $\Pi_j|\phi_1\rangle = 0$ for all $1 \le j \le m$. By `S3440`, each surviving term $\Pi_j|\phi_\ell\rangle$ has computational support codimension $t_{j,\ell} \le t_*$, and after applying at most $j$ commuting controlled-$Z$ phase-healing gates on the branch support and tensoring with $|+\rangle^{\otimes j}$ (`S2382`), the healed branch $\Pi_j'|v'\rangle$ satisfies $\Lambda_{\mathrm{fs}}(\Pi_j|v\rangle) \le 2^{-j/2}\Lambda_{\mathrm{fs}}(\Pi_j'|v'\rangle) \le 2^{(t_*-j)/2}\sqrt{b(1-p)q_j}\||v\rangle\|_2$. Summing over the decomposition $|v\rangle = P_0|v\rangle + \sum_{j=1}^m \Pi_j|v\rangle$ via the triangle inequality for $\Lambda_{\mathrm{fs}}$ and applying the greedy flag majorization inequality $\sum_{j=1}^m 2^{-j/2}\sqrt{q_j} \le C_m < \sqrt{2}+1$ of `S2360` yields
$$
\Lambda_{\mathrm{fs}}(|v\rangle) \le \bigl(\sqrt{Dp} + 2^{t_*/2}C_m\sqrt{b(1-p)}\bigr)\||v\rangle\|_2 \le \sqrt{D + 2^{t_*}C_m^2 b}\,\||v\rangle\|_2
$$
by Cauchy--Schwarz on $(\sqrt{D}, 2^{t_*/2}C_m\sqrt{b}) \cdot (\sqrt{p}, \sqrt{1-p})$, establishing (1). Part (2) follows by substituting the $m=1$ intra-cluster factor $C_1^2 = 1/2$ and the $m=2$ inter-cluster factor $1 + C_2^2 < 3+2\sqrt{2} = (\sqrt{2}+1)^2$ into the cluster tree recurrence of `S2384` with $D(r) = (2s)^{4r-6}$ and choosing $r = \max\bigl(2, \lceil \sqrt{\log_2(\sqrt{2}+1) s / (2\log_2(2s))}\rceil\bigr)$.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 09 and 10, Agents 09 and 10): Statement's $C_m$ is not S2360's; false at $m=1$; part 2 incoherent; manuscript's version is conditional

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-10-12-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-10-12-report.md: right $C_m$ is S2360(3); recurrence dominated by S2360(2), exponent by S3442; no successor.
