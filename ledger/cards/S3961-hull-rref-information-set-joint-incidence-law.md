---
id: S3961
aliases: [S3961]
kind: lemma
title: RREF information-set joint incidence law on the top two slices of the reduced layer hull
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S2820, S2821, S3958]
assumes: []
concludes: []
related: [S3141, S2702, S3962]
proofs: [attacks/round31-argon/43-distance4-hull-quotient-code-ov3-k3.md]
referees: [attacks/round36-referee/referee-N76.md]
superseded_by:
tags: [round35, dicke, layer-hull, rref-information-set, joint-incidence]
lean:
statement_sha: b1290ef928b51d76
---

## Statement

In the setting of `S3958`, let $d := \dim A^{(k)}$, let $P \subseteq V$ with $|P| = d$ be such that $\mathrm{proj}_P : \widetilde{A} \to \mathbb{F}_2^P$ is an affine bijection, and for $0 \le w \le k'$ let $m_w := |\{z \in \widetilde{A} \cap \Lambda_{k'} : |\mathrm{supp}(z) \cap P| = w\}|$. Then $m_w \le \binom{d}{w}$ for $0 \le w \le k' - 1$, $m_0 \le 1 - \mathbf{1}_{0 \in \widetilde{A}}$, and
$$m_{k' - 1} + k'\, m_{k'} = \sum_{S \in \binom{P}{k' - 1}} |\mathrm{Ext}(S)| \le s_{\max} \binom{d}{k' - 1}.$$

## Description

Clause (1) of S3141, correct as sealed. S3141 is refuted by the last link of its clause (2); see S3962, S3963. A point $z$ with $|\mathrm{supp}(z) \cap P| = k' - 1$ contains one subset of $P$ of size $k' - 1$, a point with $\mathrm{supp}(z) \subseteq P$ contains $k'$, and S3958 counts the rest.

## Evidence

Route 43, section 2, Theorem 2.1(1). Referee: `attacks/round35-repair/referee-R17.md`, S3141.

## History

- 2026-10-30 created in round 35 by agent W2-I from clause (1) of S3141.
- 2026-10-30 attacks/round36-referee/Z2-report.md: the bijection $\mathrm{proj}_P$ is a hypothesis and route 43 never cites S2420; edge dropped.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N76.md`): Correct. Injection by $\mathrm{proj}_P$ gives the slice bounds and $m_0$; incidence count weights slices $k' - 1$, $k'$ by $1$, $k'$, and S3958 bounds each fibre. Also holds at $k' = 1$. |
