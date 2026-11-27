---
id: S36592
aliases: [S36592]
kind: proposition
title: survival counts see the junk corner - for m = 2 mod 4 one product bra on B gives value ceil(m/2) for W (x) W and at most 2 for W (x) W - J (x) J, so junk localization does not cap survival counts
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0030, S35540]
assumes: []
concludes: []
related: [S36590, S36593, S0338]
proofs: [attacks/round55-beyond-linear/04-global-count.md]
referees: [attacks/round55-beyond-linear/05-referee-04.md]
superseded_by:
tags: [second-layer, W-state, junk, survival-count, round55]
lean:
statement_sha: 5c18e5ae83823a9c
---

## Statement

Let $m\equiv2\pmod4$, $m\ge6$, $\sigma=\mathbf 1_{\{|x|\equiv1(4)\}}$, $J=\sigma-W_m$, and $\beta=\langle+|^{\otimes(m-1)}\otimes\langle-|$ on $B$. Then $\langle\beta|\mathbf 1_{\mathrm{Odd}}\rangle=\langle\beta|S^{\otimes m}\mathbf 1_{\mathrm{Odd}}\rangle=0$, $\langle\beta|W_m\rangle=(m-2)2^{-m/2}$, so $\langle\beta|_B(W\otimes W)=\langle\beta|W\rangle W_A$ has rank $\lceil m/2\rceil$ while $\langle\beta|_B(W\otimes W-J\otimes J)=\langle\beta|W\rangle\sigma_A$ has rank $\le2$. Moreover $\mathcal L=(\langle+|\langle-|\langle+i|\langle-i|$ on four qubits of $A)\otimes\beta$ annihilates every term of the decomposition of $W\otimes W-J\otimes J=\frac12(\sigma\otimes\delta+\delta\otimes\sigma)$ of [[S35540]] built from $\sigma=\frac12\mathbf 1_{\mathrm{Odd}}-\frac i2S^{\otimes m}\mathbf 1_{\mathrm{Odd}}$ and pair states, while $\mathcal L(W\otimes W)\ne0$ has rank $\ge\lceil(m-4)/2\rceil$.

## Description

[[S35540]] caps every argument that uses the target only off $E_m\times E_m$ at $a+b+10$. Survival counts are not of that kind: a single product bra separates the target from its corner-free look-alike. $\mathbf 1_{\mathrm{Odd}}$ and $S^{\otimes m}\mathbf 1_{\mathrm{Odd}}$ are $X$- and $Y$-basis GHZ states, killed once both members of an orthogonal pair of bras occur. So the only cap on survival counts is [[S36590]], whose configuration is near-maximally entangled.

## Evidence

`attacks/round55-beyond-linear/04-global-count.md`, Section 1.3 (Proposition 3).

## History

- 2026-11-22 created in round 55 by line 04.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/05-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
