---
id: S34071
aliases: [S34071]
kind: proposition
title: corrected S33923 - a five-term family for h (x) C[F_2^2 minus 0] would have no P'-local X-stabilizers, no stabilizer state that is a product across L|P', terms over five distinct points of P(V/U), and at least four maximally entangled terms, any three with M_3 - a M_1 - b M_2 = h f^T
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0030, S0316, S0317, S0326, S0373, S33120, S33460, S33623, S33920, S33921, S34070]
related: [S33923, S33624, S33926, S33928, S33929, S34072, S34073]
proofs: [attacks/round52-first-rungs/43-pencil-tau.md, attacks/round52-first-rungs/48-referee-43.md]
referees: [attacks/auto-S34071-referee-pencil-tau/referees.md#01-referee-s34070-s34071]
superseded_by:
tags: [W-state, pencil, structure, exact-values]
lean:
statement_sha: 211f5ed162a3fad2
---

## Statement

$\tau_3(3)=\chi_{\rm sub}(U)$ with $U=h\otimes\mathbb C[N]$ on two plus two qubits $L,P'$, $N=\mathbb F_2^2\setminus\{0\}$, $h=\mathbf 1_N$. Suppose $\tau_3(3)=5$, and let $V\supseteq U$ be the span of five stabilizer states and $\pi:V\to V/U$. Then: (F1) no stabilizer state of $V$ is an eigenvector of a Hermitian Pauli on $P'$ with nonzero $X$-part; (F2) none has $P'$-support inside a set $\{0,y\}$; (F3) each stabilizer state of $V$ has $P'$-support either a line not through $0$ (Schmidt rank $2$ across $L|P'$) or all of $\mathbb F_2^2$ (Schmidt rank $4$, of the form $(\mathbb 1\otimes C)|\Phi\rangle$ with $C$ a two-qubit Clifford), and no stabilizer state of $V$ is a product across $L|P'$; (F4) two non-proportional stabilizer states of $V$ span a plane meeting $U$ only in $0$, so the five terms lie over five distinct points of $\mathbb P(V/U)$; (F5) every stabilizer bra on $P'$ other than $\langle00|$ kills at most one stabilizer ray of $V$, at most one term has a line as $P'$-support, and at least four have full $P'$-support. Any three full-support terms, viewed as $4\times4$ matrices $M_j$, satisfy $M_3-\alpha M_1-\beta M_2=hf^T$ with $\alpha\beta\ne0$ and $0\ne f\in\mathbb C[N]$.

## Description

Successor of [[S33923]]. That card's clause "$V$ contains no product state" is false as written, because every $h\otimes f\in U\subset V$ is a product across $L|P'$. What is proved, and all that is used, is that no *stabilizer* state of $V$ is such a product. Otherwise the Statement and the proof of line 43 are unchanged and were rechecked by referee line 48. With [[S34072]] (no Clifford triple satisfies the last relation, for any $f\ne0$) the hypothesis $\tau_3(3)=5$ is contradictory, which gives [[S34073]].

## Evidence

`attacks/round52-first-rungs/43-pencil-tau.md`, Proposition 43.5; `attacks/round52-first-rungs/48-referee-43.md`, Section 1.5.

## History

- 2026-11-22 created by referee line 48 of round 52 as the corrected successor of S33923 (wording of (F3)). S33923 should get `superseded_by: S34071`.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
- 2026-12-02 refereed Correct by a fresh-context referee (`attacks/auto-S34071-referee-pencil-tau/referees.md#01-referee-s34070-s34071`); (F1)-(F5) and the closing relation hold for every stabilizer state of $V$, and the reduction to $h\otimes\mathbb C[N]$ needs no Corollary 43.2a. Added the tacitly used [[S0030]], [[S0373]], [[S33921]] to `uses`. The referee finds [[S33920]] and [[S34070]] not needed by the proof (left in `uses`). The hypothesis $\tau_3(3)=5$ is false by [[S34073]], so the card is vacuously true; its value is the step to [[S34073]].
