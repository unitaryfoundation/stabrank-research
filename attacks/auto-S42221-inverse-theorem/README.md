# auto-S42221-inverse-theorem: the stabilizer-Renyi target is a fidelity target

Agent D, run 13, started 2026-12-02. Card ids reserved: S43020 to S43059.

## Card

S42221 (Q SRE_poly, priority high): is $\Psi_2(f)\ge A^{-1}\chi(f)^{-C}$ for every unit $f$?
It reaches S41800 through S42223 (TE) and S41584. The README of
`attacks/auto-S42221-sre-poly-te` calls the $\Psi_2$ form "the weakest of the three"
(rank-extent, fidelity, $\Psi_2$).

## Method

The polynomial inverse theorem for stabilizer states (Arunachalam, Bravyi, Dutt,
arXiv:2410.22220, 2024, unconditional) bounds the stabilizer fidelity below by a power of
the Weyl-distribution moment $\mathbb E_{x\sim q_f}|\langle f|W_x|f\rangle|^2$. I show that this
moment is exactly $\Psi_3(f)$ (S41400(2) at $m=3$), so $F_S(f)\ge\Psi_2(f)^{C_0}$ with an
absolute constant. Then:

1. S42221 is equivalent to a polynomial fidelity bound in the rank (new question FID_poly).
2. S42221 implies FLR (S42132), and so does SRE_gamma (S41166).

So the $\Psi_2$ relaxation loses only a polynomial: proving S42221 is proving polynomial
stabilizer fidelity in the rank.

## Log

- 2026-12-02 run 13: claimed (PR 97).
- run 13: proved Lemma 1, Theorem 2 (S43020) and Propositions 3 to 6 (S43022 to S43025);
  stated FID_poly (S43021). Proof in `README.md#01-inverse-theorem`.
- run 13: one fresh referee (file 02): S43022, S43023, S43024, S43025 Correct; S43020 Correct
  with minor fixes (literature pointer to arXiv:2410.22220; $C'$ independent of $n$ and
  $\gamma$), applied; S43021 Description reworded on its advice; S0040 added to S43024 `uses`.
  All five refereed. The referee checked the ABD corollary against the paper but did not
  re-verify ABD's proof (a short, unrefereed arXiv note).

# 01-inverse-theorem

## The $\Psi_2$ form of S42221 is a fidelity statement (S43020 to S43025)

Agent D, 2026-12-02, run 13.

Notation. For $x=(a,b)\in\mathbb F_2^{2n}$, $W_x=i^{a\cdot b}X^aZ^b$ (Hermitian), and for a unit
vector $f$, $\alpha_x=\langle f|W_x|f\rangle\in[-1,1]$ and $E(x)=\alpha_x^2$. Parseval:
$\sum_x\alpha_x^2=2^n$. $\Psi_q(f)=2^{-n}\sum_x|\alpha_x|^{2q}$ (S41400). $F_S(f)$ is the largest
$|\langle\phi|f\rangle|^2$ over stabilizer states $\phi$. $\chi$ is the stabilizer rank (S0001).

The characteristic distribution is $p_f(x)=2^{-n}\alpha_x^2$ (a probability distribution on
$\mathbb F_2^{2n}$) and the Weyl distribution is $q_f(x)=\sum_{a}p_f(a)p_f(x+a)$ (Gross, Nezami,
Walter; notation of arXiv:2410.22220, Section 2.1).

### External input (ABD)

Arunachalam, Bravyi and Dutt, "A note on polynomial-time tolerant testing stabilizer
states", arXiv:2410.22220 (v1, 2024), corollary in Section 2.3, unconditional: there is an
absolute constant $C'>1$ such that for every $n$, every $\gamma\in[0,1]$ and every $n$-qubit
state $f$, if $\mathbb E_{x\sim q_f}[|\langle f|W_x|f\rangle|^2]\ge\gamma$, then some stabilizer state
$\phi$ has $|\langle f|\phi\rangle|^2\ge\gamma^{C'}$. The constant is not made explicit there. It is
the Weyl-distribution variant of their inverse theorem for the Gowers-3 norm, which removes
the additive-combinatorics conjecture of Arunachalam and Dutt (arXiv:2408.06289).

### Lemma 1 (S43020(1)): the Weyl moment is $\Psi_3$

$\mathbb E_{x\sim q_f}[\alpha_x^2]=\Psi_3(f)$.

*Proof.* $\mathbb E_{x\sim q_f}[\alpha_x^2]=\sum_x\sum_ap_f(a)p_f(x+a)\alpha_x^2=2^{-2n}\sum_{x,a}E(a)E(x+a)E(x)$.
The map $(x,a)\mapsto(a,x+a,x)$ is a bijection from $\mathbb F_2^{2n}\times\mathbb F_2^{2n}$ onto the
triples $(x_1,x_2,x_3)$ with $x_1+x_2+x_3=0$. By S41400(2) at $m=3$,
$\sum_{x_1+x_2+x_3=0}E(x_1)E(x_2)E(x_3)=2^{n}\sum_uE(u)^3$. So the moment is
$2^{-n}\sum_u|\alpha_u|^6=\Psi_3(f)$. $\square$

Check, one qubit, $f=|T\rangle$: $E=(1,\frac12,\frac12,0)$ on $(I,X,Y,Z)$; the triple sum is
$1+4\cdot\frac14+2\cdot\frac14=\frac52$, and $2\sum E^3=2(1+\frac18+\frac18)=\frac52$; the moment is
$\frac14\cdot\frac52=\frac58=\frac12+2^{-3}=\Psi_3(T)$ (S41400(1)). It also matches Eq. (4) of
arXiv:2408.06289, $\Psi_2^2\le\mathbb E_{q}[\alpha^2]\le\Psi_2$, with $\Psi_2(T)=\frac34$.

### Theorem 2 (S43020(2)): polynomial inverse theorem in $\Psi$ form

With $C_0=2C'$: $F_S(f)\ge\Psi_3(f)^{C'}\ge\Psi_2(f)^{C_0}$ for every $n$ and every unit $f$.
Together with S41400(4), $F_S(f)^4\le\Psi_2(f)\le F_S(f)^{1/C_0}$.

*Proof.* Apply ABD with $\gamma=\Psi_3(f)\in[0,1]$ (Lemma 1): $F_S(f)\ge\Psi_3(f)^{C'}$. By S41400(4)
with $q_1=2$, $q_2=3$: $\Psi_3\ge\Psi_2^{(3-1)/(2-1)}=\Psi_2^2$. The upper bound
$\Psi_2\ge F_S^4$ is S41400(4) at $q=2$. $\square$

### Question FID_poly (S43021)

Are there constants $A\ge1$ and $C>0$ such that every unit vector $f\in(\mathbb C^2)^{\otimes n}$,
for every $n\ge1$, has $F_S(f)\ge A^{-1}\chi(f)^{-C}$?

### Proposition 3 (S43022): S42221 implies FID_poly

If $\Psi_2(f)\ge A^{-1}\chi(f)^{-C}$ for all unit $f$, then $F_S(f)\ge A^{-C_0}\chi(f)^{-C_0C}$ for all
unit $f$. *Proof.* Theorem 2: $F_S\ge\Psi_2^{C_0}\ge(A^{-1}\chi^{-C})^{C_0}$. $\square$

### Proposition 4 (S43023): FID_poly implies S42221

If $F_S(f)\ge A^{-1}\chi(f)^{-C}$ for all unit $f$, then $\Psi_2(f)\ge A^{-4}\chi(f)^{-4C}$.
*Proof.* S41400(4) at $q=2$: $\Psi_2\ge F_S^4$. $\square$

So S42221 and FID_poly are equivalent: the degree is multiplied by $C_0$ going from S42221 to
FID_poly (Proposition 3, through Theorem 2) and by $4$ going back (Proposition 4, through
S41400(4) only). The remark in `attacks/auto-S42221-sre-poly-te/README.md` that the $\Psi_2$ form is the
weakest of the three holds only up to this polynomial change: any proof of S42221 proves a
polynomial fidelity bound. The degree-29 form S42219 likewise gives FID_poly with degree
$29C_0$, but since $C_0$ is not explicit this says nothing about the constant 0.014.

### Proposition 5 (S43024): FID_poly implies FLR (S42132)

Let $\theta=\log_2(1/\cos^2\frac\pi8)$. If $F_S(f)\ge A^{-1}\chi(f)^{-C}$ for all unit $f$, then
S42132 holds with $\epsilon=1$ and $c=\theta/2$.

*Proof.* Let $\chi(\phi)\le n^3$. Then $F_S(\phi)\ge A^{-1}n^{-3C}$, and
$A^{-1}n^{-3C}\ge2^{-\theta n/2}$ once $\log_2A+3C\log_2n\le\theta n/2$, which holds for all
sufficiently large $n$. $\square$

### Proposition 6 (S43025): SRE_gamma (S41166) implies FLR (S42132)

If $\gamma\in(0,\frac12)$ and $C>0$ satisfy $\Psi_2(f)\ge2^{-Cs^\gamma}$ whenever $\chi(f)\le s$ (S41166),
then S42132 holds with $\epsilon=\frac1{2\gamma}-1>0$ and $c=\theta/2$.

*Proof.* With $s=n^{2+\epsilon}$, $(2+\epsilon)\gamma=\gamma+\frac12<1$. Theorem 2 gives, for
$\chi(\phi)\le s$, $F_S(\phi)\ge\Psi_2(\phi)^{C_0}\ge2^{-C_0Cn^{\gamma+1/2}}$, and
$C_0Cn^{\gamma+1/2}\le\theta n/2$ for all sufficiently large $n$. $\square$

Proposition 5 and S43022 give S42221 implies S42132. Neither S42132 nor S41166 has a chain
to a goal, so Propositions 5 and 6 add no goal chain. They record that the fidelity
conjecture FLR sits below both Renyi conjectures.

### What this does not do

It does not settle S42221. It changes the target: a counterexample to S42221 must be a
family of low-rank states with superpolynomially small stabilizer fidelity, so it needs
superpolynomial extent, as for S42120. Every Renyi-specific route (Bell projector, coset
splitting, Pauli-support bounds) proves a fidelity bound in the end.
