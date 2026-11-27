---
id: S4373
aliases: [S4373]
kind: proposition
title: Single-flat log law at M=6 reduces to families with trivial joint radical
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S0100, S0425, S3785, S3787, S4241]
assumes: []
concludes: []
related: [S2465, S3792, S3793, S2107]
proofs: [attacks/round38-prove/P06-note.md#s2465]
referees: [attacks/round38-prove/referee-Q11.md]
superseded_by:
tags: [round38, single-flat, m6, radical, cluster-decoupling]
lean:
statement_sha: 721a51f72f922c36
---

## Statement

Let $\tau_1,\dots,\tau_6$ be independent Clifford phases on $A\cong\mathbb F_2^d$ with $\tau_l(0)=1$, forms $B_l$ as in S3785, and $0\ne u\in\bigcap_l\mathrm{rad}(B_l-B_1)$. Put $\xi_l=\tau_l(u)/\tau_1(u)$. Then every $\xi_l$ is $\pm1$. If some $\xi_l=-1$, then $a_{\max}(V)\le6$. If all $\xi_l=1$, then every $\tau_l/\tau_1$ descends to $A/\langle u\rangle$, the descended family $\bar V$ has the same mod-2 fibre ranks, and $a_{\max}(V)\le a_{\max}(\bar V)$.

## Description

Partial result on S2465. By induction on $d$, the law at $M=6$ follows from the case $\bigcap_l\mathrm{rad}(B_l-B_1)=0$.

Proof: normalise $\tau_1=1$. Then $\tau_l(x+u)=\xi_l\tau_l(x)$. If some $\xi_l=-1$, $U=\langle u\rangle$ satisfies (H) of S3787 with the two sign classes, each of size at most 5, so $a_{\max}(V)\le2+4$ by S0425, S4241. Otherwise pull back along the projection from a complement of $u$: integral vectors and stabilizer states pull back to integral vectors and stabilizer states.

## Evidence

- `attacks/round38-prove/P06-note.md`, section S2465.

## History

- 2026-10-31 created in round 38 by agent P06, partial result on S2465.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q11.md`): Correct. Ratio shift law gives $\xi_l^2=1$. Mixed signs: (H) of S3787 with $s=2$, classes of size at most 5. All $+$: $\pi^*$ maps onto $L_V$ and into $L_S(V)$; $u\in K$ keeps ranks. |
- 2026-10-31 Created in round 38: S2465 reduces to trivial joint radical; attacks/round38-prove/P06-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
