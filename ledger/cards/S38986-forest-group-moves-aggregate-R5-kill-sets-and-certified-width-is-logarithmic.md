---
id: S38986
aliases: [S38986]
kind: proposition
title: forest group moves - commuting Paulis with forest X-patterns on r block qubits give a width-r move whose kernel contains the sum of 2^(r-1)-1 Pauli eigenspace kernels and whose kills are a union of at most 2^(r-1)-1 R5 kill sets; cluster certificates then need width log2(g/m^2) + O(log log), and generator-wise certificates fail at every width once g >= m^2/c0
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S35821, S37381, S37384, S36820, S37852, S37853]
assumes: []
concludes: []
related: [S38984, S38985, S38982, S38760, S37700, S38682]
proofs: [attacks/round59-bk-star/10-shared-moves.md]
referees: [attacks/round59-bk-star/13-referee-10.md]
superseded_by:
tags: [W-tower, partial-block, shared-move, pauli-group, certificate-cap, NORM-BASED]
lean:
statement_sha: 62b282e5c33f2b87
---

## Statement

Let $\Psi\ne0$ be a vector on $R$, $C$ a disjoint set of $c\ge3$ qubits, $\Phi_c=\Psi\otimes W_c$, $f(c')=\chi(\Psi\otimes W_{c'})$. Let $S\subseteq C$ with $|S|=r\ge2$, $F$ a forest on $S$ with $k\ge1$ edges, and for each edge $e=\{a,b\}$ a Hermitian Pauli operator $Q_e$ on $C\cup R$ whose $X$-part restricted to $S$ is $e_a+e_b$, the $Q_e$ pairwise commuting. Let $\chi_e\in\{\pm1\}$, $G=\langle Q_e\rangle$, $\chi$ the character of $G$ with $\chi(Q_e)=\chi_e$, $\Pi_G=\prod_e\frac12(I+\chi_eQ_e)$ and $M_G=\langle0^S|_S\,\Pi_G$.
1. $|G|=2^k$, every $h\in G\setminus\{I\}$ has $X$-part with at least two ones in $S$, and $M_G\Phi_c=2^{-k}\Psi\otimes W_{C\setminus S}$.
2. For every linear space $V$: $V\cap\ker M_G\supseteq\sum_{h\in G\setminus\{I\}}\big(V\cap\ker(h+\chi(h)I)\big)$. A stabilizer state $t$ satisfies $M_Gt=0$ iff some $h\in G$ has $ht=-\chi(h)t$, or $\Pi_Gt\ne0$ vanishes on $\{x_S=0\}$.
3. If $T$ is an optimal decomposition of $\Phi_c$, then for each $h\in G\setminus\{I\}$, $|\{t\in T:ht=-\chi(h)t\}|\le f(c)-f(c-2)$.
4. Let $c_0>0$, $g\ge1$ and $m\ge c$. If $c_0rg/m\le(2^k-1)\kappa$ with $\kappa\le m$, then $2^{r-1}>c_0rg/m^2$; if moreover $\kappa=1$, then $2^{r-1}>c_0rg/m$. If $c_0rg/m\le k\kappa$ with $\kappa\le c-1$, then $g<m(c-1)/c_0$.
5. In Theorem CC ([[S37384]]) applied to a decomposition with $K$ terms, the hypothesis with $k\ge1$ forces $\pi_u>96\sqrt K$; hence CC certifies no term besides $u$ when $K\ge(c/96)^2$.

## Description

Proof.
- (1) Forest edge vectors are independent, so a nonempty product of generators has nonzero, even (hence $\ge2$) $X$-weight on $S$. Expanding $\Pi_G=2^{-k}\sum_h\chi(h)h$, each $h\ne I$ contributes $\Phi_c$ evaluated where $|x_S|\ge2$, which is $0$ (Lemma D0(ii) of S37700).
- (2) $\Pi_Gh=\chi(h)\Pi_G$. For stabilizer $t$, $\Pi_Gt=0$ iff some $h$ acts on $t$ as $-\chi(h)$.
- (3) For $a,b\in S$ in the $X$-support of $h$, $\langle00|_{ab}\frac12(I+\chi(h)h)$ is an R5 move ([[S35821]], S38984) killing these terms; kills $\le f(c)-f(c-2)$ by the move lemma (S37852(a)).
- (4) Arithmetic, using $k\le r-1$ and $k\le2^k-1$.
- (5) CC needs $\pi_u\ge kH_k(2+2h_k)+k+1\ge4H_1+2$ with $H_1>\Lambda(K)\ge24\sqrt K$ (explicit $\Lambda$ of [[S36820]], as computed in S37853's referee file).

Reading (the smallest width).
- A single-Pauli cluster certificate (Lemma P [[S37381]], Theorem CC) names at most $c-1$ terms (S37853).
- Certifying only the generators gives at most $(r-1)(c-1)$ Pauli-kills per move, which is below the PBIL demand $c_0rg/m$ at every width once $g\ge m^2/c_0$. This is S37853 extended from R5 descents to all forest-group moves.
- Certifying every element needs $2^{r-1}\ge c_0rg/m^2$, i.e. width $r\ge\log_2(g/m^2)+O(\log\log)$. At the top of the window, where (5) leaves one certified term per element, it needs $r\ge\log_2(g/m)+O(\log\log m)$.
- The heuristic "one cluster per pair of $S$" (width $\approx g/m^2$) is not a move: cycles of pair Paulis create elements with no $X$-part on $S$, which validity forces to be symmetries. The $2^{r-1}-1$ group classes are more than $\binom r2$.
- So a shared move is a **coherent Pauli group**. Width $O(1)$ is out of reach of certificates at $g>2^{r_0}m^2/c_0$.

NORM-BASED only in item 5 and the reading (thresholds of S37381, S37384, S36820); items 1–4 are elementary.

## Evidence

`attacks/round59-bk-star/10-shared-moves.md` §1.4, §1.5.

## History

- 2026-11-23 created in round 59 (wave 2) by line 10.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/13-referee-10.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
