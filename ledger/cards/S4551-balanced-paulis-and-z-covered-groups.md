---
id: S4551
aliases: [S4551]
kind: theorem
title: Balanced Paulis and Z-covered groups on T^n - the two sides are Clifford images, and a covered generator costs at most two qubits, not a factor 2
status: refereed
priority: high
date: 2026-10-31
round: attacks/round40-conditioning
uses: [S0001, S0040, S2300, S4550]
assumes: []
concludes: []
related: [S2301, S0002, S0016, S3601]
proofs: [attacks/round40-conditioning/M02-note.md]
referees: [attacks/round40-conditioning/referee-U03.md]
superseded_by:
tags: [T-state, Pauli-spectrum, Clifford-symmetry, extent, round40]
lean:
statement_sha: 0ccabff0414da2fa
---

## Statement

Let $v=T^{\otimes n}$, $F=\cos^2(\pi/8)$, $A_j=(X_j+Y_j)/\sqrt2$, $P_g=\frac{I+g}2$, $Q_g=\frac{I-g}2$. Then $A_j$ is a Clifford with $A_jv=v$. (1) If a signed Pauli $g$ has letter $Z$ at qubit $j$, then $\|Q_gv\|^2=\frac12$, $Q_gv=A_jP_gv$, $\chi(P_gv)=\chi(Q_gv)$, and $\xi(v)\le4\xi(Q_gv)$. (2) Let $A$ be a group as in S4550 with $|A|=2^a$, and $J$ a set of qubits such that every nonidentity element of $A$ has letter $Z$ at some qubit of $J$. Then $|J|\ge a$, $\|P_Av\|^2=2^{-a}$, every such group $H\supseteq A$ has $\|P_Hv\|^2\le2^{-a}F^{\log_2|H|-2|J|}$, and with $w=P_Av$ one has $F_S(w/\|w\|)\le F^{n-2|J|}$ and $F^{-(n-2|J|)}\le\xi(w)/\|w\|^2\le F^{-n}$. Here $F_S$ is the stabilizer fidelity of S0040. For $A=\langle Z_1Z_2\rangle$, $J=\{1\}$ the left inequality is an equality.

## Description

What actually happens on $T$ through the tree of generators. The expectation of a Pauli is $\pm2^{-\mathrm{wt}/2}$ if it has no letter $Z$, and $0$ otherwise. For balanced $g$ the term $v_+$, which keeps a list of length $t$, is the Clifford image of $v_-$, so it has rank at most $t-r$ too, and the code term $D$ of S2301(1) disappears. The cost of a covered generator lies in $[1,F^{-2}]$ in geometric mean, where S2301 charges $2$. So the factor $2$ is not the true cost. The bound $F^{-2}=1.373$ per generator is attained at $Z_1Z_2$, where the child is a Bell pair tensor $T^{\otimes(n-2)}$.

Proof of (2): the partial expectation $E$ in $T$ on $J$ kills all nonidentity elements of $A$, so $E(P_A)=2^{-a}I$; $P_H\preceq P_A$ gives $E(P_H)\preceq2^{-a}I$; $E(P_H)$ is supported on the code of the elements of $H$ trivial on $J$, of rank at least $\mathrm{rk}H-2|J|$, and S4550 applies there. The upper bound on $\xi$ expands $T$ in $|+\rangle,|{+i}\rangle$; each product state $u_\sigma$ has $\|P_Au_\sigma\|^2=2^{-a}$ exactly.

Not every chain can be covered: a group with no letter $Z$ is diagonal in one product frame $\sigma\in\{X,Y\}^n$. See S4556.

## Evidence

`attacks/round40-conditioning/M02-note.md`, Section 2, Proposition 2.1, Lemma 2.2, Theorem 2.3, with tests at $n=2,3$.

## History

- 2026-10-31 created in round 40 by agent M02.
- 2026-10-31 round 40 referee (`attacks/round40-conditioning/referee-U03.md`): Correct. $A$, its conjugation table and $\alpha_1,\alpha_2$ recomputed. $E(P_H)\preceq2^{-a}R$ valid. Fidelity and both extent bounds hold, with equality at $Z_1Z_2$. Edge cases $a=0$, $n=1$, $2|J|>n$ pass. |
