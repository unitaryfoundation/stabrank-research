---
id: S3631
aliases: [S3631]
kind: theorem
title: Layer depth inequality with threshold k-1+ceil((k/2)(e+3)) - no log n in S0620
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0100, S0620, S3621]
assumes: []
concludes: []
related: [S0052, S3261]
proofs: [attacks/round35-repair/succ-01-note.md#sec-2]
referees: [attacks/round37-referee/referee-R16.md]
superseded_by:
tags: [round35, 2-adic, closure, depth, general-k]
lean:
statement_sha: 6bec3fcfd3474d6f
---

## Statement

In the setting of S0620, with $e=e^{\min}(V,\mathbf 1_{\Lambda_k})$ and $a=\min(k,\lceil\log_2\binom nk\rceil)$,
$$M\cdot D_k\big(a-1+\lceil\tfrac k2(e+3)\rceil\big)\ \ge\ \binom nk.$$

## Description

A by-product of S3621: S0620 with $a_N$ replaced by $\min(k,a_N)$. In the pairing of S0052 the isolating flat can always be the subcube $\{x\supseteq y\}$, of codimension $k$, which meets $\Lambda_k$ only at $y$; nothing forces $\lceil\log_2N\rceil$ forms. Proof: a basis attaining $e$ is an exact decomposition with all depths $\le e$; take $T=a-1+\lceil\frac k2(e+3)\rceil$, $E=U_{\le T}$, and the high part as $\widetilde G$. Then $N\le h_U(k)\le MD_k(T)$.

Consequently $e^{\min}\ge\frac2k\big(\frac n{kM^{1/k}}-k-1\big)-3$ when $a=k$, against the term $-k\log_2n-2$ of S0620, and at fixed $e$ one gets $M\ge c_{k,e}n^k$ with no logarithm. No exponent changes. Every threshold of the form $a_N+O(1)$ in rounds 29 to 32 can be read with $a_N$ replaced by $k$, when its proof goes through S0052 at a pairing of this kind.

## Evidence

`attacks/round35-repair/succ-01-note.md` Section 2, Corollary 2.2.

## History

- 2026-10-30 created in round 35 by agent succ-01.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R16.md`): Minor. The proof cites S3621, which assumes $\Lambda_k\setminus E\ne\emptyset$; if $\Lambda_k\subseteq U$ then $N=h_{\Lambda_k}(k)\le h_U(k)$ directly. All other hypotheses of S3621 verified. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
