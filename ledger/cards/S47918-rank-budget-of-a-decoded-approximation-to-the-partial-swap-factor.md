---
id: S47918
aliases: [S47918]
kind: proposition
title: "Rank budget of a decoded approximation to the partial-swap factor U - (1+b) log N >= (1-b)(2k - l) - 2k L_x(b) - o(k) for a sum of N decoded stabilizers on (k,k,l) qubits"
status: refereed
priority: normal
date: 2026-12-15
round: attacks/auto-S47913-arxiv-rates
uses: [S0001, S41561, S47900, S47903, S47904, S47912, S47915]
assumes: []
concludes: []
related: [S47906, S47917, S47919, S47901]
proofs: [attacks/auto-S47913-arxiv-rates/README.md, attacks/auto-S47913-arxiv-rates/manuscript-2026-12-14.tex]
referees: [attacks/auto-S47913-arxiv-rates/referees.md#03-referee-s47918, attacks/auto-S47913-arxiv-rates/referees.md#04-referee-s47918]
superseded_by:
tags: [approximate-rank, asymptotic-spectrum, lower-bound, CCZ, planar-stability, partial-swap, unchecked-import]
statement_sha: e56dd303743d0fee
---

## Statement

For $0<t<1$ put $y_t=\sqrt{1-t^2}$ and $W_t=2(t+y_t)$, and for $0<x,t<1$ put $L_x(t)=1-xt-y_xy_t$. Let $0<x,u,b<1$ and $\rho>0$ satisfy
$$\lambda=\frac{4(1-y_u)}{W_u}<1,\qquad\rho<C_x(u):=1-\log_2\bigl(1+2^{-\lambda}\bigr)-\frac{4L_x(u)}{W_u}.$$
Let $\mathcal K$ be an infinite set of positive integers, and for each $k\in\mathcal K$ let the following be given: $r=\lfloor\rho k\rfloor$; a subspace $D\le\mathbb F_2^k$ of dimension $r$ with
$$\sum_{d\in D\setminus\{0\}}2^{-\lambda|d|}\ \le\ 2^r\Bigl(\frac{1+2^{-\lambda}}2\Bigr)^k;$$
a matrix $G$ whose rows are a basis of $D$, an $s\in\mathbb F_2^r$ and the matrix $U=U_s$ of [[S47915]]; integers $\ell\ge0$ and $N\ge1$; and a complex $4^k\times4^k$ matrix $W$ such that

(i) with the row index read as two registers of $k$ qubits and the column index as one register of $2k$ qubits, $W$ is a sum of at most $N$ tensors $(\mathrm{id}\otimes\mathrm{id}\otimes K)\,s'$, where $s'$ is a scalar multiple of a stabilizer state on three registers of $k,k,\ell$ qubits ([[S0001]]) and $K:(\mathbb C^2)^{\otimes\ell}\to(\mathbb C^2)^{\otimes2k}$ is linear;

(ii) $\|W\|_{op}\le1$;

(iii) $2^{2r-2k}\,\|W-U\|_F^2\to0$ as $k\to\infty$ in $\mathcal K$.

Then
$$\liminf_{k\to\infty,\ k\in\mathcal K}\ \frac1k\Bigl[(1+b)\log_2N-(1-b)(2k-\ell)+2k\,L_x(b)\Bigr]\ \ge\ 0 .$$

## Description

The spectral step of the arXiv version, and the only place where the unchecked import [[S47912]] enters. It says that a short third register cannot be decoded into the partial-swap factor $U$ with few stabilizer terms: each term saves $(1-b)$ per missing qubit of the third register at the source triangle, and the planar comparison caps the total saving. It plays the role of the two upper bounds in the proof of [[S47906]], with $\ell$ and the number of terms left free so that the reconstruction [[S47917]] can be plugged in.

Proof outline. Put $P=2^rWW^\dagger$, $R_0=\sum_{d\ne0}\sigma_s(d)S_d$, $X=P-R_0$. By [[S47915]] (c), (ii) and (iii), $\|X-I\|_F/\|I\|_F\le2\sqrt{2^{2r-2k}\|W-U\|_F^2}\to0$. For every compatible planar system ([[S47900]]) and every $0<\eta<1$:

- at $\eta S_u$ a swap of $|d|$ pairs has value $\eta[4k-4(1-y_u)|d|]$, and the sum inequality with the code condition gives $H_{u,\eta}(R_0)\le\eta[4k-4kL_x(u)-W_u(C_x(u)-\rho)k]$;
- at the triangles of parameter $b$ each term of $W$ has value at most $\eta[2k-(1-b)(2k-\ell)]$ ([[S47904]]), the $N$ terms are summed at width $\eta(1+b)$, and $W$ and its conjugate are contracted at $O$, so $H_{b,\eta}(P)\le\eta[4k-2(1-b)(2k-\ell)+2(1+b)\log_2N]$.

If the conclusion failed along a subsequence, [[S47903]] at a small fixed $\eta$ would give both $R_0$ and $P$ a deficit linear in $k$ at the target rectangle $S_x$, hence $\sup_HH_x(X)\le4k-\Omega(k)$ by the sum inequality, against $4k-o(1)$ from [[S47912]].

Every upper bound uses only the axioms of [[S41561]] and [[S47900]] with binary labels, so it holds on the whole class over which [[S47912]] takes its supremum. $\eta$ is fixed before $k$.

## Evidence

`attacks/auto-S47913-arxiv-rates/README.md`, Section 5. Manuscript, Sections 2 and 3, Lemma 6.

## History

- 2026-12-15 carded from the arXiv version (arXiv:2612.22763), with the quantifiers of the manuscript's "as $k\to\infty$" written out. Its effective status is capped by [[S47912]], which is unrefereed.
- 2026-12-15 refereed twice by fresh-context referees, both Correct (`attacks/auto-S47913-arxiv-rates/referees.md#03-referee-s47918`, `attacks/auto-S47913-arxiv-rates/referees.md#04-referee-s47918`), as an implication from the cited cards with [[S47912]] taken as given. Both checked the leg placement against [[S47912]] and [[S47903]], the value of a swap, the normalisation of the sum inequality at its three uses ($\eta W_u$, $\eta(1+b)$, $W_x$), the use of [[S47904]] before the decoding map and of its second clause for the conjugate, the choice of $\eta$ before $k$, and that the hypotheses imply the weight condition of [[S47915]]. Both also tested the Statement against exact decodings $W=U$ with a short third register: it would fail if $\sup_uC_x(u)>2(1-y_x)$ for some $x$, and on a grid of $x$ this does not happen, with the two sides agreeing to leading order as $x\to0$. Remark: at $\ell=0$ the cap [[S47904]] is used with an empty register at the origin. The refereed status is of the implication; the import is still unchecked.
