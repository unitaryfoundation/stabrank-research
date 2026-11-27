---
id: S3744
aliases: [S3744]
kind: theorem
title: Terminal coordinate subcube with shallow free cones gives M D_k(T_*) >= delta_0 C(n', k)
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S0047, S2880, S3797, S4041, S2560]
assumes: []
concludes: []
related: [S3552, S3551, S3187, S3184, S2886, S3225, S3745, S3746]
proofs: [attacks/round35-repair/succ-13-15-note.md#s3744, attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md#thm-81, attacks/round35-repair/W3-B-note.md#sec-5]
referees: [attacks/round36-referee/referee-N80.md]
superseded_by:
tags: [Dicke, super-quadratic, subcube-cascade, free-cone]
lean:
statement_sha: 6af7755087eec117
---

## Statement

Fix $k\ge3$, $\delta_0\in(0,1/4]$ and an integer $R\ge0$, put $e_{\mathrm{sh}}=0$, $T_*=a_N-1+\lceil5k/2\rceil$, and let $\mathbf 1_{\Lambda_k}=\sum_{l=1}^Mc_l\tau_l\mathbf 1_{A_l}$ be an exact decomposition on $\mathbb F_2^n$ in the setting of [[S2880]]. Put $\alpha:=(3\delta_0/M)^{1/k}$. Let $\mathcal Q=\mathbb F_2^S\times\{0\}$ be a coordinate subcube with $n':=|S|>T_*$ and $n'\ge\alpha^Rn$, let $\mathcal F:=F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal Q)$ and $\Delta:=\Delta_3(\mathcal F)$ as in [[S4041]], let $\mathcal C$ be the set of $y\in\Delta\cap\Lambda_k$ with $\mathrm{supp}(y)\subseteq C_0(A_l)$ for every $l\in\mathcal F$ with $y\in A_l$, and let $\mathcal N:=(\Delta\cap\Lambda_k)\setminus\mathcal C$. Assume

1. the hypotheses of [[S4041]](2) hold for $F=\mathcal Q$;
2. $|S\cap C_0(A_l)|\le\alpha n'$ for every $l\in\mathcal F$ with $0\in A_l$;
3. $|\mathcal N|+h_{\Delta\setminus\Lambda_k}(k)\le(1-2\delta_0)\binom{n'}k$.

Then
$$M\,D_k(T_*)\ \ge\ \delta_0\binom{n'}k\ \ge\ \delta_0(3\delta_0)^R\,M^{-R}\binom nk\Big(1-\frac{k^2}{n'}\Big).$$

## Description

Corrected form of the refuted [[S3552]]: the actual content of Theorem 8.1(1)-(2) of route 45 and of Theorem 4.13 of file 15, with its hypotheses explicit and no cascade. The cascade of [[S3184]] is one way to reach hypothesis 2, with $n'>\alpha^Rn$, but the proof needs only the terminal subcube.

The sealed root failed in its last step. At depth $r\ge1$ it compared $M\le n^{2.1}$ with $\binom{n_r}{k-r}$, and $n_r\approx n^{0.3}$ gives $\binom{n_r}{4}\le n^{1.2}$, no contradiction. Here the layer stays $k$, the cone is paid for by hypothesis 2, and the loss in $n'$ appears explicitly as $M^{-R}$. So $M\ge\Omega_{k,R,\delta_0}((n/\log n)^{k/(R+1)})$, superquadratic exactly when $R+1<k/2$.

The proof avoids [[S3182]] and [[S3184]], which `attacks/round35-repair/referee-R18.md` and `attacks/round35-repair/referee-R19.md` fault in other clauses: the free-cone count is two lines. Hypothesis 3 replaces the route's $|\mathrm{Ov}_3^{\mathrm{shift}}|+|\Delta_3^{\mathrm{in},(\ge2)}|$ by the smaller $|\mathcal N|$.

Compare [[S2886]](3a) and [[S3225]] Route D, which assume a bound on the whole of $\Delta$.

## Evidence

Proof in `attacks/round35-repair/succ-13-15-note.md`, section S3744.

## History

- 2026-10-30 created in round 35 by agent succ-13-15 as a successor of S3552.
- 2026-10-30 attacks/round35-repair/W3-B-report.md: hypothesis 1 becomes $a_{\mathrm{full}}(\mathcal Q)\le2$ with congruence; S4041(2) gives the same conclusion, as the proof uses $|L|+\rho\le M$. S2889 was only subadditivity (S0047).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N80.md`): Minor. Free-cone count, S4041(2) slicing (W3-B sec. 5) and the size estimate all check. $C_0$ is undefined in the sealed text; read as S2560's free cone. |
- 2026-10-31 Per attacks/round36-referee/referee-N80.md, S2560 defines the free coordinate cone $C_0(A)$, and no listed card reaches it.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
