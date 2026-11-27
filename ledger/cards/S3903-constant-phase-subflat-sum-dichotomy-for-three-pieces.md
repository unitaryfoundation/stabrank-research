---
id: S3903
aliases: [S3903]
kind: lemma
title: Three pieces with constant relative phases on a set - fourth piece or scalar value
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240]
assumes: []
concludes: []
related: [S3063, S2860]
proofs: [attacks/round31-argon/39-symplectic-isotropy-tree-code-merging.md, attacks/round35-repair/W2-G-note.md#sec-2]
referees: [attacks/round36-referee/referee-N32.md]
superseded_by:
tags: [3-cell, phantom, phase-locking, successor]
lean:
statement_sha: 295b9fe7a9a6a109
---

## Statement

In the setting of S2240, let $l_1,l_2,l_3\in H$, let $B\subseteq A_{l_1}\cap A_{l_2}\cap A_{l_3}$ be a set on which $\overline{\tau_{l_1}}\tau_{l_2}\equiv\zeta_{12}$ and $\overline{\tau_{l_1}}\tau_{l_3}\equiv\zeta_{13}$ are constant, and put $C_{123}:=c_{l_1}+\zeta_{12}c_{l_2}+\zeta_{13}c_{l_3}$. Let $x\in B\setminus U_{\le T_*}$ lie on no piece of $H\setminus\{l_1,l_2,l_3\}$. If $C_{123}\ne0$ then $x\in\Lambda_k$ and $C_{123}=\overline{\tau_{l_1}(x)}$. If $C_{123}=0$ then $x\notin\Lambda_k$.

## Description

Successor of S3063, stating route 39 Theorem 3.1(2), the only true part of that theorem. Proof: $\mathbf 1_{\Lambda_k}(x)=C_{123}\tau_{l_1}(x)$. So when $C_{123}\ne0$ every point of $B\setminus(U_{\le T_*}\cup\Lambda_k)$ lies on a fourth high piece, and when $C_{123}=0$ every point of $(B\cap\Lambda_k)\setminus U_{\le T_*}$ does.

What was wrong with S3063. The sealed card has $A_{123}^\circ=\emptyset$, with no optimality in the statement; X1, X2 of `attacks/round35-repair/referee-R14.md` give 20 points of a non-empty pure locus.

Route Theorems 3.1(1),(3) get no successor. They read S2802(2) as $\dim F_*(T)\le T_*+1$ for every realized cell. Route 26 Theorem 3.1 corrects high cells, it does not empty them. Example E2 of the note: point pieces plus $\varpi^{-4},\varpi^{-4},i\varpi^{-2}$ on the even-weight hyperplane $F$, $k$ odd, is exact with $\Omega_T^\circ=F$, $\dim F_*(T)=n-1$ and $\mathrm{Ov}_4(H_{\mathrm{deep}})=\emptyset$. Both density conclusions of the route fail, and so does route Theorem 5.1(2).

## Evidence

Route 39 Theorem 3.1(2); note `attacks/round35-repair/W2-G-note.md`, section 2. No computation.

## History

- 2026-10-30 created in round 35 by agent W2-G. Successor of S3063.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N32.md`): Minor. One-line proof correct. Distinctness of $l_1,l_2,l_3$ is in the route, absent from the sealed text; $l_1=l_2$ would double-count. Read as distinct, as the title says. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
