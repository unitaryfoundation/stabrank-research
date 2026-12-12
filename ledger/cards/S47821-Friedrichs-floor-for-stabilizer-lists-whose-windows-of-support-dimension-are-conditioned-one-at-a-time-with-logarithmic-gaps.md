---
id: S47821
aliases: [S47821]
kind: theorem
title: Friedrichs floor for stabilizer lists whose windows of minimal support dimension are each well conditioned, with gaps log2(k^2/lambda)+5 between windows and loss 16 per window
status: refereed
priority: normal
date: 2026-12-09
round: attacks/auto-S46463-sum-gap-windows
uses: [S46460, S46461, S47581, S47620, S47660, S47822]
assumes: []
concludes: []
related: [S46463, S46465, S47660, S47701, S46466]
proofs: [attacks/auto-S46463-sum-gap-windows/README.md#02-proof-sum-gap]
referees: [attacks/auto-S46463-sum-gap-windows/referees.md#03-referee-s47820-s47821]
superseded_by:
tags: [Friedrichs-floor, conditioning, capture]
lean:
statement_sha: 9805cf0761e0dc58
---

## Statement

Let $K_r$, $U_r$ and $\epsilon_0$ be as in [[S46460]] ($0\le r<n/6$), $\mu$ as in [[S46461]], and $A_\sigma(u)$, $\ell_\sigma(u)$ as in [[S47620]]. For a stabilizer state $u$ let $m(u)=\min_\sigma\ell_\sigma(u)$, and let $f_r(\ell)=\ell(1-h(r/\ell))$ with $h$ the binary entropy. Let a list of $k$ stabilizer states on $n$ qubits be split into groups $G_1,\dots,G_p$ with $m(u)\in[M_i,L_i]$ for $u\in G_i$, where $2r\le M_1\le L_1<M_2\le\dots\le L_p$. Suppose group $G_i$ has $N_i$ states and a Gram matrix with least eigenvalue $\lambda_i>0$. Put $V=\mathrm{span}(G_1\cup\dots\cup G_p)$, $\theta_1=6N_12^{-f_r(M_1)}/(\lambda_1(1-2\epsilon_0))$, and for $i\ge2$ put $\epsilon_i=(|K_r|+k2^{L_{i-1}})2^{-n/2}$ and $\theta_i=3N_i(2\cdot2^{-f_r(M_i)}+k2^{L_{i-1}-M_i})/(\lambda_i(1-2\epsilon_i))$. If $\epsilon_0<\frac12$, and $\epsilon_i<\frac12$ and $\theta_i<1$ for all $i$, then $\mu(U_r,V)\ge16^{-(p-1)}\prod_{i=1}^p(1-\theta_i)$. In particular, for $r=\lfloor n/30\rfloor$, $k=2^{o(n)}$ and every $\lambda_i\ge2^{-o(n)}$: if $M_1\ge n/10$, $M_i\ge L_{i-1}+\log_2(k^2/\lambda_i)+5$ for $i\ge2$, and $L_{p-1}\le n/2-\log_2k-3$, then $\mu(U_r,V)\ge2^{-4.5p}$ for all large $n$.

## Description

Conventions:
- $A_\sigma(u)$ is the support flat of $u$ in the $\sigma$-eigenbasis, of dimension $\ell_\sigma(u)$. [[S47620]] uses it in its proof, and the Statement of [[S47660]] defines it.
- $f_0(\ell)=\ell$.
- The conditions $\epsilon_i<\frac12$ are for $i\ge2$; $\epsilon_0$ covers the first window.

Support toward FF [[S46463]], between the two known kinds of floor:
- the peak-bound multi-scale floors ([[S47660]], [[S47701]]) need no conditioning, but they need gaps of order $\sqrt{k\log k}$ between windows;
- the whole-list conditioned floor S47780 (pull request 227, not yet on main) needs no gaps, but it needs the whole list to be conditioned.

Here each window need only be conditioned by itself, gaps are logarithmic when $\lambda_i\ge k^{-O(1)}$, and FF's floor $2^{-\delta n}$ holds for up to $\delta n/4.5$ windows.

Proof:
- Glue the windows one at a time with the gap-of-a-sum lemma [[S47822]] (each $\theta_i\ge0$). At step $i$, $W$ is the sum of the coordinate subspaces of $K_r$ enlarged by the supports $A_{\sigma(u)}(u)$ of the lower states, each in its own minimal basis.
- That $W$ contains $U_r$ and all lower windows.
- Window $i$ is far from $W$ by a Gram coefficient bound and pointwise Cauchy–Schwarz, combined over three mutually unbiased bases with arbitrary sets (Step 2 of the proof of [[S47581]], generalised). Its support fractions come from the counting lemma in the proof of [[S47620]].
- The bound is NORM-BASED, through the Gram eigenvalues.

Not covered:
- windows that are themselves ill-conditioned;
- lower windows above $n/2-\log_2k$;
- dimensions below $2r$.

## History

- 2026-12-09 stated and proved by agent E (run 153, claim PR 228).
- 2026-12-09 refereed Correct with minor fixes by a fresh-context referee (`03-referee-S47820-S47821.md`). It checked:
  - (T1) and (T2);
  - the monotonicity of $f_r$;
  - the containments $U_r,V_{<i}\subseteq W_i$, the bound on $\epsilon_i$, and the bound on support fractions;
  - the base case and the induction;
  - the Corollary's constants ($0.00817n$, $\frac3{32}$, $\theta_i\le\frac14$, $2^{-4.5p}$).

  S47821 applies the lemma only with $\theta_i\ge0$, so the defect the referee found in S47820 does not reach it. `uses` now points to the corrected S47822, plus S47660 for the definition of $A_\sigma$.

  Fixes applied, Statement unchanged:
  - $A_\sigma(u)$ is defined in the Description;
  - the convention $f_0(\ell)=\ell$;
  - $\epsilon_i$ is read for $i\ge2$;
  - cosmetic changes in the proof of the Corollary.

  Novelty: no other card states a floor with each window conditioned on its own.
