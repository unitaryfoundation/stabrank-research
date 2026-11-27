---
id: S4324
aliases: [S4324]
kind: lemma
title: A high common core on a triple subflat excludes residual 4-atoms, and the diagonal indicator identity off Ov_5
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S2940, S3623, S3624, S4323]
assumes: []
concludes: []
related: [S3268, S3269, S3625, S3626]
proofs: [attacks/round38-prove/P01-note.md#S4324]
referees: [attacks/round38-prove/referee-Q01.md]
superseded_by:
tags: [Dicke, ambient-subflat, triple-hub, jump-4cells, round38]
lean:
statement_sha: 75b3bf2a09ce606f
---

## Statement

In the setting and notation of [[S4323]], let $l'\in H_{\mathrm{deep}}\setminus(S\cup\{l\})$, $E'=F_0\cap A_{l'}$, and let $E_{\mathrm{web}}=U_{\le T}\cup\mathrm{Res}_3\cup\mathrm{Res}_4\cup\mathrm{Ov}_5(H_{\mathrm{deep}})$ be the exceptional set of [[S3623]] at $\mu_0=4$.

1. If $\dim(E\cap E')>T_4$, then no $(Q,a)$ with $a|_S=b$ is active and outside $\mathcal H_4$, and $E\cap E_{\mathrm{web}}\subseteq U_{\le T}\cup\mathrm{Ov}_5(H_{\mathrm{deep}})$.
2. Let $F'$ be an affine flat, $u_1,u_2$ affine forms on $F'$ with $1,u_1,u_2$ linearly independent, $E_i=\{u_i=0\}$, $F_{\mathrm{diag}}=\{u_1+u_2=1\}$. Then $\mathbf 1_{E_1}+\mathbf 1_{E_2}=\mathbf 1_{F_{\mathrm{diag}}}$ on $F'\setminus(E_1\cap E_2)$. If moreover $E_1\subseteq A_{S\cup\{l\}}$ and $E_2\subseteq A_{S\cup\{l'\}}$, then $E_1\cap E_2\subseteq\mathrm{Ov}_5(H_{\mathrm{deep}})$, so the identity holds on $F'\setminus\mathrm{Ov}_5(H_{\mathrm{deep}})$.

## Description

Successor of S3269. For a family $E_1,\dots,E_r$, $r\ge2$, with common core $K$ of dimension $>T_4$, item 1 applies to any two indices: the core costs nothing, and no coset decomposition is needed. The sealed "complement decomposition into coset hyperplanes" exists only in codimension 1, where $E_j$ is already above the threshold. "Zero closure cost" of S3269 becomes the precise statement that $E$ adds nothing to the exceptional set outside $U_{\le T}\cup\mathrm{Ov}_5$.

Proof of 1. An unselected active atom forces $\dim E\le T_4+1$ by S4323(2). A core of dimension $\ge T_4+1$ in $E$ is then all of $E$, so $E\subseteq A_{S\cup\{l,l'\}}$, and every point of $E$ lies in five deep pieces. That contradicts activity. For the inclusion, a point of $E$ off $U_{\le T}\cup\mathrm{Ov}_5$ has $T_{\mathrm{deep}}(x)=Q$, so it could only be in $\mathrm{Res}_4$, on an atom over $b$.

Item 2 is clause (1) of S3269 without "equal telescoped discrepancy", which is undefined and unused. It is an identity of indicators. In the sound web corrections carry different phases, so it does not merge two web pieces.

## Evidence

`attacks/round38-prove/P01-note.md`, sections S3269 and S4324.

## History

- 2026-10-31 created in round 38 by agent P01 as successor of S3269.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q01.md`): Correct. Unselected atom gives $\dim E\le T_4+1$, so a core above $T_4$ equals $E$, which lies in five deep pieces, against activity. Inclusion uses S2940(3). Diagonal identity checked at all three values. |
- 2026-10-31 attacks/round38-prove/P01-report.md: successor of S3269 in the web of S3624.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
