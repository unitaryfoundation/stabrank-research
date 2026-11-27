---
id: S39567
aliases: [S39567]
kind: theorem
title: tower-step slice transfer - if every term meeting a stabilizer bra b has (m - n_t) + r_t <= tau, a decomposition of W_m (x) Psi has at least E'(floor(m - 1 - log2 m), tau) terms; twists r_t are what block the AND case at a stall
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S38330, S39220, S39561]
assumes: []
concludes: []
related: [S38251, S39222, S39260, S38721, S39562, S39564]
proofs: [attacks/round60-skeleton-uncertainty/05-and-exponent.md]
referees: [attacks/round60-skeleton-uncertainty/10-referee-05.md]
superseded_by:
tags: [W-tower, slice, twist, AND, transfer, round60]
lean:
statement_sha: f2b78913eed090ba
---

## Statement

Let $C$ be a block of $m\ge2$ qubits, $O_C\subseteq\mathbb F_2^C$ its odd-weight vectors, $\Psi\ne0$ a vector on $R$, and $W_m\otimes\Psi=\sum_{t\in T}c_t\,t$ with stabilizer states $t$ supported in $O_C\times\mathbb F_2^R$. For each $t$ let $P_t$, $r_t$ be the $C$-projection of its support and its twist rank as in [[S38330]], and $n_t=|\{i:e_i\in P_t\}|$. Let $b$ be a stabilizer state on $R$ with $\langle b|\Psi\rangle\ne0$, and suppose $(m-n_t)+r_t\le\tau$ for every $t$ with $\langle b|_Rt\ne0$, where $\tau<w:=\lfloor m-1-\log_2m\rfloor$. Then $|T|\ge E'(w,\tau)$, with $E'$ as in [[S39561]].

## Description

Proof: $\langle b|_R(W_m\otimes\Psi)=\langle b|\Psi\rangle W_m$. By [[S38330]](b), $\langle b|_Rt$ is zero or a stabilizer state on $C$ supported on $P_t\cap\tau_t^{-1}(\Lambda)$; the image of $\tau_t$ has dimension $r_t$, so this has codimension $\le r_t$ in $P_t$. By [[S39220]], $P_t$ contains the odd part of $\mathbb F_2^{S_t}$, of dimension $n_t-1$, so its codimension in $O_C$ is at most $m-n_t$. Apply [[S39561]] with $A=O_C$, $d=m-1$, $|S|=m$.

Consequences.
- (a) NORM-BASED, from $E'(w,\tau)\ge E_\infty(w-\tau)=\Omega((w-\tau)^2/\log(w-\tau))$ (round 51, S9006): if $\tau\le\eta m$ with $\eta<1$ fixed, then $|T|\ge c((1-\eta)m)^2/\log m$. So a stall with such a decomposition has $\chi(\Psi)\gtrsim m^2/\log m$, far above the growth range $m^{4/3}$ of [[S39260]].
- (b) With $E_\infty(d)\ge cd^{2+\epsilon}$, such a stall is impossible in the window $\chi(\Psi)<m^{2+\epsilon'}$ ($\epsilon'<\epsilon$, $m$ large).
- (c) What a stall actually gives ([[S38251]](e)): near-fullness $n_t\ge(1-\eta)m$ for all but $17\Delta/\eta$ terms, and a *lower* bound $2^{r_t}\ge(1-\eta)^2/(\eta+\frac1m)$ on the twist. The hypothesis fails through the exceptional terms and through large twists.
- (d) Contrapositive: if $E_\infty(d)\ge2^{cd}$, every decomposition with $|T|<2^{c(w-\tau)}$ has a term with $(m-n_t)+r_t>\tau$. At tower heights $O(\log m)$, every optimal decomposition then has a term with $(m-n_t)+r_t\ge m-O(\log^2m)$, and "stalls have fat slices" is equivalent to "no stall" (the [[S38721]] pattern).

## Evidence

`attacks/round60-skeleton-uncertainty/05-and-exponent.md`, section 1.8.

## History

- 2026-11-23 created in round 60 by line 05.
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/10-referee-05.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
