---
id: S34435
aliases: [S34435]
kind: proposition
title: anatomy of a +1 step of tau_3 - all terms hard, in general position mod the pencil, each drop-2 map kills at most one term, no two terms share a stabilizer with nonzero P-X-part
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0316, S0317, S33120, S33920, S34430, S34431, S34433]
related: [S34070, S34071, S34072, S34436, S34438]
proofs: [attacks/round52-first-rungs/58-tau-growth.md]
referees: [attacks/round52-first-rungs/64-referee-58.md]
superseded_by:
tags: [pencil, structure, W-state, entangled-terms]
lean:
statement_sha: d61a609322340b63
---

## Statement

Suppose $\tau_3(\ell)=\tau_3(\ell-1)+1$ for some $\ell\ge4$, and let $F$ be a minimal family of $U_\ell=W_3\otimes\mathbb C^\ell_{(1)}$ with span $V$ and $\pi:V\to V/U_\ell$. Then: (a) $\tau_3(\ell-1)=\tau_3(\ell-2)+2$, $\tau_3(\ell+1)=\tau_3(\ell)+2$, and $\dim V/U_\ell\ge\lceil\frac{\ell-1}2\rceil+1$; (b) no term of $F$ is annihilated by a stabilizer map $\Phi$ with $\chi_{\rm sub}(\Phi U_\ell)-\dim\Phi U_\ell\ge\tau_3(\ell)-\ell$, in particular by no map onto $W_3\otimes\mathbb C^{\ell-1}_{(1)}$; (c) distinct terms have linearly independent images under $\pi$; (d) every stabilizer map $\Phi$ with $\chi_{\rm sub}(\Phi U_\ell)-\dim\Phi U_\ell\ge\tau_3(\ell)-\ell-1$ annihilates at most one term; (e) no two distinct terms have a common stabilizer element whose $P$-part has nonzero $X$-part.

## Description

The configuration that every killing argument leaves open. (a) is [[S34433]]. (b) and (d) are [[S34430]]. (c): two terms over one point of $V/U$ would decompose some $W_3\otimes f$ with $\chi\le2$, which forces $f\propto e_i$ or $e_i+\mu e_k$ ($\mu^4=1$) by [[S0317]] (weighted) and [[S33120]](4), and then [[S0316]] hands the term a drop-1 killer, against (b). (e): a common $g$ gives the drop-2 killer $\Phi_g$ of [[S34431]] for both, against (c), (d). Consequences of (b): every term is hard. Its $P$-support meets every $\{x_k=0\}$, and no stabilizer element has $L$-part in $U(1)\langle Z_L\rangle$ together with a weight-2 $X$-part on $P$. At $\ell=3$ the same statements are (F1)–(F4) of [[S34071]], where [[S34072]] finishes by a relation argument. The $+2$ step at $\ell$ ([[S34070]]) is equivalent to the non-existence of such a family. First open case: $\ell=4$, seven terms.

## Evidence

`attacks/round52-first-rungs/58-tau-growth.md`, Proposition 58.7.

## History

- 2026-11-22 created in round 52 by line 58.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/64-referee-58.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
