---
id: S3863
aliases: [S3863]
kind: lemma
title: a flat in a cell missing the low flats and the next overlap has dimension below the crossover
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2621, S3760, S3860, S4090, S3766]
related: [S2983, S2985, S3864]
proofs: [attacks/round35-repair/W2-E-note.md]
referees: [attacks/round36-referee/referee-N82.md]
superseded_by:
tags: [project-b, terminal-cell, reed-muller]
statement_sha: 5f293f24f0765665
---

## Statement

In the setting of [[S3760]], let $\emptyset\ne T\subseteq H$, $m=|T|$, let $F\subseteq A_T$ be an affine flat of dimension $d$, and let $D\ge0$ be an integer with $|\mathrm{supp}(P_T^{\ne0}|_F)|\ge2^{d-D}$. If $F\cap U_{\le T_*}=\emptyset$ and $F\cap\mathrm{Ov}_{m+1}(H)=\emptyset$, then $d<d_0^*(D,k)$.

## Description

The true content of S2983(3), first display, and of S2985(2), S2985(3)(a).

What was wrong. S2983(3) claims that at the maximum multiplicity $|T|=\mu_0$ one has $U_T^H=\emptyset$ and $\Omega_T^\circ=F_*(T)=A_T$. R11's example refutes both. With $|u|=k-1$, $p=u+e_i$, $p'=u+e_j$, $A_1=\{u,p\}$, $A_2=\{u,p'\}$, $A_3=\{u\}$ one has $\mathbf 1_p+\mathbf 1_{p'}=\mathbf 1_{A_1}+\mathbf 1_{A_2}-2\cdot\mathbf 1_{A_3}$; at $T_*=0$, for $T=\{l_1\}$, $U_T^H=\{u\}$ and $F_*(T)=\{p\}\ne A_1$. S2985(2), (3)(a) drop $U_{\le T_*}$ from the escape set: $\mathbf 1_{\Lambda_k}=\mathbf 1_{\mathbb F_2^n}-\sum_{x\notin\Lambda_k}\mathbf 1_{\{x\}}$ has $H=\{l\}$, $\mathrm{Ov}_2(H)=\emptyset$, $d_*=n-1$. Here both hypotheses are explicit, and the conclusion is about $F$, with no statement about $\Omega_T^\circ$.

Proof. $F\subseteq C_T^H\setminus U_{\le T_*}$, because $F\cap U_T^H=F\cap\mathrm{Ov}_{m+1}(H)$. By [[S2621]](1), $\mathrm{supp}(P_T^{\ne0}|_F)=F\cap\Lambda_k$, so $2^{d-D}\le D_k(d)$ by [[S2420]](1). By [[S3860]] this excludes $d\ge d_0^*(D,k)$.

The sealed bound $\Delta_r\ge D^*_{\mathrm{eff}}+1-\lceil\log_2|H\setminus T_r|\rceil$ in S2983(3) has no proof in any route and no successor (R11). The chain sum $0+2+2$ is not a claim of its own: it reads off S3765, S3767, S3772.

## Evidence

W2-E-note section 2. Referee R11 notes on S2983, S2985.

## History

- 2026-10-30 created in round 35 wave 2 by agent W2-E, successor of the true part of S2983(3), S2985(2), S2985(3)(a).
- 2026-10-30 attacks/round36-referee/Z2-report.md: uses S2420(1), which stands; re-pointed to S4090.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N82.md`): Minor. Proof complete: $F\subseteq C_T^H\setminus U_{\le T_*}$, S2621(1), S4090(1), S3860 persistence. Only slip: $\mathrm{Ov}_{m+1}(H)$ is defined neither in the setting nor in `uses`; S3766's $\ge r$ count is the reading need
- 2026-10-31 Per attacks/round36-referee/referee-N82.md, S3766 is the only carded definition of $\mathrm{Ov}_r(H)$, and no listed card reaches it.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
