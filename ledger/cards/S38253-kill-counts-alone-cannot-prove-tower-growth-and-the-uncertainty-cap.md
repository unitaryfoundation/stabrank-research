---
id: S38253
aliases: [S38253]
kind: proposition
title: barrier - kill counts of two-point (twisted) contractions are met by fully twisted families with Delta/K <= 1/(2^m - 1), and global-count uncertainty arguments are vacuous above about (m log m)^2 terms in the tower
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S2303, S38250]
assumes: []
concludes: []
related: [S38251, S38252, S38190, S36660, S36820, S37744, S37853]
proofs: [attacks/round58-tower-growth/01-near-full-rigidity.md]
referees: [attacks/round58-tower-growth/05-referee-01.md]
superseded_by:
tags: [barrier, twist, contraction, uncertainty-principle, tower, NORM-BASED]
lean:
statement_sha: 29d001c0af7bacb2
---

## Statement

(i) Let $C$, $R'$ be disjoint sets of $m$ qubits, both identified with $\mathbb F_2^m$, $R\supseteq R'$, and for $\pi\in GL_m(\mathbb F_2)$ let $t_\pi=\sum_{x\in\mathbb F_2^m}|x\rangle_C|\pi x\rangle_{R'}|0\rangle_{R\setminus R'}$. For every nonzero vector $\phi$ on $C$, $\langle\phi|_Ct_\pi\ne0$; and for every $i$, $x$ with $|x|\ge2$, Pauli $Q$ on $R$ and $\alpha$, the map $F_{i,x,Q,\alpha}$ of S38250 kills $t_\pi$ only if the $X$-part of $Q$ equals $\pi(x+e_i)$ on $R'$ and is trivial on $R\setminus R'$. Hence each such map kills at most $|GL_m(\mathbb F_2)|/(2^m-1)$ members of $\{t_\pi:\pi\in GL_m(\mathbb F_2)\}$, and $\langle e_i|$ kills none.
(ii) With $\mathcal B$ as in S2303, $\mathcal B(s)\ge2^n$ if and only if $12\sqrt{s\log_2(2s)}\ge n$; so S2303(2) gives no information about a combination of $s\ge s^*(n)=(1+o(1))\,n^2/(288\log_2n)$ quadratic phases on $\mathbb F_2^n$.

## Description

(i): the slices $|\pi x\rangle|0\rangle$ of $t_\pi$ all lie in the $Z$-frame with twist class $\tau(x)=[X^{\pi x}]$; $Qt_x\parallel t_{e_i}$ forces $[Q]=[X^{\pi(x+e_i)}]$, and for fixed $v=x+e_i\ne0$ and $w$, $|\{\pi:\pi v=w\}|=|GL_m|/(2^m-1)$. Meaning: every inequality "kills $\le\Delta$" from S38250 is satisfied by this family with $\Delta/K\le1/(2^m-1)$, so the forced structure S38251 cannot by itself contradict a small gain; a proof of TG$'$ (S38190) must also use that the terms sum to $W_m\otimes\Psi$ (the identities on $|x_C|\ge2$ as linear relations) or the structure of $\Psi$. Multi-point contractions: SKETCH only ($t_\pi$ is killed only if $\ker(\pi+A)$ meets the support direction of $\phi$ and a quadratic phase sums to zero on all its cosets; random families should keep kills below $2^{-\Omega(m)}|\Pi|$, not proved).

(ii): the tower at height $j\le C\log m$ has $n=(j+1)m=O(m\log m)$ qubits, so applications of S2303, UC (S36660) or Lemma Q (S36820) with the global count $N=K\ge m^2\log^2m$ certify nothing. TG$'$ needs growth up to $m^{2+\epsilon}$; in $[m^{2+o(1)},m^{2+\epsilon})$ the uncertainty principle can only enter through applications to $\ll K$ pieces (local multiplicities S37744, clusters; S37853 caps cluster descents at $O(m^2)$ gain per block). Dimension-free inputs such as S38250 are needed there. NORM-BASED (S2303).

## Evidence

`attacks/round58-tower-growth/01-near-full-rigidity.md`, §1.4 (Proposition B).

## History

- 2026-11-23 created in round 58 by line 01 (near-full rigidity).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); refereed by attacks/round58-tower-growth/05-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
