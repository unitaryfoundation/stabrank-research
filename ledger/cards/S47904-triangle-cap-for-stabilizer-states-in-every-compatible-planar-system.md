---
id: S47904
aliases: [S47904]
kind: lemma
title: "Triangle cap in every compatible planar system - a stabilizer state on registers n_A, n_B, l at eta(b, y_b), eta(-b, y_b), O has value at most eta[b(n_A+n_B) + (1-b)l]"
status: refereed
priority: normal
date: 2026-12-13
round: attacks/auto-S41800-projector-chain
uses: [S0001, S41561, S41567, S47900]
assumes: []
concludes: []
related: [S41568, S41806, S47903, S47906]
proofs: [attacks/auto-S41800-projector-chain/projector-paper.tex]
referees: [attacks/auto-S41800-projector-chain/referees.md#03-referee-s47904, attacks/auto-S41800-projector-chain/referees.md#04-referee-s47904]
superseded_by:
tags: [asymptotic-spectrum, stabilizer-states, tripartite, planar-stability]
statement_sha: 1eb05e11d390591a
---

## Statement

Let $H$ be a compatible planar system ([[S47900]]), $0<b<1$, $y_b=\sqrt{1-b^2}$ and $\eta>0$. Place three registers of $n_A$, $n_B$ and $\ell$ qubits at the points $\eta(b,y_b)$, $\eta(-b,y_b)$ and $O=(0,0)$. Every stabilizer state $s$ on these $n_A+n_B+\ell$ qubits ([[S0001]]), read as a tensor on the three points, satisfies
$$H(s)\ \le\ \eta\,\bigl[\,b\,(n_A+n_B)+(1-b)\,\ell\,\bigr].$$
The same bound holds with the two outer registers at $-\eta(b,y_b)$ and $-\eta(-b,y_b)$.

## Description

By the tripartite normal form [[S41567]], local Clifford unitaries bring $s$, up to a nonzero scalar, to a product of EPR pairs, GHZ triples and local qubits, and $H$ is unchanged by invertible local maps and scalars and additive on products. Charge $\eta b$ to each outer qubit and $\eta(1-b)$ to each central qubit. An EPR pair between the outer points has value $2\eta b$, its length; one between an outer point and $O$ has value $\eta$; a GHZ triple has value $\eta(1+b)$, the semiperimeter of the triangle with sides $2\eta b,\eta,\eta$. In each case the value equals the charge. Local qubits have value $0$ and nonnegative charge.

The cap is applied to each stabilizer term before any non-Clifford local map at $O$, and before terms are summed. At $b=3/5$, $\eta=1$ it is the cap used in [[S47824]]; for the Euclidean price alone it is the first display of [[S41806]].

## Evidence

`attacks/auto-S41800-projector-chain/projector-paper.tex`, Lemma "Three registers".

## History

- 2026-12-13 carded from the projector version.
- 2026-12-13 refereed twice by fresh-context referees, both Correct (`attacks/auto-S41800-projector-chain/referees.md#03-referee-s47904`, `attacks/auto-S41800-projector-chain/referees.md#04-referee-s47904`). Both checked every factor type of [[S41567]] against the charges: outer-outer EPR $2\eta b$, outer-centre EPR $\eta$, GHZ $\eta(1+b)$, local qubits $0$.
