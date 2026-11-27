---
id: S36550
aliases: [S36550]
kind: proposition
title: halved carving - at a maximal non-full term, two cleaners of the same dimension make every pair face G1 with rate exactly 3/2, so cleaning data of one top term never certify rate above 3/2
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round55-beyond-linear
uses: [S0001, S0316, S36090]
assumes: []
concludes: []
related: [S36091, S36092, S36093, S36173, S36371, S36372, S36373, S35655, S36552]
proofs: [attacks/round55-beyond-linear/03-superlinear-adversary.md]
referees: [attacks/round55-beyond-linear/07-referee-03.md]
superseded_by:
tags: [barrier, second-layer, W-state, G1, carving, local-cap, round55]
lean:
statement_sha: 7181e978c83d8bff
---

## Statement

Let $t$ be a stabilizer state with support $A_t$ of dimension $d$, contained in an affine flat $\Omega$ with $\dim\Omega>d$. Let $B$ be a coordinate set and $I_B\subseteq B$ a set of $p\ge3$ coordinates whose restrictions to $V_t$ are linearly independent, with pair faces $W_{kl}=A_t\cap\{x_k=x_l=1\}$ for $k\ne l\in I_B$. Choose $w\in V_\Omega\setminus V_t$ and $k_1,k_2,k_3\in I_B$, put $h=x_{k_1}+x_{k_2}+x_{k_3}$, and let $u$ be the stabilizer state on $A'=A_t\cup(A_t+w)$ with $u(x)=u(x+w)=t(x)$ for $x\in A_t$. Extend $h$ to $A'$ by $h(x+w)=h(x)$, and set $u_j=u\,\mathbf 1_{\{h=j\}}$ ($j=0,1$). Then:
(i) $u_0,u_1$ are stabilizer states of dimension exactly $d$ with supports in $\Omega$;
(ii) $t,u_0,u_1$ are linearly independent;
(iii) $u_0+u_1-t=X^wt$, so $t-u_0-u_1\equiv0$ on $A_t$;
(iv) each $W_{kl}$ meets both supports, and $t+cu_j$ vanishes on no $W_{kl}$, for any $j$ and any $c$;
(v) some Hermitian Pauli whose $X$-part has at least two ones in $B$ fixes $t$, $u_0$ and $u_1$.

## Description

The barrier against escape 1 of round 55: unbounded rate obtained by closing G1 (faces cancelled by combinations) at a top term. Carving [[S36090]] is impossible at a term of maximal dimension, because the partner is larger. Halving the carving partner keeps the dimension at $d$, with $\sigma=e=1$ and deficiency $0$ in the notation of [[S36371]]. So a configuration of only three terms satisfies all of the following: vanishing on the pair faces, linear independence, local maximality, supports in the odd sector (when $t$ is not full on $\mathrm{Odd}_a\times\mathrm{Odd}_b$, [[S0316]]), and G1 at every face. Its rate is exactly $\frac32$.

Consequence. No implication from the cleaning data of one top term (the term, the terms meeting its faces, their coefficients and Pauli multiplicities) to a move of rate $>\frac32$ is true. With [[S36371]], aligned G1 certifies exactly rate $\frac32$. The double-star sketch of the round-55 brief (single partners give rate $\Theta(p)$) needs G1-freeness, which fails here at every face. The cost is displaced, not removed: by (iii), $t$ is rewritten as $u_0+u_1-X^wt$, and the translate must be cleaned elsewhere. Iterating in one frame (carving chains) raises the rate. A chain of length $k$ has a move of rate $\ge\frac{2k+1}2$ when $p\ge2k+2$ (file, 1.3(d)). Limits: $t$ must not be full on its sector (for $A_t=\Omega$ the halves are padding, which is linearly dependent), and the barrier concerns cleaning data only, not the terms producing the target on $A_t\cap\{|x_B|\le1\}$. The statement that sees past the barrier is [[S36552]].

Proof sketch. (i) $u$ is $t$ extended constantly along $w$; $h$ is non-constant on $A_t$. (ii) Evaluate a relation on $(A_t+w)\cap\{h=j\}$, where only $u_j$ is nonzero. (iv) On $W_{kl}$ at most two of the $x_{k_i}$ are fixed, so $h$ is non-constant there. (v) For $Q\in S_t$ with $X$-part $v$ and $Z$-part $z$, $Q$ fixes $u$ iff $z\cdot w=0$, which can be arranged by a factor $\pm Z^{z'}$ with $z'\in V_t^\perp$ and $z'\cdot w=1$. If moreover $\bar h(v)=0$, $Q$ preserves both halves; $\{y\in\mathbb F_2^{I_B}:\bar h(y)=0\}$ contains $e_{k_1}+e_{k_2}$.

## Evidence

`attacks/round55-beyond-linear/03-superlinear-adversary.md`, Section 1.1 (Proposition 1.1, Corollary 1.2) and Section 1.3(d).

## History

- 2026-11-22 created in round 55 by line 03.
- 2026-11-23 adopted into the ledger from round 55 (`attacks/round55-beyond-linear/`); refereed by attacks/round55-beyond-linear/07-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
