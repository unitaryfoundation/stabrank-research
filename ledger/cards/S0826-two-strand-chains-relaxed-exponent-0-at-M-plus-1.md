---
id: S0826
aliases: [S0826]
kind: theorem
title: two-strand sign chains (a_max = (M+2)/2) have relaxed lattice exponent 0 after adjoining one state
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0662, S0663, S0741, S0825]
related: [S0743, S0746, S0426, S0562, S0631, S0690, S0715]
proofs: [attacks/round29-depth/11-enlargement.md]
referees: [attacks/round29-depth/18-referee-11.md]
superseded_by:
tags: [relaxed, chain, atoms, enlargement, round29]
statement_sha: 97fd895962cca164
---

## Statement

Let $V$ be the span of a non-degenerate two-strand chain ([[S0662]]) with levels $0,\dots,L$, $M=4L+2$. Then $V^{\rm at}=V\oplus\mathbb Q(i)\mathbf 1_{N_0}$, $N_0=\{q_0=1\}\times\{0\}$, has dimension $M+1$ and $L_V\subseteq L_S(V^{\rm at})$. In particular the target $t_L$ of [[S0663]] ($e^{\min}(V,t_L)=a_{\max}(V)=2(L+1)$) and every other vector of $L_V$ have $e^{(M+1)}=0$; also $\chi_R(t_L)=2$.

## Description

By [[S0663]] the atoms are $F^0_1,F^0_2,N_0$ and $H^k_a,N^k_a$, all flats except $N_0$, and $\mathbf 1_{N_0}=\mathbf 1_{G_0\times0}-\mathbf 1_{F^0_1}-\mathbf 1_{F^0_2}$ with $\mathbf 1_{G_0\times0}$ a piece; apply [[S0825]]. So if route 03's $A(M)\ge M/2-1$ is confirmed, the worst known lattice exponent coexists with relaxed exponent $0$ at one extra dimension: universal $a_{\max}$ laws die, the enlargement law does not. Sharper than [[S0743]](3) for this family. Prior results: this is [[S0690]](ii) (refereed, same dimension $M+1$, from the definition alone) and [[S0715]](2) (refereed, stated with $\le2M$, sharpened to $M+1$ by its referee); new here are $\chi_R(t_L)=2$ and the phrasing through $e^{(M+1)}$. $M+1$ is optimal, since $a_{\max}(V)>0$ excludes $V'=V$. Checked on $L=2..6$ (zero and random translates) by `scripts/r29_11_twostrand.py`.

## Evidence

`attacks/round29-depth/11-enlargement.md` Theorem B3.2, Computed B3.3 (`uv run --with numpy python scripts/r29_11_twostrand.py 6 2 1 amax`; `... 5 3 7 rand amax`).

## History

- 2026-10-10 created in round 29 by route 11 (depends on S0663, pending referee).
- 2026-10-10 refereed Correct by round 29 route 18 (`attacks/round29-depth/18-referee-11.md` Sections 7, 12; S0663 is now refereed): independent rebuild of the explicit S0662 chain, `uv run --with numpy python scripts/r29_18_chain.py L seed [amax]` for $(L,\text{seed})=(2,1),(3,7),(4,11)$: $M+1$ nonzero atoms, one non-flat ($=N_0\times0$), Smith exponents of the flat-atom states and $u^0$ in atom coordinates all $0$ (rank $M+1$), $L_V/L_B$ exps $[0^{M-1},2L+2]$, $t_L$ the sum of two signed flat states; at $L=2$ the full enumeration gives $|\Sigma(V)|=12$, $a_{\max}=6$. Consistent with S0690(ii) and S0715(2), recorded in the Description ("S0743(2)" corrected to "(3)"). Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
