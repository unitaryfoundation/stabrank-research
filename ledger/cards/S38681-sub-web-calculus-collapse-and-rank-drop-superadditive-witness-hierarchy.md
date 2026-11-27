---
id: S38681
aliases: [S38681]
kind: theorem
title: Sub-web calculus - over any partition of an optimal decomposition into sub-webs, kernels of admissible maps and rank drops are superadditive; sub-web exchange acts additively; BK* sits at sub-webs of size 2 and TG-prime at the trivial partition
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0141]
assumes: []
concludes: []
related: [S38680, S38501, S38335, S0142, S4221, S38190]
proofs: [attacks/round59-bk-star/03-choice-of-decomposition.md]
referees: [attacks/round59-bk-star/06-referee-03.md]
superseded_by:
tags: [W-tower, BK-star, sub-web, exchange, kernel, choice-of-decomposition]
lean:
statement_sha: 4168433811da7d1e
---

## Statement

Let $T$ be an optimal decomposition of a vector $\Phi$, $\Phi=\sum_{t\in T}c_tt$, and $T=W_1\sqcup\dots\sqcup W_r$ a partition with sub-sums $w_i=\sum_{t\in W_i}c_tt$. For a vector $X$ and a linear map $F$ put $\mathrm{rd}_F(X)=\chi(X)-\chi(FX)$ and $\mathrm{cd}_F(X)=\max_V\dim(V\cap\ker F)$, the maximum over spans $V$ of optimal decompositions of $X$. Let $F$ send every stabilizer state to a stabilizer state or to $0$. Then: (1) for any optimal decompositions of the $w_i$, with spans $V_i'$, the union of these decompositions is an optimal decomposition of $\Phi$ with span $V'=V_1'\oplus\dots\oplus V_r'$, and $\dim(V'\cap\ker F)\ge\sum_i\dim(V_i'\cap\ker F)$; (2) $\mathrm{cd}_F(\Phi)\ge\sum_i\mathrm{cd}_F(w_i)$ and $\mathrm{rd}_F(\Phi)\ge\sum_i\mathrm{rd}_F(w_i)\ge\sum_i\mathrm{cd}_F(w_i)$; (3) if the nonzero vectors among $\{Ft:t\in T\}$ lie on at most $(1-\delta')|T|$ rays, then some partition of $T$ into sub-webs of size at most $2$ has $\sum_i\mathrm{rd}_F(w_i)\ge\frac{\delta'}2|T|$.

## Description

What choice of decomposition can do for BK$^*$ ([[S38501]]) beyond the moves of [[S38680]]: sub-web exchange ([[S0141]]) changes the span only through the sub-sums, and additively. So a choice of $T$ raises the collapse only if some optimal decomposition has sub-webs whose sums admit optimal spans with large $F$-kernel. Heredity: if every optimal span of $\Phi$ has kernel $\le\kappa_0$ under $F$, then $\sum_i\mathrm{cd}_F(w_i)\le\kappa_0$ for every optimal $T$ and every partition.

Witness hierarchy, for $\Phi=W_m\otimes\Psi$ and admissible $F$ with $\chi(F\Phi)\ge\chi(\Psi)$:
$$|\{t:Ft=0\}|=\sum_t\mathrm{rd}_F(t)\le\sum_i\mathrm{rd}_F(w_i)\le\mathrm{rd}_F(\Phi)\le\chi(\Phi)-\chi(\Psi).$$
Rank drop is monotone under coarsening ((2) applied inside each part), so the middle sum may be over any partition. The finest partition counts kills (BK, [[S38335]], for admissible maps). Size-$2$ parts capture BK$^*$ up to the factor $2$ by (3); they also count coefficient-matched pairs, where $c_tFt+c_{t'}Ft'$ is one stabilizer state although $Ft\not\parallel Ft'$. The trivial partition gives $\max_F\mathrm{rd}_F(\Phi)=\chi(\Phi)-\chi(\Psi)$, attained by $F=\langle e_1|_C$, which is TG$'$ ([[S38190]]) at that step. Every level implies TG$'$ at that step: $\chi(\Psi)\le\chi(F\Phi)\le\sum_i\chi(Fw_i)$.

Proof.
- (1) The union has $\sum_i\chi(w_i)=\sum_i|W_i|=|T|$ terms (sub-webs of optimal decompositions are optimal, [[S0141]]) and sums to $\Phi$. So it is optimal, hence independent, and $\dim F(\bigoplus V_i')\le\sum_i\dim F(V_i')$.
- (2) The first inequality is (1) with maximizing spans. The second: $F\Phi=\sum_iFw_i$ gives $\chi(F\Phi)\le\sum_i\chi(Fw_i)$, and $\chi(\Phi)=\sum_i\chi(w_i)$. The third: $Fw_i$ lies in $F(V_i)$, spanned by stabilizer states.
- (3) Group the non-killed terms by the ray of $Ft$. A class of $k\ge2$ terms, cut into $\lfloor k/2\rfloor$ pairs, gives $\lfloor k/2\rfloor\ge\frac{k-1}2$, each pair having $\chi(Fw)\le1$. A killed singleton gives $1$. The ray count says that the kills plus $\sum(k-1)$ over classes is at least $\delta'|T|$.

$T\otimes T$ check: $V=\mathrm{span}\{|00\rangle+i|11\rangle,|01\rangle+|10\rangle\}$. A stabilizer bra $\langle\sigma|$ on qubit 1 never kills a term. It merges the two images only if $\bar\sigma_0^2=i\bar\sigma_1^2$, i.e. $\sigma\propto|0\rangle\pm e^{i\pi/4}|1\rangle$, a magic state. All sums in the hierarchy vanish, as they must ($\chi(T^{\otimes2})=\chi(T)$).

## Evidence

`attacks/round59-bk-star/03-choice-of-decomposition.md` §1.2 (Theorem 1.2).

## History

- 2026-11-23 created in round 59 by line 03.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/06-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
