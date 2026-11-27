---
id: S36862
aliases: [S36862]
kind: lemma
title: inflation - tensoring a local padding with a stabilizer state keeps it a profile-minimal optimal padded decomposition, with any block projection and a shared block-directed Pauli
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S0316, S36991]
assumes: []
concludes: []
related: [S36863, S36864, S36476, S36822, S36781]
proofs: [attacks/round55-beyond-linear/12-padding-adversary.md]
referees: [attacks/round55-beyond-linear/16-referee-12.md]
superseded_by:
tags: [padding, barrier, local-cap, tensor, second-layer]
lean:
statement_sha: 7e6b34e3f9fd0ecc
---

## Statement

Call $(h,S,t)$ a local padding if $S$ is an optimal decomposition of the vector $h$ whose dimension profile is lexicographically minimal among optimal decompositions of $h$, $t\in S$ has maximal support dimension in $S$, and $h$ vanishes on $A_t$. If $(h_0,S_0,t_0)$ is a local padding and $s$ is a stabilizer state on $m$ new qubits $B$ with $\dim A_s=D$, then $(h_0\otimes s,\{u\otimes s:u\in S_0\},t_0\otimes s)$ is a local padding with $|S|$ unchanged and $\dim\pi_B(A_{t_0\otimes s})=D$. Every $I\otimes Q$ with $Q\in\mathrm{Stab}(s)$ fixes every term, and for $s=|+\rangle^{\otimes m}$ ($m\ge2$) some of them have two $X$-ones in $B$; the relative phases of the terms on $A_{t_0\otimes s}$ are those of $S_0$, so for $D$ large the padding is an aligned prefix in the sense of case (B) of S36473.

## Description

Proof: $\chi(h_0\otimes s)=\chi(h_0)$ (bra $I\otimes\langle s|$); by S36860(e) every term of every optimal decomposition of $h_0\otimes s$ is fixed by $I\otimes\mathrm{Stab}(s)$, hence of the form $w_0\otimes s$, so optimal decompositions and their profiles correspond (shift by $D$). Consequence: the hypothesis "block projection $\ge p_0(r_0)$" of S36476 and of S36822, and the shared Pauli of S36822, cannot be used by any argument that reads only the padded sub-sum; such an argument must exclude local paddings altogether (S36863, S36864). Inflation does not preserve the vanishing of a vector on $\{|x_B|\ge2\}$ with a growing block, which is the hypothesis line 10's S36781 uses instead.

## Evidence

`attacks/round55-beyond-linear/12-padding-adversary.md`, Section 1.3 (Lemma 3) and 1.5(b).

## History

- 2026-11-22 created in round 55 by line 12.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/16-referee-12.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
