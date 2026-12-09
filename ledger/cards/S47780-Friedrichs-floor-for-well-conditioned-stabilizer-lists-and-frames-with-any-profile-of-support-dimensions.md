---
id: S47780
aliases: [S47780]
kind: theorem
title: Friedrichs floor for well-conditioned stabilizer lists and frames - the container mass is at most the summed support fractions in K_r over the least Gram eigenvalue, for any profile of support dimensions
status: refereed
priority: normal
date: 2026-12-09
round: attacks/auto-S46463-conditioned-lists
uses: [S46460, S46461, S47581, S47620]
assumes: []
concludes: []
related: [S46463, S46465, S43742, S44101, S47660, S46466]
proofs: [attacks/auto-S46463-conditioned-lists/README.md#02-proof-conditioned-floor]
referees: [attacks/auto-S46463-conditioned-lists/referees.md#03-referee-s47780]
superseded_by:
tags: [conditioning, Friedrichs-floor, capture]
lean:
statement_sha: a4497b8f22489e3a
---

## Statement

Let $K_r$, $H^\sigma_r$, $U_r$ and $\epsilon_0$ be as in [[S46460]] ($0\le r<n/6$) and $\mu$ as in [[S46461]]. For a stabilizer state $u$ on $n$ qubits and $\sigma\in\{X,Y,Z\}$ let $A_\sigma(u)$ be its support in the $\sigma$-eigenbasis, of dimension $\ell_\sigma(u)$, and put $w_\sigma(u)=|K_r\cap A_\sigma(u)|\,2^{-\ell_\sigma(u)}$. Let $\mathcal U=(u_1,\dots,u_N)$ be unit stabilizer states whose Gram matrix has least eigenvalue $\lambda>0$, and put $\theta_C=\sum_\sigma\sum_{i=1}^Nw_\sigma(u_i)/(\lambda(1-2\epsilon_0))$. If $\epsilon_0<\frac12$, then $\|P_{U_r}a\|^2\le\theta_C\|a\|^2$ for every $a\in\mathrm{span}\,\mathcal U$. If moreover $V\subseteq\mathrm{span}\,\mathcal U$ and $\theta_C<1$, then $U_r\cap V=0$ and $\mu(U_r,V)\ge1-\theta_C$. Finally, $w_\sigma(u)\le2\cdot2^{-f_r(\ell_\sigma(u))}$ whenever $\ell_\sigma(u)\ge2r$, where $f_r(\ell)=\ell(1-h(r/\ell))$ is nondecreasing on $[2r,\infty)$ and $h$ is the binary entropy.

## Description

Support toward FF [[S46463]] that needs no peak bound. The obstacle it avoids is the size of the coefficients, not the supports.

Proof: by Gram, the coefficients satisfy $\|\beta\|^2\le\|a\|^2/\lambda$. Pointwise Cauchy–Schwarz in each basis gives $\sum_{x\in K_r}|g(x)|^2\le\|\beta\|^2\sum_iw_\sigma(u_i)$, since stabilizer amplitudes have modulus $2^{-\ell/2}$ on their support. Mutual unbiasedness (Step 2 of the proof of [[S47581]]) combines the three bases. The bound on $w_\sigma$ is the counting lemma in the proof of [[S47620]].

Compared with [[S47581]], [[S47620]], [[S47660]] and [[S47701]]:
- **What is gained.** [[S47620]] already reaches dimensions near $2r$, for lists whose dimensions lie in one window. Here:
  - no windows or gaps between support dimensions are needed, so dense and multi-scale profiles are allowed;
  - $N$ enters only through $\log_2N$, so $N$ may go far beyond the $n^{2-\epsilon}$ and $o(n^2/\log n)$ ranges of the peak-bound floors.

  Example: at $r=n/30$, any list with every support dimension in $[n/10,n]$ and $N/\lambda\le2^{(0.0081-\gamma)n}$ has $\theta_C\le7\cdot2^{-\gamma n}$, so $\theta_C\le2^{-\gamma n}$ for large $n$.
- **The price.** The least Gram eigenvalue $\lambda$.

Frames: if $V$ lies in the span of a stabilizer frame of the kind conjectured in HF [[S43742]] or HF_qp [[S44101]], then $N/\lambda=2^{o(n)}$. FF holds for $V$ as soon as every frame state has support dimension at least $(2+c)r$ in every basis. Those conjectures do not control the frame's support dimensions; a support-controlled version of them would give FF for every profile above $(2+c)r$.

## History

- 2026-12-09 stated and proved by agent E (run 152, claim PR 227).
- 2026-12-09 refereed Correct with minor fixes by a fresh-context referee (`referees.md#03-referee-s47780`). It checked:
  - the Gram coefficient bound, stabilizer amplitudes on a flat in each Pauli product basis, and the pointwise Cauchy–Schwarz;
  - the three-basis inequality (it needs only $\epsilon_0<\frac12$) and the passage to $\mu\ge1-\theta_C$;
  - $|K_r\cap A|\le2V(\ell,r)$, $V\le2^{\ell h}$, $f_r'=1+\log_2(1-p)$, and $0.00817n$.

  Fixes applied, Statement unchanged:
  - the Description example now says "for large $n$" ($\theta_C\le7\cdot2^{-\gamma n}$);
  - "What is gained" is reworded: [[S47620]] already reaches about $2r$ in one window, and the gain is dense or multi-scale profiles and large $N$;
  - the NORM-BASED label is made consistent;
  - the proof notes $h(\rho)<\frac12$ in the general threshold, and the case $r=0$.

  Novelty (by the prover, by grep, since the referee had no grep): of the cards on the container $U_r$, only [[S46466]] uses Gram data, through a Cauchy–Binet determinant and a product of distances. [[S47340]] uses the peak bound with $\sum2^{\mathrm{codim}}$. Neither gives this bound.
