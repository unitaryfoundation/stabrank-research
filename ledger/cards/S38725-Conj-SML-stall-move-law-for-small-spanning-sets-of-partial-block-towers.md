---
id: S38725
aliases: [S38725]
kind: conjecture
title: Conj SML (stall move law) - in the capped window every linearly independent spanning set of size <= 2 chi(W_m^j) of W_m^j (x) W_c, m/2 + 1 <= c <= m, loses >= c0 r chi(W_m^j)/m span dimensions under some move of r block coordinates mapping it to W_m^j (x) W_(c-r); implies TG-prime
status: stated
priority: parked
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S38726, S38190, S38501, S38721, S38720, S37703, S37704, S0336, S0337, S37384, S37700]
proofs: []
referees: []
superseded_by:
tags: [W-tower, move, increment-law, conjecture, stall]
lean:
statement_sha: dd22a8b43671289a
---

## Statement

There are $c_0>0$, $\epsilon\in(0,1]$ and $m_0$ such that for all integers $m\ge m_0$ and $j\ge1$ with $\chi(W_m^{\otimes(j+1)})<m^{2+\epsilon}$, writing $\Psi=W_m^{\otimes j}$ and $g=\chi(\Psi)$, for every integer $c$ with $\frac m2+1\le c\le m$ and every linearly independent set $B$ of stabilizer states on the $jm+c$ qubits with $\Psi\otimes W_c\in\mathrm{span}\,B$ and $|B|\le2g$, there are an integer $r$ with $1\le r\le c-\frac m2+1$ and a linear map $M$, a composition of Pauli projections $\frac12(I-\lambda Q)$ ($Q$ a Hermitian Pauli on all qubits, $\lambda=\pm1$) and contractions $\langle b|_i$ ($b\in\{0,1\}$, $i$ a qubit of the $W_c$ block), such that $M(\Psi\otimes W_c)=\kappa\,\Psi\otimes W_{c-r}$ for some $\kappa\ne0$ (on the $c-r$ uncontracted block qubits) and $|B|-\dim\mathrm{span}\{Mb:b\in B\}\ge c_0\,r\,g/m$.

## Description

The per-stage content of the composite map of [[S38720]], required on every small linearly independent spanning set of a partial-block state, because a composite map produces non-optimal images. By [[S38726]] it implies TG$'$ ([[S38190]]) with $\delta=\min\{1,\frac{c_0}4\}$, hence the goal [[S0023]] through S38191. By [[S38721]], no statement about optimal decompositions at stall steps alone can be logically different from TG$'$. SML avoids this because it quantifies over all small sets at all partial blocks.

Calibration (PROVED, NORM-BASED, `04-calibration-adversary.md` §1.6). SML holds with $r=2$ when $g\le m^{4/3}2^{-C\sqrt{\log m}}$. Block reach ([[S37700]] Lemma D0(iii)) gives a term with block projection $\ge\frac{cg}{|B|}-1\ge\frac m4-1$. Theorem CC ([[S37384]]) and the R5 move then kill $\ge\frac{m/4-1}{D_{2g}}\ge\frac{2c_0g}m$ elements of $B$ once $gD_{2g}\le\frac{m^2}{16c_0}$. So SML, like TG$'$, is a theorem below $m^{4/3}$ and open in the window.

Restatement checks.
1. Not TG$'$ in disguise. Applied to an optimal $B$, SML gives a partial-block increment law: $\chi(\Psi\otimes W_c)\ge\chi(\Psi\otimes W_{c-r})+\frac{c_0rg}m$ whenever $\chi(\Psi\otimes W_c)\le2g$. TG$'$, which concerns the full block, implies neither this law nor SML. SML is vacuous at $c$ only when $\chi(\Psi\otimes W_c)>2g$.
2. Not implied by any lower bound at $c=m$.
3. At the top of the window. For $g\ge m^{2-o(1)}$ each move must drop $\gtrsim r\,m^{1-o(1)}$ dimensions. A single Pauli cluster certifies at most $\frac m2$ per two coordinates ([[S38720]], scope), so this needs shared moves: SML is then a relative, all-small-sets form of the shared-move law [[S37703]], which asks for a gain $r\,m^{1+\epsilon}$ on *some optimal* decomposition of $W_m^{\otimes2}\otimes W_c$.
4. Compared with [[S0336]]/[[S0337]]. Those ask a drop $cb$ (a constant fraction of $g$) per projection, on optimal decompositions at the second layer. SML asks $\frac{c_0rg}m$ per $r$ coordinates, on all small sets.
5. The uniform version over all $\Psi$ is not claimed (S38190 check (5)).
6. No conflict with $\chi(T^{\otimes2})=\chi(T)$: blocks are $W_m$, not magic states.

## Evidence

`attacks/round59-bk-star/04-calibration-adversary.md` §1.6, §2.

## History

- 2026-11-23 created in round 59 by line 04 (calibration and adversary).
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
