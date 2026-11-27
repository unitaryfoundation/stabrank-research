---
id: S41320
aliases: [S41320]
kind: theorem
title: unconditional general-entangled lower bound for intermediate-layer pure Dicke states breaking N^(4/3) and S2442 up to N^(3/2) sqrt(log N) (NORM-BASED)
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S0314, S2442, S3796, S39060, S40447, S41203]
assumes: []
concludes: []
related: [S2305, S37820, S41200, S41201, S4300, S4301]
proofs: [attacks/round62-dicke-beyond-32-25/24-referee-21.md]
referees: [attacks/round62-dicke-beyond-32-25/30-referee-27.md]
superseded_by:
tags: [Dicke, W-state, W-tower, entangled-terms, lower-bound, polynomial, general-k, NORM-BASED, round62]
lean:
statement_sha: 73cd20482b93cd6b
---

## Statement

Let $N\ge 2$ and $1\le k\le N-1$ be integers, and put $k_*:=\min(k,N-k)\in[1,\lfloor N/2\rfloor]$.
- (a) (Heterogeneous block projection and explicit intermediate-layer bound.) For all positive integers $J,m,n,r$ with $Jm+rn\le N$ and $J+n=k_*$, $\chi(D^N_k)\ge\chi(W_m^{\otimes J}\otimes W_r^{\otimes n})$. Consequently, for every $N\ge 2.5\times 10^7$ and every integer $k$ with $\sqrt N\le k_*\le N/6$,
  $$\chi\big(D^N_k\big)\ \ge\ 2^{-23}\,\frac{\sqrt N\,\big(k_*\log_2(2N/k_*)\big)^{3/2}}{\log_2(2N)}.$$
- (b) (Universal bound and polynomial breakthrough across $N^{5/9}\le k_*\ll N$.) There exists a universal constant $c>0$ such that for every integer $N\ge 2$ and every $1\le k\le N-1$,
  $$\chi\big(D^N_k\big)\ \ge\ c\,\frac{\sqrt N\,\big(k_*\log_2(2N/k_*)\big)^{3/2}}{\log_2(2N)}.$$
  In particular, for every fixed $\beta\in[\frac59,1)$ and $k_*=\lfloor N^\beta\rfloor$,
  $$\chi\big(D^N_k\big)\ =\ \Omega_\beta\!\left(N^{\frac{1+3\beta}{2}}\sqrt{\log N}\right),$$
  strictly beating both [[S40447]](b) ($N^{4/3}2^{-C_1\sqrt{\log_2(2N)}}$) and [[S2442]](1) ($\Theta_\beta(N^{2\beta}\log N)$) across the entire range $\beta\in[\frac59,1)$ (and beating [[S2442]](1) for every sublinear layer $k_*=o(N)$ down to $N^{5/9}$), attaining $\chi\big(D^N_{\lfloor N^{2/3}\rfloor}\big)=\Omega(N^{3/2}\sqrt{\log N})$ at $\beta=\frac23$, $\Omega(N^{13/8}\sqrt{\log N})$ at $\beta=\frac34$, and $\Omega_\varepsilon(N^{2-\frac32\varepsilon}\sqrt{\log N})$ at $\beta=1-\varepsilon$.

## Description

First unconditional general-entanglement stabilizer rank lower bound for **pure Dicke states $D^N_k$** that strictly breaks BOTH the $N^{4/3}$ multi-block R5 barrier ([[S40447]](b)) AND the Sinha–Lovitz fidelity/extent bound $\widetilde\Omega(k_*^2)$ ([[S2442]](1)) by a full polynomial factor across the entire intermediate-layer window $N^{5/9}\le k_*\ll N$, reaching $\chi(D^N_{\lfloor N^{2/3}\rfloor})=\Omega(N^{3/2}\sqrt{\log N})$ (a full $N^{1/6}/\sqrt{\log N}$ polynomial leap past the previous best $N^{4/3}\log N$).

Proof idea: by $X^{\otimes N}$ symmetry assume $k=k_*\le N/2$. Restricting $N-(Jm+rn)$ qubits to $|0\rangle$ ([[S0314]]) and applying the commuting odd-parity block projector $\big(\prod_{j=1}^J\frac{I-Z^{C_j}}{2}\big)\big(\prod_{s=1}^n\frac{I-Z^{B_s}}{2}\big)$ over $J+n=k_*$ disjoint blocks forces weight exactly $1$ in every block, giving $\chi(D^N_k)\ge\chi(W_m^{\otimes J}\otimes W_r^{\otimes n})$. Unlike uniform $W_m^{\otimes H}$, $D^N_k$ allows **unequal block sizes**: assign half the qubits to the multi-block shell engine ($m:=\lfloor\sqrt{8N}\rfloor$, $J:=\lfloor m/16\rfloor$, so $N/3<Jm\le N/2$) and half to the fidelity engine ($n:=k_*-J>\frac45 k_*$, $r:=\lfloor(N-Jm)/n\rfloor\ge 3$ for $k_*\le N/6$). By [[S39060]](ii), $L_{W_r^{\otimes n}}=n\log_2(4r/9)$ obeys $\frac{2}{25}k_*\log_2(2N/k_*)<L_\Phi<\frac14 rn<Jm$ (using $\inf_{r\ge 3}\frac{\log_2(4r/9)}{\log_2(4(r+1))}>\frac{1}{10}$ and $\sup_{r\ge 3}\frac{\log_2(4r/9)}{r}=\frac{4}{9e\ln 2}<\frac14$). Feeding $\Phi=W_r^{\otimes n}$ into [[S41203]](b) proves (a) for all $N\ge 2.5\times 10^7$ and $\sqrt N\le k_*\le N/6$; combining with [[S2442]](1) (for $k_*>N/6$ and $k_*\le 4\log_2 N+70$) and [[S40447]](b) (for $4\log_2 N+70<k_*<\sqrt N$) yields (b). NORM-BASED via [[S41203]], [[S39060]], [[S40447]], and [[S2442]].

## Evidence

- `attacks/round62-dicke-beyond-32-25/24-referee-21.md`, Section 3 (Bonus Theorem).

## History

- 2026-11-25 created in round 62 by referee 24 as a bonus corollary of S41203 + S39060 + heterogeneous block projection.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
