---
id: S2703
aliases: [S2703]
kind: lemma
status: refereed
priority: high
title: "Exact weight-3 codeword bound for distance-3 linear codes and affine cosets"
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
author: round31-argon-21
uses: [S0001, S0740, S1640, S2560, S2561, S2702]
related: [S0351, S2562, S2700, S2704]
proofs: [attacks/round31-argon/21-column-class-meet-3way-k3.md]
tags: [Dicke, third-layer, distance-3-code, quotient-code, steiner-triples]
referees: [attacks/round35-repair/referee-R05.md]
statement_sha: 8e59ab141164511f
---

## Statement

Let $\bar{A}_0 \subseteq \mathbb{F}_2^q$ be a linear code of dimension $d_{\mathrm{code}}$ and minimum Hamming distance $d_{\min}(\bar{A}_0) \ge 3$, and let $\bar{A} = u_0 + \bar{A}_0 \subseteq \mathbb{F}_2^q$ be any affine coset of $\bar{A}_0$. Let $I_{\mathrm{piv}} \subseteq [q]$ be an information set of size $d_{\mathrm{code}}$ for $\bar{A}_0$, and for $w \in \{0, 1, 2, 3\}$ let $m_w := |\{u \in \bar{A} \cap \Lambda_3 : |u \cap I_{\mathrm{piv}}| = w\}|$.

1. **(Pair Disjointness on $I_{\mathrm{piv}}$):** We have $m_0 \le 1 - \mathbf{1}_{0 \in \bar{A}}$, $m_1 \le d_{\mathrm{code}}$, and
   $$m_2 + 3 m_3 \le \binom{d_{\mathrm{code}}}{2}.$$

2. **(Sharp Weight-3 Coset and Linear Code Bounds):** Consequently,
   $$|\bar{A} \cap \Lambda_3| = m_0 + m_1 + m_2 + m_3 \le D_2(d_{\mathrm{code}}) - \mathbf{1}_{0 \in \bar{A}} - 2 m_3 \le D_2(d_{\mathrm{code}}) - \mathbf{1}_{0 \in \bar{A}},$$
   and when $0 \in \bar{A}$ ($\bar{A} = \bar{A}_0$):
   $$|\bar{A}_0 \cap \Lambda_3| \le \binom{d_{\mathrm{code}} + 1}{2} - 2 m_3 \le \binom{d_{\mathrm{code}} + 1}{2}.$$
   In particular, for any affine flat $A \subseteq \mathbb{F}_2^n$, the odd-class weight-3 count satisfies $N_3^{\mathrm{odd}}(A) \le s_{\max}(A)^3 \big(D_2(d_{\mathrm{code}}(A)) - \mathbf{1}_{0 \in A}\big)$, and if $s_{\max}(A) \le 1$ then $|A_{\mathrm{red}} \cap \Lambda_3| \le D_2(d - s_0(A)) - \mathbf{1}_{0 \in A}$.

## Description

Proved in Lemma 3.2 of `attacks/round31-argon/21-column-class-meet-3way-k3.md`. Because $d_{\min}(\bar{A}_0) \ge 3$, no two distinct vectors in $\bar{A} \cap \Lambda_3$ can share two coordinates in $[q]$. In particular, the $m_2$ pairs $\{a, b\} = u \cap I_{\mathrm{piv}}$ of $w = 2$ words and the $m_3$ triples of pairs inside $\mathrm{supp}(u) \subseteq I_{\mathrm{piv}}$ of $w = 3$ words are pairwise disjoint subsets of $\binom{I_{\mathrm{piv}}}{2}$, giving $m_2 + 3 m_3 \le \binom{d_{\mathrm{code}}}{2}$ and eliminating the $\frac{1}{3}\binom{d_{\mathrm{code}}}{2}$ excess of [[S0740]] and [[S2561]]–[[S2562]] at $k = 3$.

## Evidence

- Proof: `attacks/round31-argon/21-column-class-meet-3way-k3.md` (§3, Lemma 3.2).
- Computational verification: `scripts/r31_21_verify.py` (`S2709`).

## History

- 2026-10-22: Created and proved by Agent 21 in Round 31 Wave 2.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R05.md`): Minor. Clause 1 and the coset bounds are proved. The route never proves the closing "for any affine flat" sentence; S2560(1) gives it in two lines. |
- 2026-10-30 Route 21 Lemma 3.2 is a pair-disjointness count and never cites S0065; attacks/round36-referee/Y1-report.md.
