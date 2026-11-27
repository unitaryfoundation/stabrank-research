---
id: S38295
aliases: [S38295]
kind: lemma
title: product terms count additively - a decomposition of Psi tensor Theta into K product terms psi_t tensor theta_t has K >= dim span(psi_t) + dim span(theta_t) - 1 >= chi(Psi) + chi(Theta) - 1 (Sylvester); flattenings are additive in height
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001]
assumes: []
concludes: []
related: [S38190, S38294, S38296, S2303]
proofs: [attacks/round58-tower-growth/02-tower-across-heights.md]
referees: [attacks/round58-tower-growth/07-referee-02.md]
superseded_by:
tags: [W-state, tower, product, flattening, barrier, cross-height]
lean:
statement_sha: 12c304de1cf2db84
---

## Statement

Let $\Psi\ne0$ be a vector on $R$, $\Theta\ne0$ a vector on a disjoint $C$, and $\Psi\otimes\Theta=\sum_{t=1}^Kc_t\,\psi_t\otimes\theta_t$ with all $c_t\ne0$. Then
$$K\ \ge\ \dim\operatorname{span}\{\psi_t\}+\dim\operatorname{span}\{\theta_t\}-1.$$
If every $\psi_t$ is a stabilizer state then $\dim\operatorname{span}\{\psi_t\}\ge\chi(\Psi)$; if every $\theta_t$ lies in a set $\mathcal D$ of vectors then $\dim\operatorname{span}\{\theta_t\}\ge\chi_{\mathcal D}(\Theta)$, the least number of elements of $\mathcal D$ whose span contains $\Theta$.

## Description

Proof: Sylvester's rank inequality for $X=[\psi_1\cdots\psi_K]$ and $Y=\operatorname{diag}(c)[\theta_1\cdots\theta_K]^{\mathsf T}$, whose product $\Psi\Theta^{\mathsf T}$ has rank one; contracting $C$ with a functional $f$, $f(\Theta)\ne0$, puts $\Psi$ in $\operatorname{span}\{\psi_t\}$, and a vector in the span of $d$ stabilizer states is a combination of $d$ of them.

Use for the tower $W_m^{\otimes(j+1)}$ ([[S38190]]): a decomposition whose terms are products across one block cut has $K\ge\chi(W_m^{\otimes j})+\lceil m/2\rceil-1$, or $+\chi_{\mathcal D}(W_m)-1$ if the new-block factors lie in $\mathcal D$ (for full-support factors the S2303 count quoted in the round-58 brief gives $m^{2-o(1)}$; not rechecked here). If all terms are products across every cut, the least such $K$, $\rho_j$, satisfies $\rho_{i+j}\ge\rho_i+\rho_j-1$, so flattenings prove only $\rho_j\ge j(\rho_1-1)+1$. So every flattening argument is additive in height: a factor $1+\delta$ above $m^2$ must come from the absence of linear dependencies among the factors or from entangled (twisted) terms. This explains why the all-product remark of the brief stops at $m^2/\log m$. Elementary; certainly not new as linear algebra.

## Evidence

`attacks/round58-tower-growth/02-tower-across-heights.md`, §1.5.

## History

- 2026-11-23 created in round 58 by line 02 (tower across heights).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); refereed by attacks/round58-tower-growth/07-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
