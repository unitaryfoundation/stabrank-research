---
id: S39330
aliases: [S39330]
kind: lemma
title: absorbers of W_m under completely admissible maps - closure, heredity, factors, compression onto the full space (supersedes S39267)
status: proved
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S0300]
assumes: []
concludes: []
related: [S39267, S39260, S39261, S39262, S39268, S0302]
proofs: [attacks/round59-bk-star/18-uniformity-in-Psi.md, attacks/round59-bk-star/20-referee-18.md]
referees: []
superseded_by:
tags: [W-tower, uniformity, absorption, spanning-number, correction]
lean:
statement_sha: 26187cd30079d888
---

## Statement

Call $\Psi\ne0$ on a qubit set $R$ a $\delta$-absorber of $W_m$ if $\chi(W_m\otimes\Psi)<(1+\delta)\chi(\Psi)$. Call a linear map $F$ from the qubits $R$ to qubits $R'$ completely admissible if, for every qubit set $X$ disjoint from $R\cup R'$, $I_X\otimes F$ sends every stabilizer state on $X\cup R$ to a nonzero multiple of a stabilizer state on $X\cup R'$ or to $0$. Let $F$ be completely admissible.
- (a) If $\Psi$ is a $\delta$-absorber of $W_m$ and $\chi(F\Psi)=\chi(\Psi)$, then $F\Psi$ is a $\delta$-absorber of $W_m$.
- (b) If $\Psi$ is a $\delta$-absorber of $W_m$, then it is a $\delta$-absorber of $W_l$ for every $1\le l\le m$.
- (c) If $X$ and $Y$ are on disjoint qubit sets and $\chi(W_m\otimes X)\le(1+\delta_0)\chi(X)$, then $\chi(W_m\otimes X\otimes Y)\le(1+\delta_0)\chi(X)\chi(Y)$; hence $X\otimes Y$ is a $\delta$-absorber of $W_m$ whenever $\chi(X\otimes Y)>\frac{1+\delta_0}{1+\delta}\chi(X)\chi(Y)$.
- (d) If $Q$ is a subspace on $R$ with $F(Q)=\mathbb C^{\mathbb F_2^{R'}}$, then $\mathcal S(W_m\otimes\mathbb C^{\mathbb F_2^{R'}})\le\mathcal S(W_m\otimes Q)$.

## Description

Corrected form of [[S39267]]. That card assumes only that $F$ sends stabilizer states to stabilizer states or $0$. Its proofs of (a) and (d) apply $I_C\otimes F$ to stabilizer states on $C\cup R$, which that class does not allow: $F=\langle T|$ on one qubit qualifies (every scalar is a 0-qubit stabilizer state), yet $(I\otimes\langle T|)(|00\rangle+|11\rangle)=|0\rangle+e^{-i\pi/4}|1\rangle$. Whether S39267's Statement still holds for maps of rank $\ge2$ is not known (referee 20, §1.7).

Every composition of Cliffords, stabilizer ancillas, Pauli projections $\frac12(I\pm Q)$ and contractions with stabilizer bras is completely admissible. This includes every map the line uses: Cliffords and Pauli projections on $R$, computational contractions, the transfer map of [[S0302]], and the encoding $|x\rangle\mapsto|Lx\rangle$ (a CNOT circuit followed by $\sum_z\langle z|$).

Proofs.
- (a), (d): $I_C\otimes F$ is admissible by hypothesis, with $X=C$. It maps $W_m\otimes\Psi\mapsto W_m\otimes F\Psi$ and $W_m\otimes Q$ onto $W_m\otimes F(Q)$. Images of a spanning set are stabilizer states or $0$ and span the image.
- (b): $\langle0|^{\otimes(m-l)}$ on $m-l$ qubits of $C$ maps $W_m$ to $W_l$.
- (c): tensor an optimal decomposition of $W_m\otimes X$ with one of $Y$.

Uses (as in S39267).
- By (b), a $W_3^{\otimes b}$-absorber is a $W_3$-tower stall at height $b$.
- By (c), absorbing factors refute [[S39261]] only together with a near-multiplicativity lower bound, and by [[S39260]] an absorbing factor lies in the window.
- By (d), when $\mathcal S(Q)=\dim Q=2^{|R'|}$, a positive answer to [[S39268]] at $2^{|R'|}$ excludes linear absorption ([[S39262]]) on $Q$. So the dense generic space is the easiest to absorb *among dimension-tight subspaces that compress onto it*, not among all subspaces.
- Example: $m=2^\ell$, $Q=\mathcal W_j$, the span of the $|e_{i_1}\rangle\otimes\cdots\otimes|e_{i_j}\rangle$. The blockwise encoding $Le_i=\mathrm{bin}(i-1)$ maps $\mathcal W_j$ onto $\mathbb C^{m^j}$, and the tower $W_m^{\otimes j}$ to a multiple of $|{+}\rangle^{\otimes j\ell}$.

## Evidence

`attacks/round59-bk-star/18-uniformity-in-Psi.md` §1.1 (F2, F3), §1.6(b),(c), §1.7(iv); `attacks/round59-bk-star/20-referee-18.md` §1.7 (the gap, the counterexample to the step, the corrected class).

## History

- 2026-11-23 created in round 59 by referee 20 (of line 18) as the corrected form of S39267.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
