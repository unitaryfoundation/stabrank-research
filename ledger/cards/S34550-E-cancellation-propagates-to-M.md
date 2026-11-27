---
id: S34550
aliases: [S34550]
kind: lemma
title: exact cancellation on the essential junk E propagates to the whole mod-4 class M inside a flat with few weight-3 points
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S34132]
assumes: []
concludes: []
related: [S34131, S34253, S34256, S34372, S33564, S34551, S34552]
proofs: [attacks/round52-first-rungs/62-collective-rigidity.md]
referees: [attacks/round52-first-rungs/66-referee-62.md]
superseded_by:
tags: [Dicke, third-layer, junk, rigidity, mod-4]
lean:
statement_sha: 25a4604738235097
---

## Statement

Let $M=\{x\in\mathbb F_2^n:|x|\equiv3\pmod4\}$, $\Lambda_3=\{x:|x|=3\}$, $E=M\setminus\Lambda_3$. Let $F$ be an affine subspace of $\mathbb F_2^n$ consisting of odd-weight vectors, $D=\dim F$. Let $S$ be a finite set of stabilizer states each of whose supports $A_s$ meets $F$, containing some $s_0$ with $A_{s_0}\supseteq F$; let $c_s\ne0$ ($s\in S$), $c'_s=\dim F-\dim(A_s\cap F)$, and $f=\sum_{s\in S}c_ss$ restricted to $F$. Put $\kappa=2+\sum_{s\in S\setminus\{s_0\}}(c'_s+3)$. If $f(x)=0$ for every $x\in F\cap E$ and $|F\cap\Lambda_3|<2^{D-\kappa}$, then $f(x)=0$ for every $x\in F\cap M$.

## Description

The mod-4-aware form of the Warning bound in [[S34253]](a). On odd vectors $[x\in M]=\binom{|x|}2\bmod2$, a function of degree $\le2$ on $F$. Writing each term in normal form $\kappa_si^{\ell_s}(-1)^{q_s}$ (extended affinely, resp. quadratically, off its support) and dividing by $s_0$, the set $\{f\ne0\}$ is a Boolean function of, per term $s\ne s_0$, the membership bit $[x\in A_s]$ (degree $c'_s$), one affine and one quadratic bit; so $h=[x\in M][f(x)\ne0]$ has degree $\le\kappa$. By hypothesis $h$ is supported on $F\cap\Lambda_3$, and a nonzero function of degree $\le\kappa$ on a $D$-flat has at least $2^{D-\kappa}$ points of support (minimum distance of $\mathrm{RM}(\kappa,D)$). If all terms contain $F$, $\kappa=3|S|-1$.

Uses only the equations on $E$ and $\Lambda_3$, so it is not capped by the mod-4 barrier [[S34132]]. Consequences: two terms that are the only ones through $F\cap E$ cancel on $F\cap M$ when $\dim F\ge14$ (information-set count $|F\cap\Lambda_3|\le\sum_{j\le3}\binom{\dim F}j$), or when $F$ lies in a face $\{x_\tau=1\}$, $|\tau|=3$, and $\dim F\ge6$; and the terms that cancel the essential junk of a covering term $s$ above a triple $\tau$ contribute $0$ at $\mathbf 1_\tau$ whenever $2+\sum(c'+3)\le\dim(A_s\cap F_\tau)-1$ (face clusters). It is a degree argument and is defeated by one small term on the flat, which is the face-local cheapness of [[S34372]] and [[S33564]] seen from the other side.

## Evidence

`attacks/round52-first-rungs/62-collective-rigidity.md`, Section 1.1 (Lemma 1.1, Corollary 1.2).

## History

- 2026-11-22 created in round 52 by line 62.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/66-referee-62.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
