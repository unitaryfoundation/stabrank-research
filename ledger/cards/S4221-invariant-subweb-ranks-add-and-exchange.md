---
id: S4221
aliases: [S4221]
kind: theorem
title: P-invariant sub-webs of rank-attaining decompositions: ranks of the projections add, each projection has a rank-attaining basis among the images of depth <= e_W + 2 (<= e_W for Z-type), exchange through a projection
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round36-referee
uses: [S0001, S0041, S0200, S0201]
assumes: []
concludes: []
related: [S0203, S0057, S0056, S0031, S0207, S0204]
proofs: [attacks/round25-exchange/06-projections.md, attacks/round36-referee/referee-N58.md]
referees: [attacks/round36-referee/referee-N113.md]
superseded_by:
tags: [exact, projection, exchange, 2-adic]
lean:
statement_sha: 2ef6a1a7432fc294
---

## Statement

Let $t=\sum_{l\le M}b_ls_l$ be rank-attaining ($M=\chi(t)$), $W\subseteq[M]$ a sub-web, $e_W$ the depth of $b|_W$, and $P$ a Hermitian Pauli with $PV_W=V_W$. Conventions: $e_\emptyset=0$, $e^{\min}(0)=0$. Then
$$\chi(\Pi_{+P}w_W)=\dim\Pi_{+P}V_W,\qquad\chi(\Pi_{-P}w_W)=\dim\Pi_{-P}V_W,\qquad|W|=\chi(\Pi_{+P}w_W)+\chi(\Pi_{-P}w_W).$$
The induced decompositions of $\Pi_{\pm P}w_W$ have depth $\le e_W+2$ ($\le e_W$ for $Z$-type $P$), and each is rank-attaining if and only if its terms are linearly independent. In every case the nonzero images $\Pi_{\pm P}s_l$, $l\in W$, $\mu_4$-normalised, contain a stabilizer basis of $\Pi_{\pm P}V_W$ in which $\Pi_{\pm P}w_W$ has depth $\le e_W+2$ ($\le e_W$ for $Z$-type $P$), and this is a rank-attaining decomposition of $\Pi_{\pm P}w_W$. Replacing $W$ by the union of any rank-attaining decompositions of $\Pi_{+P}w_W$ and $\Pi_{-P}w_W$ gives another rank-attaining decomposition of $t$. Consequently
$$e^{\min}(t)\le\max\big(e_{[M]\setminus W},\,e^{\min}(\Pi_{+P}w_W),\,e^{\min}(\Pi_{-P}w_W)\big),$$
and $e^{\min}(\Pi_{\pm P}w_W)\le e_W+2$, with $e^{\min}(\Pi_{\pm P}w_W)\le e_W$ for $Z$-type $P$.

## Description

Corrected form of [[S0203]], the one place where minimality transfers through a termwise projection: for an invariant span the lift $w=\Pi_+w+\Pi_-w$ is lossless, so the depth question for $W$ reduces to the two projected targets on $n-1$ qubits. Without invariance the induced decompositions never contradict minimality ([[S0207]]).

What was wrong. S0203 said "the induced decompositions of $\Pi_{\pm P}w_W$ are rank-attaining". The route's Theorem 3.1 has "after discarding dependent images", which the card dropped, and discarding is not harmless. In `attacks/round36-referee/referee-N58.md`: $t=(3,7,1,1)$ on two qubits, $t=4s_1-3s_2+2s_3$, $\chi(t)=3$, $P=Z_1$ gives three induced terms for $\chi(\Pi_+t)=2$. The bound on $e^{\min}(\Pi_{\pm P}w_W)$ also needed a repair: an arbitrary basis extracted from the images can lose valuation $2$. What changed: the false clause is now an "if and only if"; the basis form is new and carries the depth bound; $e_W$ and the conventions are stated. Everything else is S0203's text.

Proof. Write $\Pi_\epsilon=\Pi_{\epsilon P}$. $PV_W=V_W$ gives $V_W=\Pi_+V_W\oplus\Pi_-V_W$. By [[S0201]] the images are multiples of stabilizer states or $0$ and span $\Pi_\epsilon V_W$, so $\chi(\Pi_\epsilon w_W)\le\dim\Pi_\epsilon V_W$. Minimality in sub-sum form gives $|W|=\chi(w_W)\le\chi(\Pi_+w_W)+\chi(\Pi_-w_W)\le|W|$, so all are equalities. Induced depth: $\Pi_\epsilon s_l=u_l\pi_l$ with $v(u_l)\ge-2$ and $u_l\in\{0,1\}$ for $Z$-type $P$. Basis: fix $\mathbb Q(i)$-coordinates on $Y=\Pi_\epsilon V_W$, $d=\dim Y$, and take $B\subseteq W$, $|B|=d$, with $\det\pi_B\ne0$ of least valuation. Cramer gives $\pi_j=\sum_{i\in B}c_{ji}\pi_i$ with $v(c_{ji})\ge0$, so $\Pi_\epsilon w_W=\sum_{i\in B}\beta_i\pi_i$ with $v(\beta_i)\ge\min_lv(b_lu_l)$. It has $d=\chi(\Pi_\epsilon w_W)$ terms, so it is rank-attaining. Exchange: the new family has $M-|W|+\chi(\Pi_+w_W)+\chi(\Pi_-w_W)=M$ terms and sums to $t$. The bound on $e^{\min}(t)$ reads the depths blockwise.

It excludes every decoration with a $Z$-type invariant Pauli ([[S4222]]). For rigid spans it is sub-sum exchange ([[S0133]]).

## Evidence

- `attacks/round25-exchange/06-projections.md` Thm 3.1, Cor 3.2. Its Cor 3.2 last clause and hand-back item 4 repeat the failed phrasing; read them with this card.
- `attacks/round36-referee/referee-N58.md`: section 2, the depth repair at the head of section 4, and the S0203 note with the counterexample.

## History

- 2026-10-31 created in round 36 by agent Y6 as the corrected form of S0203 (`attacks/round36-referee/Y6-report.md`).
- 2026-10-31 Created as the corrected form of S0203: induced decompositions are rank-attaining only if independent, and a basis among the images carries the depth bound; see attacks/round36-referee/Y6-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N113.md`): Correct. Equalities from the direct sum; induced depth from $u_l$; the iff from spanning plus the count; the Cramer basis gives the $e^{\min}$ bounds; exchange by term count. Only `uses` wants S0141. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
