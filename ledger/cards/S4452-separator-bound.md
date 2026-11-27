---
id: S4452
aliases: [S4452]
kind: theorem
title: Separator bound - a family with small dual separator and many parts beats the square-root exponent
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S3421, S4391]
assumes: []
concludes: []
related: [S4450, S4451]
proofs: [attacks/round39-fullsupport/L01-note.md]
referees: [attacks/round39-fullsupport/referee-T01.md]
superseded_by:
tags: [full-support, quadratic-phases, separator, independence, round39]
lean:
statement_sha: ec6ebd7ec786bd83
---

## Statement

For a quadratic phase $\theta$ on $\mathbb F_2^n$ let $U(\theta)=\{y:\theta(x+y)=\theta(x)\ \forall x\}^\perp$. Let $g=\sum_{j\in J}c_j\phi_j$, fix a quadratic phase $\phi_*$, put $\theta_j=\phi_j\bar\phi_*$, and let $J\setminus\{j:\phi_j\in\mathbb C\phi_*\}=S_1\sqcup\dots\sqcup S_p$, $s_i=|S_i|$, $U_i=\sum_{j\in S_i}U(\theta_j)$. Let $N$ be a subspace of the dual of $\mathbb F_2^n$ of dimension $e$ such that the sum of the images of $U_1,\dots,U_p$ in the quotient by $N$ is direct. Then
$$\|g\|_\infty^2\le2^e\Big(1+\sum_{i\le p}\big(\mathcal B_{\mathrm{DP}}(s_i+1)-1\big)\Big)\mathbb E|g|^2.$$
If moreover $s_i+1\le t$ for all $i$, then $\log_2(\|g\|_\infty^2/\mathbb E|g|^2)\le e+\log_2(p+1)+4\sqrt{t\log_2(2t)}$.

## Description

On a coset of $N^\perp$ the $p$ parts are independent random variables, so their mean-zero parts are orthogonal and leverage adds, as in S4451. Each part is bounded by the universal bound of S3421 and S4391. The cost $e$ is the dimension of a separator in the dual.

So a family of $s$ terms with $e\le s^{1/2-\varepsilon}$ and $p\ge s^{2\varepsilon}$ equal parts has exponent $O(s^{1/2-\varepsilon}\sqrt{\log s})$: a real subclass beating $\sqrt s$, and for $\delta_0$ a structural restriction on any decomposition, since there the left side is $n$.

It is one-shot. It does not recurse, because a restriction to a coset is not controlled by $\mathcal B$ of the family, and restriction can raise cut rank. It is weak on the tower, where every balanced cut has $e$ of order $n$; there S4450 is tight instead.

## Evidence

`attacks/round39-fullsupport/L01-note.md`, Section 3, Theorem 3.1, Corollary 3.2, Remark 3.3.

## History

- 2026-10-31 created in round 39 by agent L01.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T01.md`): Correct. Lifts are independent bits on each coset, mean-zero parts are orthogonal, leverage adds, S3421(2) bounds each part. Second display follows from S4391. Card's partition, which drops all terms proportional to $\phi_*$, wor
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
