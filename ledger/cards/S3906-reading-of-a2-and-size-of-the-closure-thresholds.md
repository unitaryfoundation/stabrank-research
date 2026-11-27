---
id: S3906
aliases: [S3906]
kind: lemma
title: Reading of a_2 as a_N and logarithmic size of the closure thresholds
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S4170]
assumes: []
concludes: []
related: [S3100, S2345, S2346, S2669, S3621]
proofs: [attacks/round31-argon/41-fixed-k7-superquadratic-dicke-reduction.md]
referees: [attacks/round36-referee/referee-N32.md]
superseded_by:
tags: [2-adic-closure, threshold-audit, successor]
lean:
statement_sha: b1356cf726df10b1
---

## Statement

Let $k\ge2$, $e\ge0$, $n\ge k$, $a_N:=\lceil\log_2\binom nk\rceil$ and $T(e):=a_N-1+\lceil\frac k2(e+3)\rceil$. In S2865, S2705 and S2669 the symbol $a_2$ denotes $a_N$, so that their threshold $a_2-1+\lceil5k/2\rceil$ is $T(2)$. Moreover $T(e)\le k\lceil\log_2n\rceil-1+\lceil\frac k2(e+3)\rceil$ and $D_k(T(e))\le(1+T(e))^k=O_{k,e}((\log n)^k)$.

## Description

Successor of S3100, stating route 41 Lemma 2.1(1) and the size bounds of Lemma 2.1(3).

What was wrong with S3100. Its last sentence says the cutoff $a_2\le C_k$ in S2805(2),(3) is "vacuous and may be omitted completely". S2805(2) has no such hypothesis. In S2805(3) the cutoff gives the constant factor $D_k(C_k-1+\lceil5k/2\rceil)$ and $M=\Omega(n^{k/3})$, $\Omega(n^{k/2})$. With $a_2=a_N\to\infty$ the hypothesis is unsatisfiable, not vacuous, and dropping it costs a polylog (R15). Note that sealed S2802, S2805 use another $a_2$, namely $e_{\max}$, in the $\delta_{0^n}$ setting (R16); what routes 41, 42 use is route 26 with $a_N$.

What changed. The sentence is dropped. Clause 2 of S3100 is not repeated: it is S2343(2), S2640(3) at $e_{\mathrm{sh}}=0$, S2669(1).

The threshold is no longer needed at this size. S3621 replaces $a_N$ by $\min(k,a_N)$, so a closure at depth $e$ works at the constant $k-1+\lceil\frac k2(e+3)\rceil$, and $D_k$ of it is $O_{k,e}(1)$. S3907, S3908 use that.

## Evidence

Route 41 Section 2; `attacks/round24-k5/04-slack.md` Theorem 4.2 (threshold $\lceil\log_2N\rceil-1+\frac k2(e+3)$); `attacks/round35-repair/referee-R15.md`.

## History

- 2026-10-30 created in round 35 by agent W2-G. Successor of S3100.
- 2026-10-30 attacks/round35-repair/W3-D-report.md: S2865, S2705, S2669 all have threshold $a_2-1+\lceil5k/2\rceil$ and stay live; the sentence stays true at $k=3$ for S2705.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N32.md`): Minor. Arithmetic and size bounds correct. Route 41 names only S2345, S2346; $a_2=a_N$ for S2865, S2705, S2669 checked through routes 19, 21, 29. |
- 2026-10-30 $k\ge2$: $T(e)$ is the threshold of S4170(4); attacks/round36-referee/Y1-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
