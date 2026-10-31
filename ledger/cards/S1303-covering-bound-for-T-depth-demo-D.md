---
id: S1303
aliases: [S1303]
kind: proposition
title: covering bound for T-state depth - d_pi >= 2 min dim(A_l cap F) - v_pi(T-Gauss sum over F); full-support decompositions have d_pi >= n (demo D), and no such test forces more than n
status: refereed
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S1300, S4170]
assumes: []
concludes: []
related: [S0157, S0620, S1307]
proofs: [attacks/round29-depth/35-tstate-depth.md]
referees: [attacks/round29-depth/48-referee-35.md]
superseded_by:
tags: [exact, 2-adic, T-state, Gauss-sums, lower-bound]
lean:
statement_sha: 25af5c13fd3f12f8
---

## Statement

Let $t_n=\sum_lc_l\tau_l\mathbf 1_{A_l}$ with $c_l\in\mathbb Q(\omega)$, $\tau_l$ Clifford phases on flats $A_l$, and $d=\max(0,-\min_lv_\pi(c_l))$ (notation of [[S1300]]). For every affine flat $F$ and Clifford phase $\sigma$ on $F$:
(a) $v_\pi\big(\sum_{x\in F}t_n(x)\overline{\sigma(x)}\big)\ge\dim F$, with equality for $F=\mathbb F_2^n$, $\sigma=1$ (the sum is $(1+\omega)^n$);
(b) $d\ \ge\ 2\min\{\dim(A_l\cap F):A_l\cap F\ne\emptyset\}-v_\pi\big(\sum_{x\in F}t_n(x)\overline{\sigma(x)}\big)$.
In particular $d\ge2\min_l\dim A_l-n$; a decomposition into full-support stabilizer states has $d\ge n$; and the right side of (b) never exceeds $\dim F\le n$.

## Description

The exact version of the user's demo D (S0157 Description: full-support decompositions of $T^{\otimes n}$ have forced depth $n/4$, in $v_2$-units, i.e. $n$ in $\pi$-units). Proof: (a) expand $t_n(x)=\prod_j(1+(\omega-1)x_j)=\sum_R(\omega-1)^{|R|}\mathbf 1[x_R=1]$; each $\{x\in F:x_R=1\}$ is empty or a sub-flat of dimension $\ge\dim F-|R|$ carrying a Clifford Gauss sum of $\varpi$-valuation $\ge$ its dimension (Lemma 4.1 of `attacks/round24-k5/04-slack.md`, cited via [[S0052]]), i.e. $\pi$-valuation $\ge2\cdot$dimension, so the $R$-term has valuation $\ge|R|+2\max(0,\dim F-|R|)\ge\dim F$; $N_{K/\mathbb Q}(1+\omega)=\Phi_8(-1)=2$. (b) Pair the identity with $\bar\sigma\mathbf 1_F$. The bound bites only when every piece meeting $F$ meets it in more than half of $\dim F$; small pieces defeat it (every decomposition of $T^{\otimes3}$ and the QPG-derived ones contain two-point states; at $n=4$ the 449 optimal decompositions have a piece of support $\le8$, and the orbit with four support-$8$ pieces is forced to $d\ge2\cdot3-4=2$ by $F=\mathbb F_2^4$, consistent with S1305). It is tight on the QPG decomposition of $T^{\otimes6}$: $F=\{x_2=1,x_3=0\}$ avoids both two-point pieces $|0^6\rangle-i|1^6\rangle$ and its $C_1$-image, the parity pieces meet it in dimension $3$, the target sum is $\omega(1+\omega)^4$, so $d\ge2$, and $d=2$ (S1304). A twisted version (degree-$k$ twist, $k\ge4$) has target-side valuation $\ge4\dim F/k$; see S1307 for why that forces nothing.

## Evidence

`attacks/round29-depth/35-tstate-depth.md` Lemma 5.0, Proposition 5.1 and the example after it.

## History

- 2026-10-10 created in round 29 by route 35.
- 2026-10-10 refereed Correct after a fix by round 29 route 48 (`attacks/round29-depth/48-referee-35.md` S1303): (a) by the product expansion and $v_\varpi\ge g$ for a Clifford Gauss sum over a $g$-flat ($|G|^2\in\{0\}\cup2^{\ge g}$), $N(1+\omega)=2$; (b) by pairing; the QPG $T^{\otimes6}$ tightness example checked ($F$ misses the four two-point points, parity pieces meet it in dimension $3$, $\sum_Ft=\omega(1+\omega)^4$). Fix (Description only): the claim that every known optimal decomposition contains a two-point state was wrong at $n=4$ (round 10: 49 decompositions have none, one orbit has four support-$8$ pieces); replaced by the accurate statement. Status set to refereed.
- 2026-10-30 Uses only the $k$-free bound $v\ge d'$ of S4170(1); attacks/round36-referee/Y1-report.md.
