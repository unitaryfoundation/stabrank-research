---
id: S3621
aliases: [S3621]
kind: theorem
title: Per-piece closure for a web congruent to the layer off E, threshold a = min(k, ceil log2 |Lambda minus E|)
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S3620]
assumes: []
concludes: []
related: [S3261, S0620, S3000, S3631]
proofs: [attacks/round35-repair/succ-01-note.md#sec-2]
referees: [attacks/round36-referee/referee-N15.md]
superseded_by:
tags: [round35, 2-adic, closure, per-piece-threshold, exactness, hilbert-function]
lean:
statement_sha: b0225ba3ebca866c
---

## Statement

Let $k\ge2$, $n\ge k$, let $\widetilde G$, $R$, $\varpi$ and $e_\alpha$ be as in S3620, let $E\subseteq\mathbb F_2^n$ with $P:=\Lambda_k\setminus E\ne\emptyset$, and let $a$ be an integer with $a\ge\min(k,\lceil\log_2|P|\rceil)$. Suppose that every $\alpha$ has $F_\alpha\subseteq E$ or $\dim F_\alpha\ge a+\lceil\frac k2(e_\alpha+3)\rceil$, and that every $x\in\mathbb F_2^n\setminus E$ has $\widetilde G(x)\in R$ and $\widetilde G(x)\equiv\mathbf 1_{\Lambda_k}(x)\pmod\varpi$. Then:

1. $P\subseteq\mathrm{cl}_k(E)$ and $\binom nk\le h_E(k)$.
2. If $a\ge k$, then every $y\in P$ satisfies $y\in\mathrm{cl}_k(E\cap W_y)$ with $W_y=\{x:x_i=1\ \forall i\in\mathrm{supp}\,y\}$, and with $E^+=\{x\in E:|x|>k\}$ one has $\binom nk\le|E\cap\Lambda_k|+h_{E^+}(k)$.

## Description

The corrected per-piece closure lemma, successor of S3261. Writing $T_*(e)=a-1+\lceil\frac k2(e+3)\rceil$, a piece is high when $\dim F_\alpha>T_*(e_\alpha)$, the formula of S3261 with $a$ in place of $a_N$.

What changed. (1) Exactness: the hypothesis is a congruence on all of $\mathbb F_2^n\setminus E$, and the pieces that are not high lie in $E$. The "Consequently" clause of S3261 is false. (2) Threshold: $a$ is the codimension of a flat through $y$ isolating $y$ in $P$. It is not a 2-adic valuation: for $k=3$, $n=7$ ($v_2(35)=0$) the note gives an exact decomposition of $\mathbf 1_{\Lambda_3}$ with one 5-flat of depth $0$ plus point pieces, and $y\notin\mathrm{cl}_3(U)$, while $5>v_2(N)-1+\lceil9/2\rceil$. (3) $\lceil\log_2|\Lambda\setminus U|\rceil$ of S0052 and S0620 is correct but not needed: the subcube $W_y$ has codimension $k$ and meets $\Lambda_k$ only at $y$, so $a=\min(k,\cdot)$ works and for fixed $k$ the thresholds lose their $\log n$.

Proof: apply S3620 at $W_y$, or at the isolating flat of S0047, and count as in S0047. Item 2 uses $E\cap W_y\subseteq E^+$ and that points of $\Lambda_k$ are independent for degree-$k$ evaluation. Off-layer points of $E$ still count through $h_E$: closure is not containment, and $|E\cap\Lambda_k|$ alone cannot replace $h_E(k)$.

## Evidence

Proof and the threshold example: `attacks/round35-repair/succ-01-note.md` Section 2.

## History

- 2026-10-30 created in round 35 by agent succ-01, successor of S3261.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N15.md`): Correct. Both cases of $a\ge\min(k,\lceil\log_2\lvert P\rvert\rceil)$ give a flat of codimension $\le a$ isolating $y$; S3620 applies; both counts follow from $E\cap W_y\subseteq E^+$ and layer independence. |
- 2026-10-30 Enters only through S3620 (N15); attacks/round36-referee/Y1-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
