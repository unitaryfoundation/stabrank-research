---
id: S0061
aliases: [S0061]
kind: proposition
title: Dicke draft rem:noevidence, rho_2(1_{Lambda_2}) = Theta(n) (REFUTED)
status: refuted
date: 2026-09-29
round: writeup/dicke
uses: [S0041]
proofs: [writeup/dicke/main.tex]
referees: [attacks/round24-k5/11-referee-10.md]
related: [S0060]
tags: [Dicke, F2-shadow, refuted, paper-fix-pending]
statement_sha: 9ae3755b62e08171
---

## Statement

$\rho_2(\mathbf 1_{\Lambda_2})=\Theta(n)$, so the $\mathbb F_2$ shadow gives no evidence of a superlinear rank for $D^n_2$ (remark rem:noevidence, `writeup/dicke/main.tex` l. 1543–1545).

## Description

False: [[S0060]] gives $\rho_2(\mathbf 1_{\Lambda_2})\ge(1-o(1))n^2/(4\log_2^2n)$. The draft's subsection title (l. 1525) and intro l. 150 are also false as worded; Thm F2cap itself is correct. Referee 11 §5 lists the exact LaTeX corrections P1–P5. **Paper fix pending (awaiting the user).**

## Evidence

`attacks/round24-k5/11-referee-10.md` §5; `REPORT.md` (Paper items awaiting the user).

## History

- 2026-10-02 card created (backfill of round 24), already refuted.
