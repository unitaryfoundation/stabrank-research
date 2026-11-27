---
id: S3747
aliases: [S3747]
kind: computation
title: Experiment 4 as scripted - random Walsh-Dicke expansion checks, Alt_5 enumeration on 8 configurations, N_iso counts on 32
status: proved
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3502, S4284]
assumes: []
concludes: []
related: [S3567, S3566, S2322]
proofs: [scripts/round32_krypton_audit.py, attacks/round32-krypton/16-computational-round32-k7-ov4-and-m8-audit.md]
referees: []
superseded_by:
tags: [computation, diagonal-clifford, walsh-hadamard, Dicke, pure-cz]
lean:
statement_sha: aaa5a893f3c5ff7e
---

## Statement

Experiment 4 of `scripts/round32_krypton_audit.py` (seed 20261026324) reports zero violations of the following checks.

1. For 3,600 random matrices, 1,800 in $\mathrm{Sym}_n(\mathbb F_2)$ and 1,800 in $\mathrm{Alt}_n(\mathbb F_2)$, across $(n,k)\in\{5,6,7,8\}\times\{2,3,5\}$, the multilinear coefficients of $F_{B,k}$ satisfy [[S3502]]: they vanish above degree $k$, equal $(-2)^{|S|}C_{B,S}$ for $|S|\le k$, and on the 68,200 top monomials $C_{B,S}=i^{q_B(\mathbf 1_S)}$, real for $B\in\mathrm{Alt}_n$.
2. At $n=5$, on one state for each of the 8 configurations ($t_0\in\{0,1,2,4\}$, Cases A and B of [[S3501]](2)), the mean of $2^{t}$ over all 1,024 matrices of $\mathrm{Alt}_5(\mathbb F_2)$ equals the value in [[S3501]](2).
3. On one state for each of the 32 configurations ($n\in\{5,6,7,8\}$, $t_0\in\{0,1,2,n-1\}$, Cases A and B), $1+2^{1-n}N_{\mathrm{iso}}(S_0)$, with $N_{\mathrm{iso}}$ counted by enumerating the $X$-projection, equals the value in [[S3501]](2).

## Description

What the script checks, replacing the overclaimed [[S3567]]. That card's clause 2 reports the $\mathrm{Sym}_n$ and $\mathrm{Alt}_n$ expectation laws on "32 configurations". Reading the code (lines 1205-1299):

- $\mathbb E_{\mathrm{Alt}_n}[2^t]$ is enumerated only at $n=5$, which is 8 configurations. For $n\ge6$, `obs_alt` is assigned from `formula_alt`.
- $\mathbb E_{\mathrm{Sym}_n}[2^t]$ is never enumerated: at $n=5$, `obs_sym` is a closed form, and for $n\ge6$ it is assigned from `exact_sym`. It tests nothing, despite the comment on 4,096 matrices. That law is [[S2322]](1), already proved.
- $\min_{\mathrm{Alt}_n}2^t$ is enumerated only at $n=5$. The value at $n=7$ is assigned by the rule on line 1281, so "verified at odd $n\in\{5,7\}$" fails at 7.

Item 3 is a genuine count, but it only confirms the counting in the proof of [[S3501]](2). The mathematics is not in doubt: [[S3501]] and [[S3502]] prove it, and this card adds a sanity check.

## Evidence

Script `scripts/round32_krypton_audit.py`, Experiment 4; output table in route 16, section 4.2, which prints 10 of the 32 rows. No log file exists. The script was read for this card, not re-run: the "zero violations" is the route's record, backed by the `assert` statements at lines 1190 and 1299. The counts 3,600 and 68,200 were recomputed by hand from the loops.

## History

- 2026-10-30 created in round 35 by agent succ-13-15 as a restatement of S3567.
- 2026-10-31 Round 36: items 2 and 3 use S3501(2), unchanged in S4284; re-pointed; attacks/round36-referee/Y12-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
