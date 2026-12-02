# Referee report on S41480

Referee: independent agent (auto run, 2026-12-02). Read only the card, its `uses`,
its proof sources (26-attacking-SRE-bell-projector.md, 28-referee-26.md), and S41166 for context.

## 1. Statement as written (clauses)

- (1) Kerdock multiplexer $|f_{k,m}\rangle$: $\chi\le s=2^k$; $1/s\le F_S\le 1/s+2^{-m}$;
  $s/(1+(s-1)2^{-m})\le\xi\le s$; $s^{1-2q}\le\Psi_q\le s^{1-2q}+2^{-m}+s2^{-(q-1)m}$ ($q>1$);
  in particular $\Psi_2^{\min}(s)\le s^{-3}$, $\Psi_q^{\min}(s)\le s^{1-2q}$.
- (2) $|f_r^-\rangle$: $\chi\le2$ ($=2$ for $r\ge3$), $\xi\le 2/(1-2^{-r/2})$, exact $\Psi_2$ formula;
  (a) $r=6$: $65/686$ and $\Psi_2^{\min}(2^k)\le(65/686)^k$; (b) $r=8$: $227/2250$, $\xi\le32/15$,
  product $<0.9796$, tensor powers give exponent $\log(2250/227)/\log(32/15)\approx3.0273$.
- (3) $\Psi_q\ge F_S^{2q}\ge\xi^{-2q}\ge\|c\|_1^{-4q}$ (and $\ge(\lambda_{\min}/s)^{2q}$ if $G\succ0$);
  for fixed $\gamma\in(0,1/2)$: (i) $\Leftrightarrow$ (ii) $\Leftrightarrow$ (iii).

## 2. Definitions used

- $\Psi_q(f)=2^{-n}\sum_{a,b}|\langle f|X^aZ^b|f\rangle|^{2q}$ (S41400); $\Psi_1\equiv1$ by Parseval.
- $F_S$ = max stabilizer fidelity (S2305); $\xi=\min\|c\|_1^2$ over all stabilizer
  decompositions (S2301, $\xi=\Lambda_S^2$). Elementary fact used: $\xi\ge1/F_S$, since
  $1=\sum_j c_j\langle f|\phi_j\rangle\le\|c\|_1\sqrt{F_S}$.
- $\Psi_q^{\min}(s,m)$, $\Psi_q^{\min}(s)$, $m(s)=\lfloor2(s-1)\log_2(2s)\rfloor$ as in S41280(2), S41400(5).
- Z4-quadratic phase $\sigma(x)=i^{q(x)}2^{-m/2}$, $q(x)=\sum_j d_jx_j+2\sum_{j<l}B_{jl}x_jx_l$:
  $q(x\oplus a)-q(x)\equiv q(a)+2x^{T}Ba \pmod 4$ with $B_{jj}=d_j\bmod2$ (checked on one
  variable: $d(x+a-2xa)-dx=da-2dxa$), so the unsigned stabilizer group is $\{(a,Ba)\}$.

## 3. Clause-by-clause check

### Clause (1): Kerdock multiplexer

Write $f=\sum_\beta\sqrt{p_\beta}|\beta\rangle|\sigma_\beta\rangle$, $p_\beta=1/s$.

- Pairwise structure. $\overline{H_\alpha}=\{(a,B_\alpha a)\}$; for $\alpha\ne\beta$,
  $(a,B_\alpha a)=(a,B_\beta a)$ with $a\ne0$ would need $(B_\alpha+B_\beta)a=0$, impossible by the
  rank hypothesis, so the sets $\overline{H_\alpha}\setminus\{0\}$ are pairwise disjoint. For any
  Pauli $P'$, $\langle\sigma_\alpha|P'|\sigma_\beta\rangle$ is $2^{-m}$ times a Z4 Gauss sum whose
  form has F2 matrix $B_\alpha+B_\beta$ (Pauli action only changes the linear part). Since
  $|\sum_x i^{Q(x)}|^2=2^m\sum_{a\in\ker B}i^{Q(a)}$, full rank gives modulus $2^{-m/2}$ (S3505).
  Only the pairwise rank hypothesis is used, never field linearity of the labelling
  $\mathbb F_2^k\to\mathbb F_{2^m}$, so the statement's mixed indexing does no harm.
- Region (i) ($X$-part 0 on register 1, $P'=I$): $\langle Z^{b}\otimes I\rangle=\sum_\alpha(-1)^{b\cdot\alpha}/s=\mathbf 1[b=0]$.
  So the contribution is exactly $2^{-(k+m)}=1/(s2^m)$.
- Region (ii) ($X$-part 0, $P'\ne I$): nonzero only for $P'\in\overline{H_\alpha}\setminus\{0\}$,
  for a unique $\alpha$, with modulus $1/s$. The contribution is exactly $(1-2^{-m})s^{1-2q}$.
- Region (iii) ($a_1\ne0$): $\langle f|X^{a_1}Z^{b_1}\otimes P'|f\rangle=\pm\sum_\beta(-1)^{b_1\cdot\beta}
  \sqrt{p_\beta p_{\beta\oplus a_1}}\langle\sigma_{\beta\oplus a_1}|P'|\sigma_\beta\rangle$, modulus
  $\le2^{-m/2}$. There are $(2^k-1)2^k4^m$ such Paulis, so the contribution is
  $\le(s-1)2^{-(q-1)m}$.
- Hence, exactly, $\Psi_q=s^{-1}2^{-m}+(1-2^{-m})s^{1-2q}+R_{iii}$ with
  $0\le R_{iii}\le(s-1)2^{-(q-1)m}$. Lower bound: $s^{-1}2^{-m}\ge2^{-m}s^{1-2q}$ iff
  $s^{2q-2}\ge1$, true for $q\ge1$, so $\Psi_q\ge s^{1-2q}$ (this also follows from S41400(3)).
  Upper bound: $\le s^{1-2q}+2^{-m}+s2^{-(q-1)m}$. Correct.
- $\chi\le s$ and $\xi\le(\sum_\alpha s^{-1/2})^2=s$: each $|\alpha\rangle|\sigma_\alpha\rangle$ is a
  stabilizer state. $F_S\ge|\langle\alpha,\sigma_\alpha|f\rangle|^2=1/s$. Correct.
- $F_S$ upper bound. Let $\tau$ be a stabilizer state and $A=\pi_{X,1}(\overline{G_\tau})\le\mathbb F_2^k$.
  The source asserts, without proof (line 214 contains a mid-paragraph self-correction), that
  $q_\alpha=\|(|\alpha\rangle\langle\alpha|\otimes I)\tau\|^2$ is uniform on a coset of $A$ and
  that the fibres are Pauli-related. I re-proved it:
  $q_\alpha=2^{-k}\sum_b(-1)^{b\cdot\alpha}\langle Z^b\otimes I\rangle_\tau$. This is nonzero only
  for $\pm Z^b\otimes I\in G_\tau$, which by maximality of $G_\tau$ holds iff $Z^b\otimes I$ commutes
  with $G_\tau$, iff $b\in A^\perp$. So $q_\alpha$ is uniform $2^{-\dim A}$ on a coset of
  $(A^\perp)^\perp=A$. For $a_1\in A$, an element $X^{a_1}Z^{b_1}\otimes Q\in G_\tau$ maps fibre
  $\alpha$ to fibre $\alpha\oplus a_1$ via $Q$, so all fibres $\tau_\alpha$ share one unsigned
  group $\overline{H'}$ of dimension $m$.
  Then $|\langle\tau_\alpha|\sigma_\alpha\rangle|^2\le2^{\dim(\overline{H'}\cap\overline{H_\alpha})-m}$ (standard). The sets
  $(\overline{H'}\cap\overline{H_\alpha})\setminus\{0\}$ are disjoint in $\overline{H'}\setminus\{0\}$, so
  $\sum_{\alpha\in S_\tau}|\langle\tau_\alpha|\sigma_\alpha\rangle|^2\le2^{-m}(|S_\tau|+2^m-1)\le1+(s-1)2^{-m}$.
  Cauchy-Schwarz gives $|\langle\tau|f\rangle|^2\le s^{-1}(1+(s-1)2^{-m})<1/s+2^{-m}$. Correct.
- $\xi\ge1/F_S\ge s/(1+(s-1)2^{-m})$ (using the sharper intermediate bound). Correct.
- "In particular": $\Psi_2(f_{k,m})\le s^{-3}+(s+1)2^{-m}\to s^{-3}$ as $m\to\infty$ with $k$
  fixed, so the infimum is $\le s^{-3}$. Correct. The parenthetical
  $\Psi_q^{\min}(s)\le s^{1-2q}$ must be read with the clause's standing hypothesis $q>1$: at $q=1$,
  $\Psi_1\equiv1>s^{-1}$ by Parseval, so the bound fails there. The clause's display is stated
  only for real $q>1$, so this is the natural reading. It is noted, not counted as a gap.

### Clause (2): $|f_r^-\rangle$

Put $t=2^{-r/2}$ and $c^2=1/(2(1-t))$. The norm is right: $\||0^r\rangle-|+^r\rangle\|^2=2-2t$.
- $\chi\le2$ trivially. Amplitudes are $c(1-t)$ at $0^r$ and $-ct$ elsewhere: full support with
  unequal moduli unless $t=1/2$, i.e. $r=2$. So the state is non-stabilizer for $r\ge3$, and
  $\chi=2$. At $r=2$ it is $(|00\rangle-|01\rangle-|10\rangle-|11\rangle)/2$, the phase
  $(-1)^{x_1\vee x_2}$, which is a stabilizer state; this agrees with $\Psi_2=1$ below.
  $\xi\le(2c)^2=2/(1-t)$. Correct.
- Pauli expectations. $(0,0)$: 1. $a=0,b\ne0$: $c^2(1-2t)=A$. $a\ne0,b=0$: $A$, by the
  $H^{\otimes r}$ symmetry, which maps $f\mapsto-f$. $a,b\ne0$: $\langle0|X^aZ^b|0\rangle=\langle+|X^aZ^b|+\rangle=0$,
  and $\langle0^r|X^aZ^b|+^r\rangle=\langle a|Z^b|+^r\rangle=(-1)^{a\cdot b}t$. So
  $|\langle P\rangle|=2c^2t\,|\mathrm{Re}((-i)^w)|$ with $w=|a\wedge b|$. That is $2c^2t$ for
  even $w$ and $0$ for odd $w$, independent of the Hermitian-sign convention. The source's line
  225 drops the $(-1)^{a\cdot b}$ (already flagged by referee 28), but the moduli are unchanged.
  Count: $(2^r-1)(2^{r-1}-1)$ pairs with $a,b\ne0$, $a\cdot b\equiv0$.
- Hence $\Psi_2=2^{-r}[1+2(2^r-1)A^4+(2^r-1)(2^{r-1}-1)t^4/(1-t)^4]$, using $16c^8t^4=t^4/(1-t)^4$.
  The last term is $(2^r-1)(2^{r-1}-1)2^{-3r}(1-t)^{-4}=(1-2^{-r})(1-2^{1-r})/(2^{r+1}(1-t)^4)$.
  This matches the displayed formula. Correct for every integer $r\ge2$.
- (a), (b): see Section 4 for the exact arithmetic. Tensor step: $\Psi_2$ is multiplicative
  (S41400(1)), and $\chi$ and $\xi$ are submultiplicative (tensor the decompositions; the
  source cites S2301 for this, but it is immediate from the definition). For (b), with
  $\beta=\ln(2250/227)/\ln(32/15)$, $\Psi_2(f^{\otimes k})=(227/2250)^k=(32/15)^{-\beta k}\le\xi(f^{\otimes k})^{-\beta}$
  because $\xi(f^{\otimes k})\le(32/15)^k$ and $\beta>0$. Correct. The refutation of
  $\Psi_2\ge\xi^{-3}$ already holds at $k=1$:
  $\Psi_2(f_8^-)=227/2250\approx0.10089<(15/32)^3=3375/32768\approx0.10300\le\xi(f_8^-)^{-3}$.

### Clause (3): first display and dichotomy

- $\Psi_q\ge F_S^{2q}$ is S41400(4). $F_S\ge1/\xi$ (Section 2), and $\xi\le\|c\|_1^2$ by
  definition. For $G\succ0$: $1=c^\dagger Gc\ge\lambda_{\min}\|c\|_2^2\ge(\lambda_{\min}/s)\|c\|_1^2$.
  Correct. Here $s$ is the number of terms, not $\chi$; the display is right as stated.
- (i)$\Rightarrow$(iii), with $C'=C$: a decomposition into $s$ terms gives $\chi(f)\le s$, so
  $\Psi_2\ge2^{-C\chi^\gamma}\ge2^{-Cs^\gamma}$ ($\gamma>0$). Correct, under both readings of (iii)
  (the $\lambda_{\min}$ hypothesis or the $u$ hypothesis).
- (iii)$\Rightarrow$(ii), same $C'$. Under (ii)'s hypothesis,
  $\|c\|_2\ge s^{-1/2}\|c\|_1\ge s^{-1/2}2^{\frac{C'}8s^\gamma}$. With $u=c/\|c\|_2$,
  $\|\sum u_j\phi_j\|=1/\|c\|_2\le\sqrt s\,2^{-\frac{C'}8s^\gamma}$, and
  $\lambda_{\min}(G)\le u^\dagger Gu\le s2^{-\frac{C'}4s^\gamma}$. So (ii)'s hypothesis class is
  contained in (iii)'s, whichever reading of (iii) is taken, and the parenthetical
  implications in (ii) are correct. Also (iii-$\lambda$) implies (iii-$u$), because the
  $u$-condition implies the $\lambda_{\min}$-condition. So both readings of (iii) sit in the
  chain.
- (ii)$\Rightarrow$(i). Let $\chi(f)=s$. If $s=1$, $\Psi_2=1$. If $s\ge2$, S41280(2) gives
  $\Psi_2(f)\ge(16s^4)^{-1}\Psi_2^{\min}(s,m(s))$. Take $g$ on $m(s)$ qubits with $\chi(g)=s'\le s$
  and an optimal decomposition. If $s'=1$, $\Psi_2(g)=1$. Otherwise pad the decomposition to
  exactly $s$ terms with zero coefficients on further stabilizer states; there are enough
  distinct ones, since $2^{m(s)}\ge s$. Padding leaves $\|c\|_1$ unchanged. If
  $\|c\|_1\ge2^{\frac{C'}8s^\gamma}$, (ii) gives $\Psi_2(g)\ge2^{-C's^\gamma}$. Otherwise
  $\Psi_2(g)\ge\|c\|_1^{-8}>2^{-C's^\gamma}$. So $\Psi_2(f)\ge2^{-C's^\gamma-4-4\log_2s}\ge2^{-(C'+K_\gamma)s^\gamma}$,
  where $K_\gamma:=\sup_{s\ge2}(4+4\log_2s)/s^\gamma<\infty$ because $\gamma>0$ is fixed. Correct.
  The source and the Description leave the padding step implicit. It is needed because (ii)
  is phrased with exactly $s$ terms on $\le m(s)$ qubits while $m(s')<m(s)$. It is valid under
  the reading that the $c_j$ may vanish, which the statement does not exclude. More robustly,
  the case split never uses the value of $\|c\|_1$, so any $s$-term decomposition of $g$ will
  do. One with distinct states and nonzero coefficients always exists: Clifford-map one term
  $\phi$ to $|0^{m}\rangle$, rewrite it as $(|{+}\rangle+|{-}\rangle)|0^{m-1}\rangle/\sqrt2$ on a
  fresh-enough qubit, and repeat. Each step adds one term, and there are far more stabilizer
  states on $m(s)$ qubits than $s$. So there is no gap.

## 4. Explicit examples recomputed

**Kerdock, $k=m=1$.** Here $\mathbb F_2$, $B_0=0$, $B_1=[1]$, $\sigma_0=|{+}\rangle$,
$\sigma_1=|{+i}\rangle$, and $f=(|0{+}\rangle+|1,{+i}\rangle)/\sqrt2=CS|{+}{+}\rangle$, rank 2.
- Region (i): $\langle I\rangle=1$, $\langle Z_1\rangle=0$, giving $1/4$.
- Region (ii): $\overline{H_0}=\{I,X\}$, $\overline{H_1}=\{I,Y\}$. The four Paulis $\{I,Z\}\otimes\{X,Y\}$
  have modulus $1/2$, and $\{I,Z\}\otimes Z$ give 0. Contribution $4/16/4=1/16=(1-2^{-1})2^{-3}$.
- Region (iii): $w=\langle{+}|P'|{+i}\rangle\in\{(1+i)/2,(1+i)/2,(1+i)/2,(1-i)/2\}$ for $P'=I,X,Y,Z$.
  The eight Paulis have modulus $|\mathrm{Re}\,w|$ or $|\mathrm{Im}\,w|$, all $1/2$. Contribution
  $8/16/4=1/8\le(s-1)2^{-m}=1/2$.
- Parseval check: $1+4\cdot\frac14+8\cdot\frac14=4=2^2$. Total $\Psi_2=7/16\in[1/8,\,1/8+1/2+1]$. Consistent.

**$|f_r^-\rangle$.**
- $r=2$: $t=1/2$, $A=0$, $\Psi_2=\frac14+0+\frac{(3/4)(1/2)}{8\cdot(1/16)}=\frac14+\frac34=1$. Consistent
  with the state being a stabilizer state.
- $r=6$: $t=1/8$, $c^2=4/7$, $A=3/7$, $2c^2t=1/7$. Parseval: $1+126\cdot\frac9{49}+1953\cdot\frac1{49}=1+\frac{3087}{49}=64$.
  Then $\Psi_2=\frac1{64}[1+126\cdot\frac{81}{2401}+\frac{1953}{2401}]=\frac{2401+10206+1953}{153664}=\frac{14560}{153664}=\frac{65}{686}$.
  Reduction: $14560/153664=455/4802=65/686$, with $686=2\cdot7^3$. Value $\approx0.094752$.
  $\log_2(686/65)=3+\log_2(1.3192308)$, and $\ln1.3192308\approx0.277049$, so
  $\log_2(686/65)\approx3.39970$. Sanity: $\Psi_2\ge F_S^4\ge(c^2(1-t)^2)^4=(7/16)^4\approx0.0366$. Consistent.
- $r=8$: $t=1/16$, $c^2=8/15$, $A=7/15$, $2c^2t=1/15$. Parseval: $1+510\cdot\frac{49}{225}+32385\cdot\frac1{225}=1+255=256$.
  Then $\Psi_2=\frac{50625+1224510+32385}{256\cdot50625}=\frac{1307520}{12960000}=\frac{227}{2250}$,
  since $2043=9\cdot227$. Also $(32/15)^3=32768/3375$ and $227\cdot32768=7438336$, so
  $7438336/7593750=3719168/3796875\approx0.979534<0.9796$.
  $\ln(2250/227)\approx2.293736$ and $\ln(32/15)\approx0.757686$, ratio $\approx3.02729$.

Every number in the Statement is confirmed.

## 5. Quantifier audit

- Clause (1): "for every $k\ge1$, $m\ge k$". The hypothesis $m\ge k$ is used only for the
  existence of the $2^k$-subset of $\mathbb F_{2^m}$. Every bound is non-asymptotic. The
  "in particular" is an infimum over $m\to\infty$ at fixed $k$, which is legitimate because
  $\Psi_2^{\min}(s)$ is an infimum over all $n$. The only caveat is that
  $\Psi_q^{\min}(s)\le s^{1-2q}$ needs $q>1$ (false at $q=1$). The clause's own display is
  restricted to $q>1$, so this is the clause's scope, not an error.
- Clause (2): every claim is exact at finite $r$ and $k$. The "$\approx$" values are
  decimal renderings of exact expressions, and the exact inequalities ($<0.9796<1$) are
  stated separately. The tensor-power bound holds for every $k\ge1$ with exactly
  $\beta=\ln(2250/227)/\ln(32/15)$. No hidden limits.
- Clause (3): $\gamma$ is fixed in $(0,1/2)$, and the constant $C=C'+K_\gamma$ depends on
  $\gamma$. This is allowed by the existential "there exists $C>0$" in (i). $\gamma>0$ is
  used essentially, to absorb $16s^4$; $\gamma<1/2$ is not used. No step assumes a
  parameter tends to zero.

## 6. Conclusion

Every clause is proved as written. My additions to the written proof, none of which changes
the Statement:
1. A proof of the stabilizer-fibre fact used for the $F_S$ upper bound (uniform $q_\alpha$ on
   a coset of $A$, Pauli-related fibres). The source asserts it mid-correction; referee 28
   sketches it.
2. The harmless sign slip on source line 225.
3. The padding step in (ii)$\Rightarrow$(i), which the source leaves implicit.
4. The $q>1$ scope of the parenthetical $\Psi_q^{\min}(s)\le s^{1-2q}$.

Verdict: Correct
