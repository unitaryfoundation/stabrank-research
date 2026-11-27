---
id: S3959
aliases: [S3959]
kind: theorem
title: Variable-support Steiner degree-drop bound for the k-layer of an affine flat
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S2820, S2821, S3958]
assumes: []
concludes: []
related: [S3140, S3145, S3962, S3967]
proofs: [attacks/round31-argon/43-distance4-hull-quotient-code-ov3-k3.md]
referees: [attacks/round36-referee/referee-N76.md]
superseded_by:
tags: [round35, Dicke, layer-hull, steiner-bound, degree-drop]
lean:
statement_sha: f1feb562d23b25e4
---

## Statement

In the setting of `S3958`, with $d := \dim A^{(k)}$,
$$k'\, |A \cap \Lambda_k| = \sum_{S \in \binom{V}{k' - 1}} |\mathrm{Ext}(S)| \le s_{\max} \binom{|V|}{k' - 1},$$
and hence
$$|A \cap \Lambda_k| \le \frac{s_{\max}}{k'} \binom{|V|}{k' - 1} \le \frac{s_{\max}}{k'} \binom{\min(n - r_1,\ k'(d + 1))}{k' - 1} \le \frac{s_{\max}}{k} \binom{n}{k - 1}.$$

## Description

Clause (2) of S3140, correct as sealed; the coordinator's `superseded_by` for S3140 names this card. Double-count pairs $(S, z)$ with $z$ of weight $k'$ in $\widetilde{A}$ and $S \subseteq \mathrm{supp}(z)$ of size $k' - 1$, and use S3958. The degree in $|V|$ drops from $k$ to $k - 1$ at the price of $s_{\max}$, with no free-cone term.

The last link uses $\frac{1}{k'}\binom{n - r_1}{k' - 1} \le \frac{1}{k}\binom{n}{k - 1}$. The route's product identity for this drops a factor; the ratio is $\prod_{t < r_1} \frac{k - t}{n - t} \le 1$ (R17). Harmless.

At $k = 3$, $r_1 = 0$ this is the second term of the minimum in sealed S3145(2), the only case in which that term is correct.

## Evidence

Route 43, section 1, Lemma 1.1(2). Referee: `attacks/round35-repair/referee-R17.md`, S3140.

## History

- 2026-10-30 created in round 35 by agent W2-I from clause (2) of S3140.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N76.md`): Minor. Double count and the $|V|$ bound are right. The route's product identity for the last link is false, off by $k/(k - r_1)$; the true ratio $\prod_{t < r_1} (k - t)/(n - t) \le 1$ needs only $n \ge k$. |
