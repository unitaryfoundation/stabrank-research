---
id: S39264
aliases: [S39264]
kind: theorem
title: UTG on T-power bases implies chi(T^(x)N) >= c N^(2+eps) directly, without towers; the cap makes UTG exactly goal strength
status: refereed
priority: normal
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S0302]
assumes: [S39261]
concludes: [S0023]
related: [S39263, S38190, S38191, S39064, S0006]
proofs: [attacks/round59-bk-star/18-uniformity-in-Psi.md]
referees: [attacks/round59-bk-star/20-referee-18.md]
superseded_by:
tags: [W-tower, uniformity, T-state, reduction, transfer]
lean:
statement_sha: 77880df7199d5516
---

## Statement

Suppose the inequality of [[S39261]] holds with constants $(\delta,\epsilon,m_0)$ for every base of the form $\Psi=T^{\otimes k}$, $k\ge0$. Then there are $c>0$ and $N_0$, depending on $(\delta,\epsilon,m_0)$, such that $\chi(T^{\otimes N})\ge cN^{2+\epsilon}$ for all $N\ge N_0$.

## Description

Proof.
- *Transfer.* The proof of [[S0302]] is a postselected stabilizer map $F_m$ (its Description: Cliffords, Pauli projectors, ancillas) with $F_m(|{+}\rangle^{\otimes m}\otimes T^{\otimes a_m})=\kappa W_m$, where $\kappa\ne0$ and $a_m=4(m-h(m))\le4m-4$. The map $F_m\otimes I$ is admissible, so $\chi(W_m\otimes\Psi)\le\chi(T^{\otimes a_m}\otimes\Psi)$ for every $\Psi$.
- *Step.* $X_k=\chi(T^{\otimes k})$ is nondecreasing ($\langle0|$ on one copy). If $X_k<m^{2+\epsilon}$ and $m\ge m_0$, then $X_{k+a_m}\ge\min\{(1+\delta)X_k,m^{2+\epsilon}\}$.
- *Adaptive block size.* Take $m$ minimal with $m\ge m_0$ and $m^{2+\epsilon}\ge(1+\delta)X_k$. Each step multiplies $X$ by at least $1+\delta$ at cost $\le4(m_0+1)+4((1+\delta)X)^{1/(2+\epsilon)}$.
- *Counting.* At most one step starts in each level $[(1+\delta)^j,(1+\delta)^{j+1})$. A geometric sum gives $X_N\ge Y$ for some $N\le C_1\log Y+C_2Y^{1/(2+\epsilon)}$.

Readings.
- UTG ([[S39261]]) implies [[S0023]] at exactly the strength TG$'$ gives through [[S38191]]: exponent $2+\epsilon$, no log loss.
- The cap is essential. At fixed $m=m_0$ the uncapped law gives $\chi(T^{\otimes4(m_0-1)i})\ge(1+\delta)^i$ (S38190 check (5)).
- A proof of TG$'$ that never uses the tower structure of the base therefore proves the goal for $T$ directly, with towers dispensable.
- Contrapositive: if $\chi(T^{\otimes k})=O(k^c)$ with $c<2+\epsilon$, then $T$-powers absorb $W_m$ and UTG fails.
- Not affected by [[S39064]], which varies the block. Here the block is always $W_m$.

## Evidence

`attacks/round59-bk-star/18-uniformity-in-Psi.md` §1.4 (Theorem 3).

## History

- 2026-11-23 created in round 59 by line 18 (uniformity in Psi).
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/20-referee-18.md (fixes listed there).
