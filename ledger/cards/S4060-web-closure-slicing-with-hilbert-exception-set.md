---
id: S4060
aliases: [S4060]
kind: theorem
title: Web closure slicing - a high web equal to the layer off low flats and E gives C(n,k) <= sum D_k(dim F) + h_E(k)
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S0620, S4170]
assumes: []
concludes: []
related: [S2345, S2880, S3220, S3621, S3840, S3832]
proofs: [attacks/round35-repair/W3-D-note.md#sec-1]
referees: [attacks/round36-referee/referee-N15.md]
superseded_by:
tags: [2-adic-closure, layer-slicing, hilbert-function, successor]
lean:
statement_sha: c998b521779bf0c9
---

## Statement

Let $k\ge2$, $n\ge k$, $N=\binom nk$, $a_N=\lceil\log_2N\rceil$, $R=\mathbb Z_{(2)}[i]$, $\varpi=1+i$, let $D_k$ be as in [[S0041]] and $h$ the Hilbert function of [[S0047]]. Fix an integer $e\ge0$ and put $T:=a_N-1+\lceil\frac k2(e+3)\rceil$. Let $G=\sum_\alpha b_\alpha\tau_\alpha\mathbf 1_{B_\alpha}$ be a finite sum of stabilizer pieces with $b_\alpha\in\varpi^{-e}R$ and $\dim B_\alpha>T$ for every $\alpha$. Let $\mathcal F$ be a finite family of affine flats and $E\subseteq\mathbb F_2^n$. If $G(x)=\mathbf 1_{\Lambda_k}(x)$ at every $x\in\mathbb F_2^n\setminus(\bigcup\mathcal F\cup E)$, on and off the layer, then
$$\binom nk\ \le\ \sum_{F\in\mathcal F}D_k(\dim F)+h_E(k).$$
If every $F\in\mathcal F$ has $\dim F\le T$, the right side is at most $|\mathcal F|D_k(T)+h_E(k)$.

## Description

The true form of clause 1 of the refuted S2345, and the step most users of that card mean. Apply S0052 to $G$ plus point pieces on the support of $\mathbf 1_{\Lambda_k}-G$, then count by S0047.

What was wrong with S2345(1) (`attacks/round35-repair/referee-X4.md`, Example E):

1. $h$ was an in-layer count. It must be the Hilbert function, so $E$ pays for its off-layer points. In-layer, the sealed form reads $\binom nk\le0$ on an explicit decomposition.
2. Its $D_k$ was no capacity. Here $D_k$ is S0041's, the dimension of $\mathrm{RM}(k,F)$.
3. Only $H'_{\mathrm{hi}}$ had a dimension bound. Here every piece of the web, shallow ones included, clears $T$.
4. Closure is not containment: S0052 gives $\Lambda_k\setminus E'\subseteq\mathrm{cl}_k(E')$, never $\Lambda_k\subseteq E'$.

[[S2880]](3) and [[S3220]](2) hold the case of the exchanged web with no extra low flats; [[S3840]](3) holds the telescoping web. This card has a free web. [[S3621]] is a stronger per-piece form; this one uses only refereed input.

## Evidence

`attacks/round35-repair/W3-D-note.md`, section 1. `attacks/round24-k5/04-slack.md` Theorem 4.2 for the threshold.

## History

- 2026-10-30 created in round 35 by agent W3-D as successor of S2345, clause 1.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N15.md`): Correct. $G$ plus point pieces on $\mathrm{supp}(\mathbf 1_{\Lambda_k}-G)$ is exact, all high pieces clear Theorem 4.2's threshold, $h$ is the Hilbert function. Sealed S0052's threshold is too weak; the route theorem, re-derived,
- 2026-10-30 $k\ge2$: the step is S4170(3) with $a=a_N$, without point pieces; attacks/round36-referee/Y1-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
