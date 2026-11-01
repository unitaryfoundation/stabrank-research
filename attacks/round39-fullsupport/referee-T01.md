# Referee T01: round 39, line L01

Referee: independent agent T01, date 2026-10-31. Proof note: `attacks/round39-fullsupport/L01-note.md`, Sections 0 to 5. I did not write these proofs. Facts 5 and 6 of the brief were not relied on.

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4450 | Correct | yes | Lemma 0.1, Lemma 0.2 and the coset identity from S4270 rechecked; Parseval, Cauchy-Schwarz and the $\frac12(\|f_i\|^2+\|f_{i'}\|^2)$ step all hold; density and the isotropic case follow. Checked on $s=1,2$, the tower, zero target. |
| S4451 | Wrong (last sentence of clause 3 only) | no | $\pi=(-1)^{uv+w}$ has form rank $2$ and $\eta=0$, so $s=2$ gives $\mathcal B=2\ne4=3s-2$. Clauses 1, 2 and the $\eta_f$ formula of clause 3 are proved. |
| S4452 | Correct | yes | Lifts are independent bits on each coset, mean-zero parts are orthogonal, leverage adds, S3421(2) bounds each part. Second display follows from S4391. Card's partition, which drops all terms proportional to $\phi_*$, works verbatim. |
| S4453 | Correct | yes | Induction with $s_{\alpha_0}\le s/w$ uses $\kappa\ge0$ and independence correctly. For the phases, $\kappa=2$ needs level sets of mass at most $\frac34$, rechecked; zero coefficients reduce to $s'\le s$. Tight on the tower. |
| S4454 | Correct | yes | $P\phi_j$ is a scalar times a character times $\phi_j$, supports give the factor $\frac12$, clause 2's $\zeta$ argument and clause 3's two-point support hold; constants from S3421(2) and S4391 at $t=2\tau$ recomputed. |

## Notes

**S4450.** Rederived $\alpha(w+w')=\alpha(w)+\alpha(w')-a(x_0)+2w^TBw'$ for $\alpha(w)=a(x_0+w)$ from the S4270 identity, so the restricted phase meets Lemma 0.1. Lemma 0.1: $\psi|_R$ is a $\pm1$ character, so there are exactly $2^r$ admissible characters, and $|\mathbb E\psi|^2=|W|^{-1}\sum_{v\in R}\psi(v)$. Lemma 0.2: the exponent identity mod $4$ holds. Symmetry of $\varepsilon_{ii'}$ gives the factor $1-\sum_{i'\ne i}\varepsilon_{ii'}$ per $i$. Density: the bound is uniform across cosets because $\Sigma_i$ depends only on forms. $m=1$ has empty sum, $\varepsilon=0$. Example $\{1,(-1)^{x_1x_2}\}$, $m=2$: $\varepsilon=\frac12$, bound $4$, true value $4$.

**S4451.** Counterexample, attacked: tree with one edge, $s=2$, block $(u,v,w)\in\mathbb F_2^3$, $\pi=(-1)^{uv+w}$. It is real, quadratic and nonconstant. Its form in the sense of S4270 is the polar form of $uv+w$, namely $\begin{pmatrix}0&1\\1&0\end{pmatrix}\oplus(0)$, of rank $2$. Summing over $w$ gives $\mathbb E\pi=0$, so $\eta=0$. For $f=a+b\pi$: $\mathbb E|f|^2=|a|^2+|b|^2$ and $\|f\|_\infty^2=\max|a\pm b|^2\le2(|a|^2+|b|^2)$, with equality at $a=b$. So $\mathcal B=2$, while $3s-2=4$. The general formula gives $1+(2-1)=2$, which is right. All edges of this type give $\mathcal B=s$. Real rank-$2$ phases have $\eta\in\{0,\frac12\}$, depending on whether $q$ is constant on the radical.

The rank convention is that of note Section 3 ($\dim U(\theta)\le\rho+1$, the bound attained here). The note's Theorem 2.3 has the parenthesis "($\eta_f=\frac12$)", which the card dropped.

Clauses that stand: 1, 2, and in 3 the formula $\mathcal B=1+\sum_f(\frac2{1-\eta_f}-1)$. Repair for a successor: replace "If all $\pi_f$ have rank $2$" by "If all $\eta_f=\frac12$". Then $\mathcal B=1+3(s-1)=3s-2$. Proof rechecked: masses $(1\pm\eta)/2$, $\mathcal B(\{1,\pi\})=2/(1-\eta)$, leaf induction by Theorem 2.2. $s=1,2,3$ checks recomputed: $1$, $4$, $7$. Card title repeats the flaw.

**S4452.** Directness in the quotient means the lifts restrict to independent functionals on $W=N^\perp$, so their values are independent uniform bits. Functionals in $N$ are constant on the coset, so $\theta_j$, $j\in S_i$, depends on the lifts for $i$ only. Terms with $\phi_j\in\mathbb C\phi_*$ are constants on the coset. Restrictions to a coset are phases on $\mathbb F_2^{n-e}$ up to a scalar (form from Lemma 0.2 times a character). S3421(2) covers repeated phases and zero coefficients, since its proof goes through $\chi_C\le s$. Case $e=n$ is trivial; $p=0$ gives $g=c\phi_*$, bound $2^e$. Second display: $\sqrt{tL_t}$ is increasing, so S4391 applies directly and no padding is needed; $1+p(2^X-1)\le(p+1)2^X$. It presumes $g\ne0$, as the ratio does. $\mathcal B_{\mathrm{DP}}(2)=\min(5,16)=5$ recomputed.

**S4453.** Hypothesis at $w=1$ forces elements nowhere zero, which holds for $\{1,\varpi_i\}$. Vacuous for $w\ge3$. Level sets: if $m\not\equiv0$ mod $2$, then $\varpi^2$ is a nonconstant character, mass at most $\frac12$. Otherwise $\varpi=$ scalar times $(-1)^q$, $q$ nonconstant of degree at most $2$, and $q,q+1$ are nonzero of degree at most $2$, so each has density at least $\frac14$. $\delta_0=2^{-m}\sum_S\phi_S$: $s=2^m$, density $4^{-m}$, tight.

**S4454.** $\phi_*(x)\overline{\phi_*(x+y)}=i^{a(0)-a(y)}(-1)^{x^TBy}$. Clause 2 is tight on $n=2$, $\delta_0=\frac12(1+\varpi)$, $\tau=1$, density $\frac14$. Clause 3: $h(0)=1$, $h(y)=-\phi_*(y)\overline{\phi_*(0)}\ne0$, and $y\ne0$ gives two points; $\tau\ge1$. Then $n-1\le4\sqrt{2\tau\log_2(4\tau)}$ squares to the sealed $(n-1)^2/32$. Tower with $m=2$, $y$ in block $1$, base $1$: $\tau=2$, $\mathcal B_{\mathrm{DP}}(4)=84\ge8$. The proof that the tower has $\tau\ge s/2$ also checks. `dens` and $\delta_0$ are undefined in the sealed text; read as $\Pr[f\ne0]$ and the indicator of $0$.

## Flags

- Outside the batch: S4457's sealed text says "rank-$2$ real quadratic phases" and concludes $\mathcal B=3s-2$. Taking every $\pi=(-1)^{uv+w}$ gives $\mathcal B=s$, by the $\eta_f$ formula. The note's Section 8 says "of the form $(-1)^{uv}$", which is safe. S4457 is also the only card using S4451, and it needs the $\eta_f=\frac12$ form.
- S4451's Description says clause 3 makes Fact 5 of the brief exact. Fact 5 is known to be wrong, so that sentence should go. The proof does not rest on it.
- No new card of this round is cited in the `uses` of S4450 to S4454. S4452 uses Lemma 2.1 of the same note, proved there, and not any clause of S4451.
- Cited cards S4270, S3421 and S4391 are `refereed`, and the clauses used are as quoted. S0001 is listed in all five but not invoked.
