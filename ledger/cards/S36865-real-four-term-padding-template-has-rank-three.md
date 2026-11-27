---
id: S36865
aliases: [S36865]
kind: proposition
title: the 4-term padding template of S36474(d) with real phases in general position sums to a vector of stabilizer rank 3 (Clifford-equivalent to |0^6> + W_6 + |1^6>), so it is never part of an optimal decomposition
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S0030, S36474, S36991]
assumes: []
concludes: []
related: [S36476, S36822, S36863, S36550]
proofs: [attacks/round55-beyond-linear/12-padding-adversary.md]
referees: [attacks/round55-beyond-linear/16-referee-12.md]
superseded_by:
tags: [padding, W-state, exact-values, adversary, second-layer]
lean:
statement_sha: cff0d654532f1e6f
---

## Statement

On $(y,z)\in\mathbb F_2^2\times\mathbb F_2^d$, $z=(z_1,z_2,z')$, let $t=\mathbf 1_{\{y=0\}}$, $u_1=-\mathbf 1_{\{y_2=0,\,y_1=z_1\}}$, $u_2=-(-1)^{(z_1+1)\ell_a+z_2\ell_b}\mathbf 1_{\{y_1=z_1+1,\,y_2=z_2\}}$, $u_3=-(-1)^{(z_1+1)m_a+(z_2+1)m_b}\mathbf 1_{\{y_1=z_1+1,\,y_2=z_2+1\}}$, with $\ell_a,\ell_b,m_a,m_b$ affine functions of $z$ whose linear parts in $z'$ are linearly independent. Then $h=t+u_1+u_2+u_3$ vanishes on $\{y=0\}$ and $\chi(h)=3$. Every real-phase instance of the template of S36474(d) has this form.

## Description

$h$ is $\pm$ a character of $z'$ on eight cells of $(y,z_1,z_2)$; a Hadamard on $z'$ makes it a signed sum of eight basis states whose only affine relation is the sum of all eight, so it is Clifford-equivalent to $g=|0^6\rangle+W_6+|1^6\rangle$. Upper bound: $g=\mathbf 1_{\mathrm{Odd}_3}\otimes|000\rangle+|000\rangle\otimes\mathbf 1_{\mathrm{Odd}_3}+(-1)^{x_1+x_4}\mathbf 1_{\{0,111000,000111,111111\}}$. Lower bound: $\langle0|_6g$ is six affinely independent points, Clifford-equivalent to $W_6$, rank 3 ([[S0030]]). By S36860(b) the four-term padding is never a sub-sum of an optimal decomposition. With $\phi_2=\phi_3=1$ the rank is 2 (`07-referee-03.md` §1.3). Open: degenerate linear data where every $\{3,3,2\}$ regrouping of the eight points meets the support, and the complex ($\mathbb Z_4$) template.

## Evidence

`attacks/round55-beyond-linear/12-padding-adversary.md`, Section 1.4 (Proposition 5).

## History

- 2026-11-22 created in round 55 by line 12.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/16-referee-12.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
