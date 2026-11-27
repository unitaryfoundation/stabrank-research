---
id: S3774
aliases: [S3774]
kind: lemma
title: an active cell either has no zero on A_T or carries an even parity relation on its hull
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2621, S3760]
related: [S2400, S2981, S3767, S3769]
proofs: [attacks/round35-repair/recard-35-report.md#6-3]
referees: [attacks/round36-referee/referee-N18.md]
superseded_by:
tags: [project-b, parity-sub-hull, deep-cells]
statement_sha: 0248e096a524cce6
---

## Statement

In the setting of [[S3760]], let $T$ be active, with $c_l\in\mathbb C\setminus\{0\}$ arbitrary. Then at least one of the following holds.

1. $g_T^H(x)\ne0$ for every $x\in A_T$.
2. There is $S\subseteq T$ with $|S|$ even and $|S|\ge2$ such that $\bigoplus_{l\in S}\lambda_l$ is constant on $F_*(T)$.

If all $c_l$ lie in $\mathbb Q(i)$, then 1 holds when $\max_{l\in T}(-v_\varpi(c_l))\le0$, and 2 holds with $S$ the set of $l\in T$ of maximal depth otherwise.

## Description

Not in route 35. It generalises the parity locks the route takes from S2242 and S2801 to every active cell.

Choose a $\mathbb Q(i)$-linear $\pi:\mathrm{span}_{\mathbb Q(i)}\{1,c_l\}\to\mathbb Q(i)$ with $\pi(1)=1$, and put $b_l=\pi(c_l)$, $h=\sum_{l\in T}b_l\tau_l$ on $A_T$. Since $\tau_l$ takes values in $\mathbb Q(i)$, $h=\pi\circ g_T^H$. So $h=1$ on $\Omega_T^\circ$ by [[S2621]](1), and a zero of $g_T^H$ is a zero of $h$. Let $s=\min_lv_\varpi(b_l)$, $S=\{l:v_\varpi(b_l)=s\}$, $w_l=\varpi^{-s}b_l\in R$.

If $s\ge0$: reducing $h=1$ modulo $\varpi$ forces $s=0$ and $|S|$ odd, and then $h\equiv1\pmod\varpi$ on all of $A_T$. So 1 holds.

If $s<0$: on $\Omega_T^\circ$, $\sum_lw_l\tau_l=\varpi^{-s}\in\varpi R$. Modulo $\varpi$ this gives $|S|$ even. Modulo $\varpi^2$, using $-1\equiv1$ and $i^\lambda=1+\lambda(i-1)$, it gives that $\sum_{l\in S}\lambda_l$ is constant on $\Omega_T^\circ$, hence on the hull since the sum is affine. So 2 holds.

## Evidence

`attacks/round35-repair/recard-35-report.md`, section 6.3, with the congruence written out. Needs an independent referee: this proof is new in round 35.

## History

- 2026-10-30 created in round 35 by agent recard-35.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N18.md`): Correct. Functional $\pi$ valid (zero $b_l$ harmless); congruence (K) recomputed; case split and the $\mathbb Q(i)$ clause with $\pi=\mathrm{id}$ all hold. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
