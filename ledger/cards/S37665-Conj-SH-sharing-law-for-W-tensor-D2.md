---
id: S37665
aliases: [S37665]
kind: conjecture
title: Conj SH(theta) sharing law - some optimal decomposition of W_a tensor D^b_2 has c a^(theta-1) chi(D^b_2) terms annihilated by one pair map on the W-block
status: stated
priority: parked
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S37661, S37666, S33303, S33306, S37664, S0622]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, product, sharing, open]
lean:
statement_sha: b6611744b307323f
---

## Statement

There are $\theta\in(\frac45,1]$ and $c_0>0$ with the following property. For all integers $4\le a\le b$, let $A$ be the $a$ qubits of $W_a$ in $W_a\otimes D^b_2$. Then some decomposition $T$ of $W_a\otimes D^b_2$ into $\chi(W_a\otimes D^b_2)$ stabilizer states, some pair $\{i,j\}\subseteq A$ and some map $M$, equal to $\langle00|_{ij}$ (restriction of qubits $i,j$ to $|0\rangle$) or to $\langle00|_{ij}\circ\frac12(I-\lambda Q)$ with $\lambda=\pm1$ and $Q$ a Hermitian Pauli operator whose $X$-part contains $i$ and $j$, satisfy $|\{t\in T:Mt=0\}|\ge c_0\,a^{\theta-1}\chi(D^b_2)$.

## Description

The structural statement that the R5 descent of [[S37661]] needs for the product law: one pair map shared by about $a^{\theta-1}\chi(D^b_2)$ terms of an optimal decomposition. It gives MW$(\theta)$ ([[S37666]]) and hence [[S0622]] ([[S37660]]). Product decompositions satisfy it with $\theta=1$ (one block Pauli $X_iX_j$ fixes the $\chi(D^b_2)$ terms with $A$-factor $|e_i\rangle+|e_j\rangle$), so it holds wherever the product decomposition is optimal.

Restatement check (`attacks/round57-layer-three/01-product-law.md`, Section 2). (1) With $T$ allowed to be any decomposition and the kill count replaced by "$|T|-|\{Mt=0\}|\le\chi(W_a\otimes D^b_2)-g$", the statement is equivalent to the increment law $\chi(W_a\otimes D^b_2)\ge\chi(W_{a-2}\otimes D^b_2)+g$ (the decomposition $\{t'\otimes|00\rangle\}\cup\{(|10\rangle+|01\rangle)\otimes|0\rangle\otimes s\}$ always has exactly $\chi(W_{a-2}\otimes D^b_2)$ survivors), i.e. a restatement of MW; requiring $T$ optimal makes it strictly stronger than that increment law and not implied by MW. (2) No size hypothesis on $T$; not vacuous: a term with $A$-support $\{0,e_i\}$ is annihilated by no pair map. (3) By [[S37664]](b), the same statement with $W_b$ in place of $D^b_2$ would give $\chi(W_m\otimes W_m)\ge m^{1+\theta}$; a proof must use a property of $D^b_2$ that $W_b$ lacks. The obstacle: in the hypothetical cluster forest (all terms with $A$-projection about $\sqrt{\chi(D^b_2)}$, unit slices Pauli-twisted differently per term) no pair map kills more than about $\sqrt{\chi(D^b_2)}$ terms, and no known constraint excludes it.

## Evidence

`attacks/round57-layer-three/01-product-law.md`, Section 2 (and 1.6 for the ideas tried).

## History

- 2026-11-23 created in round 57 by line 01 (product law).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
