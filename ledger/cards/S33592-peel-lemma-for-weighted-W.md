---
id: S33592
aliases: [S33592]
kind: lemma
title: peel lemma - any Z-odd stabilizer state can be killed by a Pauli projector and at most two restrictions that keep a weighted W state of width f a weighted W state of width >= f - 2; N states cost rank at most N
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0317, S0373]
related: [S0030, S0031, S33065, S33593]
proofs: [attacks/round52-first-rungs/32-two-sided-products.md]
referees: [attacks/round52-first-rungs/37-referee-32.md]
superseded_by:
tags: [W-state, technique, lower-bound]
lean:
statement_sha: ab89585bccad3567
---

## Statement

Call $\omega=\sum_{i\in F}\alpha_i|e_i\rangle$ on $m$ qubits with all $\alpha_i\ne0$ a weighted $W$ state of width $|F|$. Let $s$ be a stabilizer state on the same qubits with $Z^{\otimes m}s=-s$. There is a linear map $\Phi$, equal to $\frac12(\mathbb 1-\sigma)$ for a Hermitian Pauli $\sigma$ commuting with $Z^{\otimes m}$ (or to $\mathbb 1$), followed by restriction of one or two qubits to $|0\rangle$, such that $\Phi s=0$, $\Phi\omega$ is a weighted $W$ state of width at least $|F|-2$ on the remaining qubits, and $\Phi$ maps every stabilizer state $t$ with $Z^{\otimes m}t=-t$ to $0$ or to a multiple of a stabilizer state that is $Z$-odd on the remaining qubits. Consequently, for any such states $s_1,\dots,s_N$ there is a composition $\Phi$ of at most $N$ such maps with $\Phi s_i=0$ for all $i$ and $\chi(\Phi W_m)\ge\lceil m/2\rceil-N$.

## Description

Line 32, Lemma 3. Cases: a basis state $|y\rangle$ ($y$ odd) is killed by restricting a coordinate with $y_k=1$; otherwise take $\sigma=\epsilon X^uZ^v$ in the stabilizer group of $s$ with $X$-part $u\ne0$ (even, as the support lies in the odd strings). If $u=e_k+e_l$, restricting $y_k=0$ leaves $\frac12(\sum_{i\ne k}\alpha_i|e_i\rangle-\epsilon(-1)^{v_k}\alpha_k|e_l\rangle)$; if $|u|\ge4$, restricting two coordinates of $u$ removes all translated points. Width loss $\le2$ per step; the rank bound is [[S0317]] at $k=1$. This is the peel step of [[S0030]] made explicit for weighted $W$ states, in the form needed to kill chosen states one after another; [[S33065]] (i) uses the one-step rank statement.

## Evidence

`attacks/round52-first-rungs/32-two-sided-products.md`, Section 1.3 (Lemma 3 and the iteration).

## History

- 2026-11-22 created in round 52 (wave 3) by line 32.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/37-referee-32.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
