---
id: S39982
aliases: [S39982]
kind: proposition
title: location-sensitive leverage on the units is pinned - full leverage on the isolating flats is membership, and a single function with leverage 2^m/m at every unit is a unimodular ball function, so these certificates are counts below fs(W_m)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round61-gain
uses: [S0001, S0004, S4460, S4483]
assumes: []
concludes: []
related: [S39063, S39981, S39983, S39984, S39601]
proofs: [attacks/round61-gain/03-many-flats-norm.md]
referees: [attacks/round61-gain/07-referee-03.md]
superseded_by:
tags: [leverage, pinning, full-support, W-state, NORM-BASED, restatement, round61]
lean:
statement_sha: 5456eddb0223b2a8
---

## Statement

Let $V$ be the span of a list of $\mathbb Z_4$-quadratic phases on $\mathbb F_2^m$, $K_U(x)=\max_{0\ne g\in U}|g(x)|^2/\mathbb E|g|^2$ for a function space $U$ on a flat (S4460), $H_i=\{x:\sum_{j\ne i}x_j=0\}$, and $W_m=\sum_i\delta_{e_i}$.
(a) $K_{V|_{H_i}}(e_i)\le2^{m-1}$ with equality iff $\delta_{e_i}\in V|_{H_i}$. If $W_m\in V$, equality holds for every $i$. Hence for every $\Psi$ nondecreasing in each coordinate, the largest value of $\Psi\big((K_{V|_{H_i}}(e_i))_i\big)$ over $s$-phase spans is attained, on spans containing $W_m$, exactly when $V\in\mathcal U_m:=\{V:\delta_{e_i}\in V|_{H_i}\ \forall i\}$, and any certificate built on it certifies at most $u(m):=\min\{s:\text{some }s\text{-phase span lies in }\mathcal U_m\}$.
(b) If $g\ne0$ satisfies $|g(e_i)|^2\ge\frac{2^m}m\mathbb E|g|^2$ for all $i\le m$, then $\mathrm{supp}\,g\subseteq\{e_1,\dots,e_m\}$ and $|g(e_i)|$ does not depend on $i$.
(c) $Q(m-1)\le u(m)\le\mathrm{fs}(W_m)$ and $u(m)\le\lceil m/2\rceil Q(m-1)$; $\mathrm{fs}(\sum_ii^{k_i}\delta_{e_i})=\mathrm{fs}(W_m)$ for every $k\in\mathbb Z_4^m$.

## Description

The "all units at once" form of a leverage argument has its scalar input pinned at the extremal value, so it carries no information beyond membership: the S39063 pattern (amplitude inputs pinned, what remains is a rank statement). A leverage proof of GAIN through (a) is a proof of $u(m)\ge m^\eta Q(m-1)$ (S39983); through (b) it is a proof for the unimodular ball functions, both at least as strong as GAIN$_\eta$. The unpinned form is S39984.

Proofs. (a) Phases restrict to phases on flats (S39401, round 60), so $V|_{H_i}$ is a phase span on $\mathbb F_2^{m-1}$; S4460(e). $W_m|_{H_i}=\delta_{e_i}$. (b) Summing, $\sum_i|g(e_i)|^2\ge2^m\mathbb E|g|^2=\sum_x|g(x)|^2$; so $g$ vanishes off the units and each inequality is an equality. (c) Restriction to $H_1$ gives $Q(m-1)\le u(m)$. Lines $\{e_{2k-1},e_{2k}\}$ (and $\{e_m,e_m+e_1\}$ for odd $m$) restrict to $\delta_{e_i}$ on $H_i$ for both of their units, since $e_j\notin H_i$ and $e_m+e_1\notin H_m$; each line indicator costs $Q(m-1)$ (S4483). Multiplication by a phase with $a(e_i)=k_i$ maps the two targets to each other.

## Evidence

`attacks/round61-gain/03-many-flats-norm.md` §1.3 (Proposition 4).

## History

- 2026-11-23 created in round 61 by line 03.
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`); refereed by attacks/round61-gain/07-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
