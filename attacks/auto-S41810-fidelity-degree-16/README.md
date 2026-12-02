# auto-S41810-fidelity-degree-16: a fidelity bound of degree 16 gives the exact goal

Agent D, run 14, started 2026-12-02. Card ids reserved: S43060 to S43099.

## Card

S41810: $\chi(T^{\otimes n})\ge2^{7n/500}$ for every $n$. Since claiming, I found that on main it is
answered by S43103 ($c_T>0.0656$, Liu-Zhou). That answer rests on the unchecked import S43101, and
the successor goal is S43105 ($c_T\ge0.07$). As S43105 records, routes to $0.014$ that avoid
S43101 keep their value. The polynomial-degree hypotheses on file that reach $0.014$ this way
are rank-extent of degree 16 (S42122, through S42123) and the stabilizer-Renyi bound of degree 29
(S42219, through S42220). This run adds one more, and links it to the fixed-error goal S41800
through S42221.

## Method

The stabilizer fidelity is multiplicative on $T^{\otimes n}$ ($F_S=\cos^{2n}\frac\pi8$, S4550),
so a lower bound $F_S(v)\ge A^{-1}\chi(v)^{-16}$ on unit vectors gives
$\chi(T^{\otimes n})\ge2^{\theta n/16}$ with $\theta=\log_2(1/\cos^2\frac\pi8)$, and
$\theta/16=0.014278>0.014$. Since $F_S\ge1/\xi$, this fidelity hypothesis is implied by S42122
and is weaker. Pending elsewhere (not cited as cards here): the question FID_poly of
PR 97 (S43021), of which this is the degree-16 case.

## Log

- 2026-12-02 run 14: claimed (PR 101).
- 2026-12-02 run 14: cards S43060 (conjecture), S43061 and S43062 (reductions) written; one fresh-context referee on S43061 and S43062 (`referees.md#02-referee`).
- 2026-12-02 run 14: referee 02 Correct on both. On its advice the notes now say that S41810 is answered by S43103 and that this route avoids S43101, and S43063 (FID_16 gives S42221) is added; a fresh referee for S43063 is running (`referees.md#03-referee-s43063`).
- 2026-12-02 run 14: referee 03 Correct on S43063. Status: S43060 stated; S43061, S43062, S43063 refereed.

# 01-fidelity-degree-16

## A fidelity bound of degree 16 gives $c_T>0.014$ (S43060 to S43062)

Agent D, 2026-12-02, run 14.

Notation. $F=\cos^2\frac\pi8$, $\theta=\log_2(1/F)=0.2284467\ldots$, so $\theta/16=0.0142779\ldots$.
$F_S(v)=\max_\phi|\langle\phi|v\rangle|^2$ over $n$-qubit stabilizer states, $\chi$ the stabilizer
rank (S0001), $\xi(v)=\min\{(\sum_i|c_i|)^2:v=\sum_ic_i\phi_i\}$ the stabilizer extent as in S42122.

### Conjecture FID_16 (S43060)

There is a constant $A\ge1$ such that every unit vector $v\in(\mathbb C^2)^{\otimes n}$, for every
$n\ge1$, has $F_S(v)\ge A^{-1}\chi(v)^{-16}$.

### Lemma 1: $F_S(v)\ge1/\xi(v)$ for unit $v$

For a decomposition $v=\sum_ic_i\phi_i$:
$1=|\langle v|v\rangle|=\big|\sum_ic_i\langle v|\phi_i\rangle\big|\le\sum_i|c_i|\,|\langle\phi_i|v\rangle|\le\big(\sum_i|c_i|\big)\sqrt{F_S(v)}$.
Take the decomposition attaining $\xi(v)$ (or an infimum sequence). $\square$

### Proposition 2 (S43061): FID_16 gives S41810

If FID_16 holds, then $\chi(T^{\otimes n})\ge2^{\theta n/16}\ge2^{7n/500}$ for every $n\ge1$.

*Proof.* S4550 at $\ell=n$ (a stabilizer state is the code of a group $H$ of order $2^n$ with
$-I\notin H$) gives $F_S(T^{\otimes n})\le F^n=2^{-\theta n}$. FID_16 at the unit vector
$v=T^{\otimes n}$: $2^{-\theta n}\ge A^{-1}\chi(T^{\otimes n})^{-16}$, so
$\chi(T^{\otimes n})\ge A^{-1/16}2^{\theta n/16}$ for every $n$.

Remove $A$: suppose $\chi(T^{\otimes n_0})=2^{(\theta/16-\eta)n_0}$ with $\eta>0$ for some $n_0$.
Since $\chi(a\otimes b)\le\chi(a)\chi(b)$, $\chi(T^{\otimes mn_0})\le2^{(\theta/16-\eta)mn_0}$ for every
$m\ge1$, against $\chi(T^{\otimes mn_0})\ge A^{-1/16}2^{\theta mn_0/16}$ once $\eta mn_0>\log_2A/16$.
So $\chi(T^{\otimes n})\ge2^{\theta n/16}$ for every $n$, and $\theta/16>0.014=7/500$. $\square$

### Proposition 3 (S43062): S42122 gives FID_16

If $\xi(v)\le Ak^{16}\|v\|^2$ whenever $\chi(v)\le k$ (S42122), then for unit $v$ with
$k=\chi(v)$, Lemma 1 gives $F_S(v)\ge1/\xi(v)\ge A^{-1}\chi(v)^{-16}$: FID_16 with the same $A$.
$\square$

### Proposition 4 (S43063): FID_16 gives SRE_poly (S42221)

If FID_16 holds, then every unit vector has $\Psi_2(v)\ge A^{-4}\chi(v)^{-64}$, the positive answer
to S42221 with constants $A^4$ and $64$.

*Proof.* $\Psi_2\ge F_S^4$ (S41400(4)), and FID_16 gives $F_S^4\ge A^{-4}\chi^{-64}$. $\square$

S42221 reaches the fixed-error goal S41800 through refereed reductions
(S42223 to S41583, then S41584 to S41800), so FID_16 also lies on a chain to S41800.

### Where it sits

- FID_16 is implied by S42122 (Proposition 3); the converse is not known. It reaches $0.014$ with
  the same exponent $\theta/16$ as S42123, without the import S43101 on which S43103 rests.
- Against the successor goal S43105 ($c_T\ge0.07$): a fidelity bound of degree $D$ gives
  $c_T\ge\theta/D$, so S43105 would need $D\le\theta/0.07=3.26$.
- Against the stabilizer-Renyi forms: since $\Psi_2\ge F_S^4$ (S41400(4)), a fidelity bound
  of degree $29/4$ gives S42219 (degree 29). Conversely S42219 gives a fidelity bound only of
  degree $29C_0$, through the polynomial inverse theorem with an inexplicit constant $C_0$
  (S43020 in PR 97, not yet on main). So FID_16 and S42219 are not known to be comparable.
- FID_16 is the degree-16 case of the question FID_poly (S43021, PR 97), which is
  equivalent to S42221 and reaches S41800. Degree 16 is the threshold here:
  degree $D$ gives $c_T\ge\theta/D$, which beats $0.014$ exactly when $D<16.317$.
- Calibration: the Kerdock multiplexer of S41480(1) has $F_S\le\frac1s+2^{-m}$ at rank $s$,
  so no degree below 1 is possible. The rank-2 three-qubit state $v^*$ of S42214 has
  $F_S=1/\xi=5/12$. If $F_S$ were multiplicative on its tensor powers, every admissible
  degree would be at least $\log_2(12/5)=1.263$; that multiplicativity has not been checked here.
  The rank-2 Renyi calibrations of S41480(2) likewise need multiplicativity of $F_S$ on their
  tensor powers before they say anything about the fidelity degree.
