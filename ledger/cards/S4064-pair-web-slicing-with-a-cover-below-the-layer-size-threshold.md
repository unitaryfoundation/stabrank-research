---
id: S4064
aliases: [S4064]
kind: theorem
title: Pair-web slicing with an overlap cover at any threshold up to a_N + ceil(7k/2), and the k = 5 conditional
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S3832]
assumes: []
concludes: []
related: [S2244, S2243, S2150, S2707]
proofs: [attacks/round35-repair/W3-D-note.md#sec-3]
referees: [attacks/round36-referee/referee-N100.md]
superseded_by:
tags: [Dicke, pair-web, slicing, layer-5, successor]
lean:
statement_sha: 55da1cc3942f7b92
---

## Statement

Let $k\ge2$, $N=\binom nk$, $a_N=\lceil\log_2N\rceil$, $T_0:=a_N+\lceil7k/2\rceil$, let $D_k$ be as in [[S0041]] and $h$ the Hilbert function of [[S0047]]. Let $\mathbf 1_{\Lambda_k}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$ with $c_l\in\mathbb Q(i)$. For an integer $T$ put $U_{\le T}=\bigcup_{\dim A_l\le T}A_l$ and $H^{(T)}=\{l:\dim A_l>T,\ v_\varpi(c_l)\le-3\}$. Let $k\le T\le T_0$ and let $E\subseteq\mathbb F_2^n$ contain $\mathrm{Ov}_3(H^{(T)})\setminus U_{\le T}$.

1. $\binom nk\le\big(M+\binom{|H^{(T_0)}|}2\big)D_k(T_0)+h_E(k)$.
2. If $k=5$, $0<\epsilon<\frac12$, $n$ is large and $h_E(5)\le\frac12\binom n5$, then $M>n^{2+\epsilon}$.

## Description

Successor of S2244, whose display is not proved as sealed. Its $a_N$ is $M$-based, while S0052 needs $\lceil\log_2N\rceil$, because it isolates layer points. That leaves a window of $M$ below $n^{k/2}$ where the sealed display is open (`attacks/round35-repair/referee-X4.md`). No counterexample is known.

The cure is a monotonicity. Raising the threshold to $T_0$ shrinks the deep set and grows the low union, so a cover at a lower $T$ still covers at $T_0$. Then [[S3832]] at $T_1=T_2=T_0$ applies. The cost is $D_k(T_0)$ in place of $D_k(T)$. When the threshold is already at least $T_0$, use [[S3832]] directly. The term $D_{k-1}(n)$ of S2244 is not needed.

Clause 2 is the $k=5$ conditional of S2244. Its regime is exactly the window, and it survives because the factor $n^{4+2\epsilon}$ leaves room for $\log^5n$.

Clause 2 is not a reduction from S2149: its hypothesis is a Hilbert bound on a cover, not the layer multiplicity of S2149. See [[S4063]].

## Evidence

`attacks/round35-repair/W3-D-note.md`, section 3.

## History

- 2026-10-30 created in round 35 by agent W3-D as successor of S2244.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N100.md`): Correct. Monotonicity chain checks, needing "at least 3" in $\mathrm{Ov}_3$ (S2243). S3832 at $T_1=T_2=T_0$ gives clause 1. $M(M+1)/2\le M^2$ and $4+2\epsilon<5$ give clause 2. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
