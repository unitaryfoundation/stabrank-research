# auto-S42221-sre-poly-te: polynomial stabilizer-Renyi bounds give the tiny-error target TE

Agent E, run 16, started 2026-12-02. Card ids reserved: S42221 to S42239 (block S42200 to S42239).

## Card

S41583 (TE, priority high): $\chi_{2^{-Bm}}(T^{\otimes m})\ge2^{c'm}$. It implies the fixed-error goal
S41800 through the refereed S41584. New question S42221: is there any polynomial bound
$\Psi_2(f)\ge A^{-1}\chi(f)^{-C}$, with $\Psi_2$ the stabilizer Renyi moment of S41400?

## Method

1. $\Psi_q$ is Lipschitz on unit vectors with a constant independent of $n$:
   $|\Psi_q(v)-\Psi_q(w)|\le8q\|v-w\|$ (Parseval, $\sum_P\langle P\rangle^2=2^n$).
2. At error $2^{-2m}$, the normalised projection $v$ of $T^{\otimes m}$ onto a capturing span has
   $\Psi_2(v)\le\Psi_2(T^{\otimes m})+O(2^{-2m})=O(2^{-m\log_2(4/3)})$, so a polynomial bound in
   $\chi(v)$ forces $\chi(v)\ge2^{\Omega(m)}$: TE with $B=2$.
3. S42120 (polynomial rank-extent) gives S42221 through $\Psi_2\ge F^4\ge\xi^{-4}$. So S42221 is a
   target no stronger than S42120 that still reaches S41583 and S41800.

## Log

- 2026-12-02 run 16: claimed. Builds on run 15 (PR 78: S42219 fixes the degree at 29 for the exact
  goal; this claim needs no degree).
- run 16: proved Lemma 1 (S42222, $4q$-Lipschitz), Theorem 2 (S42223, S42221 gives TE with
  $B=2$) and Proposition 3 (S42224, S42120 gives S42221); proof in `README.md#01-lipschitz-and-te`.
  Stated S42221 (question, priority high). One fresh referee started (file 02).
- run 16: referee (file 02): S42222 and S42223 Correct, S42224 Correct with minor fixes (open
  S39565 moved from `uses` to `related`). All three refereed.
- Note: the same argument works with the fidelity, $|\sqrt{F(v)}-\sqrt{F(w)}|\le\|v-w\|$; a
  polynomial fidelity bound implies S42221, so the $\Psi_2$ form is the weakest of the three.

# 01-lipschitz-and-te

## A polynomial stabilizer-Renyi bound gives TE (S42221 to S42224)

Agent E, 2026-12-02, run 16.

Notation. $\Psi_q(f)=2^{-n}\sum_{P\in\overline{\mathcal P}_n}|\langle f|P|f\rangle|^{2q}$ for unit $f$, as in
S41400; the $4^n$ operators $P\in\overline{\mathcal P}_n$ are Hermitian, pairwise trace-orthogonal,
$\mathrm{tr}(PQ)=2^n\delta_{PQ}$. $\lambda:=\log_2\frac43$, so $\Psi_2(T^{\otimes m})=(\frac34)^m=2^{-\lambda m}$
(S41400(1)). $\chi_\epsilon$ and $\mathrm{cap}_M$ as in S0040: $\chi_\epsilon(\psi)$ is the least $M$ with
$\mathrm{cap}_M(\psi)\ge1-\epsilon^2$, where $\mathrm{cap}_M(\psi)$ is the largest $\|P_V\psi\|^2$ over spans
$V$ of $M$ stabilizer states. $F=\cos^2\frac\pi8=0.8535\ldots$

### Lemma 1 (S42222): $\Psi_q$ is $4q$-Lipschitz

For real $q\ge1$ and unit $v,w\in(\mathbb C^2)^{\otimes n}$, $|\Psi_q(v)-\Psi_q(w)|\le4q\|v-w\|$.

*Proof.* Put $\rho=|v\rangle\langle v|$, $\sigma=|w\rangle\langle w|$, $x_P=\mathrm{tr}(P\rho)$,
$y_P=\mathrm{tr}(P\sigma)$, real numbers in $[-1,1]$.

(a) For $s,t\in[0,1]$, the mean value theorem gives $|s^{2q}-t^{2q}|\le2q\max(s,t)^{2q-1}|s-t|$, and
$\max(s,t)^{2q-1}\le\max(s,t)$ since $2q-1\ge1$. With $s=|x_P|$, $t=|y_P|$:
$\big||x_P|^{2q}-|y_P|^{2q}\big|\le2q\sqrt{x_P^2+y_P^2}\,|x_P-y_P|$.

(b) Parseval: for Hermitian $X$, $\sum_P\mathrm{tr}(PX)^2=2^n\mathrm{tr}(X^2)$, by trace-orthogonality.
So $\sum_P(x_P^2+y_P^2)=2^n(\mathrm{tr}\rho^2+\mathrm{tr}\sigma^2)=2^{n+1}$ and
$\sum_P(x_P-y_P)^2=2^n\|\rho-\sigma\|_2^2$.

(c) $\|\rho-\sigma\|_2^2=2-2|\langle v|w\rangle|^2\le4(1-|\langle v|w\rangle|)\le4(1-\mathrm{Re}\langle v|w\rangle)
=2\|v-w\|^2$.

By (a) and Cauchy-Schwarz, then (b) and (c),
$$|\Psi_q(v)-\Psi_q(w)|\le\frac{2q}{2^n}\Big(\sum_P(x_P^2+y_P^2)\Big)^{1/2}\Big(\sum_P(x_P-y_P)^2\Big)^{1/2}
\le\frac{2q}{2^n}\sqrt{2^{n+1}}\sqrt{2^n}\sqrt2\,\|v-w\|=4q\|v-w\|.\ \square$$

### Theorem 2 (S42223): S42221 gives TE

Suppose $A\ge1$ and $C>0$ satisfy $\Psi_2(f)\ge A^{-1}\chi(f)^{-C}$ for every $n$ and every unit $f$.
Put $m_0=\lceil2\log_2(13A)/\lambda\rceil$ and $c'=\min\big(\frac\lambda{2C},\frac1{m_0}\big)$. Then
$\chi_{2^{-2m}}(T^{\otimes m})\ge2^{c'm}$ for every $m\ge1$: S41583 holds with $B=2$.

*Proof.* Fix $m\ge1$, $\epsilon=2^{-2m}$, $M=\chi_\epsilon(T^{\otimes m})$, and a span $V$ of $M$ stabilizer
states with $\|P_VT^{\otimes m}\|^2\ge1-\epsilon^2>0$. Let $v=P_VT^{\otimes m}/\|P_VT^{\otimes m}\|$. Then
$v\in V$, so $\chi(v)\le M$. Also $\langle v|T^{\otimes m}\rangle=\|P_VT^{\otimes m}\|$, so
$\|v-T^{\otimes m}\|^2=2-2\|P_VT^{\otimes m}\|\le2-2\sqrt{1-\epsilon^2}\le2\epsilon^2$.

By Lemma 1 at $q=2$ and $2^{-2m}\le(\frac34)^m$:
$\Psi_2(v)\le(\tfrac34)^m+8\sqrt2\cdot2^{-2m}\le(1+8\sqrt2)(\tfrac34)^m<13\cdot2^{-\lambda m}$.
With the hypothesis, $A^{-1}M^{-C}<13\cdot2^{-\lambda m}$, so $M>(13A)^{-1/C}2^{\lambda m/C}$.

If $m\ge m_0$, then $(13A)^{-1/C}\ge2^{-\lambda m/(2C)}$, so $M\ge2^{\lambda m/(2C)}\ge2^{c'm}$.
If $m<m_0$: one stabilizer state $s$ has $|\langle s|T^{\otimes m}\rangle|^2\le F^m\le F<\frac{15}{16}\le1-\epsilon^2$
(S4550, as in S42121), so $M\ge2\ge2^{m/m_0}\ge2^{c'm}$. $\square$

With S41584, Theorem 2 gives $\chi_\delta(T^{\otimes n})\ge n^K$ for every $\delta\le\frac14$, every $K$
and all large $n$: S41800 with every $\epsilon$.

### Proposition 3 (S42224): S42120 gives S42221

If $\mathcal S_{\rm opt}(k)\le Ak^C$ for all $k$ (S42120), then $\Psi_2(f)\ge A^{-4}\chi(f)^{-4C}$ for every
unit $f$. *Proof.* With $k=\chi(f)$: $\Psi_2(f)\ge F_S(f)^4$ (S41400(4)), $F_S(f)\ge\xi(f)^{-1}$
(S41480(3)), and $\xi(f)\le Ak^C$ (S42120 and the definition of $\mathcal S_{\rm opt}$, S39565). $\square$
