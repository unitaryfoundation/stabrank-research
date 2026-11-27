---
id: S1544
aliases: [S1544]
kind: theorem
title: product lifts with any number of ancillas of a depth at least 2L+1 vector of a two-strand chain lose a rank
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0662, S0663, S1060, S1320, S1541]
assumes: []
concludes: []
related: [S1326, S1330, S1542, S1543, S1545, S0921, S1546]
proofs: [attacks/round29-depth/47-lossless-lifts.md]
referees: [attacks/round29-depth/50-referee-47.md]
superseded_by:
tags: [chain, contraction, lift, 0/1-target, round29]
lean:
statement_sha: 2a1755a098567e0a
---

## Statement

Let $V$ be the span of a non-degenerate two-strand chain ([[S0662]]) with $L\ge1$ levels, $M=4L+2$, pieces $r_1,\dots,r_M$. Let $\tilde t=\sum_l\gamma_l\,g_l\otimes r_l$ be a $0/1$ vector on $k+n$ qubits with $g_l$ stabilizer states on $k$ ancillas (a product lift), $\varphi$ an unnormalised stabilizer state on the ancillas and $c=\Phi_\varphi\tilde t=\sum_l\gamma_l\langle\varphi,g_l\rangle r_l$. If $e^{\min}(V,c)\ge2L+1$ then on each leaf block $T^L_a$ the two values $h,n$ of $c$ satisfy $hn=0$, $h=n$ or $h/n\in\mu_4$, and $\chi(c)\le M-1$. The same holds for product lifts in a ray basis in which each triple $\{u'^{L-1}_a,B^{L-1}_a,\sigma^{L-1}_a\}$ is represented by $\{u',B\}$ or $\{u',\sigma\}$.

## Description

Extends route 36's one-ancilla product lifts ([[S1326]], computed for $L\le3$) to all $L$ and all $k$, for deep vectors. The slices $t_y=\sum_l\gamma_lg_l(y)r_l$ are $0/1$ vectors of $V$ and the column $(x_l(t_y))_y=\gamma_lg_l$ of each piece is proportional to a stabilizer state, so its nonzero entries have one modulus. At a leaf, $x_{B}(t_y)=\frac e2(h_y+n_y)\in\{0,\pm\frac12,\pm1\}$: modulus $1$ would make $x_B(c)$ integral, against [[S1541]]; so the entries are $\pm\frac12$ on $Y=\{y:h_y\neq n_y\}$, a flat, and $h+n=\langle\varphi,\mathbf 1_Y\rangle$, $h-n=\langle\varphi,\psi\rangle$ with $\psi\propto g_{u'}$ a stabilizer state on $Y$. Sums of a stabilizer phase over a flat lie in $\{0\}\cup\mu_4\varpi^j$; $v(h+n)\le1$ ([[S1541]]) and $h-n\equiv h+n\bmod2$ leave $h+n=u\varpi^j$, $h-n=u'\varpi^j$, $j\le1$, and integrality of $h,n$ forces $u'=\pm u$ or ($j=1$) $u'=\pm iu$: one value is $0$ or the ratio is $\pm i$. Each leaf then costs one state, and the block count (root $\le3$ for $4$ owned pieces, other blocks $\le2$) gives $\chi(c)\le M-1$. Under $\{B^{L-1},\sigma^{L-1}\}$ the leaf columns involve the parent values and the argument does not apply. The other triples $k\le L-2$ may be chosen freely (only the leaf columns are used); at $L=1$ every ray basis is the piece basis. The conclusion is $\chi(c)\le M-1$, so it excludes lossless product lifts; whether a product lift can have $\chi(\tilde t)=M$ with $\chi(c)<M$ (the [[S0925]]-relevant variant, route 46) is not addressed.

## Evidence

- `attacks/round29-depth/47-lossless-lifts.md` Theorem 3.3; Computed 4.3 (two-ancilla product lifts at $L=1$, `scripts/r29_47_prod.py 4 1 1 2` and `... 4 1 3 2`: every depth-$4$ contraction has an explicit decomposition with $\le5$ terms).

## History

- 2026-10-10 created in round 29 by route 47.
- 2026-10-10 refereed Correct by round 29 route 50 (`attacks/round29-depth/50-referee-47.md` Section 5): slice coordinates, one-modulus columns, exclusion of modulus $1$ by [[S1541]], the Gauss-sum form $h\pm n\in\{0\}\cup\mu_4\varpi^j$, the unit analysis and the block count $3+4(L-1)+2$ re-derived; the scope (piece basis and $\{u',B\}$, $\{u',\sigma\}$ at triple $L-1$) is exactly what the proof covers. Description: scope remark and the S0925 caveat; `uses` + S1060 (the block costs). Statement unchanged. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
