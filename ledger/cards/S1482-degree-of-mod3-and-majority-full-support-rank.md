---
id: S1482
aliases: [S1482]
kind: proposition
title: deg of 1_{|x| = r mod 3} is the largest k <= n with k != -r mod 3; full-support decompositions of MOD_3 need M log2 M >= n - 1
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S1340, S1481]
related: [S1346, S1421, S1420, S0103]
proofs: [attacks/round29-depth/44-approx-degree.md]
referees: [attacks/round29-depth/45-referee-44.md]
superseded_by:
tags: [exact, degree, MOD3, majority, full-support, round29]
lean:
statement_sha: fea010a446c716ce
---

## Statement

(a) For $n\ge2$ and $r\in\{0,1,2\}$, $\deg_{\mathbb F_2}t^{(n)}_{3,r}=\max\{k\le n:k\not\equiv-r\pmod 3\}\ge n-1$, and $\deg_{\mathbb F_2}\mathbf 1_{\{|x|\ge\lceil n/2\rceil\}}\ge2^{\lfloor\log_2n\rfloor}$. (b) Every decomposition of $t^{(n)}_{3,r}$ into $M$ linearly independent stabilizer states all of full support has $M\log_2M\ge n-1$.

## Description

(a) Lucas: the coefficient of $e_k$ is $N_r(k)=\#\{j\subseteq k\text{ in binary}: j\equiv r\ (3)\}\bmod2$; in $\mathbb F_4$, $\sum_rN_r(k)\omega^r=\prod_{b\in k}(1+\omega^{2^b})=\omega^{2e+o}\ne0$, and since $\sum_rN_r$ is even exactly two $N_r$ are odd, the even one being $r\equiv-k$. Majority: $a_{2^m}=1$ for $2^m\le n<2^{m+1}$. Brute-force check for $n\le64$ (`scripts/r29_44_symdeg.py`). (b) [[S1481]] gives depth $D\ge n-1$; Cramer's rule on $M$ rows with Gaussian-integer minors and Hadamard's bound give $D\le M\log_2M$. So the full-support rank of MOD$_3$ is $\ge(1-o(1))n/\log_2n$ without Smolensky, against $\sqrt n/\log n$ from [[S1421]] for unrestricted decompositions. A depth bound $D=O(\log M)$ for full-support decompositions would make it $2^{\Omega(n)}$ (see [[S1485]]).

## Evidence

`attacks/round29-depth/44-approx-degree.md` Lemma 3.2, Corollary 3.3; `uv run --with numpy python scripts/r29_44_symdeg.py 64`.

## History

- 2026-10-10 created in round 29 by route 44.
- 2026-10-10 refereed Correct by round 29 route 45 (`attacks/round29-depth/45-referee-44.md` section S1482): Lucas reduction, the $\mathbb F_4$ parity argument ($r_3\equiv2e+o\equiv-k$) and the majority coefficient $a_{2^m}$ re-derived; brute force from full truth tables (no Lucas) for $2\le n\le20$, `scripts/r29_45_symdeg.py 20`, 0 mismatches. (b): $\kappa=0$ so $D\ge n-1$ by S1481; Cramer on a nonsingular $M\times M$ minor, $v_\pi(\det)\le2\log_2|\det|\le M\log_2M$ (Hadamard, unit-modulus entries) gives $D\le M\log_2M$; this is the Hadamard clause of [[S0103]] for one basis, re-derived directly. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
