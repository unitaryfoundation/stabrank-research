<a id="01-referee"></a>
### 01 Referee of S42227 and S42228

Fresh-context referee, 2026-12-02. Proof checked: `README.md#01-quasi-polynomial-wte`.
Cards read: S0001, S0040, S41400, S41401, S41480, S41800, S42080, S42081, S42221, S42222, S42223, S42226.

**Verdicts.**
- S42227: **Correct.**
- S42228: **Correct.**
- The Description of S42226 (fidelity and extent variants, threshold $\frac1{32\log_215}$, the $\Psi_q$
  remark) is correct.

#### Definitions and inputs

- S0040: $\chi_\delta(\psi)=\min\{M:\mathrm{cap}_M(\psi)\ge1-\delta^2\}$, with $\mathrm{cap}_M$ the largest
  $\|P_S\psi\|^2$ over sets $S$ of $M$ stabilizer states. The README's paraphrase matches.
- S41400(1): $\Psi_q(T^{\otimes n})=(\frac12+2^{-q})^n$, so $\Psi_2(T^{\otimes k})=(3/4)^k=2^{-\lambda k}$ with
  $\lambda=\log_2\frac43>0$. Checked.
- S42222: $|\Psi_q(v)-\Psi_q(w)|\le4q\|v-w\|$ for unit $v,w$ on the same $n$ qubits; at $q=2$ the
  constant is $8$. Both $v$ and $T^{\otimes k}$ below are unit vectors on $k$ qubits, so it applies.

#### Theorem 1 (S42227 clause 1)

Put $\epsilon=2^{-\lambda k}<1$ and $M=\chi_\epsilon(T^{\otimes k})$; a set of $M$ stabilizer states with span
$V$ has $p:=\|P_VT^{\otimes k}\|\ge\sqrt{1-\epsilon^2}>0$, so $v=P_VT^{\otimes k}/p$ is defined.

- Distance. $\langle v,T^{\otimes k}\rangle=\langle P_VT^{\otimes k},T^{\otimes k}\rangle/p=p$ is real, so
  $\|v-T^{\otimes k}\|^2=2-2p\le2-2\sqrt{1-\epsilon^2}\le2-2(1-\epsilon^2)=2\epsilon^2$, using
  $\sqrt{1-x}\ge1-x$ on $[0,1]$. So $\|v-T^{\otimes k}\|\le\sqrt2\epsilon$. Correct.
- Lipschitz step. $\Psi_2(v)\le\Psi_2(T^{\otimes k})+8\sqrt2\epsilon=(1+8\sqrt2)2^{-\lambda k}$, and
  $1+8\sqrt2\approx12.31<13$. Correct.
- Monotonicity. $v\in V$ is a combination of the $M$ spanning stabilizer states, so
  $1\le\chi(v)\le M$ (by S0001; $v\ne0$). The map $x\mapsto2^{-cx^2}$ is decreasing on $x\ge0$, so
  with $L=\log_2M\ge\log_2\chi(v)\ge0$ the hypothesis at $f=v$ gives
  $A_0^{-1}2^{-cL^2}\le A_0^{-1}2^{-c\log_2^2\chi(v)}\le\Psi_2(v)<13\cdot2^{-\lambda k}$.
  Taking $\log_2$: $cL^2>\lambda k-\log_2(13A_0)$. When the right side is positive,
  $L>\sqrt{(\lambda k-\log_2(13A_0))/c}$, which is clause 1 (with strict inequality). Correct.

The argument is S42223's with the hypothesis swapped; nothing in it depends on the polynomial
form beyond monotonicity in $\chi$, which holds here.

#### Clauses 2 and 3, and the remark

- Clause 2. Write $b=\log_2(13A_0)\ge\log_213>0$. Then
  $\sqrt{(\lambda k-b)/c}=\sqrt{\lambda/c}\sqrt k\,\sqrt{1-b/(\lambda k)}$, which exceeds $C\sqrt k$ for all
  large $k$ whenever $C<\sqrt{\lambda/c}$. S42080 asks for some $A>0$ and some $C>2\sqrt{2A\log_215}$
  with $\chi_{2^{-Ak}}(T^{\otimes k})\ge2^{C\sqrt k}$ for all large $k$; with $A=\lambda$ any $C$ in
  $(2\sqrt{2\lambda\log_215},\sqrt{\lambda/c})$ works. The interval is nonempty iff
  $\lambda/c>8\lambda\log_215$ iff $c<\frac1{8\log_215}$ (as $\lambda>0$): exactly the stated condition,
  in both directions. $\frac1{8\log_215}=0.031995\ldots$, so "$\approx0.0320$" is right. Correct.
- Clause 3. S42081 needs $A>0$, $\kappa\ge0$, $0<\delta\le\frac14$ and
  $\chi_{2^{-Ak}}(T^{\otimes k})\ge2^{\kappa\sqrt k}$ for large $k$; clause 2 supplies this with $A=\lambda$,
  $\kappa=C$ for every $C<\sqrt{\lambda/c}$ (S42081 does not need $C$ above the WTE threshold). It gives
  every $\gamma<C/\sqrt{2\lambda\log_215}$; the supremum over $C$ is
  $\sqrt{\lambda/c}/\sqrt{2\lambda\log_215}=1/\sqrt{2c\log_215}$, and every $\gamma$ below it is reached by
  some admissible $C$. Correct. Further $1/\sqrt{2c\log_215}>2$ iff $2c\log_215<\frac14$ iff
  $c<\frac1{8\log_215}$. Then $\gamma=2+\epsilon$ for small $\epsilon>0$ and $\delta=\frac14$ is S41800
  (constants $0<\delta<1$, $\epsilon>0$, all large $n$). Correct. (The card's "every $\delta\le\frac14$"
  inherits $\delta>0$ from S42081; at $\delta=0$ it holds trivially since $\chi_0\ge\chi_\delta$.)
- Remark (error $2^{-Ak}$, $A\le\lambda$). Then $\Psi_2(v)\le2^{-\lambda k}+8\sqrt2\cdot2^{-Ak}
  \le(1+8\sqrt2)2^{-Ak}$ since $2^{-\lambda k}\le2^{-Ak}$; the same steps give rank exponent
  $\sqrt{A/c}$, and $\sqrt{A/c}>2\sqrt{2A\log_215}$ iff $c<\frac1{8\log_215}$; through S42081 the
  exponent is again $1/\sqrt{2c\log_215}$, independent of $A$. For $A>\lambda$ the bound stays
  $13\cdot2^{-\lambda k}$ while the WTE threshold grows, so this method gets worse. Correct.

#### S42228

With $L=\log_2\chi(f)\ge0$: $c(L-\frac C{2c})^2=cL^2-CL+\frac{C^2}{4c}\ge0$, so $CL\le cL^2+\frac{C^2}{4c}$
and $\chi^{-C}=2^{-CL}\ge2^{-C^2/(4c)}2^{-cL^2}$. Hence
$\Psi_2\ge A^{-1}\chi^{-C}\ge(A2^{C^2/(4c)})^{-1}2^{-cL^2}$, and $A2^{C^2/(4c)}\ge1$ as S42226 requires.
Since $c>0$ is arbitrary, any $c\in(0,\frac1{8\log_215})$ is reached. Correct (it holds for real $L$,
so $L\ge0$ is not even needed).

#### Fields and the Description of S42226

- S42227: `uses` [S0001 ($\chi$), S0040 ($\chi_\epsilon$), S41400 ($\Psi_2$, its value at $T^{\otimes k}$),
  S42222 (Lipschitz), S42081 (clause 3)] is complete; nothing else is used. `assumes: [S42226]` and
  `concludes: [S42080]` are accurate: a positive answer to S42226 (some $A\ge1$ and
  $c<\frac1{8\log_215}$) is exactly the hypothesis of clauses 2 and 3, and clause 2 is S42080. Not
  listing S41800 in `concludes` is fine, since it follows through the refereed S42081.
- S42228: `uses` [S0001, S41400], `assumes: [S42221]`, `concludes: [S42226]` are accurate.
- S42226 Description, checked line by line:
  - WTE with $A=\log_2\frac43$ and S41800 with every exponent below $1/\sqrt{2c\log_215}$, which
    exceeds $2$ exactly when $c<\frac1{8\log_215}$: matches S42227 (2), (3).
  - Fidelity and extent variant: S41480(3) at $q=2$ gives $\Psi_2\ge F_S^4\ge\xi^{-4}$ (also S41400(4)
    for the first inequality). If $\log_2\xi\le c''\log_2^2\chi+O(1)$ then
    $\Psi_2\ge2^{-O(1)}2^{-4c''\log_2^2\chi}$, so $c=4c''$, and $c<\frac1{8\log_215}$ iff
    $c''<\frac1{32\log_215}$. The same holds with $-\log_2F_S$ in place of $\log_2\xi$, since
    $\Psi_2\ge F_S^4=2^{-4(-\log_2F_S)}$. Correct.
  - $\Psi_q\le\Psi_2$ for $q\ge2$ (S41400(4)), so a lower bound on $\Psi_q$ with constant $c$ implies
    the same bound on $\Psi_2$: the $\Psi_q$ question is no weaker. Correct; the card rightly does not
    claim equivalence (the reverse direction $\Psi_q\ge\Psi_2^{q-1}$ multiplies $c$ by $q-1$).
  - S41401(1) is $\Psi_2\ge2^{-4\sqrt{2sL_s}-8}$ with $L_s=\log_2(2s)$: quoted correctly.
  - Calibrations: S41480(2a) gives exponent $\log_2(686/65)=3.3997\ldots$, which "at least $3.40$"
    rounds (as S42221 also does). A polynomial family $\Psi_2\approx2^{-DL}$ with $L=\log_2s$ obeys
    $2^{-DL}\ge A^{-1}2^{-cL^2}$ for every $c>0$ once $A\ge2^{D^2/(4c)}$ (the S42228 computation),
    so it rules out no $c>0$. Correct.
  - Threshold independent of the error exponent: matches the remark above. Correct.

**Non-binding remark.** The title of S42227 uses the letter $A$ both for the constant of S42226
and for WTE's error exponent ($A=\log_2\frac43$); the Statement avoids the clash by writing $A_0$.
Renaming the first to $A_0$ in the title would help readers; it does not affect correctness.
