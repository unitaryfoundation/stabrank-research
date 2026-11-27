---
id: S1142
aliases: [S1142]
kind: theorem
title: depth is nearly free at every layer - spans containing 1_{Lambda_k} with e_min >= 2L+2 and dimension chi(D^n_k) + O_k(n^(k-1)) + 4L + 2
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004, S0100, S0314, S0662, S0663, S0940, S1141]
related: [S0620, S0740, S0055, S0664, S0667, S0624, S0630, S0727, S1143]
proofs: [attacks/round29-depth/27-cheap-deep-layers.md]
referees: [attacks/round29-depth/33-referee-27.md]
superseded_by:
tags: [Dicke, exact, 2-adic, exchange, upper-bound, general-k]
lean:
statement_sha: 0785304d2507c386
---

## Statement

For $k\ge2$ and $e\ge0$ let $f^{(k)}_e(n)=\min\{\dim V:V\text{ stabilizer-spanned},\ \mathbf 1_{\Lambda_k}\in V,\ e^{\min}(V,\mathbf 1_{\Lambda_k})\ge e\}$, and $a(L)=L+3+\lceil\log_2(L+1)\rceil$. If $L\ge1$ and $a(L)\le n-k$, then
$$f^{(k)}_{2L+2}(n)\le\sum_{j=0}^{k-2}\chi(D^{n-1-j}_{k-j})+\Big\lceil\frac{n-k-3}2\Big\rceil+4L+2,$$
and if $n\ge k+4$ then $f^{(k)}_4(n)\le\sum_{j=0}^{k-2}\chi(D^{n-1-j}_{k-j})+\lceil(n-k-4)/2\rceil+4$. In particular, for $n\ge6$, $\chi(D^n_2)\le f^{(2)}_e(n)\le\chi(D^n_2)+n/2+2e$ for every even $e$ with $4\le e\le\max(4,2L_{\max}(n)+2)$, where $L_{\max}(n)=\max\{L\ge1:a(L)\le n-2\}=n-5-\log_2n+O(1)$ for $n\ge7$ and $L_{\max}(6)=0$.

## Description

Deep decompositions of the Dicke layer cost almost nothing beyond optimal ones. Take $R=\{x_{n-1}=\dots=x_{n-k+1}=1,\ x_0+x_1+x_2+x_3=1\}$. It meets $\Lambda_k$ in four affinely independent points. Push the non-degenerate two-strand chain of the [[S0662]] example ($m=L+3$, levels in binary, $4L+2$ pieces, target two non-coplanar lines with $e^{\min}=2L+2$ by [[S0663]]) into $R$ by an affine injection. Decompose the rest of $\mathbf 1_{\Lambda_k}$ over the fibres $\{x_{n-1}=\dots=x_{n-j}=1,\ x_{n-1-j}=0\}$, with the last fibre's leftover points in pairs, all off $R$. The gadget lemma [[S1141]] keeps the depth. The $e=4$ form uses the affinely independent five-point cell of $V_4$ ([[S0940]]) in $R=\{\dots,\ x_0+\dots+x_4=1\}$. The $k=2$ inequality uses $\chi(D^{n-1}_2)\le\chi(D^n_2)$ ([[S0314]]).

Reading: [[S0620]] says a span of dimension $K$ containing $\mathbf 1_{\Lambda_k}$ has depth $\gtrsim\frac2{k^2}nK^{-1/k}$, so cheap decompositions must be deep. This card says the converse direction carries no information: any even depth up to about $2n$ is available at additive cost $O_k(n^{k-1})+2e$. Hence a lower bound on the size of deep decompositions is never easier than a lower bound on $\chi(D^n_k)$ itself ([[S1143]]). It is the target-relative form of "depth alone is cheap" ([[S0055]], [[S0664]]).

## Evidence

- Route file Section 3: Lemma 3.1, Theorem 3.2, Remark 3.5 (every $k$).
- Exact instances (`uv run --with numpy python scripts/r29_27_glue.py gadgets v4n6 v4n7 chain1n7 amax`). Lattice depth $4$ at $(n,M)=(6,6)$, $(7,8)$ ($V_4$) and $(7,10)$ (chain $L=1$). The identities at $n=8,9,10$ ($M=11,22,31$, presented depth $4,6,8$) are checked exactly by `scripts/r29_27_glue.py v4n8 chain2n9 chain3n10`. The chain gadgets with binary level coding are checked standalone: $e^{\min}=4,6$ at $L=1,2$.
- Level coding: the binary coding of the S0663 exact checks (`scripts/r29_03_halving.py`, $r=\lceil\log_2(L+1)\rceil$ level coordinates), which is what $a(L)$ counts. S0663's proof is coding-free (equal slice sizes force at most two consecutive levels; any two labels form a line), so any injective level coding works.
- Referee recomputation with independent code (`scripts/r29_33_glue.py`, `scripts/r29_33_deep.py chain1 v4cell v4n6 chain1n7`): $e^{\min}=4$ exactly (brute force over all bases inside $\Sigma$) at $(n,M)=(6,6)$ and $(7,10)$.

The construction only controls spans of dimension $\chi(D^n_k)+O_k(n^{k-1})$; rank-attaining spans ([[S0624]], [[S0727]]) are not touched, but a proof of [[S0624]] cannot survive adding $O_k(n^{k-1})$ dimensions.

## History

- 2026-10-10 created in round 29 by route 27.
- 2026-10-10 refereed Correct after fix by round 29 route 33 (`attacks/round29-depth/33-referee-27.md`, S1142): flat $R$, affine independence, embedding and push-forward, off-$R$ fibre decomposition and independence, the $O_k(n^{k-1})$ count, the $V_4$ form and the $k=2$ arithmetic re-derived; S0663 checked to cover the binary level coding. Statement fix (well-definedness only): old "$L_{\max}(n)=\max\{L\ge0:a(L)\le n-2\}=n-5-\log_2n+O(1)$ (with $a(0)=+\infty$)", new "$L_{\max}(n)=\max\{L\ge1:a(L)\le n-2\}=n-5-\log_2n+O(1)$ for $n\ge7$ and $L_{\max}(6)=0$" (the old max is over an empty set at $n=6$). `related` + S0667, S0624. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
