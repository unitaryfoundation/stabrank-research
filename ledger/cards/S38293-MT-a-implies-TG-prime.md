---
id: S38293
aliases: [S38293]
kind: theorem
title: reduction - MT_a (S38292) implies TG' (S38190) for every a >= 3, with the same delta, eps, m_0
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004, S38290]
assumes: [S38292]
concludes: [S38190]
related: [S38291, S0350, S38191]
proofs: [attacks/round58-tower-growth/02-tower-across-heights.md]
referees: [attacks/round58-tower-growth/07-referee-02.md]
superseded_by:
tags: [W-state, tower, reduction, small-blocks]
lean:
statement_sha: 4855c00a7a0129d6
---

## Statement

For every integer $a\ge3$, [[S38292]] at $a$ implies [[S38190]].

## Description

Proof. With $k=\lfloor\log_am\rfloor$, $a^k\le m$, so [[S38290]](c) gives $\chi(W_m^{\otimes j}\otimes W_a^{\otimes k})\le\chi(W_m^{\otimes j}\otimes W_m)=\chi(W_m^{\otimes(j+1)})$. Hence the inequality of [[S38292]] at $(m,j)$ gives that of [[S38190]] at $(m,j)$ with the same $\delta$, $\epsilon$, $m_0$ and the same range of $j$. Then [[S38191]] gives [[S0023]].

The merging map behind it: the $a^k$ qubits of the $W_{a^k}$ sub-block are indexed by $[a]^k$, and output qubit $(b,i)$ is the parity of the input qubits whose $b$-th index is $i$; it sends $e_{(i_1,\dots,i_k)}$ to $(e_{i_1},\dots,e_{i_k})$, a linear map, hence rank-non-increasing. The converse is not claimed: [[S38292]] is stronger than [[S38190]].

## Evidence

`attacks/round58-tower-growth/02-tower-across-heights.md`, §1.2 item 3 and §1.3(c).

## History

- 2026-11-23 created in round 58 by line 02 (tower across heights).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); refereed by attacks/round58-tower-growth/07-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
