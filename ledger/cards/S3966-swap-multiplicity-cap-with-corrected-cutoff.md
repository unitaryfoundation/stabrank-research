---
id: S3966
aliases: [S3966]
kind: theorem
title: Swap-multiplicity cap for active cells with the relative-phase cutoff raised by 3(m-1)
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S2620, S2621, S3964, S3965]
assumes: []
concludes: []
related: [S3143, S2622, S2763, S3967]
proofs: [attacks/round35-repair/W2-I-note.md#sec-4]
referees: [attacks/round36-referee/referee-N91.md]
superseded_by:
tags: [round35, dicke, layer-hull, downward-induction, relative-phase, swap-multiplicity]
lean:
statement_sha: a4f6ae089356e3c0
---

## Statement

In the setting of `S3965`, let $\mu_0 \ge 1$, $1 \le |T| \le \mu_0$, and define $\bar{d}$ on $\{1, \dots, \mu_0 + 1\}$ by
$$\bar{d}(\mu_0 + 1) := T_*, \qquad \bar{d}(m) := \bar{d}(m + 1) + 3(m - 1) + \lceil \log_2 M \rceil + 1.$$
Let $E_0 := E^{(0)}_{\mathrm{hull}}(B, x_0)$. If every $T' \supsetneq T$ in $H$ meeting $(E_0 \setminus \{x_0\}) \setminus U_{\le T_*}$ satisfies $\dim(E_0 \cap A_{T'}) \le \bar{d}(|T| + 1)$, then $\dim E_0 \le \bar{d}(|T|) - 1$, and hence
$$d_{\mathrm{pair}}(B) \le \bar{d}(|T|) + k - r_1(B) - 1, \qquad s_{\max}(B) \le \bar{d}(|T|) + k - r_1(B).$$

## Description

Replaces the cap in S3143(3), which is false. In closed form $\bar{d}(m) = d^{\mathrm{rel}}_{\mathrm{cut}}(m) + 3(m - 1)$, with $d^{\mathrm{rel}}_{\mathrm{cut}}$ the sealed cutoff. The sealed formula has $d^{\mathrm{rel}}_{\mathrm{cut}}(\mu_0 + 1) = T_* - 3\mu_0 < T_*$, so the route's count $|L| 2^{T_*} \le M 2^{d(|T| + 1)}$ fails at $|T| = \mu_0$. Counterexample: $k = 3$, $T_* = 1$, $\mu_0 = |T| = 4$, $n = 18$, the decomposition of `attacks/round35-repair/referee-R17.md` has $\dim E_0 = 14 > 12$, $s_{\max} = 16 > 14$. Here $\bar{d}(4) = 22$.

The recursion matches the route's step exactly: each step costs the degree $3(m - 1)$ and $\lceil \log_2 M \rceil$, plus 1. For fixed $\mu_0$ and $k$ the sealed conclusion $s_{\max} = O_{\mu_0, k}(\log nM)$ stands whenever $T_* = O(\log nM)$, a hypothesis the sealed card omits. S2622(2) has the same mismatch between recursion and closed form (R17); that card is outside this batch.

The Kraft display of S3143(3) is true (R17) and has no user, so it gets no card; the cap needs only the Reed-Muller count.

## Evidence

`attacks/round35-repair/W2-I-note.md`, section 4; route 43, section 4, proof of Theorem 4.1(3).

## History

- 2026-10-30 created in round 35 by agent W2-I as the successor of S3143(3).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N91.md`): Correct. Note section 4 is exact: support count $2^{d_0-3(m-1)}\le M2^{\bar d(m+1)}$, recursion gives $\bar d(m)-1$, S3965(1) converts to $d_{\mathrm{pair}}$, $s_{\max}$. |
