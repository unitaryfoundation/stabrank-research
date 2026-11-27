---
id: S4042
aliases: [S4042]
kind: theorem
title: Free-cone coordinate subcube carries the exact smaller Dicke layer and promotes its closure to full support
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S0004, S2560]
assumes: []
concludes: []
related: [S2884, S3888, S3223]
proofs: [attacks/round31-argon/30-telescoping-coset-hub-elimination.md#sec-4, attacks/round35-repair/referee-X2.md]
referees: [attacks/round36-referee/referee-N89.md]
superseded_by:
tags: [round35, Dicke, free-cone, coordinate-subcube, self-reduction]
lean:
statement_sha: 5cd31af3faf2e4a3
---

## Statement

Let $\mathbf 1_{\Lambda_k^n}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$ be an exact stabilizer decomposition on $\mathbb F_2^n$ ($n\ge k\ge2$), and let $T\subseteq[M]$ be nonempty with $0\in A_T=\bigcap_{l\in T}A_l$ and $s_0:=|C_0(A_T)|\ge k$. Put $\mathcal Q_T:=\mathbb F_2^{C_0(A_T)}\times\{0\}_{[n]\setminus C_0(A_T)}\subseteq A_T$, $\mathrm{cl}_{\mathrm{fc}}(T):=\{l\in[M]:0\in A_l,\ C_0(A_T)\subseteq C_0(A_l)\}$, $F_{\mathrm{full}}(G):=\{l\in[M]:G\subseteq A_l\}$ for a flat $G$, and $\mathcal A(\mathcal Q_T):=\{l:A_l\cap\mathcal Q_T\ne\emptyset\}$. Then:

- under $\mathcal Q_T\cong\mathbb F_2^{s_0}$, $\mathbf 1_{\Lambda_k^n}|_{\mathcal Q_T}=\mathbf 1_{\Lambda_k^{s_0}}$;
- $T\subseteq F_{\mathrm{full}}(A_T)\subseteq\mathrm{cl}_{\mathrm{fc}}(T)=F_{\mathrm{full}}(\mathcal Q_T)$;
- every $l\in\mathcal A(\mathcal Q_T)\setminus\mathrm{cl}_{\mathrm{fc}}(T)$ has $A_l\cap\mathcal Q_T\subsetneq\mathcal Q_T$, $C_0^{\mathcal Q_T}(A_l\cap\mathcal Q_T)=C_0(A_l)\cap C_0(A_T)=C_0(A_{T\cup\{l\}})$ and $s_{\max}^{\mathcal Q_T}(A_l\cap\mathcal Q_T)\le s_{\max}(A_l)$.

## Description

Clause (1) of S2884, which stands (`attacks/round35-repair/referee-X2.md`). S2884 is refuted for clause (3). Its clause (2) is not carded again: S3888 has the sharper form with $\psi_*$ and states $M=\chi(D^n_k)$ explicitly.

The card is also the definition of $\mathcal Q_T$ and $\mathrm{cl}_{\mathrm{fc}}(T)$ for S3888 and S3223.

Proof: a point $(y,0)$ has weight $|y|$. A piece contains $\mathcal Q_T$ iff $0\in A_l$ and $e_i\in\mathrm{dir}(A_l)$ for $i\in C_0(A_T)$ (S2560(1)). For active $l$, $\mathrm{dir}(A_l\cap\mathcal Q_T)=\mathrm{dir}(A_l)\cap\mathbb F_2^{C_0(A_T)}$, so the cone is the meet of S2560(2), and each non-zero column class of $A_l\cap\mathcal Q_T$ lies inside a non-zero column class of $A_l$.

## Evidence

- `attacks/round31-argon/30-telescoping-coset-hub-elimination.md`, Theorem 4.1(1) and its proof.
- `attacks/round35-repair/referee-X2.md`, section S2884: (1) checked line by line.

## History

- 2026-10-30 created in round 35 by agent W3-B, successor of S2884(1).
- 2026-10-30 attacks/round36-referee/Z4-report.md: the proof uses S2560(1) and the weight of $(y,0)$; route 30 section 4 names S2568 only in a prose list.
- 2026-10-30 Defines $F_{\mathrm{full}}$ itself and its proof never invokes S2881, attacks/round36-referee/Z9-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N89.md`): Correct. All three clauses follow from weight of $(y,0)$, $\mathcal Q_T\subseteq A_l$ iff $0\in A_l$ and $e_i\in\mathrm{dir}(A_l)$, and S2560(2); $A_{T\cup\{l\}}\ne\emptyset$ since $l$ meets $\mathcal Q_T$. |
- 2026-10-31 Per attacks/round36-referee/referee-N89.md, S1640 is not needed directly and is reached only through S2560.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
