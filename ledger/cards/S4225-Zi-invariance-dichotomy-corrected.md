---
id: S4225
aliases: [S4225]
kind: proposition
title: Z_i dichotomy, corrected: a rank-attaining decomposition of the layer with P-invariant span exists iff the ranks of the two projections add; depth equality only for Z-type P
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0001, S0004, S0041, S0200, S0201, S4221]
assumes: []
concludes: []
related: [S0210, S0018, S0211]
proofs: [attacks/round25-exchange/06-projections.md, attacks/round36-referee/referee-N58.md]
referees: [attacks/round36-referee/referee-N113.md]
superseded_by:
tags: [exact, Dicke, projection, exchange]
lean:
statement_sha: cb5b127b520223c6
---

## Statement

For every $i\le n$ exactly one holds: (1) $\chi(D^n_5)=\chi(D^{n-1}_5)+\chi(D^{n-1}_4)$, and then rank-attaining decompositions of $\mathbf 1_{\Lambda_5}$ with $Z_i$-invariant span exist, and over such decompositions the minimal depth equals $\max(e^{\min}(\mathbf 1_{\Lambda_5}),e^{\min}(\mathbf 1_{\Lambda_4}))$, the two layers taken on $n-1$ qubits; (2) $\chi(D^n_5)<\chi(D^{n-1}_5)+\chi(D^{n-1}_4)$, and then no rank-attaining decomposition of $\mathbf 1_{\Lambda_5}$ has $Z_i$-invariant span, i.e. every one has $\dim(V\cap Z_iV)<M$. More generally let $t=\mathbf 1_{\Lambda_5}$ and let $P$ be a Hermitian Pauli. Exactly one holds: (1') $\chi(t)=\chi(\Pi_{+P}t)+\chi(\Pi_{-P}t)$, and then rank-attaining decompositions of $t$ with $P$-invariant span exist; (2') $\chi(t)<\chi(\Pi_{+P}t)+\chi(\Pi_{-P}t)$, and then none exists. For $Z$-type $P$ in case (1'), the minimal depth over such decompositions equals $\max(e^{\min}(\Pi_{+P}t),e^{\min}(\Pi_{-P}t))$.

## Description

Corrected form of [[S0210]]: [[S4221]] applied to the full web. $\Pi_{\pm Z_i}\mathbf 1_{\Lambda_5}$ are the two restricted layers. Subadditivity always holds; strictness ([[S0211]]) would say the simplest invariant structure is never available and exchange must be sought in proper sub-webs.

What changed. S0210 ended "The same dichotomy holds for every Pauli $P$", which includes the depth equality. For $P$ with nonzero $X$-part that equality is unproved: the projection bound gives only $e^{\min}(\Pi_{\pm P}t)\le e^{\min}_{P\text{-inv}}(t)+2$, and a minimal-depth decomposition of $\Pi_+t$ need not have pieces in $E_+$. The analogue fails for the general target $|0\rangle+2|1\rangle$, $P=X$; no counterexample is known for $\mathbf 1_{\Lambda_5}$ (`attacks/round36-referee/referee-N58.md`). So the general clause is now written out without it, and the depth equality is kept for $Z$-type $P$. The $Z_i$ part is unchanged, except that the two $e^{\min}$ are named as indicators.

Proof. Exactly one: $t=\Pi_{+P}t+\Pi_{-P}t$ gives subadditivity. Case (2'): a rank-attaining decomposition with $P$-invariant span would give equality by [[S4221]] at $W=[M]$. Case (1'): take rank-attaining decompositions of $\Pi_{\pm P}t$ and project each termwise by $\Pi_{\pm P}$, which fixes its sum. By [[S0201]] the images are multiples of stabilizer states or $0$, so each is again a rank-attaining decomposition, now with pieces in $E_\pm(P)$. Their union has $\chi(t)$ terms, sums to $t$, and has $P$-invariant span. Depth, $Z$-type $P$: $\Pi_{\pm P}$ is a restriction with unchanged coefficients, so the construction gives depth $\le\max(e^{\min}(\Pi_{+P}t),e^{\min}(\Pi_{-P}t))$, and [[S4221]] at $W=[M]$ gives the reverse inequality. For $P=Z_i$, $\Pi_{\pm Z_i}t$ is the layer on $n-1$ qubits tensored with a basis state, and rank-attaining decompositions correspond with the same coefficients.

## Evidence

- `attacks/round25-exchange/06-projections.md` Cor 3.5, which carries the overclaim; read it with this card.
- `attacks/round36-referee/referee-N58.md`: section 2 and the S0210 note.

## History

- 2026-10-31 created in round 36 by agent Y6 as the corrected form of S0210 (`attacks/round36-referee/Y6-report.md`).
- 2026-10-31 Created as the corrected form of S0210: the depth equality is kept only for $Z$-type $P$; see attacks/round36-referee/Y6-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N113.md`): Correct. Subadditivity gives "exactly one"; (2') from S4221 at $W=[M]$; (1') by termwise projection; $Z$-type depth equality both ways. The non-$Z$ depth clause is absent, as it should be. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
