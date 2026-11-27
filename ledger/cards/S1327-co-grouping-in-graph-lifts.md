---
id: S1327
aliases: [S1327]
kind: lemma
title: co-grouping - in a graph lift the deepest pieces at a point share a slice in even numbers; a multiplicity-2 deep pair travels together on a flat
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0144, S1320, S1321]
assumes: []
concludes: []
related: [S1060, S1220, S0921, S0110, S1322, S1329]
proofs: [attacks/round29-depth/36-unit-tower-growth.md]
referees: [attacks/round29-depth/46-referee-36.md]
superseded_by:
tags: [exchange, 2-adic, contraction, lift, round29]
lean:
statement_sha: 87940065178e321e
---

## Statement

Let $c=\sum_l\beta_ls_l$ with $s_l=\tau_l\mathbf 1_{A_l}$ unnormalised stabilizer states on $n$ qubits, let $\varphi$ be an unnormalised stabilizer state on $k$ qubits, and let $\tilde s_l(x,y)=s_l(x)\epsilon_l(x)[y=\Lambda_l(x)]$ with $\Lambda_l:A_l\to\mathbb F_2^k$ affine, $\Lambda_l(A_l)\subseteq\mathrm{supp}\,\varphi$, and $\epsilon_l(x)=\varphi(\Lambda_l(x))^{-1}$ (so $\Phi_\varphi\tilde s_l=s_l$). Suppose $\tilde t=\sum_l\beta_l\tilde s_l$ is integral (for instance $0/1$). For $x\in\mathbb F_2^n$, $y\in\mathbb F_2^k$ put $G_y(x)=\{l:x\in A_l,\ \Lambda_l(x)=y\}$. If $m=\min_{l\in G_y(x)}v(\beta_l)<0$, then $\#\{l\in G_y(x):v(\beta_l)=m\}$ is even. In particular, if exactly two pieces $l,l'$ containing $x$ attain $\min_{h:x\in A_h}v(\beta_h)<0$, then $\Lambda_l(x)=\Lambda_{l'}(x)$, and the set $E_{ll'}=\{x\in A_l\cap A_{l'}:\Lambda_l(x)=\Lambda_{l'}(x)\}$, a flat, contains the affine hull of all such points.

## Description

A graph lift distributes the pieces of $c$ over the ancilla slices along affine maps without changing coefficients ([[S1321]](2); graph lifts are the unit-scalar lifts of the special form above, and for one ancilla with $\varphi=(1,\varphi_1)$ every unit-scalar lift is one, [[S1329]] cases (1), (2)); each $\tilde s_l$ is a stabilizer state, since $\varphi\circ\Lambda_l$ is a stabilizer phase on $A_l$; the lemma says deep pieces cannot be separated where they are the only deep pieces. Proof: $\tilde t(x,y)=\sum_{l\in G_y(x)}\beta_l\tau_l(x)\epsilon_l(x)$ is an integral value written with unit pieces, so [[S0144]] applies at the point $(x,y)$; $E_{ll'}$ is cut out of the flat $A_l\cap A_{l'}$ by an affine equation. Uses only integrality of $\tilde t$. Consequences: a sieve pair moves as a unit, so its lifts are again sieve pairs; in a sign chain a protrusion pair whose 2-deep points span its support flat stays together on that flat, which is where the edge lemma of [[S1060]] could be applied to the lifted $0/1$ vector (route 36 Section 4, Sketch only: points of multiplicity $\ge4$ and non-graph lifts are not covered).

## Evidence

- `attacks/round29-depth/36-unit-tower-growth.md` Lemma 4.1.

## History

- 2026-10-10 created in round 29 by route 36.
- 2026-10-10 refereed Correct after fixes by round 29 route 46 (`attacks/round29-depth/46-referee-36.md` Section 4): parity at $(x,y)$ via [[S0144]], the pair consequence and the flat $E_{ll'}$ re-derived. Statement fixed before first build: old "with $\Lambda_l:A_l\to\mathbb F_2^k$ affine and $\epsilon_l(x)=\varphi(\Lambda_l(x))^{-1}$", new "with $\Lambda_l:A_l\to\mathbb F_2^k$ affine, $\Lambda_l(A_l)\subseteq\mathrm{supp}\,\varphi$, and $\epsilon_l(x)=\varphi(\Lambda_l(x))^{-1}$" (the inverse needs it). Description: relation to unit-scalar lifts noted. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
