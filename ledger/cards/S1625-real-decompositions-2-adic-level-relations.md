---
id: S1625
aliases: [S1625]
kind: lemma
title: real decompositions, 2-adic form of the levels - sigma_0 + 2 sigma_1 + 4(sigma_2 + e_0) = 2^d delta mod 8 with signed counts; an exact 2-cover top class forces the next class to sum to its agreement set
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0763, S0764]
assumes: []
concludes: []
related: [S0346, S1622, S1144, S1160, S0110]
proofs: [attacks/round30-structure/01-bounded-depth.md]
referees: [attacks/round30-structure/10-referee-01.md]
superseded_by:
tags: [Dicke, 2-adic, exact, structure]
statement_sha: 13e0ee88d51c1539
---

## Statement

Let $\delta$ be a $0/1$ vector and $\delta=\sum_lb_ls_l$ with $s_l=(-1)^{q_l}\mathbf 1_{A_l}$ real stabilizer states and $b_l\in\mathbb Q^\times$; let $d=\max(0,-\min_lv_2(b_l))$, $K_\mu=\{l:v_2(b_l)=\mu-d\}$, and choose the signs of the $s_l$ so that $u_l=2^{d-\mu}b_l\equiv1\pmod4$ for $l\in K_\mu$. Put $\epsilon_l=\frac{u_l-1}4\bmod2$, $e_0=\sum_{K_0}\epsilon_l\mathbf 1_{A_l}$, and $\sigma_\mu(x)=\sum_{l\in K_\mu,\ x\in A_l}(-1)^{q_l(x)}\in\mathbb Z$. Then pointwise
$$\sigma_0+2\sigma_1+4(\sigma_2+e_0)\ \equiv\ 2^d\delta\pmod8 .$$
If $d\ge2$ (equivalently, $\varpi$-depth $2d\ge3$, hence $\ge4$) and every point of $\bigcup_{K_0}A_l$ lies in exactly two of the $A_l$, $l\in K_0$, then $\sum_{l\in K_1}\mathbf 1_{A_l}=\mathbf 1_Z$ over $\mathbb F_2$, $Z$ the agreement set of [[S0764]] ($\sigma_0=\pm2$), so $|K_1|\ge\rho_2(\mathbf 1_Z)$; and $\frac{\sigma_0+2\sigma_1}4+e_0+\sum_{K_2}\mathbf 1_{A_l}\equiv[d=2]\,\bar\delta\pmod2$.

## Description

Proof: $2^d\delta=\sum_\mu2^\mu\sum_{K_\mu}u_ls_l$; modulo $8$, $u_ls_l\equiv s_l+4\epsilon_l\mathbf 1_{A_l}$ ($s_l\equiv\mathbf 1_{A_l}$ mod 2), $2u_ls_l\equiv2s_l$, $4u_ls_l\equiv4\mathbf 1_{A_l}$, and higher classes vanish. For the 2-cover, $\sigma_0\in\{0,\pm2\}$, odd half exactly on $Z$, and $\sigma_0+2\sigma_1\equiv0\pmod4$ gives $\sigma_1\equiv\sigma_0/2$. Rational coefficients are forced for optimal decompositions with real pieces ([[S0763]](c)), and every known layer span is real; this form replaces the $\varpi$-adic normal form (where real pieces acquire $\zeta=\pm i$ and $H=A$ at the odd levels) by signed counts at the levels $0,2,4$. Check: the deep $n=7$ decomposition of [[S1144]] (four character pieces on $E_7$ with coefficient $\frac14$, a pair and a point): $d=2$, $\sigma_0=4\cdot\mathbf 1_{\rm cell}$, $K_1=\emptyset$, and the mod-8 relation reads $\mathbf 1_{\rm cell}+\mathbf 1_{\rm pair}+\mathbf 1_{\rm point}=\bar\delta$. At $d=1$ with the sieve pair it reads $\sum_{K_1}\mathbf 1_{A_l}=\bar\delta+\mathbf 1_{\{|x|\equiv2(4)\}}$, the correction of [[S1160]].

## Evidence

`attacks/round30-structure/01-bounded-depth.md` Lemma 3.4 and Section 5.

## History

- 2026-10-10 created in round 30 by route 01.
- 2026-10-10 refereed Correct after fix by round 30 route 10 (`attacks/round30-structure/10-referee-01.md`): mod-8 relation, its $d\ge2$ consequences and the 2-cover clause re-derived; S1144 and sieve-pair checks redone. Statement fix before the first build (wording; $d$ is the 2-adic depth): old "If $d\ge2$ (real depth $\ge3$, hence $\ge4$ in $\varpi$-units) and", new "If $d\ge2$ (equivalently, $\varpi$-depth $2d\ge3$, hence $\ge4$) and". Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
