---
id: S4333
aliases: [S4333]
kind: theorem
title: Dimension caps of residual m-cells at every mu_0 <= 8 with the real Smith ceiling, capacity inequality and conditional rank bound
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S2940, S3622, S3623, S3624, S3840, S3844, S4104]
assumes: []
concludes: []
related: [S3276, S3626, S3625, S3913, S3627]
proofs: [attacks/round38-prove/P02-note.md#s4333]
referees: [attacks/round38-prove/referee-Q03.md]
superseded_by:
tags: [Dicke, ambient-subflat, slicing, general-mu0, hilbert-function, successor, round38]
lean:
statement_sha: 239aa7a9c6ac7e8d
---

## Statement

In the setting of [[S3624]] let $\mu_0\le8$, $T=T_*(e_{\mathrm{sh}}+2)$, $M_{\mathrm{deep}}=|H_{\mathrm{deep}}|$, let $s_{\mathbb R}$ be as in [[S4104]], so $s_{\mathbb R}(m)=2,4,4,6,8,10$ for $m=3,\dots,8$ ([[S3840]]), and put
$$t_m:=T_*\big(e_{\mathrm{sh}}+s_{\mathbb R}(m)\big)+\Delta_m+m-1\qquad(3\le m\le\mu_0),\qquad t:=\max_{3\le m\le\mu_0}t_m.$$
If an $m$-cell $Q$ has an active atom outside $\mathcal H_m$, then $\dim A_Q\le t_m$. Consequently
$$\binom nk\le|L|\,D_k(T)+\sum_{m=3}^{\mu_0}\binom{M_{\mathrm{deep}}}mD_k(t_m)+h_{\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})\setminus U_{\le T}}(k),$$
and if the last term is at most $(1-\delta)\binom nk$ for some $\delta\in(0,1]$, then $2M^{\mu_0}D_k(t)\ge\delta\binom nk$.

## Description

Successor of [[S3276]], outcome B of round 38. [[S3624]] is the slicing; this card adds the caps of [[S3626]] at every $\mu_0\le8$ and the count over cells. At $\mu_0=4$ the caps are those of S3626.

What was wrong with S3276. Its web is the constant-coefficient web of S3263, which is not exact off the layer. Its depth $e_{\mathrm{sh}}+m-1$ is false at $m=4$ (Example D in the note, a Hadamard atom at depth $e_{\mathrm{sh}}+4$), so the right ceiling is $s_{\mathbb R}(m)$. Its inequality $D_k(d)\le\binom dk$ is false for every $d$. Its "subcompleteness" was undefined; it must be a Hilbert function.

Proof idea: $\epsilon(Q,a)$ of [[S3622]] is at most $s_{\mathbb R}(|Q|)$, by comparing the last invariant of a sign matrix with that of a nonsingular submatrix of full rank. The depth clause of [[S3623]] and the selection rule then bound $\dim A_{Q,a}$, and atoms are fibres of an affine map to $\mathbb F_2^{m-1}$.

Reading. As $a_\#\le k$, for fixed $k,\mu_0,e_{\mathrm{sh}},\Delta_m$ the bound $t$ is a constant, and the last clause gives $M\ge c\,n^{k/\mu_0}$ with no logarithm; compare [[S3913]], which works at the larger threshold with $a_N$. For $e_{\mathrm{sh}},\Delta_m=O(\log n)$ it gives $M\ge c\,(n/\log n)^{k/\mu_0}$. Both exceed $n^2$ for $k>2\mu_0$. The Hilbert hypothesis is open.

## Evidence

`attacks/round38-prove/P02-note.md`, sections S3276 and S4333.

## History

- 2026-10-31 created in round 38 by agent P02 as the successor of S3276.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q03.md`): Correct. $v(d_r(N))\le v(d_{\mathrm{top}}(N'))$ by Smith factorisation, then S3623 depth, selection, fibre codimension, subadditivity. Table $2,4,4,6,8,10$ agrees with S3840, S2162(1), S4243(1). $2M^{\mu_0}$ count checked. |
- 2026-10-31 Created in round 38 as the successor of S3276: caps at every $\mu_0\le8$ with ceiling $s_{\mathbb R}(m)$, capacity inequality, conditional rank bound; see attacks/round38-prove/P02-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
