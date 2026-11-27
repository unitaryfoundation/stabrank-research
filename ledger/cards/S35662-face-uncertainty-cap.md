---
id: S35662
aliases: [S35662]
kind: proposition
title: cap - phases on Odd plus the n halves Odd cap x_i = 1 satisfy every counting inequality of S35505 and every non-tautological instance of the flat dichotomy, so face uncertainty plus counting proves at most the layer-2 value
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004, S35505, S35660]
assumes: []
concludes: []
related: [S34132, S35500, S35501, S35503, S34880, S35651, S35657]
proofs: [attacks/round53-pg/13-giant-web-adversary.md]
referees: [attacks/round53-pg/16-referee-13.md]
superseded_by:
tags: [Dicke, third-layer, barrier, uncertainty, cap]
lean:
statement_sha: f38c637e230b4af1
---

## Statement

Let $K\ge\max(\chi(D^{n-1}_2),\lceil\frac n2\rceil)$, $\phi_1,\dots,\phi_K$ distinct stabilizer states with support $\mathrm{Odd}$, and $H'_i=\mathbf 1_{\mathrm{Odd}\cap\{x_i=1\}}$, $i\in[n]$. The configuration $T^\sharp=\{\phi_k\}\cup\{H'_i\}$ of $K+n$ terms, with any nonzero coefficients and with $\mathrm{supp}(f|_W)$ replaced by $W\cap\Lambda_3$, satisfies: every inequality listed in [[S35505]]; the second alternative of [[S35660]](i) on every flat $W\subseteq\mathrm{Odd}$ with $\dim W\ge1$; [[S35660]](ii) on every face $\mathrm{supp}\,t\cap\{x_\tau=1\}$ of every term $t\ni\mathbf 1_\tau$; and [[S35660]](iii), (iv) for every term.

## Description

[[S35505]]'s inequalities hold for the $K$ copies of $\mathrm{Odd}$ and are monotone under adding terms. On $W\subseteq\mathrm{Odd}$, $H'_i$ is partial exactly when $x_i$ is not constant on $W$, and at most one point of $W$ has $x_i=0$ at all non-constant coordinates; so partial flats cover $\ge2^{\dim W}-1$ points. Faces of terms through $\mathbf 1_\tau$ are $\mathrm{Odd}\cap\{x_\tau=1\}$, of dimension $n-4$, with the $n-3$ halves $H'_i$, $i\notin\tau$, as terms missing $\mathbf 1_\tau$. Every term has $K-1\ge1$ full companions on every flat inside $\mathrm{Odd}$. Instances of [[S35660]](i) on flats of dimension $\le\log_2\mathcal B$ are tautologies of the exact values, so the configuration meets every instance with content.

Meaning: as [[S35505]] and the mod-4 barrier [[S34132]], uncertainty on flats sees supports and overlaps only; what separates $D^n_3$ from $T^\sharp$ is the exact vanishing on $E$. The same $n$ partial terms serve every face of every high-dimensional term, so averaging over triples cannot help; in a real decomposition junk-heavy terms (any term through $1^n$) can play that role, as in the one-block sieve scheme [[S34880]](ii).

## Evidence

`attacks/round53-pg/13-giant-web-adversary.md`, Section 1.6 (Proposition 1.11).

## History

- 2026-11-22 created in round 53 by line 13.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/16-referee-13.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
