---
id: S39224
aliases: [S39224]
kind: theorem
title: SG5 implies CG with r0 = 5 for every j, hence TG-prime and S0023; conversely CG with r0 at most 4 for every j implies SG5
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S39222]
assumes: [S39223]
concludes: [S38646, S38190, S0023]
related: [S38647, S38191, S39024, S39025]
proofs: [attacks/round59-bk-star/17-incomplete-terms.md]
referees: [attacks/round59-bk-star/19-referee-17.md]
superseded_by:
tags: [W-tower, incomplete-terms, reduction]
lean:
statement_sha: e67ea48dad5070c6
---

## Statement

If S39223 holds with constants $(\delta,\epsilon_0,\epsilon,m_0)$, then with $\delta'=\min\{\delta,\epsilon_0/10\}$, for all $m\ge\max\{m_0,5\}$ and all $j\ge1$,
$$\rho_5(m;W_m^{\otimes j})\ \ge\ \min\{(1+\delta')\chi(W_m^{\otimes j}),\ m^{2+\epsilon}\},$$
where $\rho_5(m;\Psi)$ is the least size of a set of stabilizer states on $C\cup R$ ($|C|=m$) whose span contains a vector $\Theta$ with $\langle x|_C\Theta=W_m(x)\Psi$ for all $|x|\le5$ (S38646). Consequently S38646 holds with $r_0=5$ and constants $(\delta',\epsilon,\max\{m_0,5\})$, S38190 holds with $(\delta',\epsilon,\max\{m_0,5\})$, and S0023 follows. Conversely, if for some $r_0\le4$ the displayed inequality with $\rho_{r_0}$ in place of $\rho_5$ holds for all $m\ge m_0$ and all $j\ge1$ with constants $(\delta,\epsilon)$, then S39223 holds with $(\delta,\epsilon_0,\epsilon,m_0)$ for every $\epsilon_0>0$.

## Description

Places the shadow-growth conjecture SG$_5$ in the chain: capped TG$_3$ $\Rightarrow$ CG$_3$ $\Rightarrow$ CG$_4$ $\Rightarrow$ SG$_5$ $\Rightarrow$ CG$_5$ $\Rightarrow$ TG$'$ $\Rightarrow$ S0023.

Proof. Let $T$, with $|T|<\min\{(1+\delta')g,m^{2+\epsilon}\}$, span $\Theta$ with $\langle x|_C\Theta=W_m(x)\Psi$ for $|x|\le5$, and write $\Theta=\sum c_tt$. Condition (i) of S39223 holds. The unit identities hold and $\langle1_J|_C\Theta=0$ for every 5-set $J$, so S39222(a),(b) give $\mathbb E_J\chi(D(J))\le10(|T|-g)<10\delta'g\le\epsilon_0g$, which is (ii). S39223 then gives $|T|\ge\min\{(1+\delta)g,m^{2+\epsilon}\}\ge\min\{(1+\delta')g,m^{2+\epsilon}\}$, a contradiction. This is S38646 with $r_0=5$ on every $j\ge1$, in particular on the range $1\le j\le\frac{3\log_2m}{\log_2(1+\delta')}$. S38647 turns it into S38190 with the same constants, and S38191 gives S0023. Converse: a family satisfying (i) of S39223 is a $\rho_4$-family, and $\rho_4\ge\rho_{r_0}$ for $r_0\le4$ (more constraints), so its size is at least the right side.

## Evidence

`attacks/round59-bk-star/17-incomplete-terms.md` §2 (Reduction).

## History

- 2026-11-23 created in round 59 (wave 3) by line 17.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/19-referee-17.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
