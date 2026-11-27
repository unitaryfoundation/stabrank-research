---
id: S1540
aliases: [S1540]
kind: lemma
title: contractions of 0/1 vectors take values in D_phi, and a unit-scalar lift of a rank-attaining decomposition is automatically lossless
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S1320, S1321]
assumes: []
concludes: []
related: [S1330, S1543, S1542, S1327]
proofs: [attacks/round29-depth/47-lossless-lifts.md]
referees: [attacks/round29-depth/50-referee-47.md]
superseded_by:
tags: [contraction, lift, 0/1-target, round29]
lean:
statement_sha: dcfab9ba1ac3b022
---

## Statement

Let $\varphi$ be an unnormalised stabilizer state on $k$ ancillas, $\Phi_\varphi$ the contraction of [[S1320]], and $D_\varphi=\{\sum_y\varphi(y)b_y:\ b\in\{0,1\}^{2^k}\}$. (1) If $\tilde t$ is a $0/1$ vector on $n+k$ qubits then $\Phi_\varphi\tilde t$ takes all its values in $D_\varphi$. (2) If $\chi(c)=M$ and $c=\sum_{l=1}^M\beta_ls_l$ has a unit-scalar lift ([[S1321]]) $\tilde t=\sum_l\beta_l\tilde s_l$ ($\tilde s_l$ stabilizer states with $\Phi_\varphi\tilde s_l=s_l$, $\tilde t$ a $0/1$ vector), then $\chi(\tilde t)=M$, i.e. $\tilde t$ is a lossless lift of $c$ in the sense of [[S1321]]. (3) For $k=1$, $\varphi=(1,u)$: $D_1=\{0,1,2\}$, $D_{-1}=\{0,\pm1\}$, $D_{\pm i}=\{0,1,\pm i,1\pm i\}$; for $u=\pm i$ the representation $c(x)=a(x)\pm ib(x)$ with $a,b\in\{0,1\}$ is unique, so $\tilde t=|0\rangle a+|1\rangle b$ is forced by $c$, and if $c$ lies in a span $V$ with $\bar V=V$ then $a,b\in V$.

## Description

Turns the lift question of [[S1330]] into a finite value question for each ancilla functional: a lossless lift through $\varphi$ of a vector with rank-attaining span $V$ must contract onto some $c\in V$ with all atom values in $D_\varphi$, whatever the type of lift (graph, $\sigma=2$, $\sigma=1\pm i$, cancelling doubled flats, [[S1329]]). If no such $c$ has $\chi(c)=\dim V$, no lift through $\varphi$ is lossless. Part (2) says that for unit-scalar lifts the $0/1$ condition is the only issue: rank is never lost upstairs ($\le M$ terms, and $\chi(\tilde t)\ge\chi(\Phi\tilde t)$ by [[S1320]]). Naming (referee, route 50): these are the unit-scalar lifts of [[S1321]]; when $\mathrm{supp}\,\varphi=\mathbb F_2^k$ every unit-scalar lift is a graph lift of [[S1327]] (a nonzero contraction value of a state with $f$-dimensional fibres has modulus $\ge2^{f/2}$, so $f=0$), and in general one restricts to $\mathbb F_2^n\times\mathrm{supp}\,\varphi$ first (`attacks/round29-depth/50-referee-47.md` Lemma 0.1). "Lossless" is $\chi(\tilde t)=\chi(c)$; for [[S0925]] a lift with $\chi(\tilde t)=M$ and $\chi(c)<M$ would also matter ([[S1320]](2)), and nothing here addresses that. Part (3): for $u=\pm i$, $a=\mathrm{Re}\,c$, $b=\pm\mathrm{Im}\,c$, which lie in $V$ when $V$ is spanned by real vectors. Proofs: (1) $c(x)=\sum_y\varphi(y)\tilde t(x,y)$; (2) the $M$ terms give $\chi(\tilde t)\le M$; (3) the four values of $D_{\pm i}$ are distinct.

## Evidence

- `attacks/round29-depth/47-lossless-lifts.md` Section 1 (Lemmas 1.1, 1.2); value-set classes for $k=1,2$: `uv run --with numpy python scripts/r29_47_phis.py 2`.

## History

- 2026-10-10 created in round 29 by route 47.
- 2026-10-10 refereed Correct after fixes by round 29 route 50 (`attacks/round29-depth/50-referee-47.md` Section 1): (1)-(3) re-derived. Statement fixed before first build (naming of route 46): old "has a graph lift $\tilde t=\sum_l\beta_l\tilde s_l$", new "has a unit-scalar lift ([[S1321]]) $\tilde t=\sum_l\beta_l\tilde s_l$"; title likewise. Description: naming, Lemma 0.1 of route 50, the S0925 caveat. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
