---
id: S38726
aliases: [S38726]
kind: theorem
title: Conj SML (stall move law, S38725) implies TG-prime with delta = min(1, c0/4), hence the goal S0023 through S38191
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004]
assumes: [S38725]
concludes: [S38190]
related: [S38191, S0023, S38720, S38721, S38502, S37704]
proofs: [attacks/round59-bk-star/04-calibration-adversary.md]
referees: [attacks/round59-bk-star/05-referee-04.md]
superseded_by:
tags: [reduction, W-tower, move, TG-prime]
lean:
statement_sha: e1852c25b518d636
---

## Statement

If Conjecture S38725 holds with constants $c_0,\epsilon,m_0$, then TG$'$ (S38190) holds with $\delta=\min\{1,\frac{c_0}4\}$, the same $\epsilon$, and $\max(m_0,4)$ in place of $m_0$: for all $m\ge\max(m_0,4)$ and $1\le j\le\frac{3\log_2m}{\log_2(1+\delta)}$, $\chi(W_m^{\otimes(j+1)})\ge\min\{(1+\delta)\chi(W_m^{\otimes j}),m^{2+\epsilon}\}$.

## Description

Proof. Suppose $\chi(W_m^{\otimes(j+1)})<m^{2+\epsilon}$ and $K:=\chi(W_m^{\otimes(j+1)})<(1+\delta)g\le2g$, $g=\chi(W_m^{\otimes j})$. Let $T$ be optimal, $\Psi=W_m^{\otimes j}$, and let the last block play the role of the $W_c$ block of S38725, of size $b_0=m$ at stage $0$ and $b_i$ at stage $i$.
- Stage $i$, while $b_i\ge\frac m2+1$. $\mathfrak F_i$ is the family of nonzero $M_{i-1}\cdots M_0t$ ($t\in T$), and $V_i=\mathrm{span}\,\mathfrak F_i$ contains a nonzero multiple of $\Psi\otimes W_{b_i}$. Choose $B_i\subseteq\mathfrak F_i$ minimal with that vector in its span; it is linearly independent, and $|B_i|\le\dim V_i\le K<2g$.
- S38725 gives $r_i$ and $M_i$ with drop $\ge c_0r_ig/m$ on $B_i$. Extend $B_i$ by members of $\mathfrak F_i$ to a basis of $V_i$; then $\dim M_iV_i\le(|B_i|-\text{drop})+(\dim V_i-|B_i|)$. Set $b_{i+1}=b_i-r_i\ge\frac m2-1\ge1$.
- At the first $b_s<\frac m2+1$, $\sum_ir_i=m-b_s>\frac m2-1$, so $\dim V_s\le K-\frac{c_0g}m(\frac m2-1)\le K-\frac{c_0g}4$ for $m\ge4$.
- $F=\langle e_1|\circ M_{s-1}\cdots M_0$, contracting the $b_s$ remaining block qubits, maps stabilizer states to stabilizer states or $0$, and $F(W_m^{\otimes(j+1)})=\kappa\Psi$ with $\kappa\ne0$. Since $F(W_m^{\otimes(j+1)})$ lies in $\mathrm{span}\{Ft\}$, which has dimension $\le\dim V_s$, we get $g\le K-\frac{c_0g}4$, i.e. $K\ge(1+\frac{c_0}4)g\ge(1+\delta)g$, a contradiction.

So every step with $\chi(W_m^{\otimes(j+1)})<m^{2+\epsilon}$ has $\chi(W_m^{\otimes(j+1)})\ge(1+\delta)g$. SML is stated for all $j\ge1$ below the cap, so the $j$-range of TG$'$ is covered. Then [[S38191]] (refereed in round 57) gives [[S0023]]. This is the same telescoping as [[S37704]] (SM $\Rightarrow$ S0622), carried out on one decomposition, with dimension drops in place of kills.

## Evidence

`attacks/round59-bk-star/04-calibration-adversary.md` §1.6 (Theorem 6).

## History

- 2026-11-23 created in round 59 by line 04 (calibration and adversary).
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/05-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
