---
id: S35617
aliases: [S35617]
kind: theorem
title: ST(eta, gamma) implies UD-exists for every mu > max(1 - eta, (1 + gamma)/2), hence chi(D^n_3) >= n^(3/(1+3 mu)); NORM-BASED through S2303 on faces
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S35611, S34131, S35615]
assumes: [S35616]
concludes: [S35614, S33281]
related: [S35613, S2303]
proofs: [attacks/round53-pg/12-uncertainty-giant-webs.md]
referees: [attacks/round53-pg/15-referee-12.md]
superseded_by:
tags: [Dicke, third-layer, faces, uncertainty-principle, reduction, NORM-BASED]
lean:
statement_sha: 62bf12424a87631a
---

## Statement

[[S35616]] with parameters $\eta,\gamma$ implies [[S35614]] for every $\mu$ with $\max(1-\eta,\frac{1+\gamma}2)<\mu<\frac23$, and therefore $\chi(D^n_3)\ge n^{3/(1+3\mu)}$ for all large $n$ (in particular [[S33281]]).

## Description

For a covering term $s$ and the triple given by [[S35616]], apply [[S35611]](a) on $W=A_s\cap\{x_\tau=1\}$, of dimension $\ge d_s-3$ by [[S34131]]: kill the at most $K^{1-\eta}$ sparse traces avoiding the triple (one dimension each), expand every other term meeting $W$ properly (all of codimension $\le\gamma\log_2K$) into at most $K^\gamma$ phases, absorb nothing. Then $s'\le K+K^{1+\gamma}$ and
$$d_s\le3+K^{1-\eta}+12\sqrt{2K^{1+\gamma}\log_2(4K^{1+\gamma})}\le K^\mu$$
for large $K$; [[S35615]] finishes. NORM-BASED (S2303(2)). At $\eta=1$, $\gamma\to0$ the exponent tends to $\frac65$; the $\sqrt K$ comes from bounding the number of phases by $K^{1+\gamma}$, and fewer terms meeting the face would give more.

## Evidence

`attacks/round53-pg/12-uncertainty-giant-webs.md`, Section 2.6 (Theorem 2.7).

## History

- 2026-11-22 created in round 53 by line 12.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/15-referee-12.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
