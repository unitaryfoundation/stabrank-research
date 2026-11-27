---
id: S38017
aliases: [S38017]
kind: proposition
title: survivor separation - in a decomposition of W_a (x) Psi the pair-map survivors at p split into localized terms (killed by <00|_p) and straddlers; the increment chi(W_a Psi) - chi(W_(a-2) Psi) is at least chi(Psi) minus the straddlers of any pair in any optimal decomposition
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S37661]
assumes: []
concludes: []
related: [S37911, S37941, S37942, S38015, S38016, S33306]
proofs: [attacks/round57-layer-three/11-layer-induction.md]
referees: [attacks/round57-layer-three/16-referee-11.md]
superseded_by:
tags: [W-state, product, sharing, pair-map, increment-law, layer-induction]
lean:
statement_sha: 96322abcd87fb548
---

## Statement

Let $\Psi\ne0$ be a vector on $R$, $A$ a disjoint block of $a\ge3$ qubits, $T$ a finite set of stabilizer states on $A\cup R$ whose span contains $W_a\otimes\Psi$, and $p=\{i,j\}\subseteq A$. For $t\in T$ let $P_t$ be the projection to $\mathbb F_2^A$ of the support of $t$, and put $L_p=\{t:P_t\cap\{e_i,e_j\}\ne\emptyset,\ P_t\cap\{x:x_i=x_j=0\}=\emptyset\}$ and $B_p=\{t:P_t\cap\{e_i,e_j\}\ne\emptyset,\ P_t\cap\{x:x_i=x_j=0\}\ne\emptyset\}$. Then $|L_p|+|B_p|\ge\chi(\Psi)$, every $t\in L_p$ satisfies $\langle00|_{ij}t=0$, and $|T|\ge\chi(W_{a-2}\otimes\Psi)+|L_p|$. In particular, if $|T|=\chi(W_a\otimes\Psi)$, then $\chi(W_a\otimes\Psi)-\chi(W_{a-2}\otimes\Psi)\ge\chi(\Psi)-|B_p|$.

## Description

Proof. $(\langle10|_{ij}+\langle01|_{ij})\otimes\langle0^{A\setminus p}|$ sends $W_a\otimes\Psi$ to $2\Psi$ and each $t$ to a stabilizer state or $0$, nonzero only if $P_t$ meets $\{e_i,e_j\}$; the images span $\Psi$. $\langle00|_{ij}t$ is supported on the part of the support with $x_i=x_j=0$, empty for $t\in L_p$; $\langle00|_{ij}(W_a\otimes\Psi)=W_{a-2}\otimes\Psi$, and the nonzero images span it.

The user's pair-map idea in exact form: the $\langle\psi_{ij}|$-survivors ($\psi=|10\rangle+|01\rangle$) number at least $\chi(\Psi)$; those localized at $p$ are all removed by one move; the straddlers $B_p$ (survivors whose $A$-support also has a point with $x_i=x_j=0$) are the loss. Product decompositions over a perfect matching containing $p$, and the split decomposition at $p$, have $B_p=\emptyset$ (increment $\chi(\Psi)$ when optimal). In the spread decompositions of [[S38015]] at layer $k$ ($A$ the last block), $|L_p|\in\{0,(m/2)^{k-2}\}$ while $|L_p|+|B_p|\approx2(m/2)^{k-1}$: a loss factor $m/2$ at every layer. With $T$ arbitrary the bound is the increment law restated (split decompositions); with $T$ optimal, "some optimal $T$ and pair with few straddlers" is a special case of the ESM-type hypothesis of [[S37941]] (kills of $\langle00|_{ij}$ are drops), not a new target. Straddlers can be removed only through a shared Pauli ([[S38016]]).

## Evidence

`attacks/round57-layer-three/11-layer-induction.md`, §1.6 (Proposition S).

## History

- 2026-11-23 created in round 57 by line 11 (layer induction).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/16-referee-11.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
