---
id: S39943
aliases: [S39943]
kind: proposition
title: direct-sum barrier for W_m - clean and random lossy families certify gain at most 9.7 t^0.468, gain m^eta needs W-content kappa >= m^(eta/2)/4 or exponential AND at scale log m, and the canonical family is GAIN itself
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round61-gain
uses: [S39941, S39942, S4532, S39601]
assumes: []
concludes: []
related: [S39940, S39944, S39600, S4484, S2303]
proofs: [attacks/round61-gain/02-direct-sum.md]
referees: [attacks/round61-gain/06-referee-02.md]
superseded_by:
tags: [full-support, W-state, direct-sum, barrier, gain, round61]
lean:
statement_sha: a5485c4842ff4e43
---

## Statement

Notation of [[S39941]]; $\mathcal F$ is an isolating family for $W_m$ with $t$ units, $G(m)=\mathrm{fs}(W_m)/Q(m-1)$.
(a) $\Gamma(\mathcal F)\le39\,\kappa(\mathcal F)\,t^{0.468}$, and $\Gamma(\mathcal F)\le9.7\,t^{0.468}$ if $\mathcal F$ is clean.
(b) If $\Gamma(\mathcal F)\ge m^\eta$ then $\chi(\mathcal H_{\mathcal F})\ge\kappa(\mathcal F)\ge m^{\eta/2}/4$ or $Q(\lfloor\log_2m\rfloor+2)\ge m^{\eta/2}$.
(c) If $\mathcal F$ is clean, there is a flat $A$ of codimension $\le D_{\mathcal F}+2+\lfloor\log_2t\rfloor$ with $W_m=\mathbf 1_A$ on $U_{\mathcal F}$, so $\mathrm{fs}_{U_{\mathcal F}}(W_m)=\mathrm{fs}_{U_{\mathcal F}}(\mathbf 1_A)$.
(d) If the direction spaces $\vec F_i$ are independent uniform $D$-dimensional subspaces with $D\le m-t-2\log_2m-\omega(1)$, then $\mathcal F$ is isolating and clean with probability $1-o(1)$.
(e) For the canonical family $F_i=O\cap\{x_i=1\}$, $i\in[m]$: $U=O$, $D=m-2$, $\kappa=\lceil m/4\rceil$, and $\frac12\mathrm{fs}(W_m)\le\mathrm{fs}_O(W_m)\le\mathrm{fs}(W_m)$. On the coordinate subspace of $R\subseteq[m]$, $|R|=r$, the same flats give $D=r-2$ and $\Gamma\ge\frac12G(r)$.

## Description

Proofs. (a) [[S39942]] with $Q(\ell)\le7^{\lceil\ell/6\rceil}\le7^{(\ell+5)/6}$ ([[S4532]]) at $\ell=\lfloor\log_2t\rfloor+2$: $Q(\ell)\le7^{7/6}t^{\log_27/6}\le9.7\,t^{0.468}$. (b) $4\kappa Q(\ell)\ge\Gamma$ and $t\le m$. (c) Step 1 of S39942 with $S'=S$. (d) A fixed nonzero vector lies in $\vec F_i$ with probability $\le2^{D-m}$; cleanness needs $\vec F_i$ to avoid the $2^{t-1}-1$ nonzero vectors $\sum_{a\in B}e_a$, $B\subseteq S$ even, and isolation the $m-t$ vectors $e_i+e_j$, $j\notin S$; the union bound gives failure $\le t(2^{t-1}+m)2^{D-m}=o(1)$. (e) Odd vectors have a coordinate 1, so $U=O$; phases on $O$ are restrictions of phases, so $\mathrm{fs}_O(W_m)=\mathrm{ph}_O(W_m|_O)$ and [[S39601]](b) applies; a group of $\ge5$ units has a weight-5 point in its trace, so groups of four are optimal in $\kappa$.

Meaning.
- Clean families (in particular random lossy ones, by (d)) carry no W-content: their certified gain is the local growth $Q(D+\ell)/Q(D)$ of AND over $\ell=O(\log m)$ dimensions, which is $O(1)$ if $Q$ is polynomial, and at most $9.7t^{0.468}$ in any case.
- A polynomial gain needs flats containing heavy unit sums so densely that every partition of the units into $m^{\eta/2}/4$ groups leaves a heavy sum inside one group and inside some flat; otherwise it proves exponential AND ($Q(\ell)\ge2^{\eta(\ell-2)/2}$ at $\ell=\lfloor\log_2m\rfloor+2$).
- By (e), "some isolating family with $D\ge c'm$ has $\mathrm{fs}_U(W_m)\ge m^\eta Q(c'm)$" is equivalent to the lossy form $\mathrm{fs}(W_m)\ge m^\eta Q(c'm)$ of GAIN (factor 2): restricting to flats yields no weaker sufficient statement.

## Evidence

`attacks/round61-gain/02-direct-sum.md` §1.4.

## History

- 2026-11-23 created in round 61 by line 02.
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`); refereed by attacks/round61-gain/06-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
