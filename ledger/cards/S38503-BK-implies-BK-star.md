---
id: S38503
aliases: [S38503]
kind: theorem
title: Conj BK (one stabilizer bra on one block kills a constant fraction of an optimal W-tower decomposition) implies Conj BK* (kill or merge under an admissible map) with the same constants
status: proved
priority: archived
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004]
assumes: [S38335]
concludes: [S38501]
related: [S38336, S38502]
proofs: [attacks/round58-tower-growth/08-referee-03.md]
referees: []
superseded_by:
tags: [reduction, W-tower, kill, merge]
lean:
statement_sha: 6b001a838ced305d
---

## Statement

If Conjecture S38335 holds with constants $\delta',\epsilon,m_0$, then Conjecture S38501 holds with the same constants $\delta',\epsilon,m_0$.

## Description

Proof. Given $m,j$ in range with $\chi(W_m^{\otimes(j+1)})<m^{2+\epsilon}$, S38335 gives an optimal $T$, a block $C$ and a stabilizer state $\sigma$ on $C$ with $\langle\sigma|W_m\rangle\ne0$ killing at least $\delta'|T|$ terms. Put $F=\langle\sigma|_C\otimes I$ and $R'$ the other $j$ blocks. $F$ sends stabilizer states to stabilizer states or $0$; $F(W_m^{\otimes(j+1)})=\langle\sigma|W_m\rangle W_m^{\otimes j}$ has rank $\chi(W_m^{\otimes j})$; at most $(1-\delta')|T|$ images are nonzero, so they lie on at most that many rays. $\square$ So BK$^*$ is the weaker hypothesis; the reductions S38336 (BK $\Rightarrow$ TG$'$) and S38502 (BK$^*\Rightarrow$ TG$'$) are compatible.

## Evidence

`attacks/round58-tower-growth/08-referee-03.md` §1.6 item (3).

## History

- 2026-11-23 created in round 58 by the referee of line 03 (file 08).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
