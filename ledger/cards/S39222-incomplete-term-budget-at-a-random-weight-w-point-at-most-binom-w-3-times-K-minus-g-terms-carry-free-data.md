---
id: S39222
aliases: [S39222]
kind: theorem
title: Incomplete-term budget - at a uniform weight-w point at most binom(w,3)(K-g) terms on average meet three missing units, so the determined weight-5 residual of a stall has mean stabilizer rank below 10 delta g
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S38251, S39221, S39220]
assumes: []
concludes: []
related: [S38850, S39020, S39021, S39024, S38645, S38980, S39223]
proofs: [attacks/round59-bk-star/17-incomplete-terms.md]
referees: [attacks/round59-bk-star/19-referee-17.md]
superseded_by:
tags: [W-tower, incomplete-terms, weight-five, budget, f4-calibration]
lean:
statement_sha: dbc9a0ef7f5988ed
---

## Statement

Let $\Psi\ne0$ be a vector on $R$, $g=\chi(\Psi)$, $C$ a set of $m$ qubits, and $T$ a finite set of stabilizer states on $C\cup R$ with coefficients $c$ such that $\Theta=\sum_tc_tt$ satisfies $\langle e_i|_C\Theta=\Psi$ for all $i\in C$; put $K=|T|$, $S_t=\{i:\langle e_i|_Ct\ne0\}$, $\mu_t=m-|S_t|$. For $J\subseteq C$ put $N_3(J)=|\{t:|J\setminus S_t|\ge3,\ \langle1_J|_Ct\ne0\}|$ and $D(J)=\sum_{t:\,|J\setminus S_t|\le2}c_t\langle1_J|_Ct$. Then:

(a) $\sum_t\mu_t\le m(K-g)$, and for $J$ uniform among $w$-subsets of $C$, $\mathbb E\,N_3(J)\le\binom w3\sum_t\frac{(\mu_t)_3}{(m)_3}\le\binom w3(K-g)$, with $(n)_3=n(n-1)(n-2)$.

(b) If $\langle1_J|_C\Theta=0$, then $\chi(D(J))\le N_3(J)$. In particular, if $\Theta=W_m\otimes\Psi$ and $K<(1+\delta)g$, then $\mathbb E_{|J|=5}\,\chi(D(J))<10\delta g$.

(c) If instead $\Theta=f_4\otimes\Psi$ with $f_4=\sum_{|x|\equiv1\ (4)}|x\rangle$ and $K<(1+\delta)g$, then $\mathbb E_{|J|=5}\,\chi(D(J))>(1-10\delta)g$.

(d) If every $P_t\subseteq O$ and $|J|$ is odd, then $D(J)$ is unchanged when each term is replaced by a stabilizer state with the same slices at all points of weight at most 3 (coefficients kept).

(e) For $l\le m$, every set $U$ of stabilizer states on $I\cup R$ ($|I|=l$) spanning $W_l\otimes\Psi$ has at most $l(|U|-g)$ members whose $I$-support misses a unit vector.

## Description

Answers the round-59 wave-3 lead (referee 14 §1.1): terms missing $\ge3$ units carry weight-$\ge5$ data not fixed by their weight-$\le3$ slices (S39221), and they may be typical at a stall. This card quantifies that channel. At a random point of weight $w$ only terms meeting it in $\ge3$ missing units carry free data (S39221), and on average there are at most $\binom w3(K-g)$ of them: the free channel is paid for by the unit-rate gain. So at a stall the weight-5 identity, restricted to its determined part $D(J)$ (a function of the weight-$\le3$ shadow by (d)), fails only by a residual of mean stabilizer rank $<10\delta g$; with no incomplete terms it holds exactly. A near-full term with $\mu_t\le\eta m$ meets a random 5-set in $\ge3$ missing units with probability $\le10\eta^3$. Channel (C) becomes comparable to $g$ only at weights $w\gtrsim(g/\sigma_3)^{1/3}\ge\delta^{-1/3}$, the regime of polynomial cutoffs (S39024). (c) shows that the shadow of a near-stall decides $W$ versus $f_4$ at weight 5. (e) shows that on bounded blocks "mostly complete" is automatic for small decompositions, so a mostly-complete form of fixed-block growth TG$_l$ is equivalent to TG$_l$ up to constants ($\delta_l=\min\{\delta,\epsilon'/l\}$). Everything applies to partial-block stalls (PBIL$_\eta$, S38980) with $m$ replaced by the partial block size.

Proof. (a) First claim: S38251(a), valid for any set whose span contains a vector with the unit identities. $\Pr[|J\cap M_t|\ge3]\le\mathbb E\binom{|J\cap M_t|}3=\binom{\mu_t}3\frac{(w)_3}{(m)_3}=\binom w3\frac{(\mu_t)_3}{(m)_3}\le\binom w3\frac{\mu_t}m$; sum. (b) $D(J)=-\sum_{|J\setminus S_t|\ge3}c_t\langle1_J|_Ct$, a combination of $N_3(J)$ stabilizer states; with (a) at $w=5$, $\binom53=10$. (c) The identity at $1_J$ is $D(J)+\sum_{|J\setminus S_t|\ge3}c_t\langle1_J|t=\Psi$, so $g\le\chi(D(J))+N_3(J)$; average with (a). (d) S39221(a): the replacement keeps $S_t$ and the slice at $1_J$ of every term with $|J\setminus S_t|\le2$. (e) Each such member misses $\ge1$ unit; apply (a) on the block $I$.

Checks: tight for $W_3=(|e_1\rangle+|e_2\rangle+|e_3\rangle+|111\rangle)-|111\rangle$ ($\sigma_1=1=K-g$, $N_3=\chi(D)=1$); the pair decomposition of $W_m\otimes\Psi$ attains $\sum\mu_t=m(K-g)$ and has $D\equiv0\equiv N_3$ at weight 5.

## Evidence

`attacks/round59-bk-star/17-incomplete-terms.md` §1.3 (Theorem 3, Corollary 4), §1.5.

## History

- 2026-11-23 created in round 59 (wave 3) by line 17.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/19-referee-17.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
