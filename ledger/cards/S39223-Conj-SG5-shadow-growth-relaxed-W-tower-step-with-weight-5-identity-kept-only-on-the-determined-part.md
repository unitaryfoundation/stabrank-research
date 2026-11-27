---
id: S39223
aliases: [S39223]
kind: conjecture
title: Conj SG5 - shadow growth - families with the W identities exact at weights at most 4 and the determined weight-5 residual of small mean rank still grow the tower step in the capped window
status: stated
priority: parked
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S39222, S39224, S38646, S38647, S39024, S38190, S38721, S38645]
proofs: []
referees: []
superseded_by:
tags: [W-tower, incomplete-terms, weight-five, relaxed-rank, conjecture]
lean:
statement_sha: d67dac914127669d
---

## Statement

There are $\delta>0$, $\epsilon_0>0$, $\epsilon\in(0,1]$ and $m_0$ such that for all integers $m\ge m_0$ and $j\ge1$, writing $\Psi=W_m^{\otimes j}$ on $R$, $g=\chi(\Psi)$ and $C$ for a further set of $m$ qubits, the following holds. If $T$ is a finite set of stabilizer states on $C\cup R$ with coefficients $c$ such that

(i) $\sum_{t\in T}c_t\langle x|_Ct=W_m(x)\Psi$ for every $x\in\mathbb F_2^C$ with $|x|\le4$, and

(ii) $\mathbb E_J\,\chi\big(D(J)\big)\le\epsilon_0g$, where $J$ is uniform among the 5-subsets of $C$, $S_t=\{i\in C:\langle e_i|_Ct\ne0\}$, $1_J=\sum_{a\in J}e_a$ and $D(J)=\sum_{t\in T:\,|J\setminus S_t|\le2}c_t\langle1_J|_Ct$,

then $|T|\ge\min\{(1+\delta)g,\ m^{2+\epsilon}\}$.

## Description

The target of arguments that read terms through their weight-$\le3$ slices (S39020, S39221) and the $W$ vanishing through weight 5. Condition (ii) keeps the weight-5 identity only on its *determined part*: terms meeting the 5-set in at most 2 missing units, whose slices there are fixed by the weight-$\le3$ shadow (S39221). The tolerance $\epsilon_0g$ is what the free data of incomplete terms can absorb at a stall (S39222(b): $<10\delta g$). For complete families and $\epsilon_0\to0$ it is CG$_5$.

Position (S39224; R1 of referee 08): capped TG$_3$ (all $j$) $\Rightarrow$ CG$_3\Rightarrow$ CG$_4\Rightarrow$ SG$_5\Rightarrow$ CG$_5\Rightarrow$ TG$'\Rightarrow$ S0023. No converse known.

Restatement checks.
1. Not a witness form: no map, kernel, decomposition or move is asked for; S38721 does not apply. Like CG$_\theta$ (S39024, referee 14) it splits as TG$'$ $\wedge$ growth of the relaxed class at high steps, so it is never easier than TG$'$.
2. Weaker than CG$_4$ and capped TG$_3$; stronger than CG$_5$.
3. $f_4$ calibration: small decompositions of $f_4\otimes\Psi$ have mean residual $>(1-10\delta)g$ (S39222(c)), so they violate (ii) for $\epsilon_0<1-10\delta$. SG$_5$ reads weight 5 and does not ask for $f_4$-growth; a weight-$\le4$ argument proves CG$_4$, which implies it.
4. Imitators: (imitator) $\otimes$ (optimal decomposition of $\Psi$) has at least $2g$ members ($\iota_r\ge2$ for $r\ge3$), so no imitator refutes it.
5. $T$ calibration: (ii) has no magic-block analogue (no vanishing, S38642); nothing false for $T\otimes T$ is implied.
6. Uniformity: an uncapped all-$\Psi$ version would give TG for all $\Psi$, hence $2^{\Omega(N)}$ for $T$ (S38190 check 5).
7. Barrier families: S38253's window-size families and S38414's block-permutation instance violate (i) at weight 3 (referee 14 §1.5, S38644).
8. Known part: at $j=1$ it follows from $\lambda(3)>\frac12$ (via CG$_4$), open; nothing in the window is known.

## Evidence

`attacks/round59-bk-star/17-incomplete-terms.md` §2.

## History

- 2026-11-23 created in round 59 (wave 3) by line 17.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
