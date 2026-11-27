---
id: S39905
aliases: [S39905]
kind: proposition
title: reduction - LGAIN_(eta,c) implies fs(W_m) >= c^2 m^(2+eta)/(288 log2 m + 144), hence FSW_eps for every eps < eta; the inequality along a sequence with bounded ratios suffices
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round61-gain
uses: [S39900, S2303, S4483]
assumes: [S39903]
concludes: [S39600]
related: [S39601, S39752, S39753, S38191, S39901, S39904]
proofs: [attacks/round61-gain/01-formulation-small-cases.md]
referees: [attacks/round61-gain/05-referee-01.md]
superseded_by:
tags: [full-support, W-state, gain, reduction, FSW, round61]
lean:
statement_sha: 50bdc88158f4c0a9
---

## Statement

(a) If LGAIN$_{\eta,c}$ (S39903) holds, then $\mathrm{fs}(W_m)\ge c^2m^{2+\eta}/(288\log_2m+144)$ for all large $m$, so FSW$_\epsilon$ (S39600) holds for every $\epsilon<\eta$.
(b) The same conclusion, with $c^2$ replaced by $C^{-2-\eta}c^2$, holds if $\mathrm{fs}(W_{m_k})\ge m_k^\eta Q(\lceil cm_k\rceil)$ only along a sequence $m_1<m_2<\cdots$ with $m_{k+1}\le Cm_k$.

## Description

Proof. By S2303(3), $Q(\ell)\ge\ell^2/(288\log_2\ell+144)$ for $\ell\ge2$. Either $Q(\ell)\ge\ell^2$, or $\log_2(2Q(\ell))<1+2\log_2\ell$ in $\ell\le12\sqrt{Q(\ell)\log_2(2Q(\ell))}$; this is referee 11's derivation in round 60. (a) Take $\ell=\lceil cm\rceil\in[cm,m]$. (b) $\mathrm{fs}(W_m)$ is nondecreasing in $m$: restriction to $x_m=0$ maps $W_m$ to $W_{m-1}$ and phases to phases. For $m_k\le m<m_{k+1}$, $\mathrm{fs}(W_m)\ge\mathrm{fs}(W_{m_k})$ and $m_k\ge m/C$. $\square$ Unbounded gaps do not give FSW as stated ("all large $m$").

Dichotomy (PROVED, arithmetic). $\mathrm{fs}(W_m)=G(m)Q(m-1)$. So:
- AND at exponent $2+\epsilon$ gives FSW whatever $G$ does.
- If $G(m)\le m^{o(1)}$, FSW$_\epsilon$ is equivalent to $Q(m-1)\ge m^{2+\epsilon-o(1)}$.
- If $Q(n)\le n^{2+o(1)}$, FSW$_\epsilon$ is equivalent to $G(m)\ge m^{\epsilon-o(1)}$, and $\mathrm{fs}(W_m)\le m^{3+o(1)}$ by S39601(a), so there $\epsilon\le1$.
The gain matters exactly where AND fails, and there it is all of FSW.

Scope.
- FSW bounds no stabilizer rank ($\chi(W_m)=\lceil m/2\rceil$) and does not give S0023 alone.
- FSW$_{\epsilon'}$ with S39751$_a$, $a<\epsilon'$, gives TG$'$ (S39752), hence S0023 (S38191). Given FSW, S39751 is equivalent to TG$'$.
- The shape certificate beats the AND certificate by at most $m+1$ on every decomposition (S39753).

## Evidence

`attacks/round61-gain/01-formulation-small-cases.md` §1.2(b), (c), (e), (f).

## History

- 2026-11-23 created in round 61 by line 01.
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`); refereed by attacks/round61-gain/05-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
