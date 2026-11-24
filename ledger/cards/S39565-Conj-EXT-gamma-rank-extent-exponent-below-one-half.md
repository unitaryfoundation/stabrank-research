---
id: S39565
aliases: [S39565]
kind: conjecture
title: Conj EXT_gamma - the optimal rank-extent function satisfies log2 S_opt(k) <= C k^gamma for some gamma < 1/2
status: stated
priority: high
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S2301]
assumes: []
concludes: []
related: [S2302, S2306, S2320, S2303, S39564, S39566, S4552, S39264]
proofs: []
referees: []
superseded_by:
tags: [extent, rank-extent, Sinha-Lovitz, open, round60]
lean:
statement_sha: 74837e39f8bc1aa6
---

## Statement

Let $\mathcal S_{\rm opt}(k)=\sup\{\xi(|v\rangle)/\||v\rangle\|^2:\ n\ge1,\ |v\rangle\in(\mathbb C^2)^{\otimes n}\setminus0,\ \chi(|v\rangle)\le k\}$, with $\xi$ the stabilizer extent of [[S2301]]. There are $\gamma<\frac12$ and $C$ such that $\log_2\mathcal S_{\rm opt}(k)\le Ck^\gamma$ for all $k\ge1$.

## Description

[[S2301]] gives $\log_2\mathcal S_{\rm opt}(k)\le12\sqrt{k\log_2(2k)}$; the conjecture asks to beat the square root.

Known lower bounds are polynomial, so the conjecture is not refuted:
- $\mathcal S_{\rm opt}(k)\ge k^{0.576}/O(1)$ from $\xi(T^{\otimes n})=\xi(T)^n$ and [[S0006]];
- round 51 reports $\frac38k^{1.415}$ (not in the ledger).

Position (round 60, line 05).
- By [[S2306]](1) it is equivalent, up to $k\mapsto2k-1$, to the same bound for vectors $|g\rangle$ with $g$ a combination of full-support phases.
- A diagonal Clifford rank–norm bound $\Lambda_C(\mathrm{diag}\,g)^2\le2^{Cr^\gamma}\mathbb E|g|^2$ for $g$ a combination of $r$ phases would imply both this conjecture (through the proof of [[S2306]](2)) and the peak form of [[S39564]] (through [[S2303]](2)).
- This conjecture is the *extent* half of that bound; [[S39564]] is the *peak* half. The point $\delta_0$ has extent 1, and $T^{\otimes n}$ has peak ratio 1, so point-specific tools say nothing here.
- No implication with [[S39564]] in either direction is known.

Restatement check.
- Base-uniform, hence stronger than [[S0023]], in line with [[S39264]].
- Not a restatement of [[S0067]], [[S39564]] or the tower conjectures.

## Evidence

`attacks/round60-skeleton-uncertainty/05-and-exponent.md`, sections 1.9 and 2(B).

## History

- 2026-11-23 created in round 60 by line 05.
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`).
