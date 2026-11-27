---
id: S3993
aliases: [S3993]
kind: theorem
title: Three-regime partition of an overlap set and the free-cone overlap bound on a coordinate subcube
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S2722, S3992]
assumes: []
concludes: []
related: [S3182, S3994, S2726]
proofs: [attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#sec-3, attacks/round35-repair/W2-K-note.md#sec-2]
referees: [attacks/round36-referee/referee-N91.md]
superseded_by:
tags: [Dicke, free-cone, overlap-decomposition, double-counting, round35]
statement_sha: 623afd955ad420ef
---

## Statement

In the setting of [[S3992]], let $T_{\mathcal{F}}(y) := \{l \in K : y \in W_l\}$ and, for an integer $\mu \ge 1$, $\mathrm{Ov}_\mu(\mathcal{F}) := \{y \in \mathcal{Q} : |T_{\mathcal{F}}(y)| \ge \mu\}$. Partition
$$\mathrm{Ov}_\mu(\mathcal{F}) \cap \Lambda_k^{s_0} = \mathrm{Ov}_\mu^{\mathrm{cone}}(\mathcal{F}) \sqcup \mathrm{Ov}_\mu^{\mathrm{shift}}(\mathcal{F}) \sqcup \mathrm{Ov}_\mu^{(\ge 2)}(\mathcal{F})$$
according to whether $y$ lies in $\Lambda_k^{(0)}$, $\Lambda_k^{(1)}$ or $\Lambda_k^{(\ge 2)}$ of $W_{T_{\mathcal{F}}(y)}$. Then every $y \in \mathrm{Ov}_\mu^{\mathrm{cone}}(\mathcal{F})$ has $T_{\mathcal{F}}(y) \subseteq K^{(0)}$ and $y \in \Lambda_k^{(0)}(W_l)$ for all $l \in T_{\mathcal{F}}(y)$. Moreover, for every subset $U \subseteq \mathcal{Q}$ and every $1 \le t \le \mu$, with $\mathcal{A}^{(0)}_{\mu}(\mathcal{F}, U) := \{T_{\mathcal{F}}(y) : y \in \mathrm{Ov}_\mu(\mathcal{F}) \setminus U,\ T_{\mathcal{F}}(y) \subseteq K^{(0)}\}$,
$$\big|\mathrm{Ov}_\mu^{\mathrm{cone}}(\mathcal{F}) \setminus U\big| \le \min\!\left(\frac{1}{\binom{\mu}{t}} \sum_{T' \in \binom{K^{(0)}}{t}} \binom{s_0^{\mathcal{Q}}(W_{T'})}{k},\ \ \sum_{T \in \mathcal{A}^{(0)}_{\mu}(\mathcal{F}, U)} \binom{s_0^{\mathcal{Q}}(W_T)}{k}\right).$$

## Description

The Regime I part of [[S3182]](2), correct as sealed (referee R18), with two precise changes. The root's $U_{\le T_*}(\mathcal{Q})$ is replaced by an arbitrary $U$, since the double count never uses what $U$ is. At $U = \emptyset$ this is the form [[S3999]] needs. The range is $\mu \ge 1$, not $\mu \ge 2$. The root's active-cell family $\mathcal{A}_{\mathrm{act}}^{\ge \mu, (0)}$ is written out, as it was never defined.

Proof: by [[S3992]](1) each $y$ lies in $\Lambda_k^{(0)}(W_{T'})$ for all $\binom{|T_{\mathcal{F}}(y)|}{t} \ge \binom{\mu}{t}$ subsets $T' \subseteq T_{\mathcal{F}}(y)$ of size $t$, all inside $K^{(0)}$, and $|\Lambda_k^{(0)}(W_{T'})| = \binom{s_0^{\mathcal{Q}}(W_{T'})}{k}$ by [[S2722]](1).

The point of the bound: at $t = 1$ it has at most $|K^{(0)}|$ summands, not $\binom{|K|}{3}$.

Regimes II and III are in [[S3994]].

## Evidence

- `attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md`, Theorem 3.1(2), Regime I, and its proof.
- `attacks/round35-repair/W2-K-note.md`, section 2.
- `attacks/round35-repair/referee-R18.md`, notes on S3182.

## History

- 2026-10-30 created in round 35 by agent W2-K, successor of the partition and Regime I of S3182(2).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N91.md`): Correct. Partition is exhaustive; S3992(1) gives the cone membership and $T_{\mathcal F}(y)\subseteq K^{(0)}$; both double counts hold for any $U$, $\mu\ge1$, $1\le t\le\mu$, using S2722(1). |
