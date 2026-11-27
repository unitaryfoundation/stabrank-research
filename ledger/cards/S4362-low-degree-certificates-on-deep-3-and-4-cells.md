---
id: S4362
aliases: [S4362]
kind: theorem
title: Certificates of degree 1 or 2 on deep 3-cells and 4-cells with explicit lock bits
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round38-prove
uses: [S2621, S3760, S3970, S3987, S4361]
assumes: []
concludes: []
related: [S3385, S3382, S3702, S4019, S4280, S4363]
proofs: [attacks/round38-prove/P05-note.md#s4362]
referees: [attacks/round38-prove/referee-Q09.md]
superseded_by:
tags: [Dicke, phantom-immunity, deep-3-cell, deep-4-cell, degree-collapse, successor, round38]
lean:
statement_sha: cdaa12ff6ab3c68d
---

## Statement

In the setting of [[S4361]], let $b_{l_j}=c_{l_j}\ne0$, with $c_{l_j}\in\mathbb Q(i)$ and $e_j=-v_\varpi(c_{l_j})$ in cases (b), (c), (f). Write $q=(q_2,\dots,q_m)$ on $\mathbb F_2^{m-1}$. Consider the following cases, with a set $\Theta$ of linear functionals and an even integer $b$.

- (a) $m=3$: $\Theta=\{q_2\}$, $b=2$.
- (b) $m=4$, $e_1=e_2>e_3>e_4\ge1$: $\Theta=\{q_2,q_3\}$, $b=2$.
- (c) $m=4$, $e_1=e_2>e_3=e_4\ge2$: $\Theta=\{q_2,\ q_3\oplus q_4\}$, $b=2$.
- (d) $m=4$: $\Theta=\{q_2\}$, $b=4$.
- (e) $m=4$: $\Theta=\{q_2\oplus q_3\oplus q_4\}$, $b=4$.

In each case there is a certificate $\psi$ of degree $\le b/2$ with $\mathrm{supp}\,\psi\subseteq\{0\}\cup\mathcal N\cup\bigcup_{\theta\in\Theta}\{\theta=1\}$. Consequently, with
$$\mathcal N_{\mathrm{vis}}:=\{l'\in H\setminus T:\exists y\in(E\cap A_{l'})\setminus U_{\le T_*},\ P_T^{\in\mu_4}(y)=1\text{ or }\theta(\hat q(y))=1\text{ for some }\theta\in\Theta\},$$
and $U^{\mathrm{vis}}:=\bigcup_{l'\in\mathcal N_{\mathrm{vis}}}(E\cap A_{l'})$, the conclusions of [[S4361]](2),(3) hold with $\mathcal N_{\mathrm{vis}}$, $U^{\mathrm{vis}}$ in place of $\mathcal N_\psi$, $U_\psi$ and $b$ in place of $2t$. Moreover, if $E\cap\Lambda_k=\{x_0\}$ and a flat $W$ with $x_0\in W\subseteq E$ misses $U_{\le T_*}\cup U^{\mathrm{vis}}$, then $P_T^{\in\mu_4}|_W=\delta_{x_0}$ and $\dim W\le b$.

(f) If $\mathcal Z=\emptyset$, then $\psi\equiv1$ is a certificate of degree $0$, and $\mathcal N_\psi$ consists of all $l'\in H\setminus T$ meeting $E$ off $U_{\le T_*}$. This holds at $m=4$, $e_1=\dots=e_4=1$, and at $m=3$, $e_1=e_2>e_3$, $e_1,e_3\ne2$.

## Description

The deep rows of S3385 with $\hat q_{\mathrm{lock}}$ made explicit. The bits in $\Theta$ are those of [[S4280]] and S3382: a point where one of them is $1$ is never in $\Omega_{T,a}^\circ$ at depth, so a piece carrying such a point is a real puncture. Thresholds: $b+1=3$ on every 3-element $I$ and on Hierarchies I, II with $e_3\ge2$; $5$ on Hierarchy II with $e_3=1$ and Hierarchy III. This includes $e_1=2$, the referee's gap: there a lock bit can be $1$ at an unpunctured zero of $g_T^H$, and the certificate is not the bit itself but $\mathbf 1_{\{0,w\}}$ with $w$ a point of $\{\theta=1\}$ off $\mathcal Z$.

Cases (a), (d), (e) need no valuations: $\{\theta=1\}\not\subseteq\mathcal Z$ by comparing values. Cases (b), (c) use that $\Sigma^\flat(q)$ has valuation $-e_1\le-3$ when $q_2=1$, while $\frac12\eta_0$ has valuation $-2$.

For $T'$ phantom with $S=T'\setminus T$ in an emptiness case of S3702 the lock $q_2$ vanishes on $F_*(T,a)\cap A_{T'}$. So the sealed exclusion "in Branch A" of S3385 is automatic there, for instance $S=\{l'\}$ with $c_{l'}\notin\mu_4$, $e_{l'}\ne e_1-2$, $e_1\ge3$.

## Evidence

`attacks/round38-prove/P05-note.md`, section S4362, with the test at $e=(2,2,1)$.

## History

- 2026-10-31 created in round 38 by agent P05 as successor of S3385, deep rows.
- 2026-10-31 round 38 referee (`attacks/round38-prove/referee-Q09.md`): Correct. All sub-cases of (a)-(f) rederived: each support avoids $\mathcal Z$, degrees $\le b/2$, $\mathcal N_\psi\subseteq\mathcal N_{\mathrm{vis}}$, identity for $P$ on $W$. Valuations hold in (b), (c), (f). |
- 2026-10-31 Created as successor of S3385, deep rows; see attacks/round38-prove/P05-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
