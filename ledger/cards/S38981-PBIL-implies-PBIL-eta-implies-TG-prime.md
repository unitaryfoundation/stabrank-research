---
id: S38981
aliases: [S38981]
kind: theorem
title: PBIL (S38761) implies PBIL_eta (S38980) for every eta in (0,1], and PBIL_eta implies TG' (S38190) with delta = min(eta, c0/4), same eps, m0' = max(m0,4), by restart telescoping
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: [S38980]
concludes: [S38190]
related: [S38761, S38763, S38982, S38983, S38191, S0023]
proofs: [attacks/round59-bk-star/10-shared-moves.md]
referees: [attacks/round59-bk-star/13-referee-10.md]
superseded_by:
tags: [reduction, W-tower, partial-block, telescoping]
lean:
statement_sha: 16d364e15cc765fd
---

## Statement

(a) If Conjecture S38761 holds with constants $c_0,\epsilon,m_0$, then Conjecture S38980 holds with the same $c_0,\epsilon,m_0$ and every $\eta\in(0,1]$. (b) If Conjecture S38980 holds with constants $c_0,\eta,\epsilon,m_0$, then TG$'$ (S38190) holds with $\delta=\min\{\eta,\frac{c_0}4\}$, the same $\epsilon$, and $m_0'=\max(m_0,4)$.

## Description

Proof. (a) $f(c)<(1+\eta)g\le2g$, so S38761 applies with the same conclusion.

(b) Take a window step of TG$'$ with $K=f(m)<(1+\delta)g$. Monotonicity (Lemma D0(i) of S37700) gives $f(c)\le K<(1+\eta)g$ for every $c\le m$. Put $b_0=m$. While $b_i\ge\frac m2+1$, S38980 gives $r_i\in[1,b_i-1]$ with $f(b_i-r_i)\le f(b_i)-c_0r_ig/m$; set $b_{i+1}=b_i-r_i\ge1$. At the first $b_s<\frac m2+1$, we have $m-b_s>\frac m2-1$. Contracting the partial block with $\langle e_1|$ gives $g\le f(b_s)$, and $f(b_s)\le K-\frac{c_0g}m(m-b_s)<K-c_0g(\frac12-\frac1m)\le K-\frac{c_0}4g$ for $m\ge4$. So $K>(1+\frac{c_0}4)g\ge(1+\delta)g$, a contradiction. Steps at or above the cap satisfy TG$'$ trivially, and the $j$-range of TG$'$ lies inside that of S38980. Then S38191 gives S0023.

This is S38763(a) with the observation that the chain only visits partial blocks bounded by $f(m)$.

## Evidence

`attacks/round59-bk-star/10-shared-moves.md` §1.1.

## History

- 2026-11-23 created in round 59 (wave 2) by line 10.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/13-referee-10.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
