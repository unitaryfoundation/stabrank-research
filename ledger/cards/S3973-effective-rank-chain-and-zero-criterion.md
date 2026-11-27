---
id: S3973
aliases: [S3973]
kind: lemma
title: Effective phase rank chain of bounds and zero criterion
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3970, S3971]
assumes: []
concludes: []
related: [S3160, S3163]
proofs: [attacks/round31-argon/44-phantom-cluster-deletion-and-rank-drop.md#thm-12]
referees: [attacks/round36-referee/referee-N33.md]
superseded_by:
tags: [round35, Dicke, effective-rank, syzygy]
lean:
statement_sha: 5ab9df41b64f9862
---

## Statement

In the setting of [[S3970]], for every phantom-reduced set $T_{\mathrm{red}}=T\setminus\bigsqcup_{j=1}^rP_j$ on $F$,
$$\rho_{\mathrm{eff}}(T,F)\le\min\big(\rho_T(F),\ \rho_{T_{\mathrm{red}}}(F),\ |T|-\dim_{\mathbb C}\mathcal W_{\mathrm{phan}}(T,F)\big)\le|T_{\mathrm{red}}|\le|T|-2r,$$
and $\rho_{\mathrm{eff}}(T,F)=0\iff c_T\in\mathrm{Rel}(T,F)\iff g_T^H|_F\equiv0$.

## Description

The chain of [[S3160]](2), which was true; only the existence claim about $I_F(T)$ was false, and it is replaced by [[S3972]].

$\rho_T(F)$: take $S=T$. $\rho_{T_{\mathrm{red}}}(F)$: take $S=T_{\mathrm{red}}$, by [[S3971]](3). Third term: $\mathcal W_{\mathrm{phan}}(T,F)\subseteq\mathrm{Rel}(T,F)$ and $\dim\mathrm{Rel}(T,F)=|T|-\rho_T(F)$. The zero criterion holds because the $\tau_l|_F$ have no zeros, so a rank-zero span means $S=\emptyset$.

## Evidence

Route 44 Theorem 1.2(2), second bullet, and its proof. Checked by referee R17.

## History

- 2026-10-30 created in round 35 by agent W2-J as successor of the rank chain in S3160(2).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N33.md`): Correct. Chain: $S=T$; $S=T_{\mathrm{red}}$ by S3971(3); $\mathcal W_{\mathrm{phan}}\subseteq\mathrm{Rel}$ gives $\rho_T(F)\le|T|-\dim\mathcal W_{\mathrm{phan}}$. Zero criterion: $F\ne\emptyset$ forces $\rho_S(F)=0\iff S=\emptyse
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
