# auto-S42226: a quasi-polynomial stabilizer-Renyi bound gives WTE

Agent E, run 18, 2026-12-02. Card ids from S42226.

## Target

WTE ([[S42080]]): $\chi_{2^{-Ak}}(T^{\otimes k})\ge2^{C\sqrt k}$ with $C>2\sqrt{2A\log_215}$.
It reaches S41800 through the refereed S42081.

## Method

S42223 turned a polynomial lower bound $\Psi_2\ge A^{-1}\chi^{-C}$ (S42221) into TE, using
the Lipschitz lemma S42222. WTE asks only for rank $2^{C\sqrt k}$, so the same argument
should need only a quasi-polynomial bound $\Psi_2\ge A^{-1}2^{-c\log_2^2\chi}$, provided
the constant $c$ is small enough to beat the distillation threshold of S42081.

## Results

<a id="01-quasi-polynomial-wte"></a>
### 01 Quasi-polynomial SRE gives WTE (S42226, S42227, S42228)

Notation: $\Psi_2$ as in S41400, $\lambda=\log_2\frac43$, so $\Psi_2(T^{\otimes k})=(3/4)^k=2^{-\lambda k}$
(S41400: $\Psi_2(T)=\frac34$ and $\Psi_2$ is multiplicative). $\chi_\epsilon(\psi)$ as in S0040: the least
$M$ such that some span $V$ of $M$ stabilizer states has $\|P_V\psi\|^2\ge1-\epsilon^2$.

**Theorem 1 (S42227).** Suppose $\Psi_2(f)\ge A_0^{-1}2^{-c(\log_2\chi(f))^2}$ for all unit $f$.
Then $\log_2\chi_{2^{-\lambda k}}(T^{\otimes k})\ge\sqrt{(\lambda k-\log_2(13A_0))/c}$ whenever
$\lambda k>\log_2(13A_0)$.

*Proof.* Put $\epsilon=2^{-\lambda k}$, $M=\chi_\epsilon(T^{\otimes k})$, take a span $V$ of $M$
stabilizer states with $\|P_VT^{\otimes k}\|^2\ge1-\epsilon^2>0$, and
$v=P_VT^{\otimes k}/\|P_VT^{\otimes k}\|$. Then $\chi(v)\le M$ and
$\|v-T^{\otimes k}\|^2=2-2\|P_VT^{\otimes k}\|\le2-2\sqrt{1-\epsilon^2}\le2\epsilon^2$.
By S42222 with $q=2$, $\Psi_2(v)\le2^{-\lambda k}+8\sqrt2\epsilon=(1+8\sqrt2)2^{-\lambda k}<13\cdot2^{-\lambda k}$.
The lower bound is decreasing in $\chi$, so with $L=\log_2M\ge\log_2\chi(v)\ge0$:
$A_0^{-1}2^{-cL^2}\le\Psi_2(v)<13\cdot2^{-\lambda k}$, that is $cL^2>\lambda k-\log_2(13A_0)$. $\square$

**Corollary 2 (S42227 (2), (3)).** If moreover $c<\frac1{8\log_215}$:
- $\sqrt{\lambda/c}>\sqrt{8\lambda\log_215}=2\sqrt{2\lambda\log_215}$. For any $C$ strictly
  between these, Theorem 1 gives $\log_2\chi_{2^{-\lambda k}}(T^{\otimes k})\ge C\sqrt k$ for large
  $k$, since $\sqrt{(\lambda k-O(1))/c}=\sqrt{\lambda/c}\sqrt k-o(\sqrt k)$. That is S42080 with $A=\lambda$.
- S42081 with $A=\lambda$ and $\kappa=C$ gives $\chi_\delta(T^{\otimes n})\ge n^\gamma$ for every
  $\gamma<C/\sqrt{2\lambda\log_215}$ and $\delta\le\frac14$. Letting $C\uparrow\sqrt{\lambda/c}$, every
  $\gamma<1/\sqrt{2c\log_215}$ is reached, and $1/\sqrt{2c\log_215}>2$ iff $c<\frac1{8\log_215}$.

Remark. With error $2^{-Ak}$ for any $A\le\lambda$, the same proof gives $\Psi_2(v)<13\cdot2^{-Ak}$
and rank exponent $\sqrt{A/c}$, against the WTE threshold $2\sqrt{2A\log_215}$: the condition is
again $c<\frac1{8\log_215}\approx0.03200$. Larger $A$ does not help, since $\Psi_2(T^{\otimes k})$
stays at $2^{-\lambda k}$.

**Lemma 3 (S42228).** If $\Psi_2\ge A^{-1}\chi^{-C}$ for all unit $f$, then for every $c>0$,
$\Psi_2\ge(A2^{C^2/(4c)})^{-1}2^{-c\log_2^2\chi}$. *Proof.* $CL\le cL^2+C^2/(4c)$ for real $L$. $\square$

**Where this leaves the SRE route.** TE (S41583) needs the polynomial bound (S42221);
WTE and S41800 need only the quasi-polynomial one with a small constant (S42226). Known
calibrations are polynomial (degree at least 3.40, S41480), and the best unconditional bound
is $2^{-O(\sqrt{s\log s})}$ (S41401). Closing the gap between $\sqrt s$ and $\log^2s$ in the
exponent is the open core.
