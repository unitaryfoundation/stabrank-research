---
id: S38645
aliases: [S38645]
kind: theorem
title: Mod-4 wall for the vanishing data - f_4 = sum over |x| = 1 mod 4 of |x> has stabilizer rank at most 4 and agrees with W_m on all weights at most 4, so every argument reading W_m tensor Psi only at weights at most 4 transfers to f_4 tensor Psi
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38250, S38251, S38252, S38253, S38332, S38501, S38646]
proofs: [attacks/round59-bk-star/02-entangled-regime.md]
referees: [attacks/round59-bk-star/08-referee-02.md]
superseded_by:
tags: [W-tower, barrier, vanishing, mod-4, weight]
lean:
statement_sha: a83abf77e59e83e0
---

## Statement

Let $f_4=\sum_{x\in\mathbb F_2^m:\ |x|\equiv1\ (\mathrm{mod}\ 4)}|x\rangle$. (a) $f_4=\frac14\sum_{k=0}^{3}i^{-k}(|0\rangle+i^k|1\rangle)^{\otimes m}$, so $\chi(f_4)\le4$ for every $m$, and $\langle x|f_4\rangle=\langle x|W_m\rangle$ for every $x$ with $|x|\le4$. (b) Let $C$ be the block of these $m$ qubits, $\Pi_{B}=\sum_{|x|\le4}|x\rangle\langle x|_C\otimes I_R$, and let $F$ be any linear map with $F=F\circ\Pi_B$. Then $F(f_4\otimes\Psi)=F(W_m\otimes\Psi)$ for every vector $\Psi$ on $R$. In particular, if $\Theta=\sum_{t\in T}c_tt$ is a decomposition of $f_4\otimes\Psi$, then $\sum_tc_tFt=F(W_m\otimes\Psi)$ for every such $F$.

## Description

Proof: $\frac14\sum_ki^{k(|x|-1)}=[|x|\equiv1\bmod4]$ and $\prod_li^{kx_l}=i^{k|x|}$; for $|x|\le4$, $|x|\equiv1$ iff $|x|=1$. (b) $\Pi_Bf_4=\Pi_BW_m$.

Meaning. The maps used by round 58 to bound $\chi(W_m\otimes\Psi)$ through kill counts factor through $\Pi_B$: unit bras, the two-point twisted contractions $\langle e_i|+\alpha\langle x|\otimes Q$ with $|x|=3$ (S38250), hence Theorems F and S (S38251, S38252) hold verbatim for decompositions of $f_4\otimes\Psi$; so do restrictions to at most 4 units and flat bras on the planes $\{e_i,e_j,e_k,e_i+e_j+e_k\}$. RB (S38332) reads all weights, but only through $\langle\sigma|W_m\rangle\ne0$. Any proof of TG$'$ or BK$^*$ that reads $W_m\otimes\Psi$ only through such maps also proves that the bounded-rank state $f_4$ grows the tower by $1+\delta$, the regime in which magic blocks are absorbed ($\chi(T\otimes T)=\chi(T)$). So the vanishing at weight 3 is not the W-specific input; a proof must use the vanishing at weight $\ge5$ (where $f_4$ and $W_m$ differ) or a large-$m$ scalar property as in RB. SKETCH (not re-derived): permutation-invariant stabilizer states have phases depending on $|x|\bmod4$ on supports $\mathbb F_2^m$, a parity coset, $\{0\}$, $\{1^m\}$ or $\{0,1^m\}$, so no combination of them agrees with $W_m$ at weights $1$ and $5$ when $m\ge6$; non-symmetric imitations at weight $5$ are open (imitation rank, see S38646).

## Evidence

`attacks/round59-bk-star/02-entangled-regime.md` §1.6 (Lemma 6).

## History

- 2026-11-23 created in round 59 by line 02.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/08-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
