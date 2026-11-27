---
id: S2565
kind: theorem
status: refuted
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
priority: high
tags: [Dicke, high-deep-locus, pair-web, two-scale-slicing, affine-flats, column-multiplicity]
uses: [S2560, S2562, S0065]
related: [S0023, S0622, S2149, S2561, S2566, S2567, S4111]
created: 2026-10-22
updated: 2026-10-22
author: round31-argon-14
title: "Two-scale pair-web slicing theorem and polynomial-dimension absorption for high-deep 3-overlaps"
proofs: [attacks/round31-argon/14-extremal-flats-krawtchouk-fanout.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
round: attacks/round31-argon
date: 2026-10-22
superseded_by: S4111
statement_sha: 4b155116ccd8b68b
---

## Statement

In the setting of [[S2140]] and [[S2244]], let $U = \mathrm{Supp}(\Phi) \subseteq \Lambda_k$ be covered by $r$ affine flats $A_1, \dots, A_r$ on $\Lambda_k$, let $U_{M,D} = \{x \in U : \deg_{\mathcal{A}}(x) \ge M,\, d_{\max}(x) \ge D\}$, let $I_{\ge D} = \{l \in [r] : d_l \ge D\}$, and for distinct $l_1, l_2, l_3 \in [r]$ with $l_1 \in I_{\ge D}$ let $A_{12} := A_{l_1} \cap A_{l_2}$, $A_{123} := A_{l_1} \cap A_{l_2} \cap A_{l_3}$, and $d_{12} := \dim A_{12}$, $d_{123} := \dim A_{123}$.

1. **(Two-Scale Pair-Web Slicing Bound):** For any two integer dimension thresholds $1 \le T_2 \le T_1 \le D$, let $\mathcal{H}_{T_1, T_2}(D)$ be the set of triples $(l_1, \{l_2, l_3\})$ with $l_1 \in I_{\ge D}$ and distinct $l_2, l_3 \in [r] \setminus \{l_1\}$ such that
   $$d_{123} \ge T_2, \qquad d_{l_1} - d_{12} \le T_1, \qquad d_{l_1} - d_{13} \le T_1, \qquad d_{12} - d_{123} \le T_1.$$
   Let $U_{M, D}^{\mathrm{sliced}}(T_1, T_2)$ be the set of points $x \in U_{M, D}$ covered by no heavy triple $(l_1, \{l_2, l_3\}) \in \mathcal{H}_{T_1, T_2}(D)$ with $l_1 \in I_{\ge D}(x)$ and $\{l_2, l_3\} \subseteq I(x) \setminus \{l_1\}$ (after absorbing any pair $(l_1, l_2)$ or triple $(l_1, l_2, l_3)$ whose affine span has codimension $< n - (D + 2T_1)$ as in [[S2242]]–[[S2244]]). Then
   $$|U_{M, D}^{\mathrm{sliced}}(T_1, T_2)| \le \frac{|I_{\ge D}|(r - 1)}{M - 1} D_k(D + T_1) + \frac{|I_{\ge D}| \binom{r - 1}{2}}{\binom{M - 1}{2}} \big(D_k(T_2 - 1) + D_k(D + 2T_1)\big).$$
   In particular, unlike the single-scale choice $T_1 = T_2 = T$ in [[S2244]] (where $d_{123} \le T - 1$ could only be sliced at $T = O(1)$ when $|I_{\ge D}|$ is large), choosing $T_2 \ll \big(\frac{M^2 \binom{n}{k}}{|I_{\ge D}| r^2}\big)^{1/k}$ and $D + 2T_1 \ll \min\!\big(\big(\frac{M \binom{n}{k}}{|I_{\ge D}| r}\big)^{1/k}, \big(\frac{M^2 \binom{n}{k}}{|I_{\ge D}| r^2}\big)^{1/k}\big)$ ensures $|U_{M,D}^{\mathrm{sliced}}(T_1, T_2)| = o(\binom{n}{k})$, while every surviving heavy triple $(l_1, \{l_2, l_3\}) \in \mathcal{H}_{T_1, T_2}(D)$ satisfies both $d_{123} \ge T_2$ and $d_{l_1} \le d_{123} + 2T_1$.

2. **(Decoupled Column-Class Tightening on Heavy Intersections):** For every intersection flat $A_T$ ($T \in \{\{l_1, l_2\}, \{l_1, l_2, l_3\}\}$) of dimension $d_T$, replacing the coarse bound $D_k(d_T)$ in the pair-web slicing by [[S2562]] bounds $|A_T \cap \Lambda_k|$ by
   $$|A_T \cap \Lambda_k| \le \binom{s_0(A_T)}{k}\mathbf{1}_{0 \in A_T} + \left(1 + \left(\frac{k-1}{2} + \frac{1}{k}\right) s_{\max}(A_T)\right) D_{k-1}(d_T),$$
   where $s_0(A_T) = |\bigcap_{l \in T} C_0(A_l)|$ and $s_{\max}(A_T) \le \min_{l \in T} \max(s_0(A_l), s_{\max}(A_l))$ by [[S2560]](2). In particular, if $s_0(A_T)\mathbf{1}_{0 \in A_T} \le T_2 - 1$, then $|A_T \cap \Lambda_k| \le D_k(T_2 - 1)$ holds even when $d_T$ is as large as $\Theta\!\big((T_2^k / s_{\max}(A_T))^{1/(k-1)}\big)$.

## Proof

**Part 1:** For each $x \in U_{M, D}^{\mathrm{sliced}}(T_1, T_2)$, fix $l_1 \in I_{\ge D}(x)$. As $\{l_2, l_3\}$ ranges over all $\binom{\deg_{\mathcal{A}}(x) - 1}{2} \ge \binom{M - 1}{2}$ pairs in $I(x) \setminus \{l_1\}$, $(l_1, \{l_2, l_3\}) \notin \mathcal{H}_{T_1, T_2}(D)$, so at least one of three events occurs:
- **(Case A: $d_{123} \le T_2 - 1$):** By [[S0047]], $|A_{123} \cap \Lambda_k| \le D_k(d_{123}) \le D_k(T_2 - 1)$. Summing over $|I_{\ge D}| \binom{r - 1}{2}$ triples $(l_1, \{l_2, l_3\})$ and dividing by $\binom{M - 1}{2}$ bounds the Case A locus by $\frac{|I_{\ge D}|\binom{r - 1}{2}}{\binom{M-1}{2}} D_k(T_2 - 1)$.
- **(Case B: $\max(d_{l_1} - d_{12}, d_{l_1} - d_{13}) \ge T_1 + 1$):** By [[S2242]] and [[S2244]], if a pair $(l_1, l_2)$ with $d_{l_1} \ge D$ and $d_{l_1} - d_{12} \ge T_1 + 1$ is not absorbed into an ambient flat of dimension $> D + T_1$, its intersection on $\Lambda_k$ has size at most $D_k(D + T_1)$. Summing over $|I_{\ge D}|(r - 1)$ ordered pairs $(l_1, l_2)$ and dividing by $M - 1$ yields $\frac{|I_{\ge D}|(r - 1)}{M - 1} D_k(D + T_1)$.
- **(Case C: $d_{12} - d_{123} \ge T_1 + 1$ and $d_{l_1} - d_{12} \le T_1$):** Applying [[S2243]] and [[S2244]] to the pair $(A_{12}, A_{l_3})$ with $d_{12} \ge D - T_1$ and relative drop $d_{12} - d_{123} \ge T_1 + 1$ bounds the unabsorbed triple intersection on $\Lambda_k$ by $D_k(D + 2T_1)$. Summing over $|I_{\ge D}|\binom{r - 1}{2}$ triples and dividing by $\binom{M - 1}{2}$ yields $\frac{|I_{\ge D}|\binom{r - 1}{2}}{\binom{M - 1}{2}} D_k(D + 2T_1)$.

**Part 2:** Immediate from [[S2560]](2) and [[S2562]](1). $\blacksquare$

## Evidence

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N04.md`, under this card.

## History

- 2026-10-30 attacks/round35-repair/W3-D-report.md: a counting statement on flat capacities; S2244 is cited for setting and absorption language only, and no inequality of it is used.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N04.md`): Wrong. Part 2 "in particular" fails: $k=4$, $s_0=T_2-1$, $e\ge T_2$ swap pairs. Part 1: "absorbing" undefined, not the route's theorem, double count flawed. |
- 2026-10-30 attacks/round36-referee/Z4-report.md: Wrong in attacks/round36-referee/referee-N04.md; the in-particular of Part 2 fails and Part 1 has no proof. S4111 keeps the Part 2 display and the triple arithmetic.
