# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee

## 02 — referee of S43020, S43022–S43025 (and S43021 description)

Fresh-context referee. Proof file: README.md, section "# 01-inverse-theorem".

### S43020 (theorem)

**Verdict: Correct with minor fixes.**

*(1), Lemma 1: I recomputed it.* $\alpha_x=\langle f|W_x|f\rangle$ is real because $W_x$ is Hermitian.
Parseval gives $\sum_x\alpha_x^2=2^n\mathrm{Tr}\rho^2=2^n$, so $p_f$ is a distribution and so is
$q_f=p_f*p_f$. Then
$\mathbb E_{q_f}[\alpha_x^2]=2^{-2n}\sum_{x,a}E(a)E(x+a)E(x)$. The map $(x,a)\mapsto(a,x+a,x)$ is a
bijection onto $\{x_1+x_2+x_3=0\}$, with inverse $a=x_1$, $x=x_3$, and then $x_2=x_1+x_3$.

I checked S41400(2) at $m=3$ myself rather than quoting it. Use
$\sum_xW_x\otimes W_x^\dagger=2^n\,\mathrm{SWAP}$ and $W_yW_xW_y^\dagger=(-1)^{[x,y]}W_x$. These give
$\widehat E(y):=\sum_x(-1)^{[x,y]}E(x)=2^n\mathrm{Tr}(W_y^\dagger\rho W_y\rho)=2^nE(y)$ for a pure
$\rho$, so $E$ is self-dual. By Fourier inversion on $\mathbb F_2^{2n}$ (group of order $4^n$,
with the non-degenerate symplectic character),
$\sum_{x_1+x_2+x_3=0}E E E=4^{-n}\sum_y\widehat E(y)^3=2^n\sum_yE(y)^3$. The moment is therefore
$2^{-2n}\cdot2^n\sum E^3=2^{-n}\sum|\alpha|^6=\Psi_3$. The normalisations are right.

I also redid the one-qubit check at $|T\rangle$. $E=(1,\frac12,\frac12,0)$ on $(I,X,Y,Z)$. The triple
sum splits by $x_1$ as $\frac32$ ($x_1=I$), $\frac12$ ($X$), $\frac12$ ($Y$) and $0$ ($Z$), so it is
$\frac52$, which equals $2\sum E^3$. The moment is $\frac58=\Psi_3(T)$. It also lies between
$\Psi_2^2=\frac9{16}$ and $\Psi_2=\frac34$, as it should.

*(2).* ABD with $\gamma=\Psi_3\in[0,1]$ gives $F_S\ge\Psi_3^{C'}$. S41400(4) with $q_1=2$, $q_2=3$
gives $\Psi_3\ge\Psi_2^{(3-1)/(2-1)}=\Psi_2^2$, which is in the right direction. I re-derived it
by Jensen: $\Psi_3=\mathbb E_{p_f}[E^2]\ge(\mathbb E_{p_f}E)^2=\Psi_2^2$. Since $\Psi_2\le1$ and
$C'>0$, $\Psi_3^{C'}\ge\Psi_2^{2C'}$. Then $C_0=2C'>2$ because $C'>1$, and $C_0/2=C'$ as the
statement says. The "consequently" bound $F_S^4\le\Psi_2$ is S41400(4) at $q=2$. Sanity check at
$T^{\otimes n}$: $F_S=\cos^{2n}(\pi/8)\approx0.854^n$ and $\Psi_2=0.75^n$. This is consistent, and
it forces $C_0\ge0.55$, which is harmless.

*External input.* I fetched arXiv:2410.22220v1, HTML version. Section 2.1 defines
$p_\psi(x)=2^{-n}\alpha_x^2$ with $\alpha_x=\mathrm{Tr}(W_x\psi)$, and the Weyl distribution
$q_\psi(x)=\sum_ap_\psi(a)p_\psi(x+a)$. The corollary closing Section 2.3 reads, in substance:
let $\gamma\in[0,1]$; there is a constant $C'>1$ such that if an $n$-qubit state has
$\mathbb E_{x\sim q_\psi}|\langle\psi|W_x|\psi\rangle|^2\ge\gamma$, then some stabilizer state has
squared overlap $\ge\gamma^{C'}$. No conjecture is assumed. The paper says it removes the
additive-combinatorics conjecture of AD24. This matches the proof file. Points worth recording:
- The corollary is stated for pure states, and the paper's identities use $\mathrm{Tr}\Psi^2=1$.
  This fits the card, which is about unit vectors.
- Read literally ("Let $\gamma$ … there exists $C'$"), $C'$ could depend on $\gamma$. The intended
  and proved reading has $C'$ absolute: the introduction's main theorem has the same form, and
  the proof produces $\mathrm{poly}(\gamma)$ with no $\gamma$- or $n$-dependence in the exponent.
  The card's reading, absolute $C'$ independent of $n$, is the intended one.
- The corollary is derived from the Gowers-3 theorem in one sentence ("true … for a slightly
  different polynomial factor"). The main proof also leaves a normalisation and pigeonhole step
  implicit. I did not re-verify ABD's proof; it is a short, unrefereed arXiv note. This is a
  literature dependence, not a gap in the ledger argument.

*Fixes (minor).*
(a) Add the literature source to `proofs`, following the S2305 convention, for example
`"literature: Arunachalam, Bravyi and Dutt, arXiv:2410.22220 (2024), Section 2.3 corollary"`. The
card's status then shows that it rests on an external, unreferenced inverse theorem.
(b) Optionally, say in the Description that $C'$ is independent of both $n$ and $\gamma$, and
that this is the reading taken from ABD's main theorem.

*Lists.* `uses: [S0040, S41400]` is right: S0040 defines $F$ and S41400 is refereed. Neither is
an open conjecture. The card has no assumes or concludes, which is right.

### S43022

**Verdict: Correct.** From the hypothesis $\Psi_2\ge A^{-1}\chi^{-C}$ and S43020(2),
$F_S\ge\Psi_2^{C_0}\ge(A^{-1}\chi^{-C})^{C_0}=A^{-C_0}\chi^{-C_0C}$. The power is monotone because
$C_0>0$ and both sides lie in $(0,1]$. The new constants $A^{C_0}\ge1$ and $C_0C>0$ are of the
form S43021 asks for. The quantifiers ("every $n\ge1$, every unit $f$") match S42221 and S43021.
`uses: [S43020]`, `assumes: [S42221]`, `concludes: [S43021]` are right. Nothing open is in `uses`
(S43020 is proved, not a conjecture).

### S43023

**Verdict: Correct.** S41400(4) at $q=2$ gives $\Psi_2\ge F_S^4\ge A^{-4}\chi^{-4C}$, and the
constants $A^4\ge1$ and $4C>0$ are admissible. S41400 is refereed. `uses: [S41400]`,
`assumes: [S43021]` and `concludes: [S42221]` are right. The Description says the same step is
used inside S42224. I did not open S42224, but the step is the same one-line inequality.

### S43024

**Verdict: Correct** (one optional fix).

The hypotheses of S42132 match exactly. S42132 asks for constants $\epsilon>0$ and $c<\theta$
such that, for all sufficiently large $n$, every unit $\phi$ on $n$ qubits with
$\chi(\phi)\le n^{2+\epsilon}$ has $F(\phi)\ge2^{-cn}$. The card takes $\epsilon=1$, so
$\chi\le n^3$. Then $\chi\ge1$ (because $\phi\ne0$) and $C>0$ give
$F_S(\phi)\ge A^{-1}\chi^{-C}\ge A^{-1}n^{-3C}$. Also
$\theta=\log_2(1/\cos^2\frac\pi8)\approx0.228>0$, so $c=\theta/2<\theta$. The threshold
$\log_2A+3C\log_2n\le\theta n/2$ holds for all $n\ge n_0(A,C)$, and S42132 allows the threshold to
depend on its constants. $F$ in S42132 is $\mathrm{cap}_1$ of S0040, which is $F_S$.

Lists: `assumes: [S43021]` and `concludes: [S42132]` are right. `uses: [S0001]` is acceptable.
Optional fix: add S0040, since the conclusion is about $F$ as S0040 defines it, as S42132's own
`uses` do.

### S43025

**Verdict: Correct** (one optional remark).

The hypothesis matches S41166 exactly: there are $\gamma\in(0,\frac12)$ and $C>0$ such that for
every $n\ge1$, every $s\ge1$ and every unit $f$ with $\chi(f)\le s$, $\Psi_2(f)\ge2^{-Cs^\gamma}$.
The proof takes $\epsilon=\frac1{2\gamma}-1$, which is positive because $\gamma<\frac12$. Set
$s=n^{2+\epsilon}\ge1$. Then $(2+\epsilon)\gamma=(1+\frac1{2\gamma})\gamma=\gamma+\frac12<1$, which I
checked. S43020(2) gives
$F_S\ge\Psi_2^{C_0}\ge2^{-C_0Cn^{\gamma+1/2}}$, and $C_0Cn^{\gamma+1/2}\le\theta n/2$ for large
$n$ because the exponent is below 1. So $c=\theta/2<\theta$ works, uniformly over all $\phi$ with
$\chi\le n^{2+\epsilon}$, as S42132 requires.

Remark: if $s$ in S41166 is meant to be an integer, use $s=\lfloor n^{2+\epsilon}\rfloor$.
Because $\chi$ is an integer, $\chi\le n^{2+\epsilon}$ if and only if $\chi\le s$, and the bound
only improves. No change is needed.

Lists: `uses: [S43020]` (proved; nothing open), `assumes: [S41166]` and `concludes: [S42132]` are
right.

### S43021 (question, description check)

**Verdict: the Description is accurate, with two wording fixes.** The card stays stated.
- "Equivalent to S42221 … through the polynomial inverse theorem S43020": this is true, but only
  the direction S42221 $\Rightarrow$ FID_poly (S43022) uses S43020. The converse (S43023) needs
  only S41400(4). Suggested wording: "S43022, via S43020, and S43023, via S41400(4)".
- "The degree changes by a factor between $4$ and $C_0$": this is loose. $C_0$ is only known to be
  $>2$, so "between" may have the endpoints in the wrong order. Suggested wording: "the degree is
  multiplied by $C_0$ going from S42221 to FID_poly, and by $4$ going back".
- "Implied by S42120, since $F_S\ge1/\xi$": correct. If $f=\sum c_i\phi_i$, then
  $1=\sum c_i\langle f|\phi_i\rangle\le\|c\|_1\sqrt{F_S}$, so $F_S\ge1/\xi$. With
  $\xi\le A\chi^C$ for unit $f$ (S42120), this gives FID_poly. The contrapositive, that a negative
  answer needs superpolynomial extent, is also right.
- "Best unconditional bound $2^{-12\sqrt{k\log_2(2k)}}$ (S2305(2), Sinha and Lovitz)": this
  matches S2305(2), a refereed card.
- "Implies FLR S42132 (S43024)": correct.
- `uses: [S0001, S0040]`: right for the objects in the Statement.

### Summary

| Card | Verdict |
|---|---|
| S43020 | Correct with minor fixes: add ABD arXiv:2410.22220 as a `literature:` entry in `proofs`; optionally state that $C'$ is independent of $n$ and $\gamma$ |
| S43022 | Correct |
| S43023 | Correct |
| S43024 | Correct (optional: add S0040 to `uses`) |
| S43025 | Correct |
| S43021 (Description) | Accurate; reword "through S43020" (only S43022 needs it) and "factor between 4 and $C_0$" |
