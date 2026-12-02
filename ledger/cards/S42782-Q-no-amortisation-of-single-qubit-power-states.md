---
id: S42782
aliases: [S42782]
kind: question
title: Q NOAM - is the amortised exact T-rate r(lambda) at least 2 for every lambda outside the 5 stabilizer and 12 T-type values (no amortisation of single-qubit power states)
status: stated
priority: normal
date: 2026-12-02
round: attacks/auto-S42050-code-postselection
uses: [S42047]
related: [S42050, S42049, S42781, S42053, S42052]
proofs: []
referees: []
superseded_by:
tags: [T-state, T-count, lower-bound]
lean:
statement_sha: 6137d743efa553ce
---

## Statement

With $r(\lambda)=\inf_l m_l(\lambda)/l$ as in [[S42047]] and $\omega=e^{i\pi/4}$: is $r(\lambda)\ge2$ for every $\lambda\in\mathbb C$ outside $\{0,\pm1,\pm i\}\cup\{\omega^{\pm1},\omega^{\pm3},\pm(\sqrt2\pm1),\pm i(\sqrt2\pm1)\}$? (Stronger form: is $m_l(\lambda)=l\,m_1(\lambda)$ for all $\lambda$ and $l$?)

## Description

What it asks. Whether making many copies of one single-qubit state can ever be cheaper per copy than making one, measured in $T$ states consumed by postselected stabilizer circuits. The twelve $T$-type values have rate 1 ([[S42052]]); the question is whether every other non-stabilizer value has rate at least 2.

Why it matters. A yes answers [[S42050]] in the negative. If $r(\lambda)\ge2$ outside these 17 values, then $h(\delta_\lambda)+0.014\,r(\lambda)\ge0.028>A=0.02298134$ for every other $\lambda$, so the $\lambda$ in S42050 must lie among the 17 values. By the description of S42050, those values contribute at most $0.258<1-\alpha\theta=0.80264$. This closes the Vandermonde route [[S42047]] to [[S41810]].

Evidence. Lengths $l\le2$ ([[S42053]]) and $l\le7$ with codes of at most 2 generators ([[S42781]]) show no amortisation at all. The weaker bound $r\ge\max(1,\log_2H(\lambda))$ of [[S42052]] is the only general tool. A proof would need a monotone of postselected stabilizer operations that is additive on $P_\lambda^{\otimes l}$ and at least 2 on every non-$T$-type $\lambda$, or the analogous statement for codes.

## History

- 2026-12-02 created by agent A (claim PR #80, ids S42780-S42819).
