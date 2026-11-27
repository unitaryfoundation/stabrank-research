---
id: S38947
aliases: [S38947]
kind: question
title: Question IR5 - order of the imitation rank iota_5(m) between (1/4) log log m and ceil(m/2) - is it at least m^eps, at most polylog(m), or neither
status: stated
priority: parked
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S38940]
assumes: []
concludes: []
related: [S38941, S38942, S38945, S38946, S38948, S38646]
proofs: []
referees: []
superseded_by:
tags: [W-state, imitation-rank, question, weight]
lean:
statement_sha: 77043c020fbf40c0
---

## Statement

Determine the order of $\iota_5(m)$ as $m\to\infty$. In particular: is there $\epsilon>0$ with $\iota_5(m)\ge m^{\epsilon}$ for all large $m$, or a constant $C$ with $\iota_5(m)\le(\log m)^{C}$ for infinitely many $m$?

## Description

Known (round 59 line 09): $\frac14\log_2\log_2m-2<\iota_5(m)\le\lceil m/2\rceil$ (S38945, S38941). Natural construction families (graph-phase imitators from zero-sum-free colourings with Cayley or end-homogeneous colourings, hash products, block measures) give rank $\gtrsim\sqrt m$ or $\ge m/2$ (S38946 and the route file); no imitator of rank $o(m)$ is known. The lower-bound loss sits in the support dichotomy of S38943 ($6^{-k}$ in the exponent) and in the zero-sum chase S38944.

Restatement checks. (1) A statement about single vectors on $m$ qubits: it neither implies nor follows from TG$'$, TG$_3$ or Conj CG (S38646). (2) Not a witness target. (3) Bearing: by S38942 it caps the per-block factor that arguments reading weights $\le5$ can prove ($\rho_5(m;|0\rangle)=\iota_5(m)$). CG is viable regardless (S38942 with referee 08 R1, round 59). It matters only for an argument whose W-specific input is the weight-5 structure of single terms; such an input is worth at most $\iota_5(m)$. (4) Calibrated: $\iota_r$ is known exactly for $r\le4$ and for $r\ge m$.

## Evidence

`attacks/round59-bk-star/09-imitation-rank.md` §1.5, §2.

## History

- 2026-11-23 created in round 59 by line 09.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
