---
id: S33002
aliases: [S33002]
kind: lemma
title: two-coordinate fold lemma for W - folds t -> t_00 + mu P t_11 map W_m to W_(m-2) and kill at most e+1 terms, uniformly in dimension
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030, S0031, S0373]
assumes: []
concludes: []
related: [S0316, S32865, S32869]
proofs: [attacks/round52-first-rungs/09-w-stability-proof.md]
referees: [attacks/round52-first-rungs/22-referee-09.md]
superseded_by:
tags: [W-state, technique, peel, obstruction]
lean:
statement_sha: 7dc953e5cbd6f16f
---

## Statement

For a vector $t$ on $m$ qubits, coordinates $i\ne i'$ and $\alpha,\beta\in\{0,1\}$, let $t_{\alpha\beta}$ be its slice at $x_i=\alpha$, $x_{i'}=\beta$. For a Pauli operator $P$ on the remaining $m-2$ qubits and $\mu\in\{0,\pm1,\pm i\}$ put $\varphi(t)=t_{00}+\mu Pt_{11}$. Then: (1) $\varphi$ maps stabilizer states to stabilizer states or $0$, and $\varphi(\mathbf 1_{E_m})=\mathbf 1_{E_{m-2}}$; (2) if $T$ is a finite set of stabilizer states with $W_m\in\operatorname{span}T$ and $e=|T|-\lceil m/2\rceil$, then $|T|$ minus the number of distinct rays in $\varphi(T)\setminus\{0\}$ is at most $e+1$; (3) if $t$ is a stabilizer state with $t_{00}\ne0\ne t_{11}$, then exactly $2^{m-2}$ of the $4^{m-1}$ maps $\varphi$ with $\mu\ne0$ satisfy $\varphi(t)=0$.

## Description

The peel of [[S0031]]/[[S0030]] written on $W_m$ itself. It is a Pauli projector with $X$-part through $i,i'$ followed by the restriction $x_i=x_{i'}=0$; all four phases $\mu$ come from $X_iX_{i'}\otimes P$ and $X_iZ_iX_{i'}\otimes P$ with signs. Corollaries: at most $e+1$ terms lie in $\{x_i\ne x_{i'}\}$; no $e+2$ terms share a signed stabilizer element with nonzero $X$-part; at excess $0$ kill sets are disjoint. At excess $0$, any non-point term can be peeled alone. Item (3) shows that uniformly random folds are dimension-blind. Together these show that steering the induction cannot by itself force low-dimensional terms, which is the obstruction recorded for [[S32865]].

## Evidence

`attacks/round52-first-rungs/09-w-stability-proof.md`, Section 1.3 (Lemma F and Corollaries a-d).

## History

- 2026-11-21 created in round 52 by line 09.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/22-referee-09.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
