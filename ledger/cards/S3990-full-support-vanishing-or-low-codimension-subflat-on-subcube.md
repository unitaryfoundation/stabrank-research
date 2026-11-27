---
id: S3990
aliases: [S3990]
kind: theorem
title: Full-support vanishing or a forced low-codimension proper subflat on a coordinate subcube
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S0004, S0041, S3020]
assumes: []
concludes: []
related: [S3181, S2882, S2884]
proofs: [attacks/round35-repair/W2-K-note.md#sec-1, attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#sec-2]
referees: [attacks/round37-referee/referee-R30.md]
superseded_by:
tags: [Dicke, coordinate-subcube, full-support-sector, round35]
statement_sha: 17da7b6039b22991
---

## Statement

Let $\mathbf{1}_{\Lambda_k^n} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be an exact decomposition on $\mathbb{F}_2^n$ ($n \ge k \ge 2$), let $T_* \ge k$, and let $\mathcal{Q} = \mathbb{F}_2^S \times \{0\}_{[n]\setminus S}$ be a coordinate subcube with $|S| = s_0 > T_*$. Take $L(\mathcal{Q})$, $F_{\mathrm{full}}^H(\mathcal{Q})$, $F_{\mathrm{prop}}^H(\mathcal{Q})$, $g := g_{\mathrm{full},\mathcal{Q}}^H$ and $\psi_*$ from [[S3020]] at $F = \mathcal{Q}$. Put $W_l := A_l \cap \mathcal{Q}$ and $r := |F_{\mathrm{full}}^H(\mathcal{Q})| \ge 1$, and suppose
$$2^{s_0 - \psi_*(r) - 1} > \binom{s_0}{k} + |L(\mathcal{Q})|\, 2^{T_*}.$$
Then exactly one of the following holds.

- **(A)** $g \equiv 0$ on $\mathcal{Q}$. The pieces of $L(\mathcal{Q}) \sqcup F_{\mathrm{prop}}^H(\mathcal{Q})$ restricted to $\mathcal{Q}$ then form an exact decomposition of $\mathbf{1}_{\Lambda_k^{s_0}}$, so $M \ge \chi(D^{s_0}_k) + r$.
- **(B)** $g \not\equiv 0$ on $\mathcal{Q}$, and there is $l' \in F_{\mathrm{prop}}^H(\mathcal{Q})$ with
$$1 \le \mathrm{codim}_{\mathcal{Q}}(W_{l'}) \le \psi_*(r) + \big\lceil \log_2 |F_{\mathrm{prop}}^H(\mathcal{Q})| \big\rceil + 1.$$

## Description

Successor of the core of [[S3181]](2). What was wrong with the root: Branch A printed $\chi(D^n_k) = M \ge \dots$, but the decomposition is arbitrary, not optimal. Referee R18's example ($n = s_0 = 14$, $k = T_* = 2$, the 91 singletons plus $\pm\mathbf{1}_{\mathcal{Q}}$) has $M = 93$ and $\chi(D^{14}_2) \le 91$, and the sealed display reads $\chi \ge \chi + 2$. The proof gives the bound for $M$. If the decomposition is optimal, $M = \chi(D^n_k)$ and the root's display returns.

[[S3181]](1) needs no successor: it is [[S3020]](1) at $F = \mathcal{Q}$, which R12 rates Correct, and the support inclusion is proved there. The only gain over [[S3020]](2) is that a coordinate subcube has $|\mathcal{Q} \cap \Lambda_k| = \binom{s_0}{k}$, so $\binom{s_0}{k}$ replaces $D_k(s_0)$ in the hypothesis.

The sub-branches B1, B2, B3 of the root are [[S3991]].

## Evidence

- `attacks/round35-repair/W2-K-note.md`, section 1.
- `attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md`, Theorem 2.1 and its proof.
- `attacks/round35-repair/referee-R18.md`, notes on S3181.

## History

- 2026-10-30 created in round 35 by agent W2-K, successor of the dichotomy in S3181(2), with $M$ in place of $\chi(D^n_k)$.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R30.md`): Correct. W2-K section 1 proves both branches from S3020(1). Hypothesis gives $s_0 > \psi_*(r) + 1$, so S3020(1) applies; (A) counts $M - r$ surviving terms. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
