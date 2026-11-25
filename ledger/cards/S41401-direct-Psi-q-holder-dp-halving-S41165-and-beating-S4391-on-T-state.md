---
id: S41401
aliases: [S41401]
kind: theorem
title: Direct Psi_q Holder DP - unconditional Sinha-Lovitz-free bounds halving S41165(4) to 4 sqrt(2 s log2(2s)) + 8 and beating S4391 on chi(T^n) by 65 percent via Psi_4
status: refereed
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S2300, S3611, S41165, S41400]
assumes: []
concludes: []
related: [S0023, S2301, S4391, S4552, S41166, S41280, S41402, S41405]
proofs: [attacks/round62-dicke-beyond-32-25/26-attacking-SRE-bell-projector.md]
referees: [attacks/round62-dicke-beyond-32-25/28-referee-26.md]
superseded_by:
tags: [stabilizer-renyi, pauli-spectrum, dynamic-programming, T-state, face-centre, lower-bound, NORM-BASED, round62]
lean:
statement_sha: 6ee50a432e3d5723
---

## Statement

Let $\Psi_q(|f\rangle)$ be as in [[S41400]] and $L_s:=\log_2(2s)$. Then unconditionally (without [[S2301]] Pauli averaging), for every $n\ge1$, every $s\ge1$, and every unit vector $|f\rangle\in(\mathbb C^2)^{\otimes n}$ with $\chi(|f\rangle)\le s$:

1. *(Direct $\Psi_2$ bound, halving [[S41165]](4)'s exponent):*
   $$\Psi_2(|f\rangle)\ \ge\ 2^{-4\sqrt{2sL_s}-8}.$$
2. *(General real $q\ge1$ direct $\Psi_q$ Holder DP bound):*
   $$\Psi_q(|f\rangle)\ \ge\ (2s)^{-2q}\,2^{-4\sqrt{qsL_s}-2qC_q},$$
   where $C_q=0$ for all $q\in[3,4]$, $C_q=14$ for $q\in[1,3)$, and $C_q=q$ for $q>4$. In particular, at $q=3$ and $q=4$:
   $$\Psi_3(|f\rangle)\ \ge\ (2s)^{-6}\,2^{-4\sqrt{3sL_s}},\qquad \Psi_4(|f\rangle)\ \ge\ (2s)^{-8}\,2^{-8\sqrt{sL_s}}.$$
3. *(Exact magic-state lower bounds beating [[S4391]]'s universal rank-extent constant):* For every $n\ge1$, $s=\chi(T^{\otimes n})$ obeys
   $$8\sqrt{s\log_2(2s)}+8\log_2(2s)\ \ge\ n\log_2(16/9),$$
   whence
   $$s\log_2(2s)\ \ge\ \left(\frac{\log_2(16/9)^2}{64}-o(1)\right)n^2\ \approx\ (0.010766-o(1))n^2,\qquad \chi(T^{\otimes n})\ \ge\ (0.005383-o(1))\frac{n^2}{\log_2 n},$$
   improving [[S4391]]'s universal rank-extent bound $s\log_2(2s)\ge\frac{\log_2(4-2\sqrt2)^2}{8}n^2\approx0.006523\,n^2$ by $65\%$. Similarly, for the face-centre magic state $|F\rangle$ ([[S3611]]), $s=\chi(F^{\otimes n})$ obeys $4\sqrt{3s\log_2(2s)}+6\log_2(2s)\ge n\log_2(9/5)$, giving $s\log_2(2s)\ge(\frac{\log_2(9/5)^2}{48}-o(1))n^2\approx(0.014981-o(1))n^2$ (also beating [[S4391]]'s $0.014663\,n^2$).

## Description

NORM-BASED (spectral R\'enyi-moment method; completely free of [[S2301]] Sinha--Lovitz Pauli averaging, using only [[S2300]] code merging and [[S41400]] coset-splitting monotonicity).

Proof mechanism: instead of bounding $\Psi_q(|f\rangle)\ge F_S(|f\rangle)^{2q}\ge\xi(|f\rangle)^{-2q}$ via [[S4391]] (which pays $D^{2q}$ on a $D$-dimensional cluster code and yields exponent $4q\sqrt{2sL_s}$), we run the cluster-elimination DP directly on $M_q(t):=\Psi_q^{\min}(t)^{-1/(2q-1)}$. For an $r$-cluster inside a code $\mathcal C=\mathcal C(H)$ of dimension $D\le(2t)^{2(q_c-1)}$, choosing $g^*\in H\setminus\{I\}$ maximizing $\|Q_gf\|^2\ge\frac{1-p_0}{2}$ ($p_0=\|P_{\mathcal C}f\|^2$) and applying [[S41400]](3) gives $\Psi_q(|f\rangle)\ge\frac{p_0^{2q}}{D}+\frac{(1-p_0)^{2q}}{2^{2q}}\Psi_q^{\min}(t-q_c)$. Applying H\"older's inequality with exponents $(2q,\frac{2q}{2q-1})$ yields the closed recurrence
$$M_q(t)\ \le\ D^{\frac1{2q-1}}+2^{\frac{2q}{2q-1}}M_q(t-q_c),$$
in which the code dimension enters only as $D^{1/(2q)}$ in the $2q$-th root $g_q(t)=\Psi_q^{\min}(t)^{-1/(2q)}$! Optimizing $r=\lceil\sqrt{qt/L_t}\rceil$ yields $\log_2\Psi_q(|f\rangle)^{-1}\le 4\sqrt{qsL_s}+O_q(L_s)$:
- At $q=2$, this cuts [[S41165]](4)'s exponent $8\sqrt{2sL_s}$ exactly in half to $4\sqrt{2sL_s}+8$.
- As $q$ increases, the DP cost grows only as $4\sqrt q$, whereas $\log_2\Psi_q(|T\rangle)^{-1}=1-\log_2(1+2^{1-q})$ rises steeply from $0.4150$ ($q=2$) to $0.8301$ ($q=4$), making the universal target-free $\Psi_4$ bound beat [[S4391]] on $\chi(T^{\otimes n})$ by $65\%$ (note that the target-specific chain theorem [[S4552]], which uses $\|P_HT^{\otimes n}\|^2\le2^{-\beta\mathrm{rk}H}$, remains higher at $0.02855\,n^2$ and also covers approximate rank).

## Evidence

- `attacks/round62-dicke-beyond-32-25/26-attacking-SRE-bell-projector.md`, Section 1.2 (Theorem 2).

## History

- 2026-11-25 created in round 62 by line 26.
