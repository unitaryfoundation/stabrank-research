---
id: S2383
aliases: [S2383]
kind: theorem
title: Rate-2 full-support block elimination under odd-diagonal Weyl projections
status: refereed
priority: archived
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2381, S2300, S4270, S4271]
assumes: []
concludes: []
related: [S1482, S1485]
proofs: [attacks/round31-argon/05-qup2-warning-sigma-clustering.md]
referees: [attacks/round36-referee/referee-N79.md]
superseded_by:
tags: [full-support, block-elimination, odd-diagonal, quadratic-phases, qup2, round31]
statement_sha: c6c65824eb7c712f
---

## Statement

Suppose an $n$-qubit stabilizer code $\mathcal{C}$ of dimension at most $D$ contains at least $r$ full-support quadratic phases in a $t$-term full-support decomposition of $|v\rangle = \sum_{j=1}^t c_j |\phi_j\rangle$. Suppose further that under the code-elimination projections $Q_g = \frac{I-g}{2}$ ($g = g_1(u) \in H_{\mathcal{C}}$), every remaining phase $|\phi_\ell\rangle$ lies in Regime I ($(B_\ell - B_1)u = 0$) or Regime II ($u^T(B_\ell - B_1)u = 1$) of [[S2380]], and every vector expressible as a combination of at most $t-r$ full-support quadratic phases satisfies $\Lambda_{\mathrm{fs}}(|w\rangle)^2 \le b \||w\rangle\|_2^2$. Then
$$\Lambda_{\mathrm{fs}}(|v\rangle)^2 \le (D + 2b) \||v\rangle\|_2^2.$$
Consequently, for any family of $s$ full-support quadratic phases in which block elimination proceeds through Regime I and II projections, the full-support extent and peak-to-average leverage obey the rate-$2$ bound
$$\|g\|_\infty^2 \le \Lambda_{\mathrm{fs}}(|v\rangle)^2 \le (2s)^{4r}\big(2^{\lfloor s/r \rfloor + 1} - 1\big) \|g\|_2^2.$$

## Description

Exploits Regime II of [[S2380]]: when $u^T(B_\ell - B_1)u = 1$, the Pauli projector $Q_g = \frac{I - g}{2}$ acts on $|\phi_\ell\rangle$ as $\frac{I \mp i Z^v}{2}$, which preserves full support ($\Delta t = 0$) instead of restricting to an affine hyperplane ($\Delta t = 1$). Because no factor of $2$ is lost in converting hyperplane-supported stabilizer states back to full-support quadratic phases, the recursive cost in block elimination drops from $D + 4b$ to the state-extent recurrence $D + 2b$.

## Evidence

Proved in `attacks/round31-argon/05-qup2-warning-sigma-clustering.md` Section 2.2 (Theorem 2.2).

## History

- 2026-10-22 created in round 31 by agent 05.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N79.md`): Minor. First clause proved. "Consequently" has no written induction and loose symbols (function $g$, $D$, tree-wide hypothesis); a three-line induction closes it under the tree-wide reading. |
- 2026-10-31 Per attacks/round36-referee/referee-N79.md, the Consequently clause invokes the clustering of S2300.
- 2026-10-31 Uses the regimes up to scalar and the norm $\Lambda_{\mathrm{fs}}$, both kept in S4270, S4271. attacks/round36-referee/Y11-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
