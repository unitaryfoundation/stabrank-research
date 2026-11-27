---
id: S34222
aliases: [S34222]
kind: theorem
title: TD* implies W_eps - and TD* at a step with a small five-step window is false, so its diversity hypothesis adds nothing beyond W_eps
status: proved
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0004, S0314, S34101]
assumes: [S34104]
concludes: [S34220]
related: [S33803, S34102, S34221]
proofs: [attacks/round52-first-rungs/51-referee-46.md]
referees: []
superseded_by:
tags: [Dicke, third-layer, growth-law, reduction]
lean:
statement_sha: f109fb86721f9422
---

## Statement

If [[S34104]] holds with constants $\epsilon,m_1$, then [[S34220]] holds with the same $\epsilon$ and $n_1=m_1+1$: $\chi(D^{m+1}_3)-\chi(D^{m-4}_3)\ge\epsilon m$ for all $m\ge m_1$.

## Description

Proof (line 46, Proposition 3(b); checked by referee 51). Fix $m\ge m_1$, put $\iota(m)=\chi(D^{m+1}_3)-\chi(D^m_3)$ and $\Delta_5(m+1)=\chi(D^{m+1}_3)-\chi(D^{m-4}_3)\ge\iota(m)$ ([[S0314]]). If $\iota(m)\ge\epsilon m$ we are done. Otherwise the contrapositive of [[S34104]] gives an optimal decomposition $T$ and a Hermitian Pauli with nonzero $X$-part stabilizing more than $\epsilon m$ of its terms (one sign), and [[S34101]](a) at excess $0$ bounds that number by $\Delta_5(m+1)$.

Converse direction fails in general, and this is the content worth recording. By [[S34101]](a) every optimal decomposition of $D^{m+1}_3$ is strongly $\Delta_5(m+1)$-diverse. So at a step with $\Delta_5(m+1)<\epsilon m$ the hypothesis of [[S34104]] holds automatically and its conclusion is impossible; at such steps S34104 says exactly "this step does not occur", i.e. S34220. At steps with $\Delta_5(m+1)\ge\epsilon m$, S34104 makes a further claim (large increment or a large shared class) which no reduction uses and which can fail at isolated $m$ without affecting [[S34221]]. Hence S34220 is the weaker and preferable target, and a proof of it by contradiction may use the structure of route file 46, Proposition 5, which is all the diversity hypothesis of S34104 provides. [[S34102]] is this card followed by [[S34221]].

## Evidence

`attacks/round52-first-rungs/46-skip-states-and-TD.md`, Proposition 3 and Proposition 5; `attacks/round52-first-rungs/51-referee-46.md`, Section 1.3.

## History

- 2026-11-22 created in round 52 by referee line 51.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
