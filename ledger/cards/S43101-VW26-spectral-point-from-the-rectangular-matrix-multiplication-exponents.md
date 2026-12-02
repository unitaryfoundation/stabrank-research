---
id: S43101
aliases: [S43101]
kind: theorem
title: VW26 rectangular exponents, spectral form - for 1/2 < k <= 1 a spectral point with k d(B,C) + d(A,B) + d(A,C) >= 1 + k + 1/(4k), the lower bound on omega(1,k,1)
status: proved
priority: normal
date: 2026-12-02
round: attacks/auto-S41810-rectangular-exponent
uses: [S41561]
related: [S43103, S43104, S41562, S41572]
proofs: [attacks/auto-S41810-rectangular-exponent/README.md#01-proof, "literature: V. Vassilevska Williams, The exponents for rectangular matrix multiplication are also tight, preprint (November 2026), Corollary 2, https://people.csail.mit.edu/virgi/rectangularmultopt.pdf"]
referees: []
superseded_by:
tags: [asymptotic-spectrum, tensor, literature, matrix-multiplication, unchecked-import]
lean:
statement_sha: 7d8929ba8904be90
---

## Statement

For every real $k$ with $\frac12<k\le1$ there is a spectral point $\phi$ on the party set $\{A,B,C\}$ ([[S41561]]) with
$$k\,d_\phi(B,C)+d_\phi(A,B)+d_\phi(A,C)\ \ge\ 1+k+\frac1{4k}.$$

## Description

This is the lower-bound half of Corollary 2 of Vassilevska Williams, $\omega_F(1,k,1)=1+k+\frac1{4k}$ for $k>\frac12$ and every field $F$, written as the existence of a spectral point. The tensor of $2^p\times2^q$ by $2^q\times2^p$ matrix multiplication is $E_{BC}^{\otimes q}\otimes(E_{AB}\otimes E_{AC})^{\otimes p}$, and asymptotic rank is the maximum over spectral points (Strassen), so for rational $k=q/p$ the exponent $\omega_{\mathbb C}(1,k,1)$ equals $\max_\phi\big(k\,d_\phi(B,C)+d_\phi(A,B)+d_\phi(A,C)\big)$; real $k$ follows by compactness of the spectrum.

**How far to trust it.** Declared `proved` by the convention used for [[S41562]]: the source states it and gives an argument. Nobody on this project has checked that argument, and it cannot be checked from the source alone.

- At $k=1$ the statement says $\omega_{\mathbb C}\ge9/4$. Any proof of it is a proof that matrix multiplication cannot be done in exponent $2$.
- The preprint is four pages and its author line reads "(via chat-GPT+Claude etc!)". Its key Lemma 3 is proved by re-running parts of OpenAI's preprint "The matrix multiplication exponent is nine fourths" (24 November 2026) under a changed hypothesis, citing that preprint's theorems by number.
- The matching upper bound (Uznański, arXiv:2610.10494; Amanov, van den Berg and Zuiddam, arXiv:2610.30054) is not needed here.

Only the value at $k=2\log_2(4/3)=0.83\ldots$ is used ([[S43103]]). A weaker lower bound $\omega_{\mathbb C}(1,k,1)\ge2+\eta$ at that $k$ would still give a positive exponent $\eta/2$ through [[S43102]]. With the trivial bound $\omega(1,k,1)\ge2$ the exponent is $0$ ([[S43104]]).

## Evidence

`attacks/auto-S41810-rectangular-exponent/README.md#01-proof`, Section 2: the passage from the exponent to a spectral point, and what the preprint's proof rests on. The preprint was read in full (pages 1 to 4). Its optimisation (equation (4)) and the evaluation $W/D_*=1+k+\frac1{4k}$ were recomputed and are correct given its tripod price (3); Lemma 3, which supplies that price, was not checked.

## History

- 2026-12-02 created while carding Liu–Zhou, arXiv:2612.02236, Appendix A, where it is Theorem C. Declared proved on the source, by the convention of [[S41562]]; not refereed, and the proof behind it is unchecked. To settle: referee Lemma 3 of the preprint against the OpenAI manuscript it cites.
