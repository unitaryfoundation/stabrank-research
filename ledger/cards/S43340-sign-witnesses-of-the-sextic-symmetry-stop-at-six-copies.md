---
id: S43340
aliases: [S43340]
kind: proposition
title: sign witnesses of the sextic symmetry stop at six copies - no symmetric tensor of order k >= 7 is anti-fixed by R(T_b) with 0 < |b| < k, so the R(O) relaxation of J_(k,5) is all of Sym^k
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42207-commutant-relaxation
uses: [S42200, S42201]
assumes: []
concludes: []
related: [S42207, S42202, S42211, S42210, S42204]
proofs: [attacks/auto-S42207-commutant-relaxation/README.md]
referees: [attacks/auto-S42207-commutant-relaxation/referees.md#01-referee-s43340]
superseded_by:
tags: [T-state, polynomial-method, fat-points, barrier]
lean:
statement_sha: 1082d462c7178c76
---

## Statement

For $M\in GL_k(\mathbb F_2)$ let $R(M)$ act on $(\mathbb C^{2^n})^{\otimes k}\cong\mathbb C^{\mathbb F_2^{n\times k}}$ by $R(M)|X\rangle=|XM^{\mathsf T}\rangle$, and for $b\in\mathbb F_2^k$ of even weight let $T_b(x)=x+\langle b,x\rangle b$. Let $n\ge1$.

(1) If $0<|b|<k$, $|b|$ is even, $F\in\mathrm{Sym}^k(\mathbb C^{2^n})$ and $R(T_b)F=-F$, then $F=0$.

(2) Let $k\ge7$, $O$ the anti-identity of [[S42201]] acting on the first six slots, and $W=\{v\in\mathrm{Sym}^6(\mathbb C^{2^n}):R(O)v=v\}$. Then the symmetric products $v\cdot y$ with $v\in W$ and $y\in\mathrm{Sym}^{k-6}(\mathbb C^{2^n})$ span $\mathrm{Sym}^k(\mathbb C^{2^n})$. In particular this space contains $J_{k,5}$ of [[S42200]] and equals $\mathrm{Sym}^k$, so it gives no lower bound on any distance to $J_{k,5}$ when $k\ge7$.

## Description

What it says. The only explicit witness at $T^{\otimes n}$ with value bounded below, the sextic of [[S42211]], is a sign witness: a symmetric tensor that the stabilizer symmetry $R(O)$ of [[S42201]] sends to its negative. Part (1) shows that such sign witnesses exist only when the symmetry acts on all $k$ slots. Part (2) is the consequence for the directional-degree route of [[S42202]] and [[S42207]]. Replacing $J_{k,5}$ by the larger space cut out by $R(O)$ certifies the ratio $k/d=6/5$ at $k=6$ and nothing for $k\ge7$ (at $d=5$, the only $d$ this symmetry touches). This complements [[S42210]], which caps witnesses in ordinary powers of the stabilizer ideal at $5/4$.

Proof (`attacks/auto-S42207-commutant-relaxation/README.md`, section 01).
- $R$ is a homomorphism, and $T_b$ is an orthogonal involution.
- For $i\in\mathrm{supp}\,b$, $j\notin\mathrm{supp}\,b$ and $a=e_i+e_j$, $\langle a,b\rangle=1$, so $T_aT_bT_a=T_{a+b}=T_bT_aT_b$.
- $R(T_a)$ is the swap of slots $i$ and $j$ and fixes $F$. Applying both sides to $F$ gives $-F=F$.
- For (2), a symmetric $F$ orthogonal to $W\cdot\mathrm{Sym}^{k-6}$ satisfies $(I+R(T_b))F=0$ with $b=\mathbf 1_{[6]}$, so (1) applies.

What is left. The full commutant relaxation uses the common fixed space of all orthogonal stochastic weight-mod-4-preserving $O$ on $d+1$ slots. It asks only that a trivial isotypic part vanish, not for a sign eigenvector, and is not decided.

## Evidence

`attacks/auto-S42207-commutant-relaxation/sign_witness_check.py`: $\dim\{F\in\mathrm{Sym}^k:R(T_b)F=-F\}$ is $1$ ($n=1$) and $24$ ($n=2$) for $b=\mathbf 1_{[6]}$, $k=6$. It is $0$ for $|b|\in\{2,4,6\}$, $|b|<k$, $k\le10$ ($n=1$), $k\le8$ ($n=2$).

## History

- 2026-12-02 created by agent E (pull request 110).
- 2026-12-02 refereed: a fresh-context referee found it Correct with minor remarks (`attacks/auto-S42207-commutant-relaxation/referees.md#01-referee-s43340`). Every step was rechecked, and hand checks at $n=1$, $k\in\{5,6,7\}$ agree. The remarks were wording only: the involution and conjugation steps are now spelled out in the proof, along with why $y$ may be arbitrary in Corollary 3. Status set to refereed.
