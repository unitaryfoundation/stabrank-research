---
id: S33341
aliases: [S33341]
kind: proposition
title: chi((|0> + t|1>) (x) W_3) >= 3 for t not in {0, +-1, +-i}; equality at t = 2 by a rigid three-term identity
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0326, S0373, S33340]
related: [S0321, S32892, S32893, S33342]
proofs: [attacks/round52-first-rungs/17-fresh-attack-R1.md]
referees: [attacks/round52-first-rungs/27-referee-17.md]
superseded_by:
tags: [W-state, magic-qubit, exact-values]
lean:
statement_sha: 539eebdee5f33b1f
---

## Statement

For $\theta_t=|0\rangle+t|1\rangle$ and $W_3=|100\rangle+|010\rangle+|001\rangle$: if $t\notin\{0,\pm1,\pm i\}$ then $\chi(\theta_t\otimes W_3)\ge3$. Moreover $\chi(\theta_2\otimes W_3)=3$, and with $g_2=|00\rangle+|01\rangle+|10\rangle$ one has $\theta_2\otimes g_2=(|0\rangle+|1\rangle)\otimes(|00\rangle+|01\rangle+|10\rangle+|11\rangle)-|0\rangle\otimes|11\rangle+|1\rangle\otimes(|00\rangle+|01\rangle+|10\rangle-|11\rangle)$, a decomposition whose span contains $\theta_2\otimes g_2$ but not $|0\rangle\otimes g_2$.

## Description

By the parity compression [[S0326]] the question is $\chi(\theta_t\otimes g_2)$. By the slice lemma [[S0373]](4) rank 2 needs one of the six decompositions of [[S33340]] to lift with fourth-root phases and Paulis to $tg_2$. A Pauli keeps support sizes and two-point directions, and every lift forces $t\in\{\pm1,\pm i\}$. The identity at $t=2$ uses $2=2\lambda-\mu$ with $\lambda=1$, $\mu=0$. It is a rigid ($\mathbb Q$-rational) decomposition in the sense of [[S33342]]. It shows that the specific value $t=2$ of [[S32892]] can be cheaper than generic $t$: at $b=3$ the generic rank $\sigma(3)$ is $3$ or $4$.

## Evidence

`attacks/round52-first-rungs/17-fresh-attack-R1.md`, Proposition 17.2.

## History

- 2026-11-21 created in round 52 by line 17.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/27-referee-17.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
