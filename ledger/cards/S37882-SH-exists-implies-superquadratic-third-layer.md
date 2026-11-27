---
id: S37882
aliases: [S37882]
kind: theorem
title: reduction - SH-exists(theta) (S37881) gives chi(W_m^(x)3) >= (c_0/4) m^(1+theta), hence for theta > 1 chi(D^n_3) >= n^(2+eps) for every eps < theta - 1, i.e. S0622 at k = 3
status: proved
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S35821]
assumes: [S37881]
concludes: [S0622]
related: [S37747, S37746, S0023, S0623, S37703, S37704]
proofs: [attacks/round57-layer-three/07-referee-03.md, attacks/round57-layer-three/03-local-uncertainty.md]
referees: []
superseded_by:
tags: [third-layer, W-state, reduction]
lean:
statement_sha: c3cbf260d75112a0
---

## Statement

If SH$_\exists(\theta)$ of S37881 holds with constants $c_0,m_0$, then $\chi(W_m\otimes W_m\otimes W_m)\ge\frac{c_0}4m^{1+\theta}$ for all $m\ge m_0$. If moreover $\theta>1$, then for every $\epsilon<\theta-1$, $\chi(D^n_3)\ge n^{2+\epsilon}$ for all large $n$.

## Description

The proof of [[S37747]] verbatim, which never used that *every* optimal decomposition has the Pauli. Descent from $(m,m,m)$: at a shape in $[\lceil m/2\rceil,m]^3$ take the optimal $T$ and the Pauli $Q$ of SH$_\exists$, with two $X$-ones $i\ne j$ in block $X$. The R5 move (proof of [[S35821]], valid for any target vanishing where block $X$ has two ones): $\frac12(I-Q)$ kills $T_Q=\{t:Qt=t\}$ and maps the other terms to stabilizer states or $0$; $\langle0_i0_j|Q\phi=0$ and $\langle0_i0_j|\phi$ is the shape with block $X$ shortened by $2$. So $\chi(\text{shape})\ge c_0m^\theta+\chi(\text{shorter shape})$. The descent leaves the window only when a block drops below $\lceil m/2\rceil$, after losing $\ge\lfloor m/2\rfloor+1$ coordinates two per stage: at least $m/4$ stages, all in the window. Transfer: $\prod_{j=1}^3\frac12(I-Z_{A_j})$ maps $D^{3m}_3$ to $W_m^{\otimes3}$ and stabilizer states to stabilizer states or $0$; $\chi(D^n_3)$ is nondecreasing in $n$. Conclusion: [[S0622]] at $k=3$, hence the goal [[S0023]] by [[S0623]].

Since SH$(\theta)$ ([[S37746]]) implies SH$_\exists(\theta)$, this card subsumes S37747. SH$_\exists$ is the right target because SH with its universal quantifier implies that product decompositions of $W_m^{\otimes3}$ are not optimal ([[S37884]]).

## Evidence

`attacks/round57-layer-three/07-referee-03.md` §1.5 (re-derivation of the descent); `attacks/round57-layer-three/03-local-uncertainty.md` §1.7 (Theorem SH).

## History

- 2026-11-23 created in round 57 by referee 07 (of line 03).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
