---
id: S38682
aliases: [S38682]
kind: lemma
title: Operator lemma - if F A = mu F then (A - mu) maps the vectors v of V with A v in V into the kernel of F on V; instances - intersections with symmetric images, Pauli pairs (which give kills)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S0316]
assumes: []
concludes: []
related: [S38680, S38683, S38684, S4221, S0136, S0122, S38501, S38414]
proofs: [attacks/round59-bk-star/03-choice-of-decomposition.md]
referees: [attacks/round59-bk-star/06-referee-03.md]
superseded_by:
tags: [W-tower, BK-star, kernel, Pauli-pair, symmetry, intersection, choice-of-decomposition]
lean:
statement_sha: 21583ec2a45e32cf
---

## Statement

Let $V$ be a subspace of a vector space, $F$ a linear map and $A$ a linear operator on that space with $FA=\mu F$ for a scalar $\mu$, and put $Y_A(V)=\{v\in V:Av\in V\}$. Then $(A-\mu)Y_A(V)\subseteq V\cap\ker F$; in particular $\dim(V\cap\ker F)\ge\dim Y_A(V)-\dim\big(Y_A(V)\cap\ker(A-\mu)\big)$. If $A$ is an involution, $Y_A(V)=V\cap AV$ is $A$-invariant, and for $\mu=1$ the bound reads $\dim(V\cap\ker F)\ge\dim(V\cap AV)^{A,-}$, the dimension of the $(-1)$-eigenspace of $A$ on $V\cap AV$.

## Description

Proof: for $y\in Y_A$, $(A-\mu)y\in V$ and $F(A-\mu)y=\mu Fy-\mu Fy=0$. Conversely every kernel arises this way: for $F=\langle\sigma|_C$ and $\langle\sigma|a\rangle=1$, $A=I-|a\rangle\langle\sigma|_C$ has $FA=0$ and $Y_A\supseteq V\cap\ker F$. The lemma is useful when $A$ is structured.

Instances for $\Phi=W_m\otimes\Psi$ ($C$ the $W_m$ block), with admissible $F$ and $\chi(F\Phi)\ge\chi(\Psi)$, and $V$ an optimal span ([[S38680]]: $AV$ is again optimal for a symmetry $A$).
- **Intersections with symmetric images.**
  - $A=(ab)$, a transposition inside $C$; $F=\langle\sigma|_C$ with $\sigma$ symmetric in $a,b$, e.g. $|e_c\rangle$ ($c\ne a,b$) or $|{+}\rangle^{\otimes m}$.
  - $A=D_G=\mathrm{diag}((-1)^{\sum_{ab\in G}x_ax_b})$, a CZ network on $C$; $F=\langle e_i|_C$, since $\langle e_i|D_G=\langle e_i|$. The kernel then contains the part of $V\cap D_GV$ supported on $\{x:\sum_{ab\in G}x_ax_b=1\}$.
  - $A$ a swap of two blocks, with a swap-symmetric two-block contraction.
- **Pauli pairs.** $A=P=P_C\otimes P_R$ Hermitian Pauli, $\sigma$ a stabilizer state in the $\epsilon'$-eigenspace of $P_C$ with $\langle\sigma|W_m\rangle\ne0$, and $F=\Pi^\eta_{P_R}\circ\langle\sigma|_C$, so that $FP=\epsilon'\eta F$. Then $F$ kills $\Pi_P^{-\epsilon'\eta}Y_P(V)$. That space is spanned by the stabilizer states $\Pi_P^{\mp}s\in V$ for $s\in\Sigma(V)$ with $Ps\in V$, which can be exchanged into an optimal decomposition as kills.
  $\chi(F\Phi)\ge\chi(\Psi)$ holds if $P_R=I$ ($\eta=1$), or if $P_R$ is a Pauli symmetry of $\Psi$ with $\eta$ its eigenvalue, or if $P_R$ anticommutes with a Pauli symmetry of $\Psi$ (both $\eta$, by [[S0316]]).
  When both signs are available ($P_C\notin\langle iI,Z_C^{\otimes m}\rangle$, so that both eigenspaces of $P_C$ meet $W_m$, or the anticommuting case) the kernel is $\ge\frac12\dim Y_P(V)$.
  With $Y_P=V$: an optimal span invariant under a $C$-local Pauli $P_C\notin\langle iI,Z^{\otimes m}_C\rangle$ forces $\chi(\Phi)\ge2\chi(\Psi)$, as also follows from [[S4221]].

$T\otimes T$ check (where $W$ and magic separate). Write $v=a(|00\rangle+i|11\rangle)+b(|01\rangle+|10\rangle)$ as the matrix $\begin{psmallmatrix}a&b\\b&ia\end{psmallmatrix}$. The operators $A$ on qubit 1 with $(A\otimes I)V\subseteq V$ are exactly $pI+qJ$, $J=\begin{psmallmatrix}0&1\\i&0\end{psmallmatrix}$, $J^2=iI$. The left eigenvectors of $J$ are the bras of $|0\rangle\pm e^{i\pi/4}|1\rangle$, magic states. So no non-scalar operator preserving the optimal span of $T^{\otimes2}$ has a stabilizer eigenbra, consistent with $\chi(T^{\otimes2})=\chi(T)$. For product decompositions of the $W$ tower, by contrast, every operator preserving the $C$-factor span preserves $V$, and many have stabilizer eigenbras.

## Evidence

`attacks/round59-bk-star/03-choice-of-decomposition.md` §1.3 (Lemma 1.3).

## History

- 2026-11-23 created in round 59 by line 03.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/06-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
