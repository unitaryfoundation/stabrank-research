---
id: S3855
aliases: [S3855]
kind: theorem
title: Deeper-subflat zero-layer Kraft law summed over all further high pieces
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0001, S2303, S2620, S2621, S2761, S2781, S3854]
assumes: []
concludes: []
related: [S2961, S2962, S2622]
proofs: [attacks/round35-repair/W2-D-note.md#sec-6]
referees: [attacks/round36-referee/referee-N26.md]
superseded_by:
tags: [singleton-pinning, deeper-subflat, kraft-inequality, successor]
lean:
statement_sha: 74ae9b2e49932d40
---

## Statement

In the setting of `S3854`, let $T'\supsetneq T$ in $H$ with $E_{T'}:=E_0\cap A_{T'}\ne\emptyset$ and $d_{T'}:=\dim E_{T'}$. Then $E_{T'}\cap\Lambda_k=\emptyset$, $g_{T'}^H=0$ on $(E_{T'}\cap C_{T'}^H)\setminus U_{\le T_*}$, and the support of $y\mapsto\mathbf 1_{g_{T'}^H(y)\ne0}$ on $E_{T'}$ lies in $(E_{T'}\cap U_{\le T_*})\cup\bigcup_{l''\in H\setminus T'}(E_{T'}\cap A_{l''})$. If $g_{T'}^H\not\equiv0$ on $E_{T'}$, then
$$\sum_{\substack{l''\in H\setminus T'\\E_{T'}\cap A_{l''}\ne\emptyset}}2^{-\mathrm{codim}_{E_{T'}}(E_{T'}\cap A_{l''})}\ge2^{-b^*(T',E_{T'})}-|L|\,2^{\min(d_{T'},T_*)-d_{T'}}.$$

## Description

Corrected clause 2 of S2961. The root sums only over $l''\in\mathrm{Ref}_H(A_{T'},x_0)$, and that is false: $E_{T'}$ can meet pieces outside that set. R10's counterexample: $n=2$, $k=1$, $T_*=0$, $\mathbf 1_{\Lambda_1}=\mathbf 1_{\mathbb F_2^2}-\frac12\mathbf 1_{\{00,11\}}-\frac12\mathbf 1_{\{00,11\}}$, $T=\{1\}$, $x_0=10$, $T'=\{1,2\}$, $E_{T'}=\{11\}$, with sum $0$ against $\frac14$. The false step is $V_{\ker}^{(0)}(x_0;A_T)\cap\mathrm{dir}(A_{T'})\subseteq\mathrm{dir}(A_{l''})$: $\mathrm{dir}(E_{T'})$ may strictly contain $V_{\ker}^{(0)}(x_0;A_{T'})$, and $x_0\notin E_{T'}$. What changed: the sum runs over all of $H\setminus T'$. The refinement saving at deeper levels is lost, and the "zero $\Lambda_k$ overhead" stays.

## Evidence

`attacks/round35-repair/W2-D-note.md#sec-6`; `attacks/round35-repair/referee-R10.md`, section S2961.

## History

- 2026-10-30 created in round 35 by agent W2-D as successor of clause 2 of S2961.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N26.md`): Correct. Every clause follows from S2761(3), S2621(1) and the support bound; the two-piece bound with complex coefficients re-derived. Nothing rests on $\mathrm{Ref}_H$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
