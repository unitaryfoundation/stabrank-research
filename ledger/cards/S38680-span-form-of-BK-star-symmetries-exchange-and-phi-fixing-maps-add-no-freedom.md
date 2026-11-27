---
id: S38680
aliases: [S38680]
kind: theorem
title: Span form of BK* - the kernel of an admissible map on an optimal span is at most chi(Phi) - chi(F Phi); admissible Phi-fixing maps (all Clifford symmetries) and exchange inside a span never raise it
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S0141]
assumes: []
concludes: []
related: [S38501, S38502, S38190, S0316, S38681, S38684]
proofs: [attacks/round59-bk-star/03-choice-of-decomposition.md]
referees: [attacks/round59-bk-star/06-referee-03.md]
superseded_by:
tags: [W-tower, BK-star, kernel, symmetry, exchange, choice-of-decomposition]
lean:
statement_sha: 7de520b4549c94f2
---

## Statement

Let $\Phi\ne0$ be a vector on $n$ qubits, $K=\chi(\Phi)$, and let $V$ be the span of an optimal decomposition $T$ of $\Phi$. Call a linear map admissible if it sends every stabilizer state to a stabilizer state or to $0$. For every admissible $F$: (1) the nonzero vectors among $\{Ft:t\in T\}$ lie on at least $\dim F(V)$ distinct rays, and $\dim F(V)\ge\chi(F\Phi)$, so $\dim(V\cap\ker F)\le K-\chi(F\Phi)$; (2) every basis of $V$ consisting of stabilizer states is an optimal decomposition of $\Phi$; (3) if $A$ is admissible with $A\Phi=\lambda\Phi$, $\lambda\ne0$, then $A|_V$ is injective, $AV$ is the span of an optimal decomposition of $\Phi$, and $\dim(AV\cap\ker F)=\dim(V\cap\ker(FA))$, where $FA$ is admissible and $\chi(FA\Phi)=\chi(F\Phi)$; (4) if $V'\ne V$ is the span of another optimal decomposition of $\Phi$, then $\Phi$ is not in the span of the stabilizer states contained in $V\cap V'$.

## Description

Checks remark 1 of the round-59 brief and settles which moves in the choice of an optimal decomposition can matter for BK$^*$ ([[S38501]]).

Consequences.
- BK$^*\Rightarrow$ BK$^*_{\dim}$ (some optimal span $V$ and admissible $F$ with $\chi(F\Phi)\ge\chi(\Psi)$ have $\dim(V\cap\ker F)\ge\delta'K$) $\Rightarrow$ TG$'$, by the proof of [[S38502]].
- Near-optimal spans: if $V'\ni\Phi$ is spanned by stabilizer states with $\dim V'\le(1+\eta)K$ and $\dim(V'\cap\ker F)\ge\delta'\dim V'$, then $K\ge\chi(\Psi)/((1-\delta')(1+\eta))$. This is growth iff $\eta<\delta=\delta'/(1-\delta')$; remark 1's $\eta<\delta'$ suffices. Enlarging a span never improves the certificate, since $\dim F(V')\ge\dim F(V)$ for $V\subseteq V'$.
- By (3), $\max_F\dim(AV\cap\ker F)\le\max_F\dim(V\cap\ker F)$ over admissible $F$ with $\chi(F\Phi)\ge\chi(\Psi)$, with equality for invertible Clifford symmetries. For the tower these are: permutations inside a block, block permutations, CZ networks inside a block, diagonal Cliffords constant on unit vectors, and also the non-invertible block-parity projectors. Symmetry therefore adds no freedom (the brief's remark 3, extended to non-unitary $\Phi$-fixing maps).
- By (2), exchange inside a span is invisible to the kernel form. It matters only for the ray count of BK$^*$: if $F(V)$ contains at most $(1-\delta')K$ stabilizer rays, every basis of $V$ satisfies BK$^*$.
- (4) is the only general constraint on two different optimal spans: their intersection contains $\Phi$, but its stabilizer part does not span $\Phi$.

Proof. (1) A ray basis of $F(V)$ can be taken among the nonzero $Ft$; $F\Phi\in F(V)$, which is spanned by stabilizer states. (2) A zero coefficient would put $\Phi$ in the span of $K-1$ stabilizer states. (3) $AV$ is spanned by the stabilizer states $At$ (or $0$) and contains $\lambda\Phi$, so $K\le\dim AV\le K$. Then $FAv=0$ iff $Av\in AV\cap\ker F$. (4) Otherwise $K\le\dim\mathrm{span}\,\Sigma(V\cap V')\le\dim(V\cap V')\le K$, forcing $V=V'$.

$T\otimes T$ check: $K=\chi(T)=2$, so the kernel is $0$ for every admissible $F$ with $\chi(F\,T^{\otimes2})\ge2$. BK$^*$ fails there, as it must.

## Evidence

`attacks/round59-bk-star/03-choice-of-decomposition.md` §1.1 (Theorem 1.1) and §1.6.

## History

- 2026-11-23 created in round 59 by line 03.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/06-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
