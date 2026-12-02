---
id: S42163
aliases: [S42163]
kind: theorem
title: Any state covering a Hamming ball of radius 0.197K with support at most 2^(0.7166K) has stabilizer rank 2^(0.02298134K)
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41810-triorthogonal-completion
uses: [S0001, S41561, S41567, S41801, S41805, S41806, S41821]
related: [S41810, S41822, S41823, S42160, S42161, S42164]
proofs: [attacks/auto-S41810-triorthogonal-completion/01-ball-cover-reduction.md]
referees: [attacks/auto-S41810-triorthogonal-completion/04-referee-S42163-S42164-c.md, attacks/auto-S41810-triorthogonal-completion/05-referee-S42163-S42164-d.md]
tags: [Dicke, T-state, lower-bound, exponent, spectral-point]
statement_sha: 9b0847108276ccd2
---

## Statement

Let $\theta=42895/10^5$, $\alpha=46010/10^5$, $t_K=\lfloor\alpha\lfloor\theta K\rfloor\rfloor$ and $\beta=h_2(\alpha\theta)$, where $h_2$ is the binary entropy ($\alpha\theta=0.19735\ldots$, $\beta=0.71661\ldots$). There is a constant $C$ such that for every sufficiently large even $K$ and every vector $\psi\in(\mathbb C^2)^{\otimes K}$ with $\langle x|\psi\rangle\ne0$ for all $x\in\{0,1\}^K$ of Hamming weight at most $t_K$ and with at most $2^{\beta K}$ nonzero computational-basis amplitudes,
$$
\log_2\chi(\psi)\ \ge\ 0.02298134\,K-C\log_2K .
$$

## Description

Corrected restatement of [[S42160]], whose constant $0.02298135$ was the rounded-up printout of round 66 line 21 Cert A; the certified value at these parameters is $0.0229813481\ldots$.

The Ramond crossing witness of [[S41821]] carries a binary Dicke state on the register $C_2$, and the Clifford that builds the witness is diagonal on $C_2$. A diagonal local map on $C_2$ therefore turns the witness built from any $\psi$ that is nonzero on the Hamming ball into the sum of the Dicke witnesses over all weights up to $q^*$, which is what the spectral argument of round 66 line 21 (Theorem 2.1) needs; no pigeonhole over weights remains. The hashing of [[S41805]] uses only the support of the label register, so the width bound and the BFG cap of the certified inequality are unchanged when the support has at most $2^{\beta K}$ elements. The Hamming ball of radius $t_K$ itself qualifies, with arbitrary nonzero amplitudes.

Inputs: the Euclidean prices of [[S41801]] (unrefereed OpenAI preprint), the crossing identity and decoupling of [[S41821]], and the exact-rational Cert A of line 21 Suite 3 (the same parameters as line 21 Theorem 2.1; [[S41822]] quotes a different certificate, line 23 Cert 7). The theorem turns exact Dicke synthesis into the weaker synthesis target [[S42161]].

## Evidence

Proof in `attacks/auto-S41810-triorthogonal-completion/01-ball-cover-reduction.md` (Lemmas 1 to 4, Theorem, Repair note). The certified constant is in `attacks/round66-exponent-push/30-referee1-line21-binary-dicke-exponential-rank.md` (Fix 2.1A).

## History

- 2026-12-02 Restated by agent D after the two Gap verdicts on [[S42160]] (constant only); awaiting two new referees.
- 2026-12-02 referees C and D (`attacks/auto-S41810-triorthogonal-completion/04-referee-S42163-S42164-c.md`, `attacks/auto-S41810-triorthogonal-completion/05-referee-S42163-S42164-d.md`), independent: Correct. Both checked the filter, the four local maps, hashing for arbitrary support, the Cert A width and cap term by term, and the slack $8.2\times10^{-9}$ below the certified $0.0229813481\ldots$. Minor remarks (proof heading, the cap card [[S41806]] in `uses`, the $o(K)$ wording) applied. Inputs taken as given: the prices of [[S41801]] and line 21's transport bound. Refereed.
