---
id: S35862
aliases: [S35862]
kind: theorem
title: reduction - W-stability at bounded linear excess (S35861) gives chi(D^n_2)/n -> infinity and S35863; its polynomial form is false, so the face route caps at n log n
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004, S36060]
assumes: [S35861]
concludes: [S35867, S35863]
related: [S1125, S32865, S32869, S32870, S32868]
proofs: [attacks/round54-second-layer/03-adversary.md]
referees: [attacks/round54-second-layer/09-referee-03.md]
superseded_by:
tags: [Dicke, second-layer, W-stability, reduction, barrier]
lean:
statement_sha: a253743f780a8b34
---

## Statement

Call a term $t$ of a decomposition of $W_m$ low$_w$ if $\dim\mathrm{supp}\,t\le w$ and $\mathrm{supp}\,t$ meets $\{|x|=1\}$; let WS$(C,\beta,w)$ say that for all large $m$ every decomposition of $W_m$ with at most $Cm$ terms has at least $\beta m$ low$_w$ terms. Then:
(a) if for every $C$ some WS$(C,\beta,w)$ holds (S35861), then $\chi(D^n_2)/n\to\infty$;
(b) more precisely, every decomposition $T$ of $\delta_{n,2}$ with $|T|\le Cn$, for which WS$(2C,\beta,w)$ applies at $m=n-1$, satisfies $\beta n(n-1)\le(w+2)^2|T|$;
(c) for every $m\ge2$, $w\le m-2$ and $C\ge2\lceil\log_2m\rceil+3$, $W_m$ has a decomposition with at most $Cm$ terms and no low$_w$ term;
(d) S35861 implies $\chi_{\neg1}(J_m)/m\to\infty$ (S35863).

## Description

(b) is the face argument: $\langle1|_i$ maps a decomposition of $\delta_{n,2}$ to one of $W_{n-1}$; each low$_w$ term on face $i$ comes from a term of dimension $\le w+1$ containing an edge at $i$, and such a term contains at most $\binom{w+1}{\le2}\le(w+2)^2/2$ weight-2 points (bijective projection onto an information set), hence serves at most $(w+2)^2$ faces. (a) follows. (c) is [[S35860]](c). (d): an $O(m)$ decomposition of $J_m$ avoiding weight 1, plus the sieve pair, is an $O(m)$ decomposition of $W_m$ with no low$_w$ term.

Reading: if WS held up to $C\le m^\theta$ with polynomial parameters $\beta\ge C^{-a}/c_0$, $w\le c_0C^b$, (b) would give $\chi(D^n_2)\ge cn^{1+\min(\theta,1/(1+a+2b))}$, i.e. [[S1125]]; (c) shows that hypothesis is false for every $\theta>0$, and WS can hold at most up to $C\approx2\log_2m$, where (b) gives at most $\chi(D^n_2)\ge cn\log n$. So faces plus W-stability can reach the brief's second rung ($\chi/n\to\infty$) but never $n^{1+\epsilon}$. Compare [[S32868]], [[S32870]] (bounded and $(\frac12+\epsilon)$ excess, giving unbounded excess and R2).

## Evidence

`attacks/round54-second-layer/03-adversary.md`, Section 1.3 (Theorem 1.4).

## History

- 2026-11-22 created in round 54 by line 03.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/09-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
