---
id: S3850
aliases: [S3850]
kind: theorem
title: Fixed k=5 conditional bound M >> n^(5/2)/(log n)^(5/2) off low triples, jump fibres and Ov5
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S3840, S3846]
assumes: []
concludes: []
related: [S2954, S0045, S0622, S0023, S3277, S3005]
proofs: [attacks/round35-repair/W2-D-note.md#sec-5]
referees: [attacks/round37-referee/referee-R01.md]
superseded_by:
tags: [dicke-k5, layer-slicing, conditional-bound, successor]
lean:
statement_sha: 87637597c344d1fb
---

## Statement

Take `S3846` with $k=5$, $e_{\mathrm{sh}}=0$, $\mu_0=4$, $\bar e=4$, so $T_*=a_N+17$, and thresholds $d_2^*\ge d_3^*\ge T_*$. Let $X:=\bigcup\mathcal P_3\cup\bigcup\mathcal J_3\cup\bigcup\mathcal J_4\cup\big(\mathrm{Ov}_5(H_{\mathrm{deep}})\setminus U_{\le T_*}\big)\subseteq\mathbb F_2^n$. If $h_X(5)\le(1-\delta)\binom n5$ for some $\delta>0$, then
$$\Big(M+\binom M2\Big)D_5(d_2^*)\ge\delta\binom n5,$$
with $D_5(d)=\sum_{j\le5}\binom dj$. In particular, if $d_2^*\le C\log_2n$, then $M=\Omega_{\delta,C}\big(n^{5/2}/(\log n)^{5/2}\big)$.

## Description

Successor of the first bullet of clause 2 of S2954. The root is Wrong in two ways. Its closed form of $D_5$ is false ($D_5(6)=36$, not $31$; R09), and that $D_5$ is itself no capacity (`attacks/round35-repair/W2-D-note.md#sec-0`). With the true $D_5(d)=\Theta(d^5)$ the rate is $n^{5/2}/(\log n)^{5/2}$, not $n^{5/2}/\log n$. This matches S3277, which already writes $\binom M2\binom{d_2^*}5$. Second, "unpaired" is replaced by "not zero-residual" (S3846). The superquadratic conclusion survives under the hypothesis.

The word "settling" is dropped. The hypothesis is on one decomposition at one $n$. If it held for a rank-attaining decomposition at all large $n$ with fixed $\delta$, $C$, then S0045 and S0622 would follow, and S0023 by S0623. Nothing here shows it holds. The inequality of S2954(1) is S3846 at these parameters, and the second bullet of S2954(2) is S3851.

## Evidence

`attacks/round35-repair/W2-D-note.md#sec-5`.

## History

- 2026-10-30 created in round 35 by agent W2-D as successor of clause 2 of S2954.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R01.md`): Minor. Inequality is the union form of note section 3 with $T_*=a_N+17$; it is not a corollary of sealed S3846 and needs S4170(3), which `uses` omits. Repair is the `uses` line. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
