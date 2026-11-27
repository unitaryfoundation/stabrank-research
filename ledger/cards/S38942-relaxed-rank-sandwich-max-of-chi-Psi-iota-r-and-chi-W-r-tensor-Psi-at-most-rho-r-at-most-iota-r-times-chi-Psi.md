---
id: S38942
aliases: [S38942]
kind: theorem
title: relaxed-rank sandwich - max of chi(Psi), iota_r(m) and chi(W_r tensor Psi) is at most rho_r(m;Psi), which is at most min of iota_r(m) chi(Psi) and chi(W_m tensor Psi); so rho_2 = chi(Psi) and rho_4 is at most 2 chi(Psi)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round59-bk-star
uses: [S0001, S0004, S38940, S38941]
assumes: []
concludes: []
related: [S38646, S38647, S38645, S38190]
proofs: [attacks/round59-bk-star/09-imitation-rank.md, attacks/round59-bk-star/08-referee-02.md]
referees: [attacks/round59-bk-star/16-referee-09.md]
superseded_by:
tags: [W-tower, relaxed-rank, imitation-rank, weight, calibration]
lean:
statement_sha: 6dcc21fac3003b98
---

## Statement

For a nonzero vector $\Psi$ on qubits $R$, a block $C$ of $m$ qubits and $r\ge1$, let $\rho_r(m;\Psi)$ be the least size of a set $T$ of stabilizer states on $C\cup R$ whose span contains some $\Theta$ with $(\langle x|_C\otimes I_R)\Theta=\langle x|W_m\rangle\Psi$ for all $x\in\mathbb F_2^C$, $|x|\le r$. Then for $m\ge r$
$$\max\{\chi(\Psi),\ \iota_r(m),\ \chi(W_r\otimes\Psi)\}\ \le\ \rho_r(m;\Psi)\ \le\ \min\{\iota_r(m)\,\chi(\Psi),\ \chi(W_m\otimes\Psi)\}.$$
In particular $\rho_1(m;\Psi)=\rho_2(m;\Psi)=\chi(\Psi)$, $\rho_4(m;\Psi)\le2\chi(\Psi)$ for $m\ge4$, and $\rho_r(m;|0\rangle)=\iota_r(m)$.

## Description

Proof. Upper: an $r$-imitator of rank $\iota_r(m)$ tensored with an optimal decomposition of $\Psi$; or $W_m\otimes\Psi$ itself. $\rho_r\ge\iota_r(m)$: contract $\Theta$ with a stabilizer bra $\langle\sigma|_R$, $\langle\sigma|\Psi\rangle\ne0$ (stabilizer states span), giving an imitator in the span of stabilizer states or zeros. $\rho_r\ge\chi(W_r\otimes\Psi)$ is referee 08 (round 59) R1, by restriction to $r$ units. $\rho_r\ge\chi(\Psi)$ via $\langle e_1|_C$. The particular cases use $\iota_1=\iota_2=1$ (S38941) and $\iota_4=2$ (referee 08 R3).

Meaning for Conj CG (S38646). (i) An argument whose maps factor through weights $\le r$ proves its bound for $\rho_r$; at $\Psi=|0\rangle$ the best per-block factor it can prove is $\iota_r(m)$. Weights $\le2$ prove no growth (so CG with $r_0\le2$ is false: at $j=1$ it would need $\rho_2>\lceil m/2\rceil$). Weights $\le4$ prove at most a factor $2$, enough for TG$'$. (ii) Product imitators never violate CG$_{r}$ for $r\ge3$: they give $\rho_r\le\iota_r\chi(\Psi)$ with $\iota_r\ge2>1+\delta$. With R1, TG$_3\Rightarrow$CG$_{r}\Rightarrow$TG$'$ for every $r\ge3$, so CG is a viable target whatever the imitation rank is.

## Evidence

`attacks/round59-bk-star/09-imitation-rank.md` §1.1 Proposition 2, §1.7, §1.8; `attacks/round59-bk-star/08-referee-02.md` §1.7 (R1).

## History

- 2026-11-23 created in round 59 by line 09.
- 2026-11-23 adopted into the ledger from round 59 (`attacks/round59-bk-star/`); refereed by attacks/round59-bk-star/16-referee-09.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
