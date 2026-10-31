---
id: S2603
aliases: [S2603]
kind: proposition
title: Exact product-state stabilizer extent lower bound for Dicke states at the magic crossover angle
status: refereed
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001]
assumes: []
concludes: []
related: [S0023, S0045, S0338, S0351, S0622, S1125]
proofs: [attacks/round31-argon/16-computational-audit-dicke-sl.md#sec-3, scripts/round31_argon_audit.py]
referees: [attacks/round36-referee/referee-N68.md]
superseded_by:
tags: [dicke, stabilizer-extent, stabilizer-fidelity, product-state-witness, magic-angle, sinha-lovitz]
statement_sha: e8ccdd8c4f616fab
---

## Statement

For every $n \ge 1$ and $0 \le k \le n$, let $|D^n_k\rangle = \binom{n}{k}^{-1/2} \sum_{x \in \Lambda_k} |x\rangle$ be the normalized $n$-qubit Dicke state of Hamming weight $k$, and for $c \in (0, 1/2]$ let $|\phi_c\rangle = \sqrt{1-c}|0\rangle + \sqrt{c}|1\rangle$, which has single-qubit stabilizer fidelity $F_S(|\phi_c\rangle) = \max\big(1-c, \frac{1}{2}+\sqrt{c(1-c)}\big)$. The unique parameter $c_* \in (0, 1/2]$ minimizing $F_S(|\phi_c\rangle)$ is the magic crossover parameter
$$c_* = \frac{2-\sqrt{2}}{4} = \sin^2(\pi/8), \qquad F_S(|\phi_{c_*}\rangle) = 1 - c_* = \frac{2+\sqrt{2}}{4} = \cos^2(\pi/8),$$
with reciprocal base $\alpha_* = 1/F_S(|\phi_{c_*}\rangle) = 4 - 2\sqrt{2} = \sec^2(\pi/8)$. Evaluating the product-state extent inequality $\xi(|D^n_k\rangle) \ge |\langle \phi_c^{\otimes n}|D^n_k\rangle|^2 / F_S(|\phi_c\rangle)^n$ at $c = c_*$ gives the exact closed-form lower bound
$$\xi(|D^n_k\rangle) \ge \binom{n}{k} \left(\frac{c_*}{1-c_*}\right)^k = \binom{n}{k} (\sqrt{2}-1)^{2k} = \binom{n}{k} (3 - 2\sqrt{2})^k,$$
which equals $\max_{c \in (0, 1/2]} |\langle \phi_c^{\otimes n}|D^n_k\rangle|^2 / F_S(|\phi_c\rangle)^n$ whenever $k \le c_* n$. In particular, at $k = \lfloor c_* n\rfloor$, $\xi(|D^n_k\rangle) \ge \big(\frac{2}{\sqrt{\pi n}} - O(n^{-3/2})\big)(4 - 2\sqrt{2})^n$.

## Description

Applies the Bravyi et al. [BBC+19] 1-qubit fidelity multiplicativity $F_S(|\phi_c\rangle^{\otimes n}) = F_S(|\phi_c\rangle)^n$ to the symmetric product probe $|\phi_c\rangle^{\otimes n}$ against $|D^n_k\rangle$. Because $F_S(|\phi_c\rangle) = 1-c$ on $(0, c_*]$, the factor $(1-c)^n$ in the denominator cancels $(1-c)^n$ in $|\langle \phi_c^{\otimes n}|D^n_k\rangle|^2 = \binom{n}{k}c^k(1-c)^{n-k}$, leaving $\binom{n}{k}(c/(1-c))^k$, which is maximized at $c = c_* = \sin^2(\pi/8)$ where $c_*/(1-c_*) = \tan^2(\pi/8) = (\sqrt{2}-1)^2$. Combined with Sinha-Lovitz Theorem 3.5 / Corollary 6.2, this immediately yields $\chi_\delta(|D^n_{\lfloor cn\rfloor}\rangle) = \Omega_{c,\delta}(n^2/\log n)$ for every fixed $c \in (0, 1)\setminus\{1/2\}$ and $\delta \in [0, 1)$.

## Evidence

Proved in `attacks/round31-argon/16-computational-audit-dicke-sl.md` (Section 3.1, Proposition 3.1) and numerically tabulated in `scripts/round31_argon_audit.py` (Task 3A–3B).

## History

- 2026-10-22 created and proved in round 31 by Agent 16 (Route 16).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N68.md`): Correct. Overlap, crossover $c_*$, closed form, maximality for $k\le c_*n$ and the Stirling constant all re-derived; the local limit error at $k=\lfloor c_*n\rfloor$ is relative $O(1/n)$. |
