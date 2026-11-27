---
id: S37786
aliases: [S37786]
kind: theorem
title: ESh (S37785) implies chi(W_m^(x)3) >= floor(m/4) m^(1+eps), hence chi(D^n_3) >= c n^(2+eps) and S0622 at k = 3
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round57-layer-three
uses: [S0001, S0004, S0337, S34130]
assumes: [S37785]
concludes: [S0622]
related: [S37783, S37784, S37781, S33307]
proofs: [attacks/round57-layer-three/04-layer-three-adversary.md]
referees: [attacks/round57-layer-three/09-referee-04.md]
superseded_by:
tags: [W-state, third-layer, reduction, super-quadratic]
lean:
statement_sha: 13920d52287a2bdb
---

## Statement

If [[S37785]] holds with exponent $\epsilon$, then for all large $m$, $\chi(W_m\otimes W_m\otimes W_m)\ge\lfloor m/4\rfloor\,m^{1+\epsilon}$, and $\chi(D^n_3)\ge\lfloor n/12\rfloor\lfloor n/3\rfloor^{1+\epsilon}$ for all large $n$. So [[S0622]] holds at $k=3$ with every exponent below $2+\epsilon$.

## Description

Reduction card. Write $\psi_c=W_m\otimes W_m\otimes W_c$, $K_c=\chi(\psi_c)$. At a stage $c$ take the decomposition $T_c$ and projector $\Pi=\frac12(I+\epsilon'Q)$ given by ESh, and two $X$-ones $i\ne j$ of $Q$ in the third block. For $z$ with $z_i=z_j=0$, $(Q\psi_c)(z)$ is a phase times $\psi_c(z+u)$, which vanishes (third-block weight $\ge2$); so $\langle0|_i\langle0|_j\Pi\psi_c=\frac12\psi_{c-2}$, and the images $\langle0|_i\langle0|_j\Pi t$ are stabilizer states or $0$. Hence $K_{c-2}\le\dim\operatorname{span}\{\Pi t\}=K_c-\mathrm{drop}\le K_c-m^{1+\epsilon}$ (the argument of [[S0337]]). Telescope over the $\lfloor m/4\rfloor$ stages $c=m,m-2,\dots$ (all $>m/2$). Transfer to $D^n_3$ by block parity projection [[S34130]], $\chi(D^n_3)\ge\chi(W_{\lfloor n/3\rfloor}^{\otimes3})$.

## Evidence

`attacks/round57-layer-three/04-layer-three-adversary.md`, Section 2 (Theorem G).

## History

- 2026-11-23 created in round 57 by line 04 (third-layer adversary).
- 2026-11-23 adopted into the ledger from round 57 (`attacks/round57-layer-three/`); refereed by attacks/round57-layer-three/09-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
