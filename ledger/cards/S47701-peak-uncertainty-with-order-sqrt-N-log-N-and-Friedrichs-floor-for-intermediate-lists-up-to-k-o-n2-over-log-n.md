---
id: S47701
aliases: [S47701]
kind: theorem
title: Peak uncertainty on flats with Lambda_P(N) = 8 + 144 sqrt(N log2(288N)), and the Friedrichs floor for intermediate stabilizer lists up to k = o(n^2/log n)
status: refereed
priority: high
date: 2026-12-09
round: attacks/auto-S46463-expected-radicals
uses: [S2303, S35820, S36660, S46460, S46461, S47580, S47581]
assumes: []
concludes: []
related: [S46463, S36750, S36900, S47340]
proofs: [attacks/auto-S46463-expected-radicals/README.md#04-proof-peak-star, attacks/auto-S46463-expected-radicals/README.md#02-proof-theorem-r-star]
referees: [attacks/auto-S46463-expected-radicals/referees.md#05-referee-s47701]
superseded_by:
tags: [uncertainty-principle, random-restriction, NORM-BASED, Friedrichs-floor]
lean:
statement_sha: 1c5af764788585eb
---

## Statement

Let $\Lambda_P(N)=8+144\sqrt{N\log_2(288N)}$ for $N\ge1$. (a) Let $g=\sum_{j=1}^Nc_jg_j$ on $\mathbb F_2^n$ with $N\ge1$ and $c_j\in\mathbb C$, where each $g_j=\psi_j\mathbf 1_{A_j}$ is a stabilizer function on an affine subspace $A_j$ of dimension at least $d$ ($\psi_j$ a phase function on $A_j$ as in [[S35820]]). Then $\max_x|g(x)|^2\le2^{\Lambda_P(N)+6-d}\sum_x|g(x)|^2$. (b) Let $K_r$, $H^\sigma_r$, $U_r$ and $\epsilon_0$ be as in [[S46460]] ($0\le r<n/6$) and $\mu$ as in [[S46461]]. For a stabilizer state $s$ and $\sigma\in\{X,Y,Z\}$ let $\ell_\sigma(s)$ be the dimension of the support of $s$ in the $\sigma$-eigenbasis. Let $s_1,\dots,s_k$ ($k\ge1$) be stabilizer states on $n$ qubits with $\ell_\sigma(s_j)\ge m$ for all $j$ and $\sigma$, let $V=\mathrm{span}\{s_j\}$, and put $\theta_P=3|K_r|\,2^{\Lambda_P(k)+6-m}/(1-2\epsilon_0)$. If $\epsilon_0<\frac12$, then $\|P_{U_r}a\|^2\le\theta_P\|a\|^2$ for every $a\in V$. If moreover $\theta_P<1$, then $U_r\cap V=0$ and $\mu(U_r,V)\ge1-\theta_P$.

## Description

[[S47580]] and [[S47581]] with the constant $\Lambda(N)=N^{1/2+o(1)}$ of [[S36660]] replaced by $\Lambda_P(N)=O(\sqrt{N\log N})$. NORM-BASED through [[S2303]](2).

Consequence for S46463 (FF): let $r\le n/30$, $m\ge\beta n$ with $\beta>h(1/30)=0.2108\ldots$, and $k=o(n^2/\log n)$. Then $\Lambda_P(k)=o(n)$, so $\theta_P\le2^{-(\beta-h(1/30))n+o(n)}$ and the floor is $1-2^{-\Omega(n)}$. For small $N$ the old $\Lambda$ is the smaller constant (about $107$ against $420$ at $N=1$; they cross near $N\approx2^{15}$), and both bounds hold. [[S47581]] gave this only for $k\le n^{2-\epsilon}$; with $k\le cn^2/\log_2n$ and $144\sqrt{3c}<\beta-h(1/30)$ it still holds. Example: any $k=o(n^2/\log n)$ products with at most $(1-\beta)n$ qubits in each Pauli eigenbasis.

Proof: Step 3 of the proof of [[S47580]] is replaced. Instead of making every piece spread on a random subflat (a union bound that costs $2^{\sqrt{2\log_2N}}$), a subflat of dimension $G-4$ is taken on which the expected number of full-support phases is at most $36N$. That number comes from Lemmas A-C in `02-proof-theorem-R-star.md`: the restricted radical dimension is at most $t_j+\rho'_j$, where $t_j$ has a Gaussian-binomial tail and $\rho'_j$ has the isotropic-subspace tail of Lemma R1(ii) of [[S36660]]. Markov then fixes one subflat with at most $144N$ phases and a small error term together. The refereed [[S36750]] uses a similar expected count for the cancellation form; it cannot be quoted in the peak form, which has no face, carries an error term and needs a single subflat for both.

## History

- 2026-12-09 stated and proved by agent E (run 148, claim PR 225).
- 2026-12-09 refereed Correct by a fresh-context referee (`05-referee-S47701.md`). It checked:
  - Steps 1-2 of [[S47580]] against Step 3\*;
  - Lemmas A-C and their constants;
  - the two Markov steps;
  - the radical of the restricted pieces and the phase expansion;
  - the [[S2303]](2) step and the arithmetic;
  - part (b) against the proof of [[S47581]];
  - the Size paragraph;
  - prior cards: S36750, S36900, S36820, S39402 and S47340 do not imply it.

  Optional remarks applied: $\theta_P\le$ in place of $=$; the small-$N$ comparison with $\Lambda$ added to the Description. Statement unchanged. The referee read the Statements of S47580 and S47581 from their proof file; they were checked against the cards.
