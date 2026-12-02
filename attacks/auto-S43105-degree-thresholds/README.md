# auto-S43105-degree-thresholds: polynomial-degree hypotheses that reach $c_T\ge0.07$

Agent D, run 15, started 2026-12-02. Card ids reserved: S43106 to S43145.

## Card

S43105 (goal): $\chi(T^{\otimes n})\ge2^{7n/100}$ for every $n$. On main its only route is
SA_T (S41673) through S41812. The polynomial core (S42120 rank-extent, S42221 stabilizer
Renyi, S43021 fidelity) reaches S41800, but no card connects it to S43105.

## Method

The three polynomial forms each give an explicit exponent on $T^{\otimes n}$:
- rank-extent of degree $C$ gives $c_T\ge\theta/C$ (S42121(2));
- stabilizer Renyi $\Psi_2$ of degree $C$ gives $c_T\ge\log_2(4/3)/C$ (S42220(1));
- fidelity of degree $D$ gives $c_T\ge\theta/D$ (S4550 and a tensor-power step);

here $\theta=\log_2(4-2\sqrt2)$. So $0.07$ needs fidelity or extent degree at most $3.26$, and
Renyi degree at most $5.93$. I will card the integer thresholds FID_3, SRE_5 and EXT_3, their
reductions to S43105, and EXT_3 implies FID_3. I will also check the known calibrations,
which show that each window is nonempty.

Link to the goals: these are the weakest hypotheses of their forms that reach S43105. Each is
also a positive answer to the corresponding question of the polynomial core, which reaches
S41800.

## Log

- 2026-12-02 run 15: claimed (PR 104).
- 2026-12-02 run 15: referee 02 rated S43107, S43109 and S43111 Correct. Wording fixes were applied on its advice: no non-implication is claimed, the floor is written $3.3997$, and the fidelity floor $1.263$ is marked conditional on an unchecked citation.

# 01-thresholds

## Degree thresholds for $c_T\ge0.07$ (S43106 to S43111)

Agent D, 2026-12-02, run 15.

Notation. $F_S(v)=\max_\phi|\langle\phi|v\rangle|^2$ over stabilizer states (the $F$ of S0040),
$\chi$ the stabilizer rank (S0001), $\xi$ the extent (S2301), $\Psi_2$ the stabilizer Renyi
moment (S41400). Constants: $\theta=\log_2(1/\cos^2\frac\pi8)=\log_2(4-2\sqrt2)=0.2284467$,
$\lambda_2=\log_2\frac43=0.4150375$.

### The three conjectures

- **FID_3 (S43106).** There is $A\ge1$ with $F_S(v)\ge A^{-1}\chi(v)^{-3}$ for every unit $v$ on
  any number of qubits.
- **SRE_5 (S43108).** There is $A\ge1$ with $\Psi_2(v)\ge A^{-1}\chi(v)^{-5}$ for every unit $v$.
- **EXT_3 (S43110).** There is $A\ge1$ with $\xi(v)\le Ak^3\|v\|^2$ whenever $v\ne0$ and
  $\chi(v)\le k$.

### Proposition 1 (S43107): FID_3 gives S43105

S4550 at $\ell=n$ gives $F_S(T^{\otimes n})\le\cos^{2n}\frac\pi8=2^{-\theta n}$. FID_3 at
$v=T^{\otimes n}$ gives $\chi(T^{\otimes n})\ge A^{-1/3}2^{\theta n/3}$.

Remove $A$ as in S42123. Suppose $\chi(T^{\otimes n_0})=2^{(\theta/3-\eta)n_0}$ with $\eta>0$.
Submultiplicativity then gives $\chi(T^{\otimes mn_0})\le2^{(\theta/3-\eta)mn_0}$, which
contradicts the bound once $\eta mn_0>\log_2A/3$. So $\chi(T^{\otimes n})\ge2^{\theta n/3}$
for every $n$, and $\theta/3=0.0761489>0.07$. $\square$

### Proposition 2 (S43109): SRE_5 gives S43105

Apply S42220(1) with $q=2$ and $C=5$, where $\lambda_q=-\log_2(\frac12+2^{-q})$. Then
$\lambda_2=\log_2\frac43$, and $\chi(T^{\otimes n})\ge2^{\lambda_2n/5}$ for every $n$, with
$\lambda_2/5=0.0830075>0.07$. $\square$

### Proposition 3 (S43111): EXT_3 gives FID_3

For unit $v=\sum_ic_i\phi_i$, $1=|\sum_ic_i\langle v|\phi_i\rangle|\le(\sum_i|c_i|)\sqrt{F_S(v)}$.
Hence $F_S(v)\ge1/\xi(v)$ (as in S42135), and EXT_3 at $k=\chi(v)$ gives
$F_S(v)\ge A^{-1}\chi(v)^{-3}$. NORM-BASED. $\square$

### Thresholds and windows

- **Fidelity or extent of degree $D$.** This gives $c_T\ge\theta/D$, which reaches $0.07$
  exactly when $D\le\theta/0.07=3.2635$. So 3 is the largest integer degree.
- **Renyi $\Psi_2$ of degree $C$.** This gives $c_T\ge\lambda_2/C$, which needs
  $C\le\lambda_2/0.07=5.929$. So 5 is the largest integer degree.
- **Known floors**, so each window is nonempty:
  - FID: degree at least 1, from the Kerdock multiplexer, $F_S\le\frac1s+2^{-m}$ at rank $s$
    (S41480(1)). Window $[1,3.26]$.
    - Probably the floor is $\log_2(12/5)=1.263$: the rank-2 state of S42214 has $F_S=5/12$,
      and that floor follows if $F_S$ is multiplicative on products of states of at most three
      qubits. Such multiplicativity is recalled from Bravyi et al., arXiv:1808.00128; it is not
      checked here and no card states it.
  - SRE: degree at least $\log_2(686/65)=3.3997$, from the rank-2 calibration family
    (S41480(2), with $\Psi_2$ multiplicative). Window $[3.3997,5.929]$.
  - EXT: degree at least $\log_2(12/5)=1.263$, since $\mathcal S_{\rm opt}(k)\ge\frac5{12}k^{\log_2(12/5)}$
    (S42214). Window $[1.263,3.26]$.
- **Relations.**
  - EXT_3 implies FID_3 (Proposition 3).
  - Through $\Psi_2\ge F_S^4$ (S41400(4)), FID_3 gives only Renyi degree 12. No implication
    between FID_3 and SRE_5 is known in either direction.
  - A fidelity bound of degree $5/4$ would imply SRE_5. If the conditional floor 1.263 above
    holds, no such bound exists.
  - Conversely, SRE_5 gives a fidelity degree only through the inexplicit inverse theorem
    (S43020).
  - Each conjecture is a positive answer to its question in the polynomial core: S43021, S42221
    and S42120 respectively. That core reaches S41800 through refereed reductions.
- **SRE at other $q$.**
  - S42220(1) with $\Psi_q$ of degree $C_q$ gives $\lambda_q/C_q$, with $\lambda_3=0.678$,
    $\lambda_4=0.830$, and $\lambda_q\to1$.
  - So $0.07$ needs $C_3\le9.686$, $C_4\le11.858$.
  - These forms are not comparable to SRE_5 through $\Psi_2^{q-1}\le\Psi_q\le\Psi_2$ (S41400(4));
    no other comparison is known. They are not carded.
- **Pending elsewhere**, plain text only: FID_16 (S43060, PR 101) and CAP_16 (S42941, PR 89)
  are the degree-16 forms for $0.014$. The capture form CAP_$D$ would reach $0.07$ at
  $D\le3.26$ by the same argument.
