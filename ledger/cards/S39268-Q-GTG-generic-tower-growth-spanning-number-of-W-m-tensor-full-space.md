---
id: S39268
aliases: [S39268]
kind: question
title: Q GTG - generic tower growth - is S(W_m (x) C^(2^n)) >= (1+delta) 2^n whenever 2^n < m^(2+eps)? (the generic slice of UTG)
status: stated
priority: parked
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S0300, S0335]
assumes: []
concludes: []
related: [S39260, S39261, S39262, S39267, S38724, S38190]
proofs: []
referees: []
superseded_by:
tags: [W-tower, uniformity, generic, spanning-number, open]
lean:
statement_sha: d724b05b10903d80
---

## Statement

Are there $\delta>0$, $\epsilon\in(0,1]$ and $m_0$ such that for every integer $m\ge m_0$ and every integer $n\ge0$ with $2^n<m^{2+\epsilon}$,
$$\mathcal S\big(W_m\otimes\mathbb C^{2^n}\big)\ \ge\ (1+\delta)\,2^n\ ?$$

## Description

By line 04 §1.5(c) (an instance of [[S0335]]), the left side equals $\chi(W_m\otimes\Psi)$ for every $\Psi$ on $n$ qubits whose amplitudes are linearly independent over $\mathbb Q(\zeta_8)$, and then $\chi(\Psi)=2^n$. So GTG is UTG ([[S39261]]) at generic bases; UTG implies it ([[S39262]], with $Q=\mathbb C^{2^n}$).

Known:
- true for $2^n\le m^{4/3}2^{-C\sqrt{\log m}}$ ([[S39260]]);
- spanning sets dominated by products across $C|R$ have at least $(\frac32-\frac{61}m)2^n$ elements ([[S38724]]);
- smallest case $\mathcal S(W_3\otimes\mathbb C^2)=4$, so generic qubits multiply with $W_3$ (proved by hand, line 18 §1.7(v));
- trivial bounds $2^n<\mathcal S\le\lceil m/2\rceil2^n$.

In the window $n\le(2+\epsilon)\log_2m\ll m$, so every term has Schmidt rank at most $2^n$ across the cut. RB-type kill rates are then at least $2^{-n}/12$, which gives only $O(1)$ kills, and no proved mechanism bites.

Restatement checks.
1. Not vacuous: the window contains $n$ with $2^n\ge m^{4/3}$.
2. Not implied by S39260: $2^n$ above $m^{4/3}$.
3. A negative answer refutes UTG by a linear absorption (S39262). That would show a proof of TG$'$ must use the non-genericity of the tower (rank far below dimension). It would not refute TG$'$ or S0023.
4. A positive answer implies no new case of TG$'$ or of S0023: it is one step at a generic base. By [[S39267]](d) it excludes linear absorption on every dimension-tight subspace that compresses onto $\mathbb C^{2^n}$, for example the $W$-supported spaces $\mathcal W_j$.
5. $T$-analogue: $\mathcal S(T\otimes\mathbb C^{2^n})$ against $2^n$ is also open, and it implies nothing for $T$-powers.

## Evidence

`attacks/round59-bk-star/18-uniformity-in-Psi.md` §1.7, §2 item 2.

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md` **partial**: multi-block fat-kernel extraction ([[S40683]], [[S40684]]) lifts unconditional linear absorption from m^2/log m to c(delta) (Jm)^2 / log2(2Jm) for W_m^(x)J tensor Q and uniformly to c'(delta) n^2 / log2(2n) for D^n_k tensor Q across all 1 <= k <= n-1, while single-block J = 1 stays at m^2/log m without [[S39784]].

## History

- 2026-11-23 created in round 59 by line 18 (uniformity in Psi).
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
