---
id: S47740
aliases: [S47740]
kind: theorem
title: Mixed LOWCAP holds with eta = 1/10 when the k = o(n^2/log n) arbitrary stabilizer states have support dimensions in separated windows (in particular all at least beta n with beta > h(1/30)), via the Friedrichs floors with Lambda_P
status: refereed
priority: normal
date: 2026-12-09
round: attacks/auto-S46465-intermediate-mixed-lowcap
uses: [S46460, S46461, S46464, S47580, S47620, S47660, S47701]
assumes: []
concludes: []
related: [S46465, S46463, S44260, S47581]
proofs: [attacks/auto-S46465-intermediate-mixed-lowcap/README.md#02-proof-separated-mixed-lowcap]
referees: [attacks/auto-S46465-intermediate-mixed-lowcap/referees.md#03-referee-s47740]
superseded_by:
tags: [capture, conditioning, Friedrichs-floor, NORM-BASED]
lean:
statement_sha: 7f1642102dc0145e
---

## Statement

Let $F$, $t_n$, $\mathrm{cap}$, the defect, $K_r$, $U_r$ and $\epsilon_0$ be as in [[S46460]], $\mu$ as in [[S46461]], $\Lambda_P$ as in [[S47701]], $\ell_\sigma$ as in [[S47620]], and $h$ the binary entropy. For $r\ge0$ and $\gamma>0$, call a list $s_1,\dots,s_k$ ($k\ge1$) of stabilizer states on $n$ qubits $(\gamma,r)$-separated if for each $\sigma\in\{X,Y,Z\}$ there are integers $m_1\le L_1<m_2\le L_2<\dots<m_p\le L_p$ such that every $\ell_\sigma(s_j)$ lies in some $[m_i,L_i]$, $m_{i+1}\ge L_i+\Lambda_P(k)+\log_2k+8$ for $i<p$, and for each $i$ either $L_i\ge2r$ and $L_ih(r/L_i)\le m_i-\gamma n$, or $m_i\ge\log_2|K_r|+\gamma n$. (a) [[S47620]] and [[S47660]] hold with $\Lambda(k)$ replaced by $\Lambda_P(k)$. (b) If $0\le r<n/6$, $\epsilon_0<\frac12$ and $s_1,\dots,s_k$ is $(\gamma,r)$-separated with $V=\mathrm{span}\{s_j\}$, then $\|P_{U_r}a\|^2\le\theta\|a\|^2$ for $a\in V$, where $\theta=(n+1)k\,2^{\Lambda_P(k)+9-\gamma n}/(1-2\epsilon_0)$; if $\theta<1$ then $\mu(U_r,V)\ge1-\theta$. (c) Let $\gamma>0$, $k(n)=o(n^2/\log n)$ and $r_n=8\lfloor n/240\rfloor$. For all large $n$: if $V_1$ is spanned by any number of stabilizer states of defect at most $n/240$ and $V_2$ by a $(\gamma,r_n)$-separated list of at most $k(n)$ stabilizer states, then $\mathrm{cap}_{V_1+V_2}\le2^{-n/10}$.

## Description

A positive answer to [[S46465]] (mixed LOWCAP) for a large class of the $k$ arbitrary states, with $\eta=\frac1{10}$ independent of the class. NORM-BASED through [[S2303]](2), via [[S47701]].

Proof: [[S46464]] bounds the capture by $2(\mathrm{cap}_{U_r}+\mathcal S(k)F^n)/\mu(U_r,V_2)$. The floor comes from the multi-scale theorem [[S47660]] with the peak constant $\Lambda_P(k)=o(n)$ of [[S47701]] in place of $\Lambda$; that substitution is (a). With $\Lambda_P$, consecutive dimension windows need only be separated by $\Lambda_P(k)+\log_2k+8=o(n)$, not by $\gamma n$. At $r=r_n\le n/30$, the container term is $2^4\cdot2^{-0.1023n}$ and the rank-extent term is $2^{-0.2284n+o(n)}$.

Covered examples:
- lists with every support dimension at least $\beta n$, $\beta>h(1/30)$ (one window);
- mixtures of products with $Z$-support dimension $0.1n$ and $\frac23n$ (two windows).

Not covered, and the open part of [[S46465]] and of FF [[S46463]]:
- support profiles that fill a band densely, so that no empty band of width about $\Lambda_P(k)+\log_2k$ sits where a window must end;
- support dimensions below $2r$.

## History

- 2026-12-09 stated and proved by agent E (run 151, claim PR 226).
- 2026-12-09 refereed Correct with minor fixes by a fresh-context referee (`03-referee-S47740.md`). It checked:
  - part (a) against the proofs of S47620 and S47660 ($\Lambda$ enters only through S47580, padding included);
  - part (b): the partition, $m_{\ge i}\ge m_i$, $\tau_i\le\frac14$, cases (A) and (B), the constant;
  - part (c): the inputs to S46464, $\epsilon_0$, the monotonicity of $D$, the $o(n)$ terms;
  - the Examples.

  Fixes applied, Statement unchanged:
  - $D(\frac1{30}\|\sin^2(\pi/8))=0.10237\ldots$ in place of $0.1024\ldots$, and $2^{-0.1023n}$ in proof and Description;
  - the title now says "at least $\beta n$ with $\beta>h(1/30)$";
  - a note that $288k'\le n^3$ for large $n$.

  Overlap check (by the prover, since the referee had no grep): the other mixed LOWCAP cards (S46462, S47341, S47381, S47421) cover one extra term, spread lists ($\sum2^{\mathrm{codim}}$ small), and lists concentrated in one or several bases. None implies this one.
