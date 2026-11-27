---
id: S3934
aliases: [S3934]
kind: theorem
title: Pruned slicing at k = 7 and e_cut = 2 with cutoff a_sharp+24, cubic ceiling, conditional n^(7/3) rank bound
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S3920, S3921, S3931]
assumes: []
concludes: []
related: [S3093, S0622, S0623, S3625, S3641, S3642]
proofs: [attacks/round35-repair/W2-H-note.md#sec-6]
referees: [attacks/round36-referee/referee-N83.md]
superseded_by:
tags: [shifted-cutoff, layer-slicing, k7, cubic-ceiling, successor]
lean:
statement_sha: c1143cde00f61da6
---

## Statement

Let $k=7$, $n\ge7$, $e_{\mathrm{cut}}=2$, so that $H_{\mathrm{deep}}=H_{\ge3}$ and $H_{\mathrm{top}}=H_{\ge5}$, and let $T_*=T^\flat(7,2)=a_\#+24$ of S3920. In the setting of S3920, for every admissible shift $d$, with $\mathcal O(d)$ as in S3931,
$$\binom n7\le\Big(|L|+2\binom{|H_{\ge3}|}3\Big)D_7(T_*)+h_{\mathcal O(d)}(7).$$
Consequently, if $n\ge10$ and $h_{\mathcal O(d)}(7)\le(1-\delta)\binom n7$ for some $\delta>0$, a decomposition with $M$ pieces has $M^3D_7(31)\ge\delta\binom n7$.

## Description

Successor of S3093, stating route 40 Theorem 11.4 with the threshold of S3931. For $n\ge10$, $a_\#=7$ and $T_*=31$, so the conditional bound is $M=\Omega_\delta(n^{7/3})$ with no logarithm, above $n^2$.

What was wrong with S3093. CE-A at $k=7$ refutes clause 2. Clause 1's display is false: $\max_{0\le j\le2}2^{2-j}(j+4)=16$, not $6$; the object "bit $b_2$ of $4\mathbf 1_{\Lambda_7}$ mod $\varpi^4R$" is trivial, as $\varpi^4=-4$; and S2668(2) stops at depth 2, so the degree $6$ at depth 4 has no proof. $T_*(2)$ was a hull parameter, not a closure threshold.

What changed. No carry degree: closure does not need one. The depth is $4$ on flats of dimension $>a_\#+24$. This is the pairing R15 and R16 give: $H_{\ge3}$ goes with $+24$ in the old $a_N$ count, not with $+17$. The route's $\Omega_\delta(n^{7/3}/\log n)$ used a false $D_7$ with exponent 3, and gets better here.

Status of the conclusion. The hypothesis on $\mathcal O(d)$ is open and no card proves it. This card does not prove S0622. If the hypothesis held for a rank-attaining decomposition of every large $n$, then S0622 would follow at $k=7$, and S0623 gives S0023. S3625, S3641 carry cubic budgets one level up, at $\mathrm{Ov}_5$; compare S3642.

Proof. S3931 at $k=7$ with $|\mathcal B^{\mathrm{lo}}|\le2\binom{|H_{\ge3}|}3$. Then $|L|+2\binom{|H_{\ge3}|}3\le M+2\binom M3\le M^3$ for $M\ge2$, and $T_*=31$ for $n\ge10$.

## Evidence

`attacks/round35-repair/W2-H-note.md`, section 6.

## History

- 2026-10-30 created in round 35 by agent W2-H. Successor of S3093.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N83.md`): Minor. Display is S3931 plus its bound on $h_{\mathcal E^{\mathrm{lo}}}$; $a_\#=7$ for $n\ge10$, so $T_*=31$. The pointer states $M+2\binom M3\le M^3$ for $M\ge2$ only; it also holds at $M=1$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
