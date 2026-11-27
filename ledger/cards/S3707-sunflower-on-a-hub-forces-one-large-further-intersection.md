---
id: S3707
aliases: [S3707]
kind: theorem
title: A non-vanishing sunflower hull on a hub forces a single large further intersection flat
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2620, S3365, S3703, S3970]
assumes: []
concludes: []
related: [S3367, S3366, S3706, S3708]
proofs: [attacks/round35-repair/succ-07-note.md#sec-6]
referees: [attacks/round36-referee/referee-N103.md]
superseded_by:
tags: [round35, Dicke, multi-cell-sunflower, pair-hub, triple-hub, factor-M-free]
lean:
statement_sha: a495f58e438a0844
---

## Statement

In the setting of [[S3970]], let $T_0 \subseteq H$, $m_0 := |T_0| \ge 1$, $D := 3(m_0 - 1)$, and let $\mathcal{X} \subseteq A_{T_0} \cap \Lambda_k$ be a $p$-sunflower with $p \ge 3$ and $F_p := \mathrm{aff}_{\mathbb{F}_2}(\mathcal{X})$. If $g_{T_0}^H|_{F_p} \not\equiv 0$ and $p > T_* + D + \lceil\log_2 M\rceil + 3$, then there is a single $l^* \in H \setminus T_0$ with
$$\dim(F_p \cap A_{l^*}) \ge p - 3 - D - \lceil\log_2 M\rceil > T_*.$$

## Description

Successor of S3367(2). The sealed clause has $\psi_*(m_0) = \min(3(m_0 - 1), \lceil 12\sqrt{m_0\log_2(2m_0)}\rceil)$ and rests on S3366(2), which is `stated`: its use of S3365(2) needs $d' \ge \deg + \delta$, and the Sinha-Lovitz branch of $\psi_*$ is not covered. This card has a direct proof with the Reed-Muller branch only and does not use S3366. Hand computation gives $\psi_*(m) = 3(m-1)$ for $m \le 131$, so the constants at $m_0 \in \{2, 3, 4\}$ are the same ($3, 6, 9$). The range $m_0 \ge 132$ of the sealed clause is not recovered.

Since $F_p \subseteq A_{T_0}^{(k)}$ (S3703), the flat $F_p \cap A_{l^*}$ lies in $A_{T_0}^{(k)} \cap A_{l^*}$, which is the form the route wrote.

## Evidence

Proof in `attacks/round35-repair/succ-07-note.md` Section 6: degree bound S2620(1), outside-layer restriction S3365(2), exactness at off-layer points, pigeonhole over at most $M$ flats.

## History

- 2026-10-30 created in round 35 by agent succ-07.
- 2026-10-30 attacks/round35-repair/W2-J-report.md: replace S3160 by S3970.
- 2026-10-30 attacks/round35-repair/W3-E-report.md: setting now S3970, which holds the same $H$, $T_*$, $M$ and $g_T^H$ as S3160.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N103.md`): Correct. Degree at most $D$ (S2620(1)), S3365(2) at $F'=F_p$, exactness at off-layer points, pigeonhole over $[M]\setminus T_0$. All numerics recomputed; the S3365(2) case used was re-derived by hand. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
