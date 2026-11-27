---
id: S38131
aliases: [S38131]
kind: proposition
title: Pauli-projected pair moves kill wide terms - for P with X-part e_i + e_j on block C, <00|_ij (I - eps P)/2 is an admissible length-2 move on Phi (x) W_c that kills every eps P-fixed term, and such terms can meet three slices of C, also in product-count decompositions of W_a (x) W_b (x) W_c
status: proved
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S37941]
assumes: []
concludes: []
related: [S37973, S37881, S37942, S37971, S38130, S0318, S0321]
proofs: [attacks/round57-layer-three/14-referee-10.md]
referees: []
superseded_by:
tags: [third-layer, W-state, move, sharing, Pauli-projection, barrier-correction]
lean:
statement_sha: 120c3fe300d1e911
---

## Statement

Let $\Phi\ne0$ be a vector on a qubit set $S$, $C$ a disjoint block of $c\ge2$ qubits, $\phi_c=\Phi\otimes W_c$, $\{i,j\}\subseteq C$, $P$ a Hermitian Pauli operator on $S\cup C$ whose $X$-part restricted to $C$ is $e_i+e_j$, $\epsilon=\pm1$, and $M_P=\langle00|_{ij}\,\tfrac12(I-\epsilon P)$.
(a) $M_P\phi_c=\frac12\phi_{c-2}$, with $C\setminus\{i,j\}$ as the new block; so $M_P$ is an admissible move of length $2$ in the sense of [[S37941]].
(b) $M_Pt=0$ for every stabilizer state $t$ with $Pt=\epsilon t$.
(c) For distinct $i,j,k\in C$ let $u_{ijk}$ be the stabilizer state on $C$ with amplitude $1$ at $e_i,e_j,e_k,e_i+e_j+e_k$ and $0$ elsewhere. Then $X_iX_ju_{ijk}=u_{ijk}$, and $\langle e_l|_Cu_{ijk}\ne0$ iff $l\in\{i,j,k\}$. So for every stabilizer state $s$ on $S$, $s\otimes u_{ijk}$ meets three slices of $C$ and is killed by $M_{X_iX_j}$ with $\epsilon=1$.
(d) Let $c\ge3$ be odd, $\Phi=W_a\otimes W_b$, $P_A,P_B$ decompositions of $W_a,W_b$ into $\lceil a/2\rceil$, $\lceil b/2\rceil$ pair states and at most one basis state, and $R$ the pair states $|e_x\rangle+|e_y\rangle$ of a perfect matching of $C\setminus\{i,j,k\}$ together with $\frac12u_{ijk}$ and $\frac12v_{ijk}$, $v_{ijk}=CZ_{ij}u_{ijk}$. Then $\{p\otimes q\otimes r\}$ over $P_A\times P_B\times R$ is a decomposition of $\phi_c$ into $\lceil a/2\rceil\lceil b/2\rceil\lceil c/2\rceil$ stabilizer states, and $M_{X_iX_j}$ kills its $\lceil a/2\rceil\lceil b/2\rceil$ terms with $C$-factor $u_{ijk}$, each of which meets three slices of $C$.

## Description

Proof. (a) Write $\phi_c=\phi_{c-2}\otimes|00\rangle_{ij}+\Phi\otimes|0^{c-2}\rangle\otimes(|01\rangle+|10\rangle)_{ij}$. On the qubits $i,j$, $P$ acts as $X_iX_j$ times a diagonal phase, sending $|00\rangle$, $|01\rangle$, $|10\rangle$ to multiples of $|11\rangle$, $|10\rangle$, $|01\rangle$; so $\langle00|_{ij}P\phi_c=0$ and $M_P\phi_c=\frac12\langle00|_{ij}\phi_c=\frac12\phi_{c-2}$. $M_P$ is a Pauli projector followed by two basis contractions. (b) $\frac12(I-\epsilon P)t=0$. (c) The support $\{e_i,e_j,e_k,e_i+e_j+e_k\}$ is the odd-weight coset on $\{i,j,k\}$, an affine $2$-flat, with constant phase; $x\mapsto x+e_i+e_j$ permutes it. (d) $\frac12(u_{ijk}+v_{ijk})=|e_i\rangle+|e_j\rangle+|e_k\rangle$ (the sign of $v$ is $(-1)^{x_ix_j}$, $-1$ only at $e_i+e_j+e_k$), so $R$ sums to $W_c$ with $\frac{c-3}2+2=\lceil c/2\rceil$ terms; the product sums to $\phi_c$; apply (c).

Meaning. [[S37973]](c) is correct as stated: a term killed by the bare contraction $\langle00|_{ij}$ is narrow ($J_t\subseteq\{i,j\}$). But the moves of the descent [[S37941]] include Pauli projectors, and line 10's Section 1.4 and the Description of S37973 extended the dichotomy to "any pair move" ("terms with $|J_t|\ge3$ are never killed by any pair move"; "ESM would have to come from merges among wide terms or from a minority of narrow terms"). That extension is false: the kills of $M_P$ are exactly the $\epsilon P$-fixed terms, i.e. SH-type sharing on block $C$ ([[S37881]]; by [[S37971]](a) an $X$-type symmetric optimal summand), and those terms may be wide. In (d), if $\chi(W_a\otimes W_b\otimes W_c)=\lceil a/2\rceil\lceil b/2\rceil\lceil c/2\rceil$ the decomposition is optimal and has an admissible length-$2$ move killing $\lceil a/2\rceil\lceil b/2\rceil$ terms meeting three slices each. (Its local model is the $(3,3)$ identity [[S0318]], [[S0321]]: $W_3=\frac12(u+v)$.) So "wide versus narrow" decides only $\langle00|_{ij}$-kills; for ESM the relevant split is "fixed by a pair Pauli of $C$ or not", plus merges. The regime statement of [[S37973]](d) (mean slice multiplicity $\ge m^{1/5-\epsilon-o(1)}$ when $\chi(W_m^{\otimes3})\le m^{2+\epsilon}$) therefore does not exclude large kill counts.

## Evidence

`attacks/round57-layer-three/14-referee-10.md`, Section 1.4 (referee of line 10).

## History

- 2026-11-23 created in round 57 by the referee of line 10 (file 14), correcting the narrow/wide consequence drawn in `10-exchange-sharing.md` Section 1.4 and the Description of S37973.
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
