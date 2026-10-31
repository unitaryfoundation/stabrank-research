---
id: S3995
aliases: [S3995]
kind: theorem
title: Proper-subflat cell invariance and zero-support kernel on a coordinate subcube
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S2761, S2882]
assumes: []
concludes: []
related: [S3183, S3996]
proofs: [attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#sec-4]
referees: [attacks/round36-referee/referee-N91.md]
superseded_by:
tags: [dicke, coordinate-subcube, singleton-pinning, round35]
statement_sha: f414791bd521b576
---

## Statement

Let $\mathbf{1}_{\Lambda_k^n} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be an exact decomposition, $T_* \ge k \ge 2$, $\mathcal{Q} = \mathbb{F}_2^S \times \{0\}$ with $|S| = s_0 > T_*$, and take $L(\mathcal{Q})$, $F_{\mathrm{full}}^H(\mathcal{Q})$, $H_{\mathrm{prop}} := F_{\mathrm{prop}}^H(\mathcal{Q})$ from [[S2882]] at $F = \mathcal{Q}$. Put $W_l := A_l \cap \mathcal{Q}$, and for $\emptyset \ne T' \subseteq H_{\mathrm{prop}}$ with $W_{T'} := \bigcap_{l \in T'} W_l \ne \emptyset$ put $C_{T'} := W_{T'} \setminus \bigcup_{l'' \in H_{\mathrm{prop}} \setminus T'} W_{l''}$. Then:

1. For $T := F_{\mathrm{full}}^H(\mathcal{Q}) \sqcup T'$ we have $\bigcap_{l \in T} A_l \cap \mathcal{Q} = W_{T'}$, and the cell of $T$ in $F_{\mathrm{full}}^H(\mathcal{Q}) \sqcup H_{\mathrm{prop}}$ on $\mathcal{Q}$ equals $C_{T'}$.
2. For every $y_0 \in C_{T'} \cap \Lambda_k^{s_0}$, the upward zero-support kernel subflat $E_{\ker}(y_0) \subseteq W_{T'}$ of [[S2761]], taken for the flat $W_{T'}$ in $\mathbb{F}_2^S$, satisfies
$$\dim E_{\ker}(y_0) \ge s_0^{\mathcal{Q}}(W_{T'}) + d_{\mathrm{pair}}^{\mathcal{Q}}(W_{T'}) - k, \qquad E_{\ker}(y_0) \cap \Lambda_{\le k}^{s_0} = \{y_0\},$$
and $\big(E_{\ker}(y_0) \cap W_{l''}\big) \cap \Lambda_k^{s_0} = \emptyset$ for every $l'' \in H_{\mathrm{prop}} \setminus T'$.

## Description

Clause (1) of the refuted [[S3183]], whose proof stands (referee R18). Pieces full on $\mathcal{Q}$ are transparent to intersections and cells, and [[S2761]] applies inside $\mathbb{F}_2^S$ with $H' = H_{\mathrm{prop}}$. The hypothesis $y_0 \notin U_{\le T_*}(\mathcal{Q})$ of the root is not needed here. The emptiness for a superset $T'' \supsetneq T'$ follows from the $W_{l''}$ form, since $W_{T''} \subseteq W_{l''}$ for any $l'' \in T'' \setminus T'$.

## Evidence

- `attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md`, Theorem 4.1(1) and its proof.
- `attacks/round35-repair/referee-R18.md`, notes on S3183.

## History

- 2026-10-30 created in round 35 by agent W2-K, successor of S3183(1).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N91.md`): Correct. Clause 1 is set theory from the S2882 partition. Clause 2 is S2761(1),(2),(3) inside $\mathbb F_2^S$ with $H'=H_{\mathrm{prop}}$; the hypothesis $y_0\notin U$ is not needed. |
