---
id: S3967
aliases: [S3967]
kind: theorem
title: Active-cell degree-drop bound on A_T cap Lambda_k and on the in-layer cell hull under the swap cap
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S3959, S3962, S3964, S3966]
assumes: []
concludes: []
related: [S3144, S3968]
proofs: [attacks/round31-argon/43-distance4-hull-quotient-code-ov3-k3.md, attacks/round35-repair/W2-I-note.md#sec-4]
referees: [attacks/round36-referee/referee-N76.md]
superseded_by:
tags: [round35, Dicke, active-cell, layer-hull, degree-drop]
lean:
statement_sha: 4d0626b89808229d
---

## Statement

In the setting of `S3966`, let $d := \dim A_T^{(k)}$, $r_1 := r_1(A_T^{(k)})$, $V := V_{\mathrm{var}}(A_T^{(k)})$, $d_* := \dim F_*(T)$, $r_1^* := r_1(F_*(T))$.

1. If $B = A_T^{(k)}$ satisfies the hypothesis of `S3966` and $r_1 < k$, then
$$|A_T \cap \Lambda_k| \le \min\!\left(D_{k - r_1 - 1}(d) + \frac{\bar{d}(|T|) + k - r_1 - 1}{k - r_1} \binom{d}{k - r_1 - 1},\ \ \frac{\bar{d}(|T|) + k - r_1}{k - r_1} \binom{|V|}{k - r_1 - 1}\right).$$
2. If $B = F_*(T)$ satisfies the hypothesis of `S3966` and $r_1^* < k$, then
$$|\Omega_T^{(k)}| \le |F_*(T) \cap \Lambda_k| \le D_{k - r_1^* - 1}(d_*) + \frac{\bar{d}(|T|) + k - r_1^* - 1}{k - r_1^*} \binom{d_*}{k - r_1^* - 1}.$$

## Description

Replaces S3144(1), which is refuted: it inherits the false cutoff, with display value 14 against count 16 in the example of R17 for S3143. The proof is the route's substitution of the cap into S3959 and S3962, with $\bar{d}$ in place of $d^{\mathrm{rel}}_{\mathrm{cut}}$; item 2 applies them to the flat $F_*(T)$, which is its own layer hull.

Other changes from the sealed text. The degenerate case is excluded, since $k - r_1 = 0$ divides by zero. Each item names the $B$ whose hypothesis it needs. The sealed $k = 3$ display is read as the instance $r_1 = 0$ of item 1; at $r_1 = 3$ its second term is 0 against a count of 1. The sealed alternative $d_{\mathrm{cut}}(|T|)$ under S2763 has no user and is dropped, and the restriction to $k \in \{3, 5, 7\}$ is not needed.

For fixed $\mu_0, k$ and $T_* = O(\log nM)$ this gives $|A_T \cap \Lambda_k| = O_{\mu_0, k}(\log(nM))\, D_{k-1}(d)$.

## Evidence

Route 43, section 5, proof of Theorem 5.1(1); the corrected cutoff is S3966. Referee: `attacks/round35-repair/referee-R17.md`, S3144.

## History

- 2026-10-30 created in round 35 by agent W2-I as the successor of S3144(1).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N76.md`): Correct. Direct substitution of the S3966 cap into S3962 and S3959, the second with $A = F_*(T)$, its own layer hull. The S3966 proof (W2-I section 4) and recursion also checked: sound. |
