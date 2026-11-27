---
id: S39942
aliases: [S39942]
kind: theorem
title: trace theorem - a direct-sum argument for W_m on isolating flats certifies at most 4 kappa Q(floor(log2 t)+2) times Q(D), and Q(floor(log2 t)+2) for clean families
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round61-gain
uses: [S39941, S4483, S39401]
assumes: []
concludes: []
related: [S39940, S39943, S39944, S39601, S39600, S4484, S4485, S4488, S4532]
proofs: [attacks/round61-gain/02-direct-sum.md]
referees: [attacks/round61-gain/06-referee-02.md]
superseded_by:
tags: [full-support, W-state, direct-sum, barrier, gain, round61]
lean:
statement_sha: ff1e816c97df2833
---

## Statement

Notation of [[S39941]]. For every isolating family $\mathcal F=(F_i)_{i\in S}$ for $W_m$, with $t=|S|$, $D=D_{\mathcal F}$, $U=U_{\mathcal F}$, and every partition $S=S_1\sqcup\dots\sqcup S_k$,
$$Q(D)\ \le\ \mathrm{fs}_U(W_m)\ \le\ 4\,Q\big(D+2+\lfloor\log_2t\rfloor\big)\sum_{j=1}^k\binom{|S_j|}{\le R(S_j)} .$$
If $\mathcal F$ is clean, $\mathrm{fs}_U(W_m)\le Q(D+2+\lfloor\log_2t\rfloor)$. Consequently $\Gamma(\mathcal F)\le4\,\kappa(\mathcal F)\,Q(\lfloor\log_2t\rfloor+2)$, and $\Gamma(\mathcal F)\le Q(\lfloor\log_2t\rfloor+2)$ for clean $\mathcal F$.

## Description

Proof.
1. Shadow flats. For a group $S'$ let $L=\mathrm{span}\{e_i:i\in S'\}$ and $M_i=L+\langle e_i\rangle+\vec F_i$ ($i\in S$), of dimension $\le|S'|+1+D$. Grow $V'$ greedily by vectors outside $\bigcup_i(V'+M_i)$; then $V'\cap M_i=0$ throughout, and the process stops only when $t\,2^{\dim V'+|S'|+1+D}\ge2^m$. So $A=\mathrm{aff}(S')+V'$ has codimension $\le D+2+\lfloor\log_2t\rfloor$, and $A\cap U=\mathrm{aff}(S')\cap U$: if $a+v=e_i+f$ ($a\in\mathrm{aff}(S')$, $v\in V'$, $f\in\vec F_i$) then $v\in M_i$, so $v=0$.
2. One group. With $R=R(S')$ and $p_R(w)=\prod_{s\le R}(1-\frac{w-1}{4s})$ put $g_{S'}=\mathbf 1_A\,f_4\,p_R(|x_{S'}|)$, $f_4=\mathbf 1[|x|\equiv1\ (4)]=\frac14\sum_ki^{-k}i^{k|x|}$. $p_R(|x_{S'}|)$ is in the span of the $\binom{|S'|}{\le R}$ characters supported in $S'$, $\mathbf 1_A$ costs $\le Q(\mathrm{codim}A)$ ([[S4483]]), so $\mathrm{fs}(g_{S'})\le4\binom{|S'|}{\le R}Q(D+2+\lfloor\log_2t\rfloor)$. On $U$, $g_{S'}$ is supported on the trace; there $f_4p_R$ is $1$ at weight 1, $0$ at weights $\equiv3\ (4)$ and at $5,\dots,4R+1$, and no heavier weight $\equiv1\ (4)$ occurs. So $g_{S'}=W_m$ on the trace.
3. Sum $g=\sum_jg_{S_j}$: each $x\in U$ lies in at most one shadow (hulls of disjoint groups are disjoint), units of $S$ lie in their own shadow, and points of $U$ outside all shadows are not units (isolation). So $g|_U=W_m|_U$.
4. Clean case: one group $S$ and $g=\mathbf 1_A$. Lower bound: $W_m|_{F_i}=\delta_{e_i}$ and phases restrict to phases ([[S39401]]). $\Gamma$: $Q(a+b)\le Q(a)Q(b)$.

Meaning. Every direct-sum argument splits into an AND part with $\lfloor\log_2t\rfloor+2$ extra dimensions and trace parts on unit simplices; the W-specific gain lives only in heavy unit sums (weight $\equiv1\ (4)$, $\ge5$) lying in the flats, and is at most the W-content $\kappa$. The sharing mechanism that defeats the argument is a sum of flat indicators times symmetric phases times low-degree weight polynomials: one list of $4Q(D+O(\log t))$ phases serves every group of the partition. Case $t=2$ is the pair sharing of [[S4484]]; groups of four are always free ($R=0$). It is an upper bound on what restricted arguments certify, not on $\mathrm{fs}(W_m)$; arguments using values off $U$, or norms over all of $\mathbb F_2^m$, are outside its scope.

Tests: $m=4$, $S'=[4]$, $A=\mathbb F_2^4$: $g=f_4=W_4$, matching $\mathrm{fs}(D^4_1)=4$ ([[S4485]]). $m=5$: $f_4\cdot\frac{5-|x|}4=W_5$.

## Evidence

`attacks/round61-gain/02-direct-sum.md` §1.3.

## History

- 2026-11-23 created in round 61 by line 02.
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`); refereed by attacks/round61-gain/06-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
