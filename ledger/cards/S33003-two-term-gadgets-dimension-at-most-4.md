---
id: S33003
aliases: [S33003]
kind: lemma
title: two-term gadgets for W have dimension at most 4
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S33001]
assumes: []
concludes: []
related: [S33000, S33004, S4522]
proofs: [attacks/round52-first-rungs/09-w-stability-proof.md]
referees: [attacks/round52-first-rungs/22-referee-09.md]
superseded_by:
tags: [W-state, structure, gadget]
lean:
statement_sha: 2801e6aa0f0ec405
---

## Statement

Let $a\ge4$, let $P\subseteq\mathbb F_2^a\setminus E_a$ with $|P|=a-4$, $\lambda_p\ne0$ for $p\in P$, and let $t_1,t_2$ be stabilizer states on $a$ qubits with $\mathbf 1_{E_a}+\sum_{p\in P}\lambda_p\delta_p\in\operatorname{span}\{t_1,t_2\}$. Then one of $t_1,t_2$ has support of dimension at most $4$.

## Description

So among $(a,a-4,D)$-gadgets of [[S33001]] the $5$-gadget of [[S33000]] ($D=4$) is best possible, and any gadget beating Theorem A of line 09 has at least three terms. Proof: the support $N$ of the target has $2a-4$ points and contains the affinely independent $E_a$. If the two supports differ, a set difference of size at least half the larger support lies in $N$, which forces dimension $\le5$ and then $\le4$. If they coincide, $N$ is the complement of a level set of a $\mathbb Z_4$-quadratic phase. That makes it at least a half or the support of a nonzero second-order Reed–Muller codeword. At dimension $5$ the equality case would be a $3$-flat holding six affinely independent points.

## Evidence

`attacks/round52-first-rungs/09-w-stability-proof.md`, Section 1.4 (Lemma C).

## History

- 2026-11-21 created in round 52 by line 09.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/22-referee-09.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
