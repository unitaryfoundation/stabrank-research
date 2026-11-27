---
id: S37344
aliases: [S37344]
kind: lemma
title: a shared block Pauli fixing a whole decomposition of a vector vanishing on Y_B forces a two-point block inflation, so every optimal term has block projection one and whole-vector paddings never reach block projection two
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round56-milestone
uses: [S0001, S36862]
assumes: []
concludes: []
related: [S37061, S37062, S37105, S37342, S37343, S37102]
proofs: [attacks/round56-milestone/03-canonical-choice.md]
referees: [attacks/round56-milestone/07-referee-03.md]
superseded_by:
tags: [padding, Pauli, inflation, W-state, second-layer]
lean:
statement_sha: 2036a87aabc4492d
---

## Statement

Let $B$ be a coordinate set, $\phi\ne0$ with $\phi(x)=0$ whenever $|x_B|\ge2$, and $Q$ a Hermitian Pauli whose $X$-part $v$ has $|v_B|\ge2$. If $Q$ fixes every term of a decomposition $T$ of $\phi$, then $v_B=e_i+e_k$ for some $i\ne k\in B$, $\phi$ is supported on $\{x:x_B\in\{e_i,e_k\}\}$, and $\phi=C^{-1}(s\otimes\phi_1)$ with $s=|e_i\rangle+c|e_k\rangle$ on $B$ and $C$ a controlled-Pauli Clifford controlled by qubit $k$. If $T$ is optimal, every $u\in T$ has $\dim\pi_B(A_u)=1$. Consequently, if $t$ is a top term of an optimal decomposition $T$ of $\phi$ with $\dim\pi_B(A_t)\ge2$ and $P\subseteq T\setminus\{t\}$ pads $t$ with a Pauli fixing $t$ and $P$ whose $X$-part has at least two ones in $B$, then $P\ne T\setminus\{t\}$ and some term outside $\{t\}\cup P$ is not fixed by that Pauli.

## Description

$Q\phi=\phi$ gives $|\phi(x+v)|=|\phi(x)|$; both $x$ and $x+v$ must have $|\cdot_B|\le1$, so $|v_B|=2$; the two halves of $\phi$ differ by the non-$B$ part of $Q$, undone by $C$; S36862 makes optimal decompositions of $s\otimes\phi_1$ inflations. Meaning: the mechanism of S37061 (a top term in the zero set of the whole vector, inflated by S36862) yields only vectors that do not vanish on $Y_B$ or have block projection $1$; it does not obstruct S37105 in the vanishing setting, and any obstruction there is a proper sub-sum. Not norm-based.

## Evidence

`attacks/round56-milestone/03-canonical-choice.md`, Section 1.5 (Lemma 4, Corollary 5).

## History

- 2026-11-23 created in round 56 by line 03.
- 2026-11-23 adopted into the ledger from round 56 (`attacks/round56-milestone/`); refereed by attacks/round56-milestone/07-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
