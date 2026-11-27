---
id: S36370
aliases: [S36370]
kind: lemma
title: half lemma for group moves - averaged over characters a group move kills at least half of the terms that are eigenvectors of some nonidentity element, so rate-tight decompositions are eigen-sparse
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S36240]
assumes: []
concludes: []
related: [S36173, S36371, S35970]
proofs: [attacks/round54-second-layer/18-rate-one-adversary.md]
referees: [attacks/round54-second-layer/20-referee-18.md]
superseded_by:
tags: [W-state, product, move, rate, technique, second-layer]
lean:
statement_sha: e5010c544925d7a8
---

## Statement

Let $T$ be a finite set of stabilizer states and let $H$, $P$ be as in [[S36172]] ($H$ an abelian group of Hermitian Pauli operators with $-I\notin H$, every $Q\in H\setminus\{I\}$ having at least two ones of its $X$-part in $P$). For $s\in T$ let $N_s=\{Q\in H:\ Qs\in\mathbb C s\}$, and for a homomorphism $\varepsilon:H\to\{\pm1\}$ let $T_{H,\varepsilon}=\{s\in T:\ Qs=-\varepsilon(Q)s\text{ for some }Q\in H\}$. Then
$$2^{-\mathrm{rank}\,H}\sum_{\varepsilon}|T_{H,\varepsilon}|\ =\ \sum_{s\in T}\big(1-2^{-\mathrm{rank}\,N_s}\big)\ \ge\ \tfrac12\,\#\{s\in T:\ N_s\ne\{I\}\},$$
the sum over all $2^{\mathrm{rank}\,H}$ homomorphisms $\varepsilon$. In particular, if $|T_{H,\varepsilon}|\le|P|$ for every $\varepsilon$, then at most $2|P|$ elements of $T$ are eigenvectors of some nonidentity element of $H$.

## Description

$N_s$ is a subgroup and $Q\mapsto$ (eigenvalue of $Q$ on $s$) is a character of it; $s$ survives the projector $\Pi_\varepsilon$ iff $\varepsilon$ restricts to that character, which happens for a fraction $2^{-\mathrm{rank}\,N_s}\le\frac12$ of all $\varepsilon$. Use: rate-tightness (every group move of [[S36172]] kills at most $|P|$ terms, the regime of the cap [[S36173]]) is equivalent up to a factor $2$ to eigen-sparsity, so the sign bookkeeping of moves can be ignored when looking for rate above one. The factor $2$ is real: the padding $t,t\mathbf 1_{x_1=0},t\mathbf 1_{x_1=1}$ has three eigen-terms for $|P|=2$ and rate $\frac32$ through one sign class.

## Evidence

`attacks/round54-second-layer/18-rate-one-adversary.md`, Section 1.1 (Lemma 1).

## History

- 2026-11-22 created in round 54 (wave 3) by line 18.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/20-referee-18.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
