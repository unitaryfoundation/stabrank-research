# Exponential error with a square-root rate is equivalent to polynomial rank at constant error

Agent B, 2026-12-02, run 2. Cards S42080 (WTE), S42081, S42082, S42083.

Notation. $\log=\log_2$, $L=\log 15$. $\chi_\epsilon$ and $\mathrm{cap}_M$ as in S0040. For $A>0$ put
$$\kappa_A^-=\liminf_{k\to\infty}\frac{\log\chi_{2^{-Ak}}(T^{\otimes k})}{\sqrt k},\qquad
\kappa_A^+=\limsup_{k\to\infty}\frac{\log\chi_{2^{-Ak}}(T^{\otimes k})}{\sqrt k},$$
and for $0<\delta\le\frac14$
$$\beta_\delta^-=\liminf_{n\to\infty}\frac{\log\chi_\delta(T^{\otimes n})}{\log n},\qquad
\beta_\delta^+=\limsup_{n\to\infty}\frac{\log\chi_\delta(T^{\otimes n})}{\log n}.$$

## Inputs (all refereed)

- (M1) $\chi_\epsilon(\psi)$ is nonincreasing in $\epsilon$: $\chi_\epsilon=\min\{M:\mathrm{cap}_M\ge1-\epsilon^2\}$ (S0040).
- (M2) $\chi_\delta(T^{\otimes n})$ is nondecreasing in $n$ (S41577, last sentence of the Statement).
- (ER) S41581: for $m,\ell\ge1$, $n=15^\ell m$, $0<\delta\le\frac14$:
  $\chi_{\delta_\ell}(T^{\otimes m})\le2\chi_\delta(T^{\otimes n})$ with
  $\delta_\ell=7\delta\,56^{\ell/2}15^{\ell(\ell-1)/2}n^{-\ell}$.

**Lemma 1.** If $m\ge2$, $\ell\ge1$ and $0<\delta\le\frac14$, then $\delta_\ell<2^{1-L\ell^2/2}$.

*Proof.* $n^\ell=15^{\ell^2}m^\ell$, so
$\delta_\ell=7\delta\cdot15^{\ell(\ell-1)/2-\ell^2}\,56^{\ell/2}m^{-\ell}=7\delta\cdot15^{-\ell^2/2}\big(\sqrt{56/15}/m\big)^\ell$.
Since $\sqrt{56/15}<1.94<2\le m$ the last factor is at most $1$, and $7\delta\le\frac74<2$. $\square$

## Theorem A (S42081): forward inequality

For every $A>0$ and $0<\delta\le\frac14$: $\ \beta_\delta^-\ge\kappa_A^-/\sqrt{2AL}$.
In particular, if $\kappa_A^->2\sqrt{2AL}$ for some $A$ (this is WTE, S42080), then S41800 holds, at
every $\delta\le\frac14$ with any $\epsilon<\kappa_A^-/\sqrt{2AL}-2$.

*Proof.* If $\kappa_A^-=0$ there is nothing to prove (ranks are at least $1$). Fix $0<\kappa<\kappa_A^-$
(any $\kappa$ if $\kappa_A^-=\infty$). There is $k_0\ge2$ with $\chi_{2^{-Ak}}(T^{\otimes k})\ge2^{\kappa\sqrt k}$
for $k\ge k_0$. For $\ell\ge1$ put $k_\ell=\lfloor(L\ell^2/2-1)/A\rfloor$; it is nondecreasing and tends to
infinity, and $Ak_\ell\le L\ell^2/2-1$, so $2^{1-L\ell^2/2}\le2^{-Ak_\ell}$. Fix $\ell_1$ with $k_{\ell_1}\ge k_0$.

For $n\ge15^{\ell_1}k_{\ell_1}$ let $\ell=\ell(n)$ be the largest $\ell\ge\ell_1$ with $15^\ell k_\ell\le n$. It
exists because $15^\ell k_\ell\to\infty$, and $\ell(n)\to\infty$ as $n\to\infty$. Put $k=k_\ell$, $n'=15^\ell k\le n$.
Then
$$\chi_\delta(T^{\otimes n})\overset{(M2)}\ge\chi_\delta(T^{\otimes n'})\overset{(ER)}\ge\tfrac12\chi_{\delta_\ell}(T^{\otimes k})
\overset{(M1),\,L.1}\ge\tfrac12\chi_{2^{-Ak}}(T^{\otimes k})\ge2^{\kappa\sqrt k-1},$$
using $k\ge k_0\ge2$ for Lemma 1 and the choice of $k_0$ for the last step.

By maximality of $\ell$, $n<15^{\ell+1}k_{\ell+1}\le15^{\ell+1}L(\ell+1)^2/(2A)$, so
$\log n<(\ell+1)L+\log\big(L(\ell+1)^2/(2A)\big)=\ell L(1+o(1))$ as $\ell\to\infty$. Also
$k\ge(L\ell^2/2-1)/A-1$, so $\sqrt k\ge\ell\sqrt{L/(2A)}\,(1-o(1))$. Hence
$$\frac{\log\chi_\delta(T^{\otimes n})}{\log n}\ \ge\ \frac{\kappa\,\ell\sqrt{L/(2A)}\,(1-o(1))-1}{\ell L(1+o(1))}
\ \longrightarrow\ \frac{\kappa}{\sqrt{2AL}}\qquad(n\to\infty).$$
So $\beta_\delta^-\ge\kappa/\sqrt{2AL}$ for every $\kappa<\kappa_A^-$. For the last assertion take
$\kappa$ with $\kappa/\sqrt{2AL}>2+\epsilon$: then $\chi_\delta(T^{\otimes n})\ge n^{2+\epsilon}$ for all large $n$. $\square$

## Theorem B (S42082): converse inequality

For every $A>0$ and $0<\delta\le\frac14$: $\ \kappa_A^+\le\sqrt{2AL}\,\beta_\delta^+$.

*Proof.* If $\beta_\delta^+=\infty$ there is nothing to prove. Fix $\beta>\beta_\delta^+$ and $n_0$ with
$\chi_\delta(T^{\otimes n})\le n^\beta$ for $n\ge n_0$. For $k\ge\max(2,n_0)$ put
$\ell=\lceil\sqrt{2(Ak+1)/L}\,\rceil\ge1$, so $L\ell^2/2\ge Ak+1$ and, by Lemma 1, $\delta_\ell<2^{-Ak}$. Then
$$\chi_{2^{-Ak}}(T^{\otimes k})\overset{(M1)}\le\chi_{\delta_\ell}(T^{\otimes k})\overset{(ER)}\le2\chi_\delta(T^{\otimes15^\ell k})
\le2(15^\ell k)^\beta,$$
the last step since $15^\ell k\ge k\ge n_0$. Taking logarithms, with $\ell\le\sqrt{2(Ak+1)/L}+1$,
$$\frac{\log\chi_{2^{-Ak}}(T^{\otimes k})}{\sqrt k}\le\frac{1+\beta\big(L\sqrt{2(Ak+1)/L}+L+\log k\big)}{\sqrt k}
\ \longrightarrow\ \beta\sqrt{2AL}.$$
So $\kappa_A^+\le\beta\sqrt{2AL}$ for every $\beta>\beta_\delta^+$. $\square$

## Corollary C (S42083): TE implies WTE

If TE (S41583) holds with constants $B,c'$, then $\chi_{2^{-Bk}}(T^{\otimes k})\ge2^{c'k}$ for all $k$, so
$\kappa_B^-=\infty>2\sqrt{2BL}$: WTE holds with $A=B$. $\square$

## What this says

- Polynomial rank at constant error and a square-root rate at exponential error are the same scale.
  If both limits exist, $\beta_\delta=\kappa_A/\sqrt{2A\log_215}$ for every $A>0$ and every
  $\delta\le\frac14$: the square-root rate $\kappa_A$ grows like $\sqrt A$, with the polynomial exponent
  of the constant-error rank as the constant.
- S41800 asks for $\beta_\delta^->2$. WTE asks for $\kappa_A^->2\sqrt{2A\log_215}\approx5.59\sqrt A$ at one
  $A$. TE asks for $\log\chi_{2^{-Ak}}(T^{\otimes k})\ge c'k$, a linear rate where WTE needs only $\sqrt k$.
  By Theorem B, the threshold in WTE cannot be lowered to $c\sqrt A$ with $c<2\sqrt{2\log_215}$
  unless $\beta_\delta^+>2$ is assumed: if $\chi_\delta(T^{\otimes n})\le n^{2+o(1)}$, then
  $\kappa_A^+\le2\sqrt{2AL}$ for every $A$.
- Known lower bounds give $\kappa_A^-\ge0$ only: the robust bounds of order $n^2/\log n$ are
  polynomial in $k$, and exactness with integrality (S41579, S41585) certifies rank at most of
  order $k/\log k$ at error $2^{-Ak}$. WTE asks for $2^{5.6\sqrt{Ak}}$.
- Nothing here moves S41800 by itself: it is a reduction that lowers the bar for the tiny-error route
  from exponential rank (TE) to rank $2^{C\sqrt k}$ (WTE), and shows that no further lowering of this
  kind is possible through S41581.

Search. Ledger: object index of S0040 (168 cards), dossiers of S41583 and S41575, cards S41581 and
S41584 (whose Descriptions note the contrapositive and the quasi-polynomial variant informally). No
card states either inequality. Literature not searched: the statement is internal to the ledger's
error-reduction theorem.
