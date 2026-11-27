---
id: S38984
aliases: [S38984]
kind: lemma
title: width-two moves are twisted pair relations - on a span of vectors odd on the block C, the R5 move <00|_ab (I-Q)/2 and the parity-corrected two-qubit bras have kernel {v - v_00 = lambda P v_11}; its dimension is the pair-supported part plus the fixed space of lambda P times the slice transfer s_11 s_00^(-1), which kills Phi_(c-2)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S35821, S38680]
assumes: []
concludes: []
related: [S38682, S38609, S38760, S37700, S38982, S38985, S38986]
proofs: [attacks/round59-bk-star/10-shared-moves.md]
referees: [attacks/round59-bk-star/13-referee-10.md]
superseded_by:
tags: [W-tower, partial-block, R5-move, kernel, normal-form, slice-transfer]
lean:
statement_sha: b55270ef6ea81baf
---

## Statement

Let $\Psi\ne0$ be a vector on a qubit set $R$, $C$ a disjoint set of $c\ge3$ qubits, $\Phi_c=\Psi\otimes W_c$ with $W_c=\sum_{a\in C}|e_a\rangle$, and $V$ a linear span of stabilizer states with $\Phi_c\in V$ and $\frac12(I+Z^{\otimes C})V=0$. Fix $a\ne b\in C$, put $C'=C\setminus\{a,b\}$, write $v=\sum_{x\in\mathbb F_2^2}|x\rangle_{ab}\otimes v_x$ and $s_x(v)=v_x$. Let $V^{\ne}=\{v\in V:v_{00}=v_{11}=0\}$, $U=\{(v_{00},v_{11}):v\in V\}$, and for a scalar $\lambda$ and a Pauli operator $P$ on $C'\cup R$ let $K(\lambda,P)=\{v\in V:v_{00}=\lambda Pv_{11}\}$ and $\Gamma_{\lambda P}=\{(\lambda Pw,w)\}$.
1. If $Q=\omega X_aX_bZ_a^{z_a}Z_b^{z_b}\otimes P$ is a Hermitian Pauli operator and $\lambda=\omega(-1)^{z_a+z_b}$, then $M_Q=\langle00|_{ab}\frac12(I-Q)$ satisfies $M_Qv=\frac12(v_{00}-\lambda Pv_{11})$, $M_Q\Phi_c=\frac12\Psi\otimes W_{C'}$, and $V\cap\ker M_Q=K(\lambda,P)$.
2. If $\beta$ is a stabilizer state on $\{a,b\}$ with $\beta(00)\ne0$, then $M_\beta=\frac12(I-Z^{\otimes C'})\langle\beta|_{ab}$ satisfies $M_\beta v=\overline{\beta(00)}v_{00}+\overline{\beta(11)}v_{11}$ for $v\in V$, $M_\beta\Phi_c=\overline{\beta(00)}\Psi\otimes W_{C'}$, and $V\cap\ker M_\beta=K(\lambda,I)$ with $\lambda=-\overline{\beta(11)}/\overline{\beta(00)}\in\{0,\pm1,\pm i\}$.
3. $\dim K(\lambda,P)=\dim V^{\ne}+\dim(U\cap\Gamma_{\lambda P})$, and for $\lambda\ne0$ this is at most $\dim V^{\ne}+\dim(s_{00}V\cap P\,s_{11}V)$.
4. If $s_{00}$ is injective on $V$ and $\Theta=s_{11}\circ(s_{00}|_V)^{-1}$, then $\dim K(\lambda,P)=\dim\ker(I-\lambda P\Theta)$ on $s_{00}V$, and $\Theta(\Psi\otimes W_{C'})=0$.
5. For a stabilizer state $t$ on $C\cup R$ and $t^{=}=\frac12(I+Z_aZ_b)t$: $M_Qt=0$ iff $Qt^{=}=t^{=}$.

## Description

The normal form of moves of width two on the block. The parity hypothesis costs nothing on optimal spans: $\frac12(I-Z^{\otimes C})$ fixes $\Phi_c$, so it maps every optimal span to an optimal span (S38680(4)).

Proof sketch.
- (1) $X_aX_bZ^z|x\rangle=(-1)^{z\cdot x}|x+11\rangle$ gives $(Qv)_{00}=\lambda Pv_{11}$. $s_{11}\Phi_c=0$ (Lemma D0(iv) of S37700, the R5 move S35821).
- (2) For odd $v$, $v_{00},v_{11}$ are odd on $C'$ and $v_{01},v_{10}$ even; the projection keeps the odd part. Two-qubit stabilizer amplitudes with $\beta(00)\ne0$ have ratios in $\{0,\pm1,\pm i\}$.
- (3) $v\mapsto(v_{00},v_{11})$ maps $K(\lambda,P)$ onto $U\cap\Gamma_{\lambda P}$ with kernel $V^{\ne}$, and $w$ determines $(\lambda Pw,w)$.
- (4) $U$ is the graph of $\Theta$.
- (5) $Q$ commutes with $Z_aZ_b$. $\frac12(I-Q)t^{=}$ lies in the $(-1)$-eigenspace of $Q$ and on $\{x_a=x_b\}$, so it vanishes iff its $00$-slice does.

Further facts (in the line file):
- If $P$ flips the parity of $C'$, then $K(\lambda,P)=V^{\ne}$.
- Cliffords on $C'\cup R$, CZ networks on $C$ and permutations of $C$ map the family $\{M_Q\}$ to itself, so composing with them gives nothing new.
- $\lambda=0$ is the zero restriction $\langle00|_{ab}$.

Reading. A shared width-two move is either a large pair-supported part $V^{\ne}$, or a large fixed space of the twisted slice transfer $\lambda P\Theta$, which relates unit slices ($v_{00}$) to weight-$\ge3$ slices ($v_{11}$). The W identities give $\Theta$ the single kernel vector $\Psi\otimes W_{C'}$. Product decompositions: the pair terms at $(a,b)$ lie in $V^{\ne}$ (collapse, as required). The operator lemma S38682 with $A=Q$ gives the subspace $\frac12(I+Q)(V\cap QV)$ of $K$.

## Evidence

`attacks/round59-bk-star/10-shared-moves.md` §1.2.

## History

- 2026-11-23 created in round 59 (wave 2) by line 10.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/13-referee-10.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
