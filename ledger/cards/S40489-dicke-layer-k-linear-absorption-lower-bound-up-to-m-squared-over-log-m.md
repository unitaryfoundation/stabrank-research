---
id: S40489
aliases: [S40489]
kind: theorem
title: Dicke layer-k linear-absorption lower bound up to m squared over log m for every fixed k and every subspace Q
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0300, S2306, S2321, S39561, S39720, S40484]
assumes: []
concludes: []
related: [S39268, S39784, S40485, S40486, S40487]
proofs: [attacks/round62-dicke-beyond-32-25/03-beating-n2-extent-leverage-and-tower.md]
referees: [attacks/round62-dicke-beyond-32-25/05-referee-03.md]
superseded_by:
tags: [Dicke, general-k, spanning-number, linear-absorption, lower-bound, NORM-BASED, round62]
lean:
statement_sha: 57948cc473c1e0cb
---

## Statement

Fix an integer $k\ge1$ and $\delta\in(0,\frac12)$, and put $\eta:=\frac{\delta}{1-\delta}\in(0,1)$ and $\alpha_k:=(1-\eta)^{1/k}=\big(\frac{1-2\delta}{1-\delta}\big)^{1/k}\in(0,1)$. Let $m\ge2k+2$, $R$ any finite qubit set, $Q\subseteq\mathbb C^{\mathbb F_2^R}$ a subspace of dimension $D=\dim Q\ge1$, and $\mathcal S(D^m_k\otimes Q)=D+\Delta$.
- (a) (Non-NORM-BASED.) Put $w_0:=\lfloor m-1-\log_2\binom mk\rfloor$ and $\tau_1:=\lfloor(1-\alpha_k)m\rfloor+k+\lfloor\log_2(\Delta+1)\rfloor$. If $\Delta<\delta D$ and $\tau_1<w_0$, then
  $$\Delta+1\ \ge\ E'(w_0,\tau_1)\ \ge\ E_\infty(w_0-\tau_1).$$
- (b) (NORM-BASED.) Put $B_k(m):=\alpha_k m-\log_2\binom mk-k-2\log_2 m-2$. Whenever $B_k(m)\ge1$,
  $$\mathcal S(D^m_k\otimes Q)\ \ge\ D+\min\left\{\lceil\delta D\rceil,\ \left\lceil\frac{B_k(m)^2}{32\log_2(2m)}\right\rceil-1\right\}.$$
  In particular, for every fixed $k\ge1$ and $\delta\in(0,\frac12)$, $\mathcal S(D^m_k\otimes Q)\ge(1+\delta)\dim Q$ unconditionally for all $\dim Q\le c(\delta,k)m^2/\log_2(2m)$ and all sufficiently large $m$; and under E-AND$_A$ ([[S39784]]), for all $\dim Q<m^{2+\epsilon}$ ($\epsilon<\min(1,A-2)$).

## Description

Extends fat-kernel extraction and the $m^2/\log m$ linear-absorption lower bound ([[S40485]]–[[S40487]]) from $W_m=D^m_1$ to every fixed Dicke layer $D^m_k$. Uses the elementary flat-intersection bound $|P\cap\Lambda_k|\le\sum_{j=0}^k\binom{\dim P}{j}\le\binom{\dim P+k}{k}$ to force $\dim P_t>\alpha_k m-k$ for every fat term meeting $>(1-\eta)\binom mk$ weight-$k$ strings, extracts $\le\Delta+1$ fat terms spanning $D^m_k\otimes\Psi$ ($\Psi\ne0$), isolates one weight-$k$ point on a $w_0$-flat $D_0\subseteq O^{(k)}_C$ as in [[S39561]], and runs the twist-free frame-averaging steps 2–6 of [[S39720]] on $D_0\times\mathbb F_2^R$. Clause (b) is NORM-BASED via [[S40484]](b).

## Evidence

- `attacks/round62-dicke-beyond-32-25/03-beating-n2-extent-leverage-and-tower.md` §1.5 (Theorem 10).

## History

- 2026-11-25 created in round 62 by line 03.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
