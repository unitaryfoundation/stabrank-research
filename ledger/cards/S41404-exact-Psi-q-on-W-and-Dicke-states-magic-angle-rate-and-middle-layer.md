---
id: S41404
aliases: [S41404]
kind: theorem
title: Exact closed-form Psi_q(W_m) and Psi_q(D^n_k), Bell-basis multinomial formula and exponential rate R(p) of Psi_2(D^n_{pn}), magic-angle identity R(sin^2(pi/8)) = log2(3/4), and middle-layer Theta(m^-2) scaling
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S2305, S41165, S41400]
assumes: []
concludes: []
related: [S0023, S3796, S41166, S41405]
proofs: [attacks/round62-dicke-beyond-32-25/26-attacking-SRE-bell-projector.md]
referees: [attacks/round62-dicke-beyond-32-25/28-referee-26.md]
superseded_by:
tags: [Dicke, W-state, stabilizer-renyi, bell-projector, krawtchouk, exact-values, round62]
lean:
statement_sha: b0e56f085572618f
---

## Statement

Let $|D^n_k\rangle$ ($0\le k\le n$) and $|W_m\rangle=|D^m_1\rangle$ ($m\ge1$) be the normalized Dicke and $W$ states ([[S0004]]), let $K_t^{(N)}(j):=\sum_{u\in\mathbb F_2^N,\,|u|=t}(-1)^{b\cdot u}$ (for any $b\in\mathbb F_2^N$ with $|b|=j$) be the binary Krawtchouk polynomial, and let $\Psi_q$ be as in [[S41400]]. Then:

1. *(Exact Krawtchouk-product formula for all $n,k,q$):* For every $n\ge1$, $0\le k\le n$, and every real $q\ge1$,
   $$\Psi_q(D^n_k)\ =\ \frac1{\binom nk^{2q}}\sum_{r=0}^{\min(k,n-k)}\binom n{2r}\,\mathbb E_{b\in\mathbb F_2^{2r}}\!\big[|K_r^{(2r)}(|b|)|^{2q}\big]\,\mathbb E_{b'\in\mathbb F_2^{n-2r}}\!\big[|K_{k-r}^{(n-2r)}(|b'|)|^{2q}\big].$$
2. *(Exact $W$-state formulas):* For every $m\ge1$ and every real $q\ge1$,
   $$\Psi_q(W_m)\ =\ \frac{\mathbb E_{\varepsilon\in\{\pm1\}^m}\!\big[|\sum_{i=1}^m\varepsilon_i|^{2q}\big]+2^{2q-2}m(m-1)}{m^{2q}}.$$
   In particular, for every $m\ge1$:
   $$\Psi_2(W_m)=\frac{7m-6}{m^3},\qquad \Psi_3(W_m)=\frac{15m-14}{m^4},\qquad \Psi_4(W_m)=\frac{105m^3-420m^2+652m-336}{m^7},$$
   and at $m=3$, $\Psi_q(W_3)=\frac14+\frac34\cdot 9^{-q}+\frac32\cdot(4/9)^q$ for all $q\ge1$ ($\Psi_2(W_3)=\frac59$, $\Psi_3(W_3)=\frac{31}{81}$, $\Psi_4(W_3)=\frac{25}{81}$).
3. *(Exact $4$-copy Bell-basis multinomial formula and universal upper bound for $\Psi_2(D^n_k)$):* For every $n\ge1$ and $0\le k\le n$,
   $$\Psi_2(D^n_k)\ =\ \frac1{\binom nk^4}\sum_{\substack{r_1,r_2,r_3\ge0\\ r:=r_1+r_2+r_3\le\min(k,n-k)}}\frac{n!}{(n-2r)!\,(2r_1)!\,(2r_2)!\,(2r_3)!}\binom{n-2r}{k-r}^2\prod_{j=1}^3\binom{2r_j}{r_j}^2,$$
   and unconditionally
   $$\Psi_2(D^n_k)\ \le\ \frac1{\binom nk^4}\sum_{r=0}^{\min(k,n-k)}\binom n{2r}\binom{n-2r}{k-r}^2 144^r\ \le\ (n+1)^5\,2^{nR(k/n)},$$
   where $R(0)=R(1)=0$ and for $p\in(0,1)$, putting $\alpha^*(p):=\frac{7-\sqrt{49-192p(1-p)}}{16}\in(0,\min(p,1-p))$,
   $$R(p)\ :=\ h(2\alpha^*)+2\alpha^*\log_2 3+4\alpha^*+2(1-2\alpha^*)h\!\left(\frac{p-\alpha^*}{1-2\alpha^*}\right)-4h(p).$$
4. *(Exact exponential rate, magic-angle identity, fixed-$k$, and middle-layer asymptotics):*
   - (a) For every fixed $p\in(0,1)$, $\lim_{n\to\infty}\frac1n\log_2\Psi_2(D^n_{\lfloor pn\rfloor})=R(p)$. Moreover $R(1-p)=R(p)$, $R(1/2)=0$, $R$ is strictly decreasing on $(0,p^*)$ and strictly increasing on $(p^*,\frac12)$, and achieves its unique global minimum on $[0,\frac12]$ at the magic angle $p^*:=\sin^2(\pi/8)=\frac{2-\sqrt2}4$, where
     $$R\big(\sin^2(\pi/8)\big)\ =\ \log_2\!\left(\frac34\right)\ =\ \log_2\Psi_2(|T\rangle).$$
     For all $p\in[\frac1{10},\frac14]$, $|R'(p)|<5$ (with $0\le R'(p)<5$ on $[p^*,\frac14]$ and $-4<R'(p)\le0$ on $[\frac1{10},p^*]$); hence for every $m\ge10$ and integer $k'$ with $k'/m\in[\frac1{10},\frac14]$ and $|k'/m-p^*|<1/m$ (in particular $k'=\lfloor p^*m\rfloor$ for $m\ge20$ and any $k'$ with $p^*\le k'/m<p^*+1/m$ for $m\ge10$), $\Psi_2(D^m_{k'})\le 32(m+1)^5(3/4)^m$.
   - (b) For every fixed $k\ge1$ as $n\to\infty$, $\Psi_2(D^n_k)=(C_k+o(1))n^{-2k}$ with $C_k=(k!)^2\sum_{r_0+r_1+r_2+r_3=k}\binom k{r_0,r_1,r_2,r_3}^2\prod_{j=1}^3\binom{2r_j}{r_j}$ ($C_1=7$, $C_2=364$).
   - (c) At the middle layer $n=2m$ ($m\ge1$), $\frac1{16m^2}\le\Psi_2(D^{2m}_m)\le O(m^{-2})$, so $\Psi_2(D^{2m}_m)=\Theta(m^{-2})$ is only polynomial despite the exponential stabilizer-rank conjecture for $D^{2m}_m$.

## Description

Elementary exact evaluation of $\Psi_q$ on the entire Dicke and $W$-state families:
- Clause (1) uses the factorization $\langle D^n_k|X^aZ^b|D^n_k\rangle=\mathbf 1[|a|=2r]\binom nk^{-1}K_r^{(2r)}(|b_A|)K_{k-r}^{(n-2r)}(|b_{A^c}|)$ on $A=\mathrm{supp}(a)$ and $A^c$.
- Clause (2) evaluates $k=1$ explicitly, showing that $\Psi_2(W_m)=(7m-6)/m^3\sim 7/m^2$ is quadratically larger than $F_S(W_m)^4=(9/(4m))^4=\Theta(m^{-4})$, while $\Psi_q(W_m)=\Theta_q(m^{-q})$ for every $q\ge2$.
- Clause (3) expands $P_{\mathcal B_n}|D^n_k\rangle^{\otimes 4}$ in the exact product Bell basis $\mathcal B_n=\mathrm{span}\{|\Phi_0\rangle,|\Phi_1\rangle,|\Phi_2\rangle,|\Phi_3\rangle\}^{\otimes n}$ ($|\Phi_0\rangle=(|0000\rangle+|1111\rangle)/\sqrt2$, etc.), collapsing the $4$-copy projection to a $3$-index multinomial sum bounded tightly by $144^r$ and standard binary-entropy bounds.
- Clause (4) discovers the remarkable **magic-angle theorem**: the unique Dicke density minimizing the stabilizer R\'enyi-$2$ rate is $p^*=\sin^2(\pi/8)$ (matching the binomial concentration layer of the Clifford-equivalent real magic state $(\cos(\pi/8)|0\rangle+\sin(\pi/8)|1\rangle)^{\otimes n}$), where $R(p^*)=\log_2(3/4)$ matches $\Psi_2(|T\rangle^{\otimes n})$ identically; meanwhile at $p=\frac12$, $|\langle+^{2m}|D^{2m}_m\rangle|^2=\Theta(m^{-1/2})$ forces $\Psi_2(D^{2m}_m)=\Theta(m^{-2})$. Also yields the unconditional exponential stabilizer-fidelity bound $F_S(D^n_k)\le(n+1)^{5/4}2^{\frac n4 R(k/n)}$ via [[S41165]](1).

## Evidence

- `attacks/round62-dicke-beyond-32-25/26-attacking-SRE-bell-projector.md`, Section 1.5 (Theorem 5).

## History

- 2026-11-25 created in round 62 by line 26.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
