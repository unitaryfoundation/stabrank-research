---
id: S34640
aliases: [S34640]
kind: lemma
title: chi_sub of (|0> + 2|1>) tensor C^4 is 7 with an explicit family, chi_sub(phi tensor C^2) = 4 for qubits with trivial Clifford stabilizer, and chi_sub(W_3 tensor C^4) >= 7
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S33460, S34430]
related: [S34641, S34642, S34645, S33623]
proofs: [attacks/round52-first-rungs/65-tau3-four.md]
referees: [attacks/round52-first-rungs/72-referee-65.md]
superseded_by:
tags: [pencil, W-state, subspace-rank, magic-qubit]
lean:
statement_sha: 93753b8df28ae4a2
---

## Statement

Let $\phi$ be a qubit vector whose ray is not a stabilizer ray and is fixed by no nontrivial one-qubit Clifford (for instance $\phi=|0\rangle+2|1\rangle$ or $\phi=|0\rangle+(-1+i)|1\rangle$). Then $\chi_{\rm sub}(\phi\otimes\mathbb C^2)=4$ and $\chi_{\rm sub}(\phi\otimes\mathbb C^4)\ge7$, where $\mathbb C^{2^k}$ is the full space of $k$ qubits. For $\phi=|0\rangle+2|1\rangle$, $\chi_{\rm sub}(\phi\otimes\mathbb C^4)=7$: with $z_0=|00\rangle$, $z_1=|01\rangle-|10\rangle$, $z_2=|01\rangle-|11\rangle$ and $s_\star=|0\rangle(|00\rangle+|11\rangle)+|1\rangle(|01\rangle+|10\rangle)$, the seven stabilizer states $|i\rangle\otimes z_k$ ($i\in\{0,1\}$, $k\le2$) and $s_\star$ span a space containing $\phi\otimes\mathbb C^4$. Finally, with $h=|01\rangle+|10\rangle+|11\rangle$, $\chi_{\rm sub}(h\otimes\mathbb C^4)\ge7$, i.e. $\chi_{\rm sub}(W_3\otimes\mathbb C^4)\ge7$.

## Description

Hand computation. $\chi_{\rm sub}(\phi\otimes\mathbb C^2)\le3$ would make a hyperplane $(\psi\otimes w)^\perp$, $\psi\perp\phi$, stabilizer-spanned; its stabilizer states have $2\times2$ matrix $S$ with $S\bar w\in\mathbb C\phi$; products contribute at most $\mathbb C^2\otimes w^\perp$ (only if $w$ is a stabilizer state), and full-rank $S$ (Cliffords) at most one ray, since $S'S^{-1}$ would fix the ray $\phi$. For $\phi\otimes\mathbb C^4$: Pauli projections on the two-qubit factor map it onto $\phi\otimes\mathbb C^2$ ($\mathrm{ex}=2$), and every stabilizer state on $1+2$ qubits has a nontrivial local stabilizer on the two-qubit factor, so it is killed by one of them; [[S34430]](b) gives excess $\ge3$. The explicit family spans the hyperplane $\{S:(2,-1)\,S\,h=0\}$; it works because $h^\perp$ is spanned by stabilizer states and $\Pi^+_{XX}h$ is the qubit $(1,2)$ in the code $E_+(XX)$. The last claim: $\Pi^+_{XX}$ on the $h$ factor maps $h\otimes\mathbb C^4$ onto a Clifford image of $(|0\rangle+2|1\rangle)\otimes\mathbb C^4$.

Use: in the reduced form of $\tau_3(4)$, $\Pi_{X^{111}}$ maps the pencil isomorphically onto $h\otimes\mathbb C^4$, so the map has excess $\ge3$ and kills no term at a $+1$ step; composed with $L'$-projections it gives the rule N1 of [[S34641]]. Also shows that the projection route alone cannot prove $\tau_3(4)=8$: it stops at $7$. Whether $\chi_{\rm sub}(W_3\otimes\mathbb C^4)$ is $7$ or $8$ is not decided.

## Evidence

`attacks/round52-first-rungs/65-tau3-four.md`, Lemma 65.2.

## History

- 2026-11-22 created in round 52 by line 65.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/72-referee-65.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
