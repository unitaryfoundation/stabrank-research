---
id: S39065
aliases: [S39065]
kind: conjecture
title: Conj AT3 - some optimal decomposition of W_m^(x3) has Gram lambda_min >= chi^(-C) with C < 1/2; the exact certificate the norm route needs (stronger than the height-three bound)
status: stated
priority: parked
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S39066, S39063, S39060, S38190, S38192, S0350]
proofs: []
referees: []
superseded_by:
tags: [conjecture, amplitude-accounting, conditioning, W-tower, norm-based]
lean:
statement_sha: 96ea7d5d82edba46
---

## Statement

There are $C\in[0,\frac12)$ and $m_0$ such that for every integer $m\ge m_0$ there is a set $T$ of $\chi(W_m^{\otimes3})$ normalized stabilizer states on $3m$ qubits, with $W_m^{\otimes3}\in\mathrm{span}\,T$, whose Gram matrix $G_T=(\langle\hat t|\hat u\rangle)_{t,u\in T}$ satisfies
$$\lambda_{\min}(G_T)\ \ge\ \chi\big(W_m^{\otimes3}\big)^{-C}.$$

## Description

Amplitude accounting gives $\chi\ge\lambda_{\min}(G)/F$ (S39063(a)), and $F(W_m^{\otimes3})=(\frac9{4m})^3$ exactly (S39060). So AT$_3$ gives $\chi(W_m^{\otimes3})\ge(\frac{4m}9)^{3/(1+C)}$, which is superquadratic for $C<\frac12$, and then TG$'$ and S0023 (S39066).

AT$_3$ is carded as the exact requirement of the norm route at bounded height. Its relative forms are excluded by the pinning barrier S39063(c), (d).

Restatement checks.
1. **Not progress in the round-59 sense.** AT$_3$ implies the height-three bound $\chi(W_m^{\otimes3})\ge m^{2+\epsilon}$ (the statement of S38192), which already implies TG$'$. So it is that bound plus a conditioning witness: stronger, not smaller. It is recorded so that no later round proposes a weaker-looking amplitude target that is really this one.
2. **Consistent with multiplicativity.** If $\chi(W_m^{\otimes3})=\lceil m/2\rceil^3$, products of pair decompositions are optimal and orthonormal, and AT$_3$ holds with $C=0$.
3. **Fails exactly in the stall world.** If $\chi(W_m^{\otimes3})\le m^{2+\epsilon}$, then every optimal decomposition has $\lambda_{\min}\le m^{2+\epsilon}(\frac9{4m})^3=O(m^{\epsilon-1})$ (S39063(a)).
4. **Round-7 cap respected.** The statement is target-specific and claims nothing about conditioning of general stabilizer spans.
5. **$T$-analogue.** Polynomial conditioning of optimal decompositions of $T^{\otimes n}$ would give an exponential bound $\chi(T^{\otimes n})\ge(\cos\frac\pi8)^{-2n/(1+C)}$. It is consistent with $T^{\otimes2}$, whose optimal terms are orthogonal (S38608), and not known.

## Evidence

`attacks/round59-bk-star/12-large-m-scalars.md` §2.

## History

- 2026-11-23 created in round 59 (wave 2, line 12).
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`).
