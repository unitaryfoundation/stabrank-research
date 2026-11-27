---
id: S38646
aliases: [S38646]
kind: conjecture
title: Conj CG (cap growth) - the rank of the W tower step relaxed to agree with W_m tensor Psi only on weights at most r_0 of the new block still grows by 1 + delta in the capped window, for some constant r_0
status: stated
priority: parked
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38190, S38501, S38645, S38644, S38643, S38256, S38411, S38251]
proofs: []
referees: []
superseded_by:
tags: [W-tower, conjecture, relaxed-rank, vanishing, weight]
lean:
statement_sha: db8d376dfbf613c7
---

## Statement

For a vector $\Psi$ on qubits $R$, a block $C$ of $m$ qubits and an integer $r\ge1$, let $\rho_r(m;\Psi)$ be the least size of a set $T$ of stabilizer states on $C\cup R$ whose span contains a vector $\Theta$ with $(\langle x|_C\otimes I_R)\Theta=\langle x|W_m\rangle\,\Psi$ for every $x\in\mathbb F_2^C$ with $|x|\le r$. There are $\delta>0$, $\epsilon\in(0,1]$, integers $m_0,r_0$ such that for all $m\ge m_0$ and $1\le j\le\frac{3\log_2m}{\log_2(1+\delta)}$,
$$\rho_{r_0}(m;W_m^{\otimes j})\ \ge\ \min\{(1+\delta)\,\chi(W_m^{\otimes j}),\ m^{2+\epsilon}\}.$$

## Description

The weight-local form of TG$'$ (S38190): only the W identities on the new block up to weight $r_0$ are kept, as linear relations. $\rho_r$ is nondecreasing in $r$, $\rho_m(m;\Psi)=\chi(W_m\otimes\Psi)$, $\rho_r\ge\chi(\Psi)$. Implies TG$'$ (S38647). Round 58's kill-count tools (S38250-S38252) read only weights $\le3$, so a $\rho_{r_0}$-stall has the same forced structure as a true stall (near-full, entangled, incoherent).

Restatement checks. (1) Not TG$'$ in disguise: it drops all identities above weight $r_0$, so it is stronger than TG$'$ and not implied by it; with $r_0=m$ it would be TG$'$. (2) Not IR$_m$ (S38256): IR$_m$ keeps only unit identities and assumes incoherence; CG keeps the vanishing up to weight $r_0$ and concludes a rank bound; neither implies the other. (3) The analogue for a magic block $T^{\otimes k}$ with $k\le r_0$ relaxes nothing and is false at $k=1$, $\Psi=T$ ($\chi(T\otimes T)=\chi(T)$), as it must be. (4) The block-permutation instance of S38414 fails the weight-3 vanishing unless its permutations pairwise disagree everywhere and avoid units (S38644). (5) The window-size barrier families of S38253 fail the vanishing at every non-unit point (S38643). (6) The uniform version over all $\Psi$ would give exponential bounds for $T$ (S38190 check (5)); CG keeps the tower and window. (7) Main risk, imitation rank: with $\iota_r(m)=\min\{\chi(f):\langle x|f\rangle=\langle x|W_m\rangle\ \forall|x|\le r\}$, $\rho_r(m;\Psi)\le\iota_r(m)\chi(\Psi)$, and $\iota_4(m)\le4$ (S38645); so $r_0\ge5$ is needed unless a rank-4 state grows the tower, and if $\iota_{r}(m)=O(1)$ for every fixed $r$ then CG asserts growth under a bounded-rank block (the regime where $T$ is absorbed) and is likely the wrong target; then a proof must read weights growing with $m$. Deciding whether $\iota_5(m)\to\infty$ is the cheapest next check. (8) Calibration: at $j=1$ CG asks $\rho_{r_0}(m;W_m)\ge(1+\delta)\lceil m/2\rceil$, unknown for fixed $r_0$ although true for $\rho_m$ (S37700).

## Evidence

`attacks/round59-bk-star/02-entangled-regime.md` §2.

## History

- 2026-11-23 created in round 59 by line 02.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
