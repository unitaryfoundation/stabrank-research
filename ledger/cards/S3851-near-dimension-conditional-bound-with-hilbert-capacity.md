---
id: S3851
aliases: [S3851]
kind: theorem
title: Near-dimension conditional bound |L| >= delta C(n,k)/D_k(T_*) off the residual low locus
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S3840, S3846, S4170]
assumes: []
concludes: []
related: [S2956, S2954, S0351, S0622, S0023, S0045, S2346]
proofs: [attacks/round35-repair/W2-D-note.md#sec-5]
referees: [attacks/round37-referee/referee-R01.md]
superseded_by:
tags: [dicke-k3, dicke-k5, near-dimension, conditional-bound, successor]
lean:
statement_sha: 29693402dba023c5
---

## Statement

In the setting of `S3846`, let $X:=\bigcup_{m=3}^{\mu_0}\bigcup_{(T,a)\in\mathcal L_m}\Omega_{T,a}^\circ\ \cup\ \big(\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})\setminus U_{\le T_*}\big)\subseteq\mathbb F_2^n$. If $h_X(k)\le(1-\delta)\binom nk$ for some $\delta>0$, then
$$M\ge|L|\ge\frac{\delta\binom nk}{D_k(T_*)},$$
with $D_k$ as in `S0041`. For fixed $k$, $\mu_0$, $\bar e$ and $e_{\mathrm{sh}}=0$ the right side is $\Omega_{k,\mu_0,\bar e,\delta}\big(n^k/(\log n)^k\big)$.

## Description

Successor of the conditional part of S2956 ($k=3$, $\mu_0=3$, $\bar e=2$, $T_*=a_N+7$) and of the second bullet of S2954(2) ($k=5$, $\mu_0=4$, $\bar e=4$, $T_*=a_N+17$). The display of S2956 is S3846 at $k=3$, $\mu_0=4$, $\bar e=4$, $T_*=a_N+10$, with $D_3(T)=1+T+\binom T2+\binom T3$.

What was wrong. S2956 uses $D_3(T)=3T-5$, which is no capacity: a $T$-subcube holds $\binom T3$ points of $\Lambda_3$. So the display of S2956 and its rate $n^3/\log n$ are not proved; truth unknown. The correct rate from this proof at $k=3$ is $n^3/(\log n)^3$, at $k=5$ it is $n^5/(\log n)^5$. And "settling S0351" fails on either reading: S0351 asks $\Omega(n^3)$, and $n^3/(\log n)^3$ is not $\Omega(n^3)$. Under the hypothesis at all large $n$ with fixed $\delta$ for rank-attaining decompositions, S0622 at $k=3$ and S0023 would follow, not S0351. The same remark applies to the rate of S2346 at $k\ge3$, which rests on the same formula.

## Evidence

`attacks/round35-repair/W2-D-note.md#sec-5`.

## History

- 2026-10-30 created in round 35 by agent W2-D as successor of S2956 and of S2954(2), second bullet.
- 2026-10-30 $k\ge2$: the union form reruns S4170(3) with $E=U_{\le T_*}\cup X$; attacks/round36-referee/Y1-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R01.md`): Minor. Off $U\cup X$ the pointwise formula gives $G=\mathbf 1_{\Lambda_k}$, so $\binom nk\le|L|D_k(T_*)+h_X(k)$. The formula needs S2940(3), which `uses` omits. Rate follows from $T_*=O(\log n)$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
