---
id: S39691
aliases: [S39691]
kind: theorem
title: restatement check of RC_a - the hull bound at the stop scale, which is all that S39487 uses, holds for every list once fs(W_m^(x)J)^(a/(1+a)) log(2 fs)^(1/(1+a)) >= C^(-1) n and implies that bound up to constants, so it is the W-tower absolute uncertainty form at gamma = a/(1+a)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S2300, S4394, S39480]
assumes: []
concludes: []
related: [S2303, S39485, S39486, S39487]
proofs: [attacks/round60-skeleton-uncertainty/09-referee-03.md]
referees: [attacks/round60-skeleton-uncertainty/12-referee-referee-cards.md]
superseded_by:
tags: [restatement-check, quadratic-uncertainty-principle, hull, W-tower, full-support, round60]
lean:
statement_sha: 789936b92bc0961f
---

## Statement

Let $m\ge3$, $J\ge1$, $n=mJ$, $E\subseteq\mathbb F_2^m$ the unit vectors, $f_*=1_{E^J}$, $s=\mathrm{fs}(f_*)$ the least number of $\mathbb Z_4$-quadratic phases on $\mathbb F_2^n$ whose span contains $f_*$, $L=\log_2(2s)$, $0<a\le1$, $r=\lceil(s/L)^{1/(1+a)}\rceil$. Call an $a$-run tree of a list of $s$ normalized stabilizer states on $n$ qubits the tree obtained as follows, for any choice of merge order: at a node with list $\mathcal L$, greedily merge clusters (each carrying the smallest stabilizer code containing it, its hull) whose code projectors satisfy $\|P_iP_j\|_{\rm op}\ge(2s)^{-1}$; stop when a cluster $I$ reaches size $\ge r$ (stop cluster) or no merge is possible (terminal clusters); a stopped node with code group $H_{\mathcal C}$ has one child list $\{Q_g\psi/\|Q_g\psi\|:\psi\in\mathcal L\setminus I,\ Q_g\psi\ne0\}$, $Q_g=\frac12(I-g)$, per $g\in H_{\mathcal C}$. For $C>0$ let RC$'_a(C)$ be the statement: some list of $s$ full-support $\mathbb Z_4$-quadratic phase states whose span contains $f_*$ has an $a$-run tree in which every stop cluster and every terminal cluster has hull dimension at most $(2s)^{Cr^a}$. Then:
(i) RC$'_a(C)$ implies $J(m-\log_2m)\le\big((1+C)2^a+2\big)s^{a/(1+a)}L^{1/(1+a)}+\log_2(s+1)$;
(ii) if $n\le C\,s^{a/(1+a)}L^{1/(1+a)}$, then every list and every $a$-run tree satisfy the hull bound of RC$'_a(C)$;
(iii) consequently, for fixed $a$: RC$'_a(C)$ holds for some $C$ and all $m\ge3$, $J\ge1$ if and only if $s^{a/(1+a)}L^{1/(1+a)}\ge c\,n$ for some $c>0$ and all $m\ge3$, $J\ge1$.

## Description

Restatement check of the open card S39486 (RC$_a$) and its reduction S39487. RC$_a$ with constant $C$ implies RC$'_a(2^aC)$ (stop clusters have $|I|\le2r-2$, terminal ones $|I|<r$), and the proof of S39487 uses nothing else. But every hull is a code on $n$ qubits, so its dimension is at most $2^n$, and $(2s)^{Cr^a}\ge2^n$ as soon as $s$ is as large as the conclusion says. So the part of RC$_a$ that is used is equivalent to the absolute uncertainty bound for the W tower at exponent $\gamma=\frac a{1+a}$ (with a factor $L^{1-\gamma}$), and S39487 is a restatement, not a reduction to something weaker. The only extra content of RC$_a$ is a growth law for clusters of size below $(n/(CL))^{1/a}$, which no proof here uses, and which fails on families with chains or sunflowers of disjoint-block twists (hull $4^{q-1}$, S39485(b)) if such clusters occur. The card's own check "not its conclusion in disguise" (S39486 Description, item (2)) is about general families, where paths span no sparse target; it does not apply to $f_*$.

Proof. (i) The proof of S39487 along the tree, with stop codes at most $(2s)^{Cr^a}$ and terminal bound $2s(2s)^{Cr^a}$, so $\log_2M\le(1+C)r^aL$, then S39480(ii) with $\rho=4$ (deficit form of S4394(A), merging bound of S2300(2) replaced by the hypothesis). (ii) $(2s)^{Cr^a}=2^{CLr^a}$ and $r^a\ge(s/L)^{a/(1+a)}$, so the bound is at least $2^{Cs^{a/(1+a)}L^{1/(1+a)}}\ge2^n$. (iii) "If": (ii) with $C=1/c$. "Only if": (i), with $n\le3J(m-\log_2m)$ for $m\ge3$ and $\log_2(s+1)\le L\le s^{a/(1+a)}L^{1/(1+a)}$ (as $s\ge L$); $c=1/(3((1+C)2^a+3))$.

## Evidence

`attacks/round60-skeleton-uncertainty/09-referee-03.md` §1 (S39486, S39487) and §3 F2.

## History

- 2026-11-23 created in round 60 by referee 09 (refereeing line 03).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/12-referee-referee-cards.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
