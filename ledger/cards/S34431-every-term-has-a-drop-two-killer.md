---
id: S34431
aliases: [S34431]
kind: lemma
title: every P-odd stabilizer state is killed by a stabilizer map sending phi (x) C^l_(1) onto phi (x) C^(l-1)_(1) or phi (x) C^(l-2)_(1)
status: refereed
priority: high
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0373]
related: [S34430, S34432, S33622, S34070, S33624]
proofs: [attacks/round52-first-rungs/58-tau-growth.md]
referees: [attacks/round52-first-rungs/64-referee-58.md]
superseded_by:
tags: [pencil, technique, kill-count, entangled-terms]
lean:
statement_sha: 724d8ba5dea43d80
---

## Statement

Let $\phi$ be a vector on a register $L$, $\ell\ge1$, $P$ a register of $\ell$ qubits, and $s$ a stabilizer state on $L\cup P$ with $\prod_{i\in P}Z_i\,s=-s$. Then there are $k\in\{1,2\}$, a set $R\subseteq P$ of $k$ qubits and a linear map $\Phi$ from $L\cup P$ to $L\cup(P\setminus R)$, sending every stabilizer state to a multiple of a stabilizer state or to $0$, with $\Phi s=0$ and $\Phi\big(\phi\otimes\mathrm{span}\{|e_i\rangle:i\in P\}\big)=\phi\otimes\mathrm{span}\{|e_i\rangle:i\in P\setminus R\}$. One can take $k=1$ when $s=\alpha\otimes|y\rangle$ for a computational basis state $|y\rangle$ of $P$.

## Description

If every stabilizer element of $s$ has $Z$-type $P$-part, the $L$-parts commute, the $P$-local stabilizers form a $Z$-type Lagrangian, and $s=\alpha\otimes|y\rangle$; then a restriction $x_k=0$ with $y_k=1$ works. Otherwise take $g=Q_L\otimes\theta X^vZ^w\in\mathrm{Stab}(s)$ with $v\ne0$ ($|v|$ even) and $a\ne c$ in $\mathrm{supp}\,v$. A diagonal Clifford removes $Z^w$, the CNOTs $a\to b$ ($b\in v\setminus a$) send $X^v$ to $X_a$, and a controlled-$Q_L$ from $a$ removes $Q_L$, so the Clifford $C$ maps $g$ to $\pm X_a$. On the pencil $C$ fixes $\phi\otimes e_j$ ($j\ne a$) up to phases and sends $\phi\otimes e_a$ to $Q_L\phi\otimes|v\rangle$. The bra $\langle\mp|_a$ orthogonal to the $X_a$-eigenstate of $Cs$ kills $s$, and the restriction $x_c=0$ then removes $e_c$ and the image of $v$. The composite is the projection onto $\{x_a=x_c\}\cap E_{-1}(g)$, up to a Clifford. It drops only one coordinate when $|v|=2$ and $Q_L\phi\propto\phi$. The construction covers terms of Schmidt rank $4$ and high $P$-dimension, which earlier lines (S33624 Description, Corollary 43.4) regarded as out of reach of kill counts.

## Evidence

`attacks/round52-first-rungs/58-tau-growth.md`, Lemma 58.2 and the Remark after it.

## History

- 2026-11-22 created in round 52 by line 58.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/64-referee-58.md (fixes listed there).
