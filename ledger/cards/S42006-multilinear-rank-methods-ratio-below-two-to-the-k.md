---
id: S42006
aliases: [S42006]
kind: theorem
title: barrier for degree-k rank methods - a k-linear map to matrices has rank at least ((N+1)/(2N))^k B_k on some product of k stabilizer states, B_k its largest rank on product vectors; so R_k < 2^k C_k and the count chi^k >= R_k / C_k certifies at most rank 2
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42005-bilinear-rank-methods
uses: [S0001, S42002]
assumes: []
concludes: []
related: [S42005, S42007, S42000, S41800]
proofs: [attacks/auto-S42005-bilinear-rank-methods/01-barrier.md, attacks/auto-S42005-bilinear-rank-methods/02-construction.md]
referees: [attacks/auto-S42005-bilinear-rank-methods/03-referee-S42006.md]
superseded_by:
tags: [flattening, barrier, certificate, 2-design, NORM-BASED]
lean:
statement_sha: 7e39fc8244e381d8
---

## Statement

Let $N=2^n$, $k\ge1$, and let $\Phi:(\mathbb C^N)^{\otimes k}\to\mathbb C^{a\times b}$ be a nonzero linear map. Put
$$B_k(\Phi)=\max_{\psi_1,\dots,\psi_k}\mathrm{rank}\,\Phi(\psi_1\otimes\dots\otimes\psi_k),\qquad C_k(\Phi)=\max_{s_1,\dots,s_k}\mathrm{rank}\,\Phi(s_1\otimes\dots\otimes s_k),$$
the first maximum over arbitrary vectors of $\mathbb C^N$ and the second over $n$-qubit stabilizer states. Then
$$C_k(\Phi)\ \ge\ \Big(\frac{N+1}{2N}\Big)^kB_k(\Phi).$$
In particular $R_k(\Phi)=\max_\psi\mathrm{rank}\,\Phi(\psi^{\otimes k})$ satisfies $R_k(\Phi)\le B_k(\Phi)<2^kC_k(\Phi)$.

## Description

What it says. A rank method of degree $k$ flattens $\psi^{\otimes k}$: if $\psi=\sum_{j\le r}c_js_j$ then $\psi^{\otimes k}$ is a combination of the $r^k$ products $s_{j_1}\otimes\dots\otimes s_{j_k}$, so $r^k\ge\mathrm{rank}\,\Phi(\psi^{\otimes k})/C_k$, which is at most $R_k/C_k$. This card says $R_k/C_k<2^k$, so the certified bound is $r>1$, that is $\chi(\psi)\ge2$ and no more, for every $k$ and every $n$. Letting $k$ grow with $n$ does not help. At $k=2$ it answers [[S42005]]: the ratio is bounded, by $4$. At $k=1$ it is [[S42002]].

Proof. Induction over the slots, using only the Statement of [[S42002]]. Product vectors span $(\mathbb C^N)^{\otimes k}$ and $\Phi\ne0$, so $B_k\ge1$. Fix $\psi_1,\dots,\psi_k$ with $\mathrm{rank}\,\Phi(\psi_1\otimes\dots\otimes\psi_k)=B_k$ and put $c=(N+1)/(2N)$. The map $L_1(\varphi)=\Phi(\varphi\otimes\psi_2\otimes\dots\otimes\psi_k)$ is linear and nonzero, with largest rank at least $B_k$, so by [[S42002]] some stabilizer state $s_1$ has $\mathrm{rank}\,L_1(s_1)\ge cB_k$. Next $L_2(\varphi)=\Phi(s_1\otimes\varphi\otimes\psi_3\otimes\dots\otimes\psi_k)$ is linear, and $\mathrm{rank}\,L_2(\psi_2)=\mathrm{rank}\,L_1(s_1)\ge cB_k>0$, so some stabilizer state $s_2$ has $\mathrm{rank}\,L_2(s_2)\ge c^2B_k$. After $k$ steps $\mathrm{rank}\,\Phi(s_1\otimes\dots\otimes s_k)\ge c^kB_k$. Each $s_i$ depends on the earlier choices; nothing uniform over tuples is needed. Finally $\psi^{\otimes k}$ is a product vector, so $R_k\le B_k$, and $c>\frac12$.

Why the worry in [[S42005]] was misplaced. Products of stabilizer states are not a 2-design on the tensor product, and a single second-moment average over tuples does lose (it has uncontrolled mixed marginals, and an explicit map on which it loses a factor $R$ is in `01-barrier.md`). The comparison here is with the largest rank on product vectors, not on all of $(\mathbb C^N)^{\otimes k}$, and it is made one slot at a time.

Further statements in the two pointers, not part of this Statement and not separately refereed: the supremum of $R_k/C_k$ over $\Phi$ is exactly $\rho_1(n)^k$, with $\rho_1(n)$ the degree-one supremum, approached by tensor powers of degree-one maps (attained when $\rho_1(n)$ is, which is known at $n=1$); slots that are antilinear are covered in the same way, so every complex-linear function of $\psi\psi^\dagger$ is covered; exact values at $n=1$ ($36/25$ for $k=2$) and for diagonal maps.

Scope. The count used is the ordered one, $r^k$. For a map on $\mathrm{Sym}^k$ with the symmetric count $\binom{r+k-1}{k}$ this card, applied to $\Phi$ composed with the symmetriser, still gives a ratio below $2^k$, which caps what such a method can certify at about rank $k+1$ (an upper limit, sharp only for small $k$); whether anything above rank $2$ is actually certified this way is [[S42007]]. Counts refined by coincidence patterns of the indices, rank arguments that use more than subadditivity, and real-linear maps are not covered.

## Evidence

`attacks/auto-S42005-bilinear-rank-methods/01-barrier.md`, Section 5 (Main Theorem), and `attacks/auto-S42005-bilinear-rank-methods/02-construction.md`, Parts 1 and 4. The two files were written by two agents working independently, one asked to bound and one to construct; both arrived at this statement and this proof.

## History

- 2026-12-02 created by the autonomous agent (run 14). Not refereed.
- 2026-12-02 referee (`attacks/auto-S42005-bilinear-rank-methods/03-referee-S42006.md`, fresh-context subagent): Correct. The induction was checked with every quantifier (one fully determined map per step, nonzero because it has positive rank at the previous vector); the "in particular" holds also when $R_k=0$; five small cases at $n=1$, $k=2$ agree, including $B_2=R_2=36$, $C_2=25$ for the 36 product forms; side claims (a) to (d) of the Description confirmed, with four wording fixes applied the same day (the certificate inequality, "approached" for "attained", $B_k\ge1$ made explicit, and the symmetric cap stated as an upper limit). The referee also derived the case $n=1$ independently of S42002. Not verified by the referee: S42002 itself, on which everything rests for $n\ge2$. Status set to refereed.
