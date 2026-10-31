---
id: S3981
aliases: [S3981]
kind: theorem
title: Unit-modulus indicator vanishes on phantom subflats of single-step, phantom-difference and odd-top-shell type
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S3970]
assumes: []
concludes: []
related: [S3164, S2622]
proofs: [attacks/round31-argon/44-phantom-cluster-deletion-and-rank-drop.md#thm-51]
referees: [attacks/round36-referee/referee-N95.md]
superseded_by:
tags: [round35, dicke, unit-modulus-indicator, phantom-immunity]
lean:
statement_sha: 15926445af99f0d2
---

## Statement

In the setting of [[S3970]], let $T'\supsetneq T$ in $H$ with $A_{T'}\ne\emptyset$ and $g_{T'}^H\equiv0$ on $A_{T'}$, and put $S:=T'\setminus T$. Then $g_T^H=-g_S^H$ on $A_{T'}$, so $\mathrm{supp}_{A_T}(P_T^{\in\mu_4})\cap A_{T'}=\{x\in A_{T'}:g_S^H(x)\in\mu_4\}$. This set is empty in each of the following cases:

- (a) $S=\{l'\}$ with $c_{l'}\notin\mu_4$;
- (b) $g_S^H\equiv0$ on $A_{T'}$, and then $P_T^{\ne0}|_{A_{T'}}\equiv0$ as well;
- (c) all $c_l\in\mathbb Q(i)^\times$ for $l\in S$, $e_{\max}(S)\ge1$ and $|S_{\max}|$ is odd, and then $P_T^{\in R^\times}|_{A_{T'}}\equiv0$ as well.

## Description

Clause (2) of [[S3164]], true as sealed, with the hypothesis on $S$ in (c) written without $H_{\mathrm{deep}}$. Case (a) covers every $l'$ with $c_{l'}\in\mathbb Q(i)$ and $v_\varpi(c_{l'})<0$. In (c), $\varpi^{e_{\max}(S)}g_S^H(x)\equiv|S_{\max}|\pmod\varpi$, so $v_\varpi(g_S^H(x))=-e_{\max}(S)<0$.

These are the phantom types that S3385, S3387, S3388 exclude from $\mathcal N_{\mathrm{vis}}(T)$.

## Evidence

Route 44 Theorem 5.1(2) and proof. Checked by referee R18.

## History

- 2026-10-30 created in round 35 by agent W2-J as successor of S3164(2).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N95.md`): Correct. $g_T^H=-g_S^H$ on $A_{T'}$ and $-\mu_4=\mu_4$. All three cases checked; (c) needs only $e_{\max}(S)\ge1$, not $S\subseteq H_{\mathrm{deep}}$, so the dropped hypothesis is harmless. |
