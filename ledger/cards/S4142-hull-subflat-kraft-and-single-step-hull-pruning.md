---
id: S4142
aliases: [S4142]
kind: theorem
title: Hull-subflat Kraft inequality and single-step downward hull pruning for flats meeting the outside region
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S2303, S2621, S2820, S2824]
assumes: []
concludes: []
related: [S2825, S2422, S3968, S2149]
proofs: [attacks/round31-argon/27-layer-hull-compression-k2-k3.md, attacks/round36-referee/referee-N11.md]
referees: [attacks/round36-referee/referee-N89.md]
superseded_by:
tags: [round36, Dicke, layer-hull, kraft-inequality, downward-induction, successor]
lean:
statement_sha: c2bc0ff257614211
---

## Statement

Let $\mathbf 1_{\Lambda_k}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$ be an exact stabilizer decomposition on $\mathbb F_2^n$ ($k\ge2$), fix a low-dimension threshold $T_*\ge1$, let $L=\{l\in[M]:\dim A_l\le T_*\}$, $U_{\le T_*}=\bigcup_{l\in L}A_l$, $H=[M]\setminus L$, with $g_T^H$, $P_T^{\ne0}$ as in [[S2621]]. Let $T\subseteq H$ be non-empty with $(C_T^H\setminus U_{\le T_*})\cap\Lambda_k\ne\emptyset$, and let $A_T=\bigcap_{l\in T}A_l$ have $k$-layer hull $A_T^{(k)}=\mathrm{aff}(A_T\cap\Lambda_k)$ of dimension $d_T^{(k)}:=d^{(k)}(A_T)$.

1. **(Hull flat-closure and outside-subflat Kraft inequality)** Fix $x_0\in(C_T^H\setminus U_{\le T_*})\cap\Lambda_k\subseteq A_T^{(k)}$. Then:
   - for every $l'\in H\setminus T$, $x_0\in A_T^{(k)}\setminus A_{l'}$, so $A_T^{(k)}\not\subseteq A_{l'}$ and $\mathrm{codim}_{A_T^{(k)}}(A_T^{(k)}\cap A_{l'})\ge1$;
   - $g_T^H(x_0)=\sum_{l\in T}c_l\tau_l(x_0)=1\ne0$, so $P_T^{\ne0}|_{A_T^{(k)}}:A_T^{(k)}\to\mathbb F_2$ is non-zero of degree $r\le3|T|$;
   - if $d_T^{(k)}\ge k+1+3|T|$, then by [[S2824]] there is a codimension-$(k+1)$ pivot-pinned subflat $F_*:=F_{I_+}(A_T^{(k)})\subseteq A_T^{(k)}\setminus\Lambda_k$ of dimension $d_T^{(k)}-(k+1)$ with $F_*\cap\Lambda_k=\emptyset$ on which $P_T^{\ne0}|_{F_*}$ has density at least $\max(2^{-3|T|},2^{-12\sqrt{|T|\log_2(2|T|)}})$, and
   $$\sum_{\substack{l'\in H\setminus T\\F_*\cap A_{l'}\ne\emptyset}}2^{-\mathrm{codim}_{F_*}(F_*\cap A_{l'})}\ge\max\!\left(2^{-3|T|},\ 2^{-12\sqrt{|T|\log_2(2|T|)}}\right)-|L|\cdot2^{T_*-(d_T^{(k)}-k-1)}.$$

2. **(Single-step hull pruning)** Fix $\mu_0\ge1$ and define for $1\le m\le\mu_0+1$
$$d_{\mathrm{cut}}^{\mathrm{hull}}(m):=T_*+(\mu_0-m+1)(k+1)+\frac32(\mu_0-m+1)(\mu_0+m)+(\mu_0-m+1)\big(\lceil\log_2M\rceil+1\big).$$
If $1\le|T|\le\mu_0$ and every $l'\in H\setminus T$ whose flat $A_{T\cup\{l'\}}$ meets $(A_T^{(k)}\setminus\Lambda_k)\setminus U_{\le T_*}$ satisfies $\dim(A_{T\cup\{l'\}}\cap A_T^{(k)})\le d_{\mathrm{cut}}^{\mathrm{hull}}(|T|+1)$, then $d^{(k)}(A_T)\le d_{\mathrm{cut}}^{\mathrm{hull}}(|T|)$.

## Description

Successor of S2825, which is Wrong in its "In particular" sentence only. Clause 1 and the first implication of clause 2 stand. The closed form of $d_{\mathrm{cut}}^{\mathrm{hull}}$ agrees with the recursion $d(m)=d(m+1)+k+1+3m+\lceil\log_2M\rceil+1$.

What failed. S2825 claimed that a base hypothesis on active cells of size $\mu_0+1$ gives $d^{(k)}(A_T)\le d_{\mathrm{cut}}^{\mathrm{hull}}(|T|)=O_{\mu_0,k}(\log(nM))$ for all active cells. Referee N11's example has $n=18$, $k=2$, $M=171$, $T_*=\mu_0=1$: the only active cell is $\mathbb F_2^{18}$, of hull dimension $17>16=d_{\mathrm{cut}}^{\mathrm{hull}}(1)$. The induction needs bounds on $\dim(A_{T'}\cap A_T^{(k)})$ for supersets meeting points outside $\Lambda_k$, while the base hypothesis controls only cells active on $\Lambda_k$. No step joins the two, so the sentence is dropped and nothing replaces it.

What changed. The hypothesis of clause 2 is now on the flats $A_{T\cup\{l'\}}$, which is the reading the count needs: under a reading by cells, the number of sets $T'$ is not bounded by $M$. S2621(1) replaces S2142, whose Statement does not hold $P_T^{\ne0}$; it gives degree at most $3(|T|-1)\le3|T|$ on $A_T$. S2303(2) gives the Sinha-Lovitz density, so S2545 is not needed. S2240, S2421 and S2422 were never invoked.

Proof of clause 2 (N11): put $D=d_{\mathrm{cut}}^{\mathrm{hull}}(|T|+1)\ge T_*$ and $d=d_T^{(k)}$. If $d<k+1+3|T|$ the conclusion is immediate. Otherwise clause 1 gives at least $2^{d-k-1-3|T|}$ points of $F_*$ with $g_T^H\ne0$, and each lies in $U_{\le T_*}$ or in some $A_{T\cup\{l'\}}\cap A_T^{(k)}$ with $A_{T\cup\{l'\}}$ meeting the region, so their number is at most $(|H|-|T|)2^D+|L|2^{T_*}<M2^D$.

## Evidence

- `attacks/round31-argon/27-layer-hull-compression-k2-k3.md`, Section 5, Theorem 5.1.
- `attacks/round36-referee/referee-N11.md`, sections 2 and 4, S2825: counterexample, attack on the first implication, and both repairs.

## History

- 2026-10-30 created in round 36 by agent Z7, successor of S2825.
- 2026-10-30 attacks/round36-referee/Z7-report.md: successor of S2825.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N89.md`): Correct. S2621(1), S2824(2), S2303(2) give all bullets; closed form agrees with recursion; clause 2's count $<M2^D$ holds with $T'=T\cup\{l'\}$, and the hypothesis on flats is exactly what it needs. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
