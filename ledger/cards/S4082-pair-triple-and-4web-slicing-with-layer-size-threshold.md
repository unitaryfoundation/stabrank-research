---
id: S4082
aliases: [S4082]
kind: theorem
title: Pair-triple and 4-web layer slicing at mu_0 = 3, 4 off U_<=T* with the layer-size a_N, and the conditional on the Hilbert bound
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round36-referee
uses: [S0041, S0047, S0425, S2100, S2240, S2243, S2260, S2400, S4060, S4080, S4240]
assumes: []
concludes: []
related: [S2405, S0023, S0622, S0623, S1908, S2122, S2144, S2148, S2149, S2150, S2244, S2261, S2263, S2403, S2404, S4064]
proofs: [attacks/round31-argon/06-outside-layer-3cell-protrusion.md, attacks/round36-referee/referee-N01.md]
referees: [attacks/round37-referee/referee-R31.md]
superseded_by:
tags: [triple-web-reduction, 2-adic-truncation, mu0-3, mu0-4, layer-slicing, successor]
lean:
statement_sha: 4584ddb2fc37e55b
---

## Statement

In the setting of [[S2240]], let $\mathbf 1_{\Lambda_k}=\sum_{l=1}^Mc_l\phi_l$ on $\mathbb F_2^n$ with $c_l\in\mathbb Q(i)$, and $\tau_l=\kappa_li^{\lambda_l}(-1)^{q_l}$ on $A_l$ with $\kappa_l\in\mu_4$, $\lambda_l$ affine, $\deg q_l\le2$. Fix $e_{\mathrm{sh}}=2$, so that for $T_*\ge k$, $H_{\mathrm{sh}}=\{l\in H:v_\varpi(c_l)\ge-2\}$ and $H_{\mathrm{deep}}=\{l\in H:v_\varpi(c_l)\le-3\}$. Let $N=\binom nk$, $a_N=\lceil\log_2N\rceil$, $D_k$ as in [[S0041]], $h$ the Hilbert function of [[S0047]]. For $T\subseteq H_{\mathrm{deep}}$ let $A_T=\bigcap_{l\in T}A_l$; fix $l_1\in T$ and let $A_{T,\bar a}$ be the level sets on $A_T$ of $(\lambda_l-\lambda_{l_1}\bmod2)_{l\in T\setminus\{l_1\}}$, at most $2^{|T|-1}$ affine subflats. Let $\mathcal T_{2+1}(H_{\mathrm{deep}})\subseteq\binom{H_{\mathrm{deep}}}3$ be the triples with $e_1=e_2>e_3$, $e_j=-v_\varpi(c_{l_j})$ in decreasing order. Let $\mathcal S_4$ be the set of $T\in\binom{H_{\mathrm{deep}}}3\cup\binom{H_{\mathrm{deep}}}4$ with $|T_{\max}(T)|\in\{2,4\}$ ([[S2400]]). For every $T_*\ge k$:

1. **($\mu_0=3$.)**
   - (a) There is a stabilizer web with coefficients in $\varpi^{-4}R$, supported on $\{A_l\}_{l\in H_{\mathrm{sh}}}\cup\{A_P\}_{P\in\binom{H_{\mathrm{deep}}}2}\cup\{A_{T,\bar a}\}_{T\in\mathcal T_{2+1}(H_{\mathrm{deep}})}$, equal to $\mathbf 1_{\Lambda_k}$ on $\mathbb F_2^n\setminus(U_{\le T_*}\cup\mathrm{Ov}_4(H_{\mathrm{deep}}))$.
   - (b) There is a stabilizer web with coefficients in $\varpi^{-5}R$, supported on $\{A_l\}_{l\in H_{\mathrm{sh}}}\cup\{A_P\}_{P\in\binom{H_{\mathrm{deep}}}2}\cup\{A_T\}_{T\in\mathcal T_{2+1}(H_{\mathrm{deep}})}$, equal to $\mathbf 1_{\Lambda_k}$ on the same set.
2. **($\mu_0=4$.)** There is a stabilizer web with coefficients in $\varpi^{-6}R$, supported on $\{A_l\}_{l\in H_{\mathrm{sh}}}\cup\{A_P\}_{P\in\binom{H_{\mathrm{deep}}}2}\cup\{A_{T,\bar a}\}_{T\in\mathcal S_4}$, equal to $\mathbf 1_{\Lambda_k}$ on $\mathbb F_2^n\setminus(U_{\le T_*}\cup\mathrm{Ov}_5(H_{\mathrm{deep}}))$.
3. **(Displays.)** For $E_4\supseteq\mathrm{Ov}_4(H_{\mathrm{deep}})\setminus U_{\le T_*}$ and $E_5\supseteq\mathrm{Ov}_5(H_{\mathrm{deep}})\setminus U_{\le T_*}$:
   $$\binom nk\le\Big(M+\binom{|H_{\mathrm{deep}}|}2+4|\mathcal T_{2+1}(H_{\mathrm{deep}})|\Big)D_k\big(a_N+\lceil7k/2\rceil\big)+h_{E_4}(k)\quad\text{at }T_*=a_N+\lceil7k/2\rceil,$$
   $$\binom nk\le\Big(M+\binom{|H_{\mathrm{deep}}|}2+|\mathcal T_{2+1}(H_{\mathrm{deep}})|\Big)D_k(a_N+4k)+h_{E_4}(k)\quad\text{at }T_*=a_N+4k,$$
   $$\binom nk\le\Big(M+\binom{|H_{\mathrm{deep}}|}2+4\binom{|H_{\mathrm{deep}}|}3+8\binom{|H_{\mathrm{deep}}|}4\Big)D_k\big(a_N+\lceil9k/2\rceil\big)+h_{E_5}(k)\quad\text{at }T_*=a_N+\lceil9k/2\rceil.$$
4. **(Conditional.)** Let $(\mu_0,T_*)$ be $(3,a_N+\lceil7k/2\rceil)$ or $(4,a_N+\lceil9k/2\rceil)$, and $\delta\in(0,1]$. If $h_{\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})\setminus U_{\le T_*}}(k)\le(1-\delta)\binom nk$ at this $T_*$, then $M\ge c_{k,\delta}(n/\log n)^{k/\mu_0}$ with $c_{k,\delta}>0$. In particular, if the bound holds for a decomposition attaining $\chi(D^n_k)$, then $\chi(D^n_k)\ge c_{k,\delta}(n/\log n)^{k/\mu_0}$.

## Description

Corrected form of S2405, verdict Gap (`attacks/round36-referee/referee-N01.md`).

What was wrong. (1) $a_N$ was undefined in the card. The route's value $\lceil\log_2N_{\mathrm{active}}\rceil$ (line 314) is below the threshold of S0052, which isolates layer points; the same gap as S2244. (2) The derivation was only "just as in S2244". (3) Clause 3 said "so": the bound on $h$ does not follow from S2149, which is a multiplicity bound at layer points, and S2149's $W_{>T_0}$ is a different set from $H_{\mathrm{deep}}$ at $T_*$.

What changed. $a_N$ is the layer size, as round 35 already read it in History of S2405. The displays lose the term $D_{k-1}(n)$, which is not needed. The Hilbert bound is the hypothesis of clause 4, at the same $T_*$, so this is a theorem and no reduction from S2149; the implication S2149 to the Hilbert bound stays open, as for S2150. The conclusion of clause 4 exceeds $n^2$ exactly for $k\ge7$ at $\mu_0=3$ and $k\ge9$ at $\mu_0=4$; compare S0622, S0023 through S0623. Whether the hypothesis ever holds is open. Nothing here shows it.

Proof. Clauses 1, 2: route section 6, checked in N01 notes 1, 2. Off the excluded set, active sets have size $0$, $2$, $3$ or $4$ ([[S2240]](2)), triples lie in $\mathcal T_{2+1}$ ([[S4080]](1)), and $\mathcal S_4$ is what [[S2400]](1) leaves. Local coefficients come from [[S2240]](1) and $\epsilon\le2,2,3,4$ for pairs, real triples, triples, real 4-tuples ([[S2100]](ii), not S0425 or S2122 for the pair step). Clause 3: move each web flat of dimension $\le T_*$ into a family $\mathcal F$ with $\{A_l\}_{l\in L}$. Then [[S4060]] with $e=4,5,6$ gives $\binom nk\le|\mathcal F|D_k(T_*)+h_E(k)$, since $a_N-1+\lceil\frac k2(e+3)\rceil\le T_*$; this is N01's repair (note 6). Clause 4: the bracket is at most $3M^{\mu_0}$, and $D_k(T_*)\le(T_*+1)^k$ with $T_*=O_k(\log n)$.

## Evidence

- `attacks/round31-argon/06-outside-layer-3cell-protrusion.md`, section 6.
- `attacks/round36-referee/referee-N01.md`, S2405 notes 1 to 7.

## History

- 2026-10-30 created in round 36 by agent Z1 as corrected form of S2405.
- 2026-10-30 attacks/round36-referee/Z1-report.md: corrected form of S2405.
- 2026-10-31 Uses the truncated Moebius step only; its exponents come from S2100(ii), not $\bar e(4)$; attacks/round36-referee/Y8-report.md.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R31.md`): Minor. Webs, Moebius step, three displays and clause 4 all check for $k\ge2$. The setting allows $k\le1$, where S4060 does not apply; those cases follow at once from $\chi(W_n)=\lceil n/2\rceil$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
