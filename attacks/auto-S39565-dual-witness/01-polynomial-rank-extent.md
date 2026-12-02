# Polynomial rank-extent and the two goals (S42120 to S42123)

Notation. $\xi$ is the stabilizer extent of S2301, $\mathcal S_{\rm opt}(k)$ the optimal rank-extent
function of S39565, $\chi_\delta$ and capture as in S0040, $F=\cos^2(\pi/8)$, $\xi_T:=1/F=4-2\sqrt2$,
$\log_2\xi_T=0.228447\ldots$

## The question (S42120)

Is there a pair of constants $A\ge1$, $C>0$ with $\mathcal S_{\rm opt}(k)\le Ak^C$ for all $k\ge1$?
This is the open question of the note arXiv:2610.03658 and of Sinha arXiv:2610.06819 (abstract),
which prove $2^{O(k)}$ and $2^{O(\sqrt{k\log k})}$. Known lower bound: $\mathcal S_{\rm opt}(k)\ge
k^{0.576}/O(1)$ from $T^{\otimes n}$ with S0006 (see the Description of S39565).

## Lemma 1 (the dual bound used by S41811)

For every $n$, every $\delta\in[0,1)$, and every span $V$ of $t$ stabilizer states with
$\mathrm{cap}_V(T^{\otimes n})\ge1-\delta^2$, the unit vector $v=P_VT^{\otimes n}/\|P_VT^{\otimes n}\|$
has $\chi(v)\le t$ and $\xi(v)\ge(1-\delta^2)\,\xi_T^{\,n}$.

Proof. $v\in V$, so $\chi(v)\le t$. $\langle T^{\otimes n},v\rangle=\|P_VT^{\otimes n}\|$, so
$|\langle T^{\otimes n},v\rangle|^2=\mathrm{cap}_V(T^{\otimes n})\ge1-\delta^2$. For any decomposition
$v=\sum_ic_is_i$ into unit stabilizer states, $|\langle T^{\otimes n},s_i\rangle|^2\le F^n$ by S4550
(take $H$ the stabilizer group of $s_i$, $\ell=n$, $P_H=|s_i\rangle\langle s_i|$). Hence
$|\langle T^{\otimes n},v\rangle|\le F^{n/2}\sum_i|c_i|$; take the infimum over decompositions. $\square$

This is the argument of S41811, isolated so that it can be used with any rank-extent bound.

## Theorem 2 (S42121): a positive answer to S42120 gives S39565 and exponential fixed-error rank

Assume $\mathcal S_{\rm opt}(k)\le Ak^C$. Then
(a) for every $\gamma\in(0,\frac12)$ there is $C'$ with $\log_2\mathcal S_{\rm opt}(k)\le C'k^\gamma$
for all $k\ge1$, which is S39565;
(b) for all $n\ge1$ and $\delta\in[0,1)$,
$\chi_\delta(T^{\otimes n})\ \ge\ \big((1-\delta^2)/A\big)^{1/C}\,\xi_T^{\,n/C}.$

Proof. (a) $\log_2(Ak^C)=\log_2A+C\log_2k\le C'k^\gamma$ with
$C'=\log_2A+C\sup_{k\ge1}k^{-\gamma}\log_2k<\infty$. (b) Let $t=\chi_\delta(T^{\otimes n})$ and $V$ a span
of $t$ stabilizer states with capture at least $1-\delta^2$ (S0040). By Lemma 1 and the hypothesis,
$(1-\delta^2)\xi_T^{\,n}\le\xi(v)\le\mathcal S_{\rm opt}(t)\le At^C$. Solve for $t$. $\square$

Consequences. At fixed $\delta$, (b) is exponential in $n$, so S41800 holds with every $\epsilon>0$.

S41583 follows with $B=2$. Let $\delta_m=2^{-2m}$, so $1-\delta_m^2\ge15/16$, and
$c''=\log_2\xi_T/(2C)$. By (b), $\chi_{\delta_m}(T^{\otimes m})\ge(15/(16A))^{1/C}\xi_T^{\,m/C}\ge2^{c''m}$
as soon as $\xi_T^{\,m/(2C)}\ge(16A/15)^{1/C}$, that is for $m\ge m_0$. For every $m\ge1$ one
stabilizer state captures at most $F^m\le F=0.8535\ldots<15/16\le1-\delta_m^2$ (S4550), so
$\chi_{\delta_m}(T^{\otimes m})\ge2$. Hence $c'=\min(c'',1/m_0)$ works for every $m\ge1$.

## Theorem 3 (S42123): degree 16 settles S41810

Assume S42122: $\mathcal S_{\rm opt}(k)\le Ak^{16}$ for all $k$. Then $\chi(T^{\otimes n})\ge2^{7n/500}$
for every $n\ge1$.

Proof. Theorem 2(b) at $\delta=0$ ($\chi_0=\chi$): $\chi(T^{\otimes N})\ge A^{-1/16}2^{\kappa N}$ with
$\kappa=\log_2\xi_T/16=0.0142779\ldots>0.014$. Suppose $\chi(T^{\otimes n})<2^{0.014n}$ for some $n$.
Since $\chi(a\otimes b)\le\chi(a)\chi(b)$, $\chi(T^{\otimes mn})\le\chi(T^{\otimes n})^m<2^{0.014mn}$
for all $m$, while $\chi(T^{\otimes mn})\ge A^{-1/16}2^{\kappa mn}$. For $m$ with
$(\kappa-0.014)mn>\frac1{16}\log_2A$ this is a contradiction. $\square$

Any exponent $C<\log_2\xi_T/0.014=16.317\ldots$ works the same way; 16 is stated for definiteness.
