---
id: S39601
aliases: [S39601]
kind: proposition
title: gain of W_m over a point - Q(m-1) <= fs(W_m) <= (floor(m/2)+2) Q(m-1), fs(W_m)/2 <= ph_O(W_m) <= ph_(O^J)(W_m^(J)), chi(W_m^(J)) <= ph_(O^J)(W_m^(J)), and QUP or a polynomial gain give FSW
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S0030, S2303, S4483, S39400, S39401]
assumes: []
concludes: []
related: [S39600, S39602, S39603, S39404, S4484, S4481]
proofs: [attacks/round60-skeleton-uncertainty/06-referee-01.md]
referees: [attacks/round60-skeleton-uncertainty/11-referee-06-cards.md]
superseded_by:
tags: [full-support, W-state, AND, uncertainty-principle, round60]
lean:
statement_sha: 29b93c5efa6d20a4
---

## Statement

Notation of [[S39400]]; $Q(c)=\mathrm{fs}(|0^c\rangle)$, $O\subseteq\mathbb F_2^m$ the odd-weight coset, $O^J\subseteq\mathbb F_2^{mJ}$ the product over $J$ blocks. For $m\ge2$ and $J\ge1$:
(a) $Q(m-1)\le\mathrm{fs}(W_m)\le\lfloor m/2\rfloor\,Q(m-1)+(m\bmod2)\,Q(m)\le(\lfloor m/2\rfloor+2)\,Q(m-1)$;
(b) $\frac12\mathrm{fs}(W_m)\le\mathrm{ph}_O(W_m|_O)\le\mathrm{ph}_{O^J}(W_m^{\otimes J}|_{O^J})$, and $Q(m-2)\le\mathrm{ph}_O(W_m|_O)$;
(c) $\chi(W_m^{\otimes J})\le\mathrm{ph}_{O^J}(W_m^{\otimes J}|_{O^J})$;
(d) if $A(s)\le Cs^\gamma$ for all $s$ (equivalently [[S39404]]), then $\mathrm{fs}(W_m)\ge((m-1)/C)^{1/\gamma}$;
(e) if $\mathrm{fs}(W_m)\ge m^{\epsilon'}Q(m-1)$ for all large $m$, then $\mathrm{fs}(W_m)\ge m^{2+\epsilon'}/(288\log_2m+O(1))$.

## Description

Proofs.
- (a) Lower: the hyperplane $H=\{x_2+\dots+x_m=0\}$ meets $\mathrm{supp}\,W_m$ only in $e_1$. Phases restrict to phases on flats ([[S39401]]), so $W_m|_H=\delta_{e_1}$ needs $Q(m-1)$ phases. Upper: [[S4483]] applied to the pair decomposition of [[S0030]]; $Q(m)\le Q(1)Q(m-1)=2Q(m-1)$ (tensor product).
- (b) Restriction gives $\mathrm{ph}_O\le\mathrm{fs}$. Conversely, a phase $\varphi$ on $O$, written in the coordinates $x_1,\dots,x_{m-1}$, extends to $\mathbb F_2^m$ by ignoring $x_m$. Then $\mathbf 1_O=\frac12(1-(-1)^{|x|})$ turns each into two phases, so $\mathrm{fs}\le2\,\mathrm{ph}_O$. Restricting $W_m^{\otimes J}|_{O^J}$ to the flat $O\times\{e_1\}^{J-1}$ gives $W_m|_O$. The flat $O\cap H$, of dimension $m-2$, meets the units only in $e_1$.
- (c) A phase on $O^J$, extended by $0$, is a stabilizer state.
- (d) QUP gives $Q(\ell)\ge(\ell/C)^{1/\gamma}$ ([[S39401]]); combine with (a).
- (e) [[S2303]](3).

Meaning. The gain $G(m)=\mathrm{fs}(W_m)/Q(m-1)\in[1,\lfloor m/2\rfloor+2]$ is the part of the W-specific uncertainty that the point reduction S39401 discards: restriction to one flat sees one unit and loses the other $m-1$. FSW ([[S39600]]) holds if AND is superquadratic or if $G(m)\ge m^{\epsilon'}$. [[S4484]] at $k=1$ (gain $g$ forces $\chi(W_m)\ge g$) allows every $G\le m/2$. The upper bound in (a) is the pricing of S4483, so $G(m)=m^{o(1)}$ would need a phase decomposition of $W_m$ that does not go through low-dimensional stabilizer terms.

## Evidence

`attacks/round60-skeleton-uncertainty/06-referee-01.md` §2.2.

## History

- 2026-11-23 created in round 60 by referee 06 (of line 01).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/11-referee-06-cards.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
