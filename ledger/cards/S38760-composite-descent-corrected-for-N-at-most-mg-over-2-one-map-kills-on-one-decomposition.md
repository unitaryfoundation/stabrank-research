---
id: S38760
aliases: [S38760]
kind: theorem
title: composite descent, corrected - for a linearly independent decomposition of W_m (x) Psi with N <= m chi(Psi)/2 terms, one move of floor(m/4) R5 steps kills s(k_N + 1) terms with image Psi; supersedes S38720
status: proved
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S37700, S37382, S37384]
assumes: []
concludes: []
related: [S38720, S38501, S38335, S38721, S38725, S36820, S2303]
proofs: [attacks/round59-bk-star/04-calibration-adversary.md, attacks/round59-bk-star/05-referee-04.md]
referees: []
superseded_by:
tags: [W-tower, kill, admissible-map, descent, BK, NORM-BASED, correction]
lean:
statement_sha: 7f7c7dfb3944ecf9
---

## Statement

Let $\Psi\ne0$ be a vector on a qubit set $R$, $C$ a disjoint block of $m\ge8$ qubits, $\Phi=W_m\otimes\Psi$ with $W_m=\sum_{i\in C}|e_i\rangle$ on $C$, $g=\chi(\Psi)$, $s=\lfloor m/4\rfloor$, and let $T$ be a linearly independent set of $N$ stabilizer states with $\Phi\in\mathrm{span}\,T$ and $N\le\frac{mg}2$. Put $\pi_N=\frac{mg}{2N}-1$ and let $k_N\ge0$ be the largest integer $k$ with $2kH_k(2+\ln k)+k+1\le\pi_N$, where $H_k=\lfloor\Lambda(N)+\log_2k\rfloor+1$ and $\Lambda$ is the threshold used in [[S37700]] ($k_N=0$ if there is none). Then there are distinct qubits $a_i,b_i\in C$ and Hermitian Paulis $Q_i$ whose $X$-parts have ones at $a_i$ and $b_i$ ($0\le i<s$) such that $M=M_{s-1}\cdots M_0$, $M_i=\langle00|_{a_ib_i}\tfrac12(I-Q_i)$, satisfies $M\Phi=2^{-s}\Psi\otimes W_{m-2s}$ and $Mt=0$ for at least $s(k_N+1)$ elements $t\in T$. With $F=\langle e_1|M$ (contracting the $m-2s$ remaining qubits of $C$), $F$ maps stabilizer states to stabilizer states or $0$, $F\Phi=2^{-s}\Psi$, and $F$ kills the same elements. If moreover $N\le\frac{mg}4$, then $s(k_N+1)\ge\max\{s,\frac{m^2g}{32ND_N}\}$ with $D_N=2(\Lambda(N)+\log_2(2m)+1)(2+\ln(2m))+2$.

## Description

Corrects [[S38720]], whose Statement claims the kill count for every $N$. Its proof covers $k_N=0$ by Theorem CC ([[S37384]]), which is stated only for $k\ge1$. The present card adds the hypothesis $N\le\frac{mg}2$ and treats $k_N=0$ directly.

Proof of the $k_N=0$ case. At stage $i$ the block has $c_i=m-2i>\frac m2$ qubits, and $B_i$ is a minimal subfamily of the nonzero images spanning a multiple of $\Psi\otimes W_{c_i}$. Block reach ([[S37700]] Lemma D0(iii), valid for any spanning family) gives $u\in B_i$ with $\sigma_u\ge c_ig/|B_i|>\frac{mg}{2N}\ge1$, hence $\sigma_u\ge2$. Then $e_a+e_b\in\pi_C(V_u)$ for two served slices $e_a,e_b$. The $X$-parts of the stabilizer group of $u$ are exactly $V_u$, so some Hermitian Pauli $Q$ with $Qu=u$ has $X$-part with ones at $a$ and $b$, and $\langle00|_{ab}\frac12(I-Q)$ kills $u$.

For $k_N\ge1$ (which forces $N\le\frac{mg}{14}$) the proof of S38720 is unchanged. Linear independence and minimality give the zero-sum-free setting of Theorem AC ([[S37382]]), and CC with threshold $\Lambda(|B_i|)\le\Lambda(N)$ applies. The image identity is Lemma D0(iv). Kills at different stages carry different labels.

The bound $s\le s(k_N+1)$ is often the larger one. Example: at $j=1$ under [[S0338]], $N=\gamma(m,m)\ge cm^2$ with $c\le\frac14$, and the certified fraction is $\Theta(1/m)$. All uses of S38720 (Corollary 2, the calibrations, the profile item (P3), the calibration of [[S38725]]) have $N\le\frac{mg}4$ and are unaffected. Whether the kill count holds for $N>\frac{mg}2$ is open; the example $T=\{|e_j\rangle\otimes s_l\}$ ($N=mg$, every block projection $0$) has its kills from the contraction, not from a fixing Pauli.

NORM-BASED, through Theorem CC (Lemma Q [[S36820]], [[S2303]](2)).

## Evidence

`attacks/round59-bk-star/04-calibration-adversary.md` §1.1 (proof for $k_N\ge1$, asymptotics); `attacks/round59-bk-star/05-referee-04.md` §1.2 (the gap and the $k_N=0$ argument).

## History

- 2026-11-23 created in round 59 by referee 05 (of line 04) as the corrected form of S38720.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
