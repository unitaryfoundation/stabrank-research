---
id: S38441
aliases: [S38441]
kind: lemma
title: Z_q-gons with vertices vanishing off A - the centre psi lies in the span of any |A| nontrivial junks (Chebotarev), so chi(psi) <= sum of any |A| junk ranks; 3-sum-free A has |A| <= (q+1)/3
status: proved
priority: archived
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001]
assumes: []
concludes: []
related: [S38373, S38372, S38090, S38370]
proofs: [attacks/round58-tower-growth/06-referee-04.md]
referees: []
superseded_by:
tags: [W-state, tower, junk, code, upper-bound, adversary]
lean:
statement_sha: 0cbba8b537f02086
---

## Statement

Let $q$ be prime, $\omega=e^{2\pi i/q}$, $A\subsetneq\mathbb Z_q$, and let $X^{(\alpha)}$ ($\alpha\in\mathbb Z_q$) be vectors on $n$ qubits with $X^{(\alpha)}=0$ for $\alpha\notin A$. Put $\eta^{(t)}=\frac1q\sum_{\alpha\in\mathbb Z_q}\omega^{-t\alpha}X^{(\alpha)}$ for $t\in\mathbb Z_q$ and $\psi=\eta^{(0)}$. Then for every $S\subseteq\mathbb Z_q\setminus\{0\}$ with $|S|=|A|$, $\psi\in\operatorname{span}\{\eta^{(t)}:t\in S\}$; consequently $\chi(\psi)\le\sum_{t\in S}\chi(\eta^{(t)})$ for every such $S$, and $\sum_{t\ne0}\chi(\eta^{(t)})\ge\frac{q-1}{|A|}\chi(\psi)$. If moreover $A\ne\emptyset$ contains no $s_1,s_2,s_3$ with $s_1+s_2+s_3\equiv0\pmod q$, then $|A|\le\frac{q+1}3$; in particular, if every $\eta^{(t)}$ with $t\ne0$ is $0$ or a stabilizer state, then $\chi(\psi)\le|A|\le\frac{q+1}3$.

## Description

A necessary condition for the sum-free $\mathbb Z_q$-gons of question [[S38373]] (there $\psi=W_m$, $\chi(\psi)=\lceil m/2\rceil$): the $|A|$ cheapest junks already carry total stabilizer rank $\ge\lceil m/2\rceil$, the junk ranks sum to at least $\frac{3(q-1)}{q+1}\lceil m/2\rceil$ (S38373 records only $\ge\lceil m/2\rceil$), and stabilizer junks need $|A|\ge\lceil m/2\rceil$. It explains why small gons fail: for $|A|=2$ all junks lie in the plane $\operatorname{span}(W_m,X^{(a)})$, so at most one of them can be a stabilizer state once $\chi(W_m)\ge3$. It does not decide S38373: with $q\approx m^2$ and $|A|\approx q/3$ every inequality here is compatible with all junks being stabilizer states.

Proof. Inversion gives $X^{(\beta)}=\sum_t\omega^{t\beta}\eta^{(t)}$, which is $0$ for $\beta\in B:=\mathbb Z_q\setminus A$. Let $T=\mathbb Z_q\setminus(S\cup\{0\})$, so $|T\cup\{0\}|=q-|A|=|B|$. By Chebotarev's theorem every square submatrix of $(\omega^{t\beta})_{t,\beta\in\mathbb Z_q}$ is nonsingular for $q$ prime, so there is $\lambda\in\mathbb C^B$ with $\sum_{\beta\in B}\lambda_\beta\omega^{t\beta}=[t=0]$ for all $t\in T\cup\{0\}$. Then $0=\sum_\beta\lambda_\beta X^{(\beta)}=\psi+\sum_{t\in S}\kappa_t\eta^{(t)}$ with $\kappa_t=\sum_\beta\lambda_\beta\omega^{t\beta}$. Subadditivity of $\chi$ gives the rank bound; averaging it over all $|A|$-subsets $S$ (each $t\ne0$ lies in a fraction $|A|/(q-1)$ of them) gives the sum bound. Cauchy-Davenport: $|A+A+A|\ge\min(q,3|A|-2)$, and $0\notin A+A+A$, so $3|A|-2\le q-1$. With stabilizer or zero junks, $\sum_{t\in S}\chi(\eta^{(t)})\le|S|=|A|$.

## Evidence

`attacks/round58-tower-growth/06-referee-04.md`, Section 1.3 ("New (PROVED; card S38441)"), with the $|A|=2$ example and the hand check of the gon identities at $q=5$.

## History

- 2026-11-23 created in round 58 by the referee of line 04 (file 06).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); proved; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
