---
id: S3965
aliases: [S3965]
kind: lemma
title: Hull zero-support even-swap subflat chain and singleton layer pinning
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S2761, S2820, S2821, S3964]
assumes: []
concludes: []
related: [S3143, S3966, S2763]
proofs: [attacks/round31-argon/43-distance4-hull-quotient-code-ov3-k3.md]
referees: [attacks/round36-referee/referee-N76.md]
superseded_by:
tags: [round35, dicke, layer-hull, zero-support-even-swap, singleton-pinning]
lean:
statement_sha: c75285d961830cd4
---

## Statement

In the setting of `S3964`, let $x_0 \in \Omega_T^{(k)}$ and $B \in \{F_*(T), A_T^{(k)}\}$. Let $r_w(x_0) := |C_w(B) \cap \mathrm{supp}(x_0)|$ and
$$V^{(0)}(B, x_0) := \bigoplus_{w \in \mathcal{V}_{\mathrm{nz}}(B)} \mathrm{Even}\big(C_w(B) \setminus \mathrm{supp}(x_0)\big), \qquad E^{(0)}_{\mathrm{hull}}(B, x_0) := x_0 + V^{(0)}(B, x_0) \subseteq B.$$
Then

1. $\dim E^{(0)}_{\mathrm{hull}}(B, x_0) = \sum_w \max(0,\, s_w(B) - r_w(x_0) - 1) \ge d_{\mathrm{pair}}(B) - (k - r_1(B)) \ge s_{\max}(B) - 1 - (k - r_1(B))$;
2. $E^{(0)}_{\mathrm{hull}}(F_*(T), x_0) \subseteq E^{(0)}_{\mathrm{hull}}(A_T^{(k)}, x_0) \subseteq E^{(0)}_{\ker}(x_0) \subseteq A_T$, with $E^{(0)}_{\ker}$ of `S2761`;
3. $E^{(0)}_{\mathrm{hull}}(B, x_0) \cap \Lambda_{\le k+1} = \{x_0\}$;
4. for every $l' \in H \setminus T$ and every $T' \supsetneq T$ in $H$, $E^{(0)}_{\mathrm{hull}}(B, x_0) \cap A_{l'} \cap \Lambda_k = E^{(0)}_{\mathrm{hull}}(B, x_0) \cap A_{T'} \cap \Lambda_k = \emptyset$.

## Description

Clause (2) of S3143, correct as sealed. The inclusion into $E^{(0)}_{\ker}$ uses that a hull swap class lies in $C_0(A_T)$ or in one column class (S2821(1)). Item 3 is the even-step weight argument: a point of the subflat is $x_0 + u$ with $u$ of even weight and disjoint from $\mathrm{supp}(x_0)$; S2761 alone would give $\Lambda_{\le k}$ only for the kernel flat.

## Evidence

Route 43, section 4, Theorem 4.1(2). Referee: `attacks/round35-repair/referee-R17.md`, S3143.

## History

- 2026-10-30 created in round 35 by agent W2-I from clause (2) of S3143.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N76.md`): Correct. Items 1-4 checked: $\sum_w r_w = k - r_1(B)$; S3964 and S2821(1) give the chain into $E^{(0)}_{\ker}$; $u$ even and disjoint from $\mathrm{supp}(x_0)$ gives item 3; $x_0 \notin A_{l'}$ gives item 4. |
