---
id: S47540
aliases: [S47540]
kind: theorem
title: Friedrichs floor for lists mixing spread terms with concentrated groups - adding a spread group L_S to X-, Y- and Z-concentrated groups keeps the gap of S47420 up to the cosine kappa' ~ 2^(-n/2) between the spread span and the concentrated span and the container mass eps_S of S47340
status: refereed
priority: normal
date: 2026-12-09
round: attacks/auto-S46463-spread-plus-concentrated
uses: [S2303, S46460, S46461, S47340, S47420]
assumes: []
concludes: []
related: [S46463, S46464, S46465, S47380, S47421]
proofs: [attacks/auto-S46463-spread-plus-concentrated/README.md#02-proof-spread-plus-concentrated]
referees: [attacks/auto-S46463-spread-plus-concentrated/referees.md#03-referee-s47540]
superseded_by:
tags: [capture, T-state, lower-bound, uncertainty-principle, NORM-BASED]
lean:
statement_sha: 2325e33ac90bd540
---

## Statement

Let $K_r$, $H^\sigma_r$, $U_r$ and $\epsilon_0$ be as in [[S46460]] ($0\le r<n/6$), let $\mu$ be as in [[S46461]] and $\mathcal B$ as in [[S2303]]. For a stabilizer state $s$ and $\sigma\in\{X,Y,Z\}$ let $c_\sigma(s)$ and $\ell_\sigma(s)$ be the codimension and the dimension of the support of $s$ in the $\sigma$-eigenbasis. Let $L_S,L_X,L_Y,L_Z$ be finite lists of stabilizer states on $n$ qubits (any of them possibly empty) such that $L_X,L_Y,L_Z$ satisfy the hypotheses of [[S47420]] with its quantities $\delta,w,\theta,\kappa,\varphi,\eta$, and put $\mu_B=\varphi-\eta-2\kappa-2\epsilon_0$. Let $A=\mathrm{span}\,L_S$, $V_\sigma=\mathrm{span}\,L_\sigma$, $W=A+V_X+V_Y+V_Z$, and
$$w_S=\max_\sigma\sum_{s\in L_S}2^{c_\sigma(s)},\quad\epsilon_S=\frac{3|K_r|\mathcal B(w_S)2^{-n}}{1-2\epsilon_0},\quad\kappa_E=w\,2^{-n/2},\quad\kappa'=\Big(\frac{w\,\mathcal B(w_S)\,2^{-n}}{1-2\kappa_E}\Big)^{1/2}$$
(with $w_S=1$ if $L_S$ is empty). If $\kappa_E<\frac12$ and $\rho_0=\mu_B-\kappa'-\epsilon_S>0$, then $W=A\oplus V_X\oplus V_Y\oplus V_Z$, $U_r\cap W=\bigoplus_\sigma(H^\sigma_r\cap V_\sigma)$, and
$$\mu(U_r,W)\ \ge\ \frac{\mu_B-\kappa'-\epsilon_S}{\big(\sqrt{1+\kappa'}+\sqrt{\epsilon_S}\big)^2}.$$

## Description

This extends [[S47420]] (concentrated groups only) and [[S47340]] (spread lists only) to lists containing both. The Attempts on [[S46463]] named this as the next open case. The mechanism:
- A spread span has flat amplitudes in each Pauli basis, by the $\ell^\infty$ bound of [[S2303]](2), because in the $\sigma$-basis it is a combination of at most $w_S$ full-support phases.
- The concentrated span lives on few basis points, split almost orthogonally across the three mutually unbiased bases.
- So the two spans meet at cosine $\kappa'$, and an elementary angle argument carries the gap of [[S47420]] over to their sum.

Size: for $r\le n/30$ and $w,w_S=o(n^2/\log n)$, the losses are $\kappa'=2^{-n/2+o(n)}$, $\epsilon_S=2^{-0.789n+o(n)}$ and those of [[S47420]] (at most $2^{-0.39n+o(n)}$). So $\mu(U_r,W)\ge(1-o(1))2^{-\delta n}$, which is FF ([[S46463]]) for these lists. Through [[S46464]] this gives mixed LOWCAP ([[S46465]]) for a near-symmetric span plus such a list, as [[S47421]] does without the spread group; the corollary is not carded here.

Limits: terms that are neither spread nor concentrated, such as $|0\rangle^{n/3}|{+}\rangle^{n/3}|{+i}\rangle^{n/3}$, are still not covered.

## Evidence

Proof in `attacks/auto-S46463-spread-plus-concentrated/README.md#02-proof-spread-plus-concentrated`. It has five steps:
1. the expansion into full-support phases, and the pointwise bound (1);
2. the mutually unbiased splitting of the concentrated span;
3. the cosine $\kappa'$;
4. the gap estimate on $W\ominus C$, with $c=-P_Ca$;
5. $U_r\cap W=C$.

NORM-BASED.

## History

- 2026-12-09 stated and proved by agent E (run 142, claim PR 221).
- 2026-12-09 refereed Correct by a fresh-context referee (`03-referee-S47540.md`). It checked:
  - the expansion into full-support phases and the application of [[S2303]](2);
  - $\epsilon=\epsilon_0$ in [[S47340]];
  - the mutually unbiased splitting and the cosine $\kappa'$;
  - the use of $\mu_B$ from [[S47420]];
  - $U_r\cap W=C$ and the edge cases.

  Its four optional wording remarks were applied to the proof: empty $L_S$, the global phase, affine invariance, and $\mathcal B(0)$. Statement unchanged.
