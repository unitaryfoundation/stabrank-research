---
id: S3909
aliases: [S3909]
kind: proposition
title: The layer count does not bound the Hilbert count on the 4-overlap locus
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S0047, S2240, S3907]
assumes: []
concludes: []
related: [S3103, S3104, S3910, S3621, S3627]
proofs: [attacks/round35-repair/W2-G-note.md#sec-5]
referees: [attacks/round37-referee/referee-R20.md]
superseded_by:
tags: [dicke-layer, k7, closure, hilbert-function, counterexample]
lean:
statement_sha: 1f76f2dbd2badfb4
---

## Statement

Let $n\ge26$, let $T$ be an integer with $0\le T<n-1$, and let $F\subseteq\mathbb F_2^n$ be the flat of even-weight points. Then
$$\mathbf 1_{\Lambda_7}=\sum_{y\in\Lambda_7}\mathbf 1_{\{y\}}+\varpi^{-6}\big(\mathbf 1_F-\mathbf 1_F+i\mathbf 1_F-i\mathbf 1_F\big)$$
is an exact stabilizer decomposition with, at cutoff $T$, $\mathcal E_4^{\mathrm{strat}}(H)=F$ as in S3907, so that $\mathcal E_4^{\mathrm{strat}}(H)\cap\Lambda_7=\emptyset$, while
$$h_{(\mathcal E_4^{\mathrm{strat}}(H))^{\ge7}}(7)\ge\binom n7.$$

## Description

Why S3103 does not feed S3102. For any $S$ one has $|S\cap\Lambda_7|\le h_{S^{\ge7}}(7)\le|S\cap\Lambda_7|+h_{S^{>7}}(7)$, the layer points being independent for degree-$7$ evaluation. S3103 bounds the left end, the closure inequality S3907 needs the middle. This example has left end $0$ and middle at least $\binom n7$, on an actual 4-overlap locus of an actual exact decomposition. So no lemma about exact decompositions alone turns the layer count into the Hilbert count. Off-layer overlaps of high flats are the generic case: R16's example $E=\mathbb F_2^n\setminus\Lambda_7$ is the same phenomenon as a bare set.

Scope. The decomposition is far from minimal, so this refutes neither S3103 nor the implication S3103 to S0622. It says what any proof of that implication must use: minimality, or the freedom of the $Cn^2$ modification.

Proof. $U_{\le T}=\Lambda_7$ misses $F$, and the four pieces of $F$ are $H=H_{\ge1}=H_{\ge3}$. On $F\cong\mathbb F_2^{n-1}$ degree-$\le7$ functions form $\mathrm{RM}(7,n-1)$, of minimum weight $2^{n-8}$. A function vanishing on the points of weight $\ge8$ has support among at most $\sum_{j\le3}\binom n{2j}<2^{n-8}$ points, so it is zero. Hence the Hilbert count is $D_7(n-1)\ge\binom n7$.

$h$ also overstates what closure needs: $\mathrm{cl}_7(F)=F$. The sharp form is the local closure of S3621(2): one $y\in\Lambda_7$ off the exceptional set $Z$ with $y\notin\mathrm{cl}_7(Z\cap\{x\supseteq y\})$ is enough.

## Evidence

Note `attacks/round35-repair/W2-G-note.md`, section 5. No computation.

## History

- 2026-10-30 created in round 35 by agent W2-G.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R20.md`): Correct. Exact trivially; points are low, $F$ high, $U=\Lambda_7$ misses $F$, locus is $F$. RM$(7,n-1)$ minimum weight $2^{n-8}$ exceeds $245506$ even points of weight $\le6$ at $n=26$, and for larger $n$; $h=D_7(n-1)\ge\binom n7
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
