---
id: S38160
aliases: [S38160]
kind: proposition
title: R-side pair maps on pair-product decompositions of W_a (x) D^b_2 kill at most (a/2)(chi(D^b_2) - chi(D^(b-2)_2) + 1) terms, and many kills force a layer-2 kill set
status: proved
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S38052]
assumes: []
concludes: []
related: [S38051, S37911, S38053, S35821]
proofs: [attacks/round57-layer-three/15-referee-12.md]
referees: []
superseded_by:
tags: [Dicke, third-layer, second-layer, sharing, R5, product]
lean:
statement_sha: df6154c7bfcca18d
---

## Statement

Let $a\ge2$ be even, $b\ge2$, $A$ a register of $a$ qubits and $R$ a register of $b$ qubits, $\{s_i\}_{i=1}^{\kappa}$ a decomposition of $D^b_2$ (on $R$) into $\kappa=\chi(D^b_2)$ stabilizer states, $\pi_j=|e_{2j-1}\rangle+|e_{2j}\rangle$ on $A$ ($1\le j\le a/2$), and $T=\{\pi_j\otimes s_i\}$. Let $r\ne s$ in $R$, and let $M$ be $\langle00|_{rs}$ or $\langle00|_{rs}\frac12(I-\lambda Q)$ with $\lambda=\pm1$ and $Q=\sigma\,Q_A\otimes Q_R$ ($\sigma=\pm1$, $Q_A$, $Q_R$ Hermitian Pauli operators on $A$, $R$) whose $X$-part contains $r,s$. Then:

(a) for every $j$ there is a map $M'$ on $R$, equal to $\langle00|_{rs}$ or to $\langle00|_{rs}\frac12(I-\lambda'Q_R)$ for some $\lambda'=\pm1$, with $\{i:M(\pi_j\otimes s_i)=0\}\subseteq\{i:M's_i=0\}$;

(b) $|\{t\in T:Mt=0\}|\le\frac a2\big(\chi(D^b_2)-\chi(D^{b-2}_2)+1\big)$;

(c) if $|\{t\in T:Mt=0\}|\ge\frac a2+x$ with $x\ge0$, then some map $M'$ as in (a) annihilates at least $1+\frac{2x}a$ of the $s_i$.

## Description

Extends [[S38052]](c), which treats only $Q=I_A\otimes Q_R$, to every $R$-side pair map, plain or Pauli, with arbitrary action on the $W$ block. It makes exact the Description claim of S38052 (line 12 of round 57): on pair-product decompositions an $R$-side absolute law for Pauli maps (kills $\ge\lceil a/2\rceil+c\,a\,b^\epsilon$, the junk of S38052(b) being $\lceil a/2\rceil$) holds iff some optimal decomposition of $D^b_2$ has an $R$-pair map killing $\ge1+2cb^\epsilon$ terms (for plain maps: $\ge c\,a\,b^\epsilon$ kills iff $\ge2cb^\epsilon$ plain kills of some $\{s_i\}$). Either way it needs the layer-2 increment $\chi(D^b_2)-\chi(D^{b-2}_2)\ge2cb^\epsilon$ at that stage, which no proved result gives pointwise. The "if" direction is the map $I_A\otimes Q_R$ of S38052(c).

*Proof.*
- Plain $M$: $M(\pi_j\otimes s_i)=\pi_j\otimes\langle00|_{rs}s_i$; take $M'=\langle00|_{rs}$.
- Pauli $M$: $M(\pi_j\otimes s_i)=\frac12\big[\pi_j\otimes\langle00|_{rs}s_i-\lambda\sigma\,(Q_A\pi_j)\otimes\langle00|_{rs}Q_Rs_i\big]$.
  - If $Q_A\pi_j=\mu\pi_j$ ($\mu=\pm1$, as $Q_A$ is Hermitian with $Q_A^2=I$), this is $\pi_j\otimes\langle00|_{rs}\frac12(I-\lambda\sigma\mu Q_R)s_i$; take $\lambda'=\lambda\sigma\mu$.
  - Otherwise $\pi_j$ and $Q_A\pi_j$ are linearly independent, so the term vanishes iff $\langle00|_{rs}s_i=0$ and $\langle00|_{rs}Q_Rs_i=0$; take $M'=\langle00|_{rs}$.
- Kill counts on $\{s_i\}$: the plain map sends $D^b_2$ to $D^{b-2}_2$, so it kills $\le\kappa-\chi(D^{b-2}_2)$. For a Pauli $M'$, $X(Q_R)\ni r,s$, and $\langle00|_{rs}Q_RD^b_2$ is a multiple of one basis vector (S38052(c), weight-2 argument), so $\chi(D^{b-2}_2)\le(\kappa-\#\text{kills})+1$.
- (b) sums (a) over the $a/2$ values of $j$; (c) is pigeonhole over $j$. $\square$

## Evidence

`attacks/round57-layer-three/15-referee-12.md`, Sections 1.5 and 1.8.

## History

- 2026-11-23 created in round 57 (wave 2) by the referee of line 12 (file 15).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
