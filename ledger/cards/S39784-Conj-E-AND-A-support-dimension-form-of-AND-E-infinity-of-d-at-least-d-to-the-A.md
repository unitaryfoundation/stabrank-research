---
id: S39784
aliases: [S39784]
kind: conjecture
title: Conj E-AND_A - support-dimension form of AND - the least number of stabilizer states of support dimension at least d (any number of qubits) whose span contains a point indicator is at least c0 d^A, for some A > 2
status: stated
priority: parked
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S39561]
assumes: []
concludes: []
related: [S39445, S39404, S39564, S39567, S39720, S39780, S39783, S2303]
proofs: []
referees: []
superseded_by:
tags: [AND, full-support, uncertainty, support-dimension, conjecture, round60]
lean:
statement_sha: 3642380f61076f54
---

## Statement

With $E'(w,\tau)$ as in [[S39561]] and $E_\infty(d)=\lim_{w\to\infty}E'(w,w-d)$ (the least number of stabilizer states, on any number of qubits, each with support dimension at least $d$, whose span contains $|0^w\rangle$), there are $A>2$, $c_0>0$ and $d_0$ such that $E_\infty(d)\ge c_0d^A$ for all $d\ge d_0$.

## Description

The hypothesis under which the twist-free slice transfer S39720(b), its cut form [[S39780]] and the reduction [[S39783]] certify superquadratic tower steps. It is also the hypothesis of S39567(b).

Relations (PROVED):
- The limit exists and $E_\infty(d)\le E(w,d)$ for all $w$, because $E(w,d)=E'(w,w-d)$ is nonincreasing in $w$ (tensor every member with $|0\rangle$).
- **E-AND$_A$ implies S39445 at the same $A$**, because $E_\infty(N)\le E'(N,0)=Q(N)=\mathrm{fs}(|0^N\rangle)$.
- Known bounds: $E_\infty(d)=\Omega(d^2/\log d)$ (round 51, S9006 item 2, NORM-BASED, not in the ledger), and $E_\infty(d)\le Q(d)\le7^{\lceil d/6\rceil}$ (S4532).

Restatement check:
- It is about point indicators alone and does not mention the tower, so it is not TG$'$ in disguise.
- It is a priori **stronger** than AND$_A$ (S39445). The exact price (S39440) gives only $E(w,d)\ge Q(w)/Q(w-d)$, which is $O(1)$ when $Q$ is polynomial. No implication from S39445 is known.
- Not refuted. The only upper bound I know is the trivial one, $E_\infty\le Q$, from $\mathrm{fs}(|0^d\rangle)\otimes|0^{w-d}\rangle$.
- Like S39445, it does not imply S0023 by itself.
- Possible duplicate of a round-51 statement about $E(m,d)$ (`attacks/round51-restriction/21-fs-zero-state.md`, S9004–S9006). Not checked: no Grep.

## Evidence

`attacks/round60-skeleton-uncertainty/12-referee-referee-cards.md`, §2.2 (referee 12); `attacks/round60-skeleton-uncertainty/10-referee-05.md`, §1 (S39567(b) remark).

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/07-beyond-sqrt-k-and-tau.md` **barrier**: multi-cluster code-valued elimination at $\delta_0$ with deficit-weighted $Z$-type pieces is capped at factor $\sqrt{2}$ per cluster (`S40761`), keeping extent-based bounds on $E_\infty(d)$ at $d^2/\log d$.
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md` **reduced**: proved exact equivalence between $E_\infty(d)$ and high-rank phase expansions of $1$ (`S41001`) and reduced `S39784` to `FID^{\mathrm{lin}}_\gamma` (`S40888`) via `S40889`.

## History

- 2026-11-23 created in round 60 by referee 12 (second check of the wave-1 referee cards).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
