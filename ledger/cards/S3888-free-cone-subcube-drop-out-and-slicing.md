---
id: S3888
aliases: [S3888]
kind: theorem
title: Free-cone subcube full-support drop-out and zero-penalty slicing at degree function psi-star
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S0004, S2880, S3020, S3797, S4042, S4119]
assumes: []
concludes: []
related: [S3028, S2884]
proofs: [attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md#sec-5, attacks/round35-repair/referee-R12.md]
referees: [attacks/round36-referee/referee-N88.md]
superseded_by:
tags: [round35, Dicke, free-cone-subcube, degree-reset]
lean:
statement_sha: 084c4a32a7129e27
---

## Statement

In the setting of [[S4042]], with $\varpi^3$-normalized coefficients as in [[S2880]] and $T_* = a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + 5)\rceil$, let $T \subseteq [M]$ with $0 \in A_T$ and $s_0 = |C_0(A_T)| > T_*$, let $\mathcal{Q}_T$, $\mathrm{cl}_{\mathrm{fc}}(T)$ be as in [[S4042]], let $s_{\mathrm{full}} := |\mathrm{cl}_{\mathrm{fc}}(T) \cap H| \ge 1$, and let $\psi_*$ be as in [[S3020]]. Suppose $2^{s_0 - \psi_*(s_{\mathrm{full}}) - 1} > \binom{s_0}{k} + |L(\mathcal{Q}_T)| 2^{T_*}$ and $\max_{l \in F_{\mathrm{prop}}^H(\mathcal{Q}_T)} \dim(A_l \cap \mathcal{Q}_T) \le s_0 - \psi_*(s_{\mathrm{full}}) - \lceil\log_2 M\rceil - 2$. Then $g_{\mathrm{full}, \mathcal{Q}_T}^H \equiv 0$ on $\mathcal{Q}_T$ and
$$\binom{s_0}{k} \le |L(\mathcal{Q}_T)| \cdot D_k(T_*) + h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal{Q}_T))}(k);$$
and if $M = \chi(D^n_k)$, then $\chi(D^n_k) \ge \chi(D^{s_0}_k) + s_{\mathrm{full}}$.

## Description

Successor of clause (1) of S3028, which is correct. Clause (2) of S3028 is false as sealed and is repaired in S3889. Added here: $s_{\mathrm{full}} \ge 1$, needed for $\psi_*$ and S3020, and $M = \chi(D^n_k)$ for the rank inequality, as in S2884.

Proof: if $g_{\mathrm{full}, \mathcal{Q}_T}^H \not\equiv 0$, S3020(1) gives $2^{s_0 - \psi_*(s_{\mathrm{full}})}$ support points, while the support lies in $\Lambda_k$, the low union and the proper union, of total size $< 2^{s_0 - \psi_*(s_{\mathrm{full}}) - 1} + 2^{s_0 - \psi_*(s_{\mathrm{full}}) - 2}$. Then S3021(1), (2) with $|\mathcal{Q}_T \cap \Lambda_k| = \binom{s_0}{k}$ (S2884(1)).

## Evidence

- `attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md`, Theorem 5.2(1).
- `attacks/round35-repair/referee-R12.md`, S3028 note, clause (1).

## History

- 2026-10-30 created in round 35 by agent W2-F, successor of S3028(1).
- 2026-10-30 attacks/round35-repair/W3-B-report.md: S2884(1) only, now S4042, for $\mathcal Q_T$, $\mathrm{cl}_{\mathrm{fc}}(T)$ and the layer count; S2883 was notation.
- 2026-10-30 attacks/round36-referee/Z4-report.md: uses S3021(1) and the first display of (2), which stand in S4119.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N88.md`): Correct. S3020(1) against the size hypotheses forces $g\equiv0$; S4119(2) at $F=\mathcal Q_T$ gives the slicing bound; restriction to $\mathcal Q_T$ with $s_{\mathrm{full}}$ pieces dropped gives the rank bound. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
