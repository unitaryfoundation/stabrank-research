---
id: S3702
aliases: [S3702]
kind: theorem
title: Branch-A valuation-mismatch exclusion of the top-pair bit on phantom subflats
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3381, S3970, S3987]
assumes: []
concludes: []
related: [S3384, S3700, S3701]
proofs: [attacks/round35-repair/succ-07-note.md#sec-3, attacks/round32-krypton/07-unit-modulus-phantom-immune-downward-cascade.md#thm-51]
referees: [attacks/round36-referee/referee-N103.md]
superseded_by:
tags: [round35, Dicke, phantom-immunity, top-pair, branch-a, valuation-mismatch]
lean:
statement_sha: 303d2eefd9ab7133
---

## Statement

In the setting of [[S3381]] with $e_1 \ge 3$, let $x \in F_*(T, a)$ with $\hat{q}_{12}(x) = 1$. Then $v_\varpi(g_T^H(x)) = 2 - e_1$. Consequently, if $T' \supsetneq T$ satisfies $g_{T'}^H \equiv 0$ on $A_{T'} \ni x$ and $S := T' \setminus T$ has coefficients in $\mathbb{Q}(i)^\times$, then $v_\varpi(g_S^H(x)) = 2 - e_1$. In particular $\{y \in F_*(T,a) : \hat{q}_{12}(y) = 1\} \cap A_{T'} = \emptyset$ in each of the following cases: $g_S^H \equiv 0$ on $A_{T'}$; $\max_{l' \in S} e_{l'} \le e_1 - 3$; $|S_{\max}|$ is odd and its depth $e_{\max}(S)$ satisfies $e_{\max}(S) \ne e_1 - 2$.

## Description

Clause (3) of S3384, which is true and is re-carded here alone so that it survives the refutation of the root. No mathematical change. It lets Branch-A points be tracked on a phantom subflat: $\hat{q}_{12} = 1$ pins the valuation of $g_T^H$ at $2 - e_1$, while the phantom identity $g_T^H = -g_S^H$ forces the same valuation on $S$. The route's $\mathcal{N}_{\mathrm{vis}}$ in S3385 cites this clause for its Branch-A exclusion.

## Evidence

Proof in `attacks/round35-repair/succ-07-note.md` Section 3; it is the proof of Theorem 5.1(3) of route 07 with the three emptiness cases written out.

## History

- 2026-10-30 created in round 35 by agent succ-07.
- 2026-10-30 attacks/round35-repair/W2-J-report.md: replace S3160, S3164 by S3970, and S3380 by S3987 if S3380 is deprecated.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N103.md`): Correct. S3987(1) with S3381(1) gives $v_\varpi(g_T^H(x))=2-e_1$; the phantom identity transfers it to $S$; each of the three emptiness cases contradicts that finite value. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
