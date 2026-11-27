---
id: S34643
aliases: [S34643]
kind: lemma
title: column rule at a +1 step of tau_3 - terms missing a covered column span a hyperplane of V/U, and such sets have at most tau_3(l) - 3 terms
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S33920, S34070, S34430, S34433, S34435]
related: [S34642, S34646, S34647]
proofs: [attacks/round52-first-rungs/65-tau3-four.md]
referees: [attacks/round52-first-rungs/72-referee-65.md]
superseded_by:
tags: [pencil, W-state, structure, counting]
lean:
statement_sha: 0905b3da3548b9b0
---

## Statement

Let $\ell\ge4$ with $\tau_3(\ell)=\tau_3(\ell-1)+1$, $e=\tau_3(\ell)-\ell$, $r=\tau_3(\ell)$, and let $F$ be a minimal family of $U_\ell=W_3\otimes\mathbb C^\ell_{(1)}$ with span $V$ and $\pi:V\to V/U_\ell$. (a) Every $C\subseteq F$ with $\dim\pi(\mathrm{span}\,C)\le e-1$ has $|C|\le r-3$. (b) For every odd string $y$ of $P$ with $\langle y|_Ps\ne0$ for some $s\in F$, the terms $s$ with $\langle y|_Ps=0$ satisfy $\dim\pi(\mathrm{span})\le e-1$; so at least three terms are nonzero at $y$.

## Description

(b) is the dimension count in the proof of [[S34430]] with $\dim\Phi V$ in place of $\chi_{\rm sub}(\Phi U)$, for $\Phi=\langle y|_P$: $\Phi U=0$ (weight of $y$ at least $3$) or $\mathbb C W_3$ (weight $1$, then $\dim\Phi V\ge\chi(W_3)=2$). (a): $\mathrm{span}\,C\cap U=W_3\otimes F'$ with $\dim F'\ge|C|-e+1$; $\dim F'=\ell$ would give $\tau_3(\ell)\le r-1$, and $\dim F'=\ell-1$ gives $|C|\ge\tau_3(\ell-1)=r-1$ by [[S34070]](a), hence $\dim F'\ge\ell$. At $\ell=4$ ($e=3$, $r=7$) it says: terms missing a covered column are collinear in $\mathbb P(V/U)$ and number at most $4$; this is what forces three terms onto one plane in [[S34642]]. The zero columns of the pencil (strings of weight $\ge3$) are the new source of information compared with [[S34435]]: they are invisible to excess counting because the bra kills all of $U$.

## Evidence

`attacks/round52-first-rungs/65-tau3-four.md`, rules (R2), (R3) of 65.4 and (G1) of 65.7.

## History

- 2026-11-22 created in round 52 by line 65.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/72-referee-65.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
