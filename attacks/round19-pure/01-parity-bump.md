# Route 01 (round 19): the parity bump and $\nu(T^{\otimes6})$

Started 2026-09-19. Pure hand work, no computation (brief `00-brief.md`).

## Plan

1. Re-verify route 08's parity bump (Lemma 4.2, Thm 4.3, Cor 4.4): the conjugation lift, $\mu_8$-closedness of unit maps, and exactly which rate a $\mu_8$-phased 5-unit decomposition of $T^{\otimes6}$ gives.
2. Collect what is known about $\nu(T^{\otimes6})$ (round 13 computer $\ge5$, route 05 of round 18 $\ge4$ by hand, upper bound 6 via the bridge) and about optimal $T^{\otimes4}$, $T^{\otimes5}$ decompositions.
3. Attack $\nu(T^{\otimes6})\ge6$ (or $\nu_8(T^{\otimes6})\ge6$) by hand: descent, projection bound, unit accounting, Galois span lemma, fibre lemma. Alternatively look for a 5-unit construction.

## Progress log

### 2026-09-19, entry 1: the parity bump re-verified, and what rate it gives

Conventions: $\ket T=\ket0+\omega\ket1$, and a *$\mu_8$-phased* vector is $\rho\zeta t$ with $\rho\in\mathbb R$, $\zeta\in\mu_8$, and $t$ a $\mu_4$-normalised stabilizer vector. For such $t$ we have $\bar t=\varepsilon Z^ct$ with $\varepsilon=\pm1$, because $i^{-\ell}=i^{\ell}(-1)^{\ell}$ and $(-1)^{\ell(x)}$ is a linear sign.

**Lemma 1.1 (conjugation lift, Proved; route 08 Lemma 4.2).** For every $n$,
$$X^{\otimes n}\overline{T^{\otimes n}}=\omega^{-n}T^{\otimes n}.$$
To check, the amplitude at $x$ is $\bar\omega^{\,n-\lvert x\rvert}$. Hence $T^{\otimes(n+1)}=L_n(T^{\otimes n})$ with the real-linear map
$$L_n\psi=\psi\ket0+\omega^{n+1}X^{\otimes n}\bar\psi\ket1 .$$
- For odd $n$, $\omega^{n+1}\in\mu_4$. Then $L_n(\rho\zeta t)=\rho\zeta\big(t\ket0+\omega^{n+1}\bar\zeta^2\varepsilon X^{\otimes n}Z^ct\ket1\big)$, which is a $\mu_8$-phased stabilizer vector since $\bar\zeta^2\in\mu_4$.
- Contracting with $\bra0$ gives the reverse inequality.

So $\chi_8(T^{\otimes2j})=\chi_8(T^{\otimes(2j-1)})$. **Confirmed.**

**Rate (Proved).** Suppose $T^{\otimes6}=\sum_{k\le5}\rho_k\zeta_ku_k$ with units $u_k$. A pair unit is $E_k(T)$ with $E_k:\ket0\mapsto a_k$, $\ket1\mapsto\mu_kP_ka_k$. The image of a $\mu_4$ stabilizer vector under $E_k\otimes I$ has entries in $\{0\}\cup\mu_4\cup(1+i)\mu_4\cup2\mu_4$. A stabilizer vector has flat moduli, so this image is $\mu_8$-phased. Hence $\chi_8(T^{\otimes(6+N)})\le5\,\chi_8(T^{\otimes(1+N)})$. For even $t$, put $E_t=\chi_8(T^{\otimes t})$. Then
$$E_t=\chi_8(T^{\otimes(t-1)})\le5E_{t-6},$$
so $\alpha\le\log_25/6\approx0.3870$, and $\chi(T^{\otimes8})\le5\chi_8(T^{\otimes2})=10$. Route 08's statement is **correct**.

The $\mu_8$ hypothesis is necessary. For a coefficient $c$, the lift of $cu$ is a single term only if $\bar c/c\in\mu_4$, that is, $\arg c\in\frac\pi4\mathbb Z$. Without it, 5 units give only $\log_25/5=0.464$.

**Remark (Proved).** $L_5$ does **not** send units to units. For $u=a+\omega\mu Pa$ it gives $A+\omega B$ with $B=\mu(P\otimes\mathrm{diag}(1,\pm i))A$, an "$S$-pair". This has to be so, because $\nu(T^{\otimes6})\ge5>3=\nu(T^{\otimes5})$. The parity of $n$ matters, and that is what entry 2 uses.

### 2026-09-19, entry 2: unit pairing for even $n$. Lead 1 is closed: $\nu_8(T^{\otimes6})=6$

**Lemma 2.1 (unit pairing, Proved).** For even $n$, $L_n$ sends every $\mu_8$-phased unit on $n$ qubits to a $\mu_8$-phased unit on $n+1$ qubits. Hence
$$\nu_8(T^{\otimes(n+1)})=\nu_8(T^{\otimes n})\qquad(n\ \text{even}).$$

*Proof.* Take $n$ even and put $\kappa=\omega^n=i^{n/2}\in\mu_4$, so $\omega^{n+1}=\omega\kappa$. First take a pair unit $u=a+\omega b$ with $b=\mu Pa$, $\mu\in\mu_4$, $a$ a $\mu_4$-normalised stabilizer vector. Then $X\bar u=X\bar a+\bar\omega X\bar b$ (here $X=X^{\otimes n}$), and
$$L_nu=u\ket0+\omega\kappa X\bar u\ket1=\underbrace{\big(a\ket0+\kappa X\bar b\ket1\big)}_{A}+\omega\underbrace{\big(b\ket0+\kappa X\bar a\ket1\big)}_{B}.$$
Now substitute
- $\bar a=\varepsilon Z^ca$;
- $\bar b=\bar\mu\,\eta\,P\bar a$, where $\bar P=\eta P$ and $\eta=\pm1$;
- $PX^{\otimes n}P=\xi X^{\otimes n}$, where $\xi=\pm1$.

This gives
$$A=a\ket0+\kappa\bar\mu\eta\varepsilon\,XPZ^ca\ket1,\qquad(P\otimes I)A=Pa\ket0+\kappa\bar\mu\eta\varepsilon\xi\,XZ^ca\ket1,$$
$$B=\mu\big(Pa\ket0+\kappa\bar\mu\varepsilon\,XZ^ca\ket1\big)=\mu\,(P\otimes Z^e)A,\qquad(-1)^e=\eta\xi .$$
$A$ is a controlled-Pauli image of $a\otimes(\ket0+\kappa'\ket1)$ with $\kappa'\in\mu_4$, so it is a $\mu_4$ stabilizer vector. $B$ is $\mu$ times a Pauli image of $A$. So $L_nu=A+\omega\mu(P\otimes Z^e)A$ is a pair unit.

The other cases:
- **Rays.** $L_na=a\ket0+\omega\kappa\varepsilon XZ^ca\ket1$, a pair with $t=a\ket0$ and Pauli $X^{\otimes n}Z^c\otimes X$. Likewise $L_n(\omega b)=\omega b\ket0+\kappa X\bar b\ket1$ is a unit.
- **Coefficients.** $L_n(\rho\zeta u)=\rho\zeta\big(u\ket0+\bar\zeta^2\omega^{n+1}X\bar u\ket1\big)$. The factor $\bar\zeta^2\in\mu_4$ multiplies both $\ket1$-branches, which replaces $\kappa$ by $\kappa\bar\zeta^2$ in $A$ and $B$ alike, so the ratio $(-1)^e$ is unchanged.

$L_n$ is real-linear and $L_n(T^{\otimes n})=T^{\otimes(n+1)}$ (Lemma 1.1). So a $\mu_8$ unit decomposition of $T^{\otimes n}$ with $r$ terms lifts termwise to one of $T^{\otimes(n+1)}$ with $r$ terms. The reverse inequality comes from contracting with $\bra0$: that is a stabilizer map, and it sends units to units or $0$ and keeps $\mu_8$ phases. $\square$

(Contrast with odd $n$, where $\omega^{n+1}\in\mu_4$ and the same computation gives $B=\mu(P\otimes\mathrm{diag}(1,\pm i))A$: entry 1.)

**Checks against known values.**
- $\nu_8(T^{\otimes0})=\nu(T)=1$: $L_0(1)=\ket T$.
- $\nu_8(T^{\otimes2})=2=\nu(T^{\otimes3})$.
- $\nu_8(T^{\otimes4})=3=\nu(T^{\otimes5})$. The upper bound is the $\mu_8$ QPG $\mathrm{cat}_5$ through the bridge. Lifting it by $L_4$ gives a 3-unit $T^{\otimes5}$: **QPG's pair decomposition of $T^{\otimes5}$ is the $L_4$-lift of the $T^{\otimes4}$ one.**

**Theorem 2.2 ($\nu_8(T^{\otimes6})=6$; Proved modulo the round-13 computer theorem $\nu(T^{\otimes7})=6$).**
$$6=\nu(T^{\otimes7})\le\nu_8(T^{\otimes7})=\nu_8(T^{\otimes6})\le c^8_7\le6 .$$
The upper bound is route 08's bridge applied to the $\mu_8$-phased QPG decomposition of $\mathrm{cat}_7$. $\nu(T^{\otimes7})=6$ is round 13's exact search, which allowed arbitrary complex coefficients. **So lead 1 is dead:** no $\mu_8$-phased 5-unit $T^{\otimes6}$ exists, and the bump target $\log_25/6$ via $T^{\otimes6}$ is unreachable.

**Corollary 2.3 (the bump adds no new unit targets, Proved).** By Lemma 2.1, the bumped rate of a $\mu_8$ decomposition $\nu_8(T^{\otimes2j})\le r$, namely $\log_2r/(2j)$, is exactly the plain rate of $\nu(T^{\otimes(2j+1)})\le r$ with $b=2j$. The bumped target implies the plain one. So route 08's table 4.4 reduces to targets that were already known and are strictly harder:

| route 08 target | equivalent $\mu_8$ target | implies (old target) | status |
|---|---|---|---|
| $\nu_8(T^{\otimes6})\le5$ | $\nu_8(T^{\otimes7})\le5$ | $\nu(T^{\otimes7})\le5$ | **false** (round 13) |
| $\nu_8(T^{\otimes8})\le8$ | $\nu_8(T^{\otimes9})\le8$ | $\nu(T^{\otimes9})\le8$ ($0.375$) | open |
| $\nu_8(T^{\otimes10})\le15$ | $\nu_8(T^{\otimes11})\le15$ | $\nu(T^{\otimes11})\le15$ | open |

In words: for unit decompositions, **the parity bump is the pairing $\nu_8(T^{\otimes2j})=\nu_8(T^{\otimes2j+1})$**. It is the exact $T$-side mirror of cat pairing $c_{2j+1}=c_{2j+2}$. Under the bridge $\nu(T^{\otimes n})\le c_{n+1}$, the pairs $(2j,2j+1)$ of $\nu_8$ sit over the pairs $(2j+1,2j+2)$ of $c$. The data $\nu_8(T^{\otimes n})=1,1,2,2,3,3,6,6$ for $n=0..7$ equal $c_{n+1}$ throughout (**Conjecture** $\nu_8(T^{\otimes n})=c_{n+1}$). Entry 3 extends this from units to arbitrary $\mu_8$ identities.

### 2026-09-19, entry 3: the bump is a linear identity one size up (general maps)

**Theorem 3.1 (bump = lift, Proved).** Let $F$ be a linear map from $m$ to $n$ qubits whose Choi vector is $\mu_8$-phased, $\rho\zeta C$ with $C$ a $\mu_4$ stabilizer vector. Put $d=n-m$.
- If $d$ is odd, then $L_n\big(F(T^{\otimes m})\big)=\hat F(T^{\otimes m})$ with $\hat F=F\otimes\ket0+\omega^{d+1}X^{\otimes n}\bar FX^{\otimes m}\otimes\ket1$.
- If $d$ is even, then $L_n\big(F(T^{\otimes m})\big)=\tilde F(T^{\otimes(m+1)})$ with $\tilde F=F\otimes\ket0\bra0+\omega^{d}X^{\otimes n}\bar FX^{\otimes m}\otimes\ket1\bra1$.

In both cases the new map is a stabilizer map. So a $\mu_8$ identity $T^{\otimes n}=\sum_jF_j(T^{\otimes m_j})$ becomes, after $L_n$, a **linear** heterogeneous identity at size $n+1$ with savings $2\lceil d_j/2\rceil$.

*Proof.* Two facts:
- $\overline{F(\psi)}=\bar F(\bar\psi)$ and $\overline{T^{\otimes m}}=\omega^{-m}X^{\otimes m}T^{\otimes m}$ (Lemma 1.1). These give $L_n(F(T^{\otimes m}))=F(T^{\otimes m})\ket0+\omega^{n+1-m}X^{\otimes n}\bar FX^{\otimes m}T^{\otimes m}\ket1$, which is the odd formula.
- For even $d$, $\tilde F(L_mT^{\otimes m})=F(T^{\otimes m})\ket0+\omega^{d}\omega^{m+1}X^{\otimes n}\bar F(\overline{T^{\otimes m}})\ket1$, which is the same vector. Here $L_mT^{\otimes m}=T^{\otimes(m+1)}$.

For the stabilizer claim: the Choi vector of $X^{\otimes n}\bar FX^{\otimes m}$ is a Pauli times $\overline{\mathrm{Choi}(F)}=\rho\bar\zeta\varepsilon Z^cC$. So the Choi vector of $\hat F$ (resp. $\tilde F$) is
$$\rho\zeta\big(C\ket0+\lambda\bar\zeta^2(\pm R)C\ket1\big)$$
with $R$ a Pauli and $\lambda=\omega^{d+1}$ (resp. $\omega^d$). Since $\lambda\in\mu_4$ in both cases, this is a stabilizer vector. For the wrong parity, $\lambda\in\omega\mu_4$ and the construction fails. That is the $S$-pair of entry 1. $\square$

Lemma 2.1 is the special case $m=1$ ($d=n-1$ odd for even $n$) together with rays ($m=0$). Taking $m\le n$ general also re-proves route 08's Thm 4.3: the rate of the lifted linear identity is the root of $\sum\lambda^{-2\lceil d_j/2\rceil}=1$ (Prop 1.1 at $n+1$).

**Consequence (Proved): the bump is not a new mechanism.** Every bumped pattern at $n$ is an ordinary linear pattern at $n+1$ with all savings even. So all round-18 tools apply at $n+1$. Route 08 §4.5's bumped $n=6$ survivors go to $n=7$ as follows, using route 05's descent criterion ($d_{(t)}\ge2t$ for $t<k$, $d_{(k)}\ge2k-1$):

| bumped pattern at 6 (route 08 4.5) | linear pattern at 7 | status |
|---|---|---|
| $\{1,3\}$ (bumped Fibonacci, 0.347) | $\{2,4\}$ | **dead** (Fibonacci, all $n$) |
| $\{3,5,5\}$, $\{4,5,5\}$ ($\approx0.30$) | $\{4,6,6\}$ | **dead** ($4\ge2,6\ge4,6\ge5$) |
| $\{3,4,5\}$, $\{3,3,5\}$, $\{3,3,6\}$, $\{4,4,5\}$ | $\{4,4,6\}$ | **dead** ($4\ge2,4\ge4,6\ge5$) |
| $\{2,5,5\}$, $\{1,5,5\}$, $\{1,5,6\}$ | $\{2,6,6\}$ | **dead** ($2\ge2,6\ge4,6\ge5$) |
| $\{5^k6^{5-k}\}$ (5 units) | $\{6^5\}$, i.e. $\nu(T^{\otimes7})\le5$ | **dead** (round 13, computer) |
| $\{4,5,5,5\}$, $\{4,5,5,6\}$, $\{4,5,6,6\}$ | $\{4,6,6,6\}$ | open: this is route 03's **A1** at $n=7$ |

So route 08's lead reduces **entirely** to round 18's lead 2 (A1 $\{4,6,6,6\}$ at $n=7$, $\alpha\approx0.371$). The lift even produces A1 in its natural form: $T^{\otimes7}$ = one $T^{\otimes3}$-image + three $T^{\otimes1}$-images. (Check of the table: $\{4,6,6\}$ needs $d_{(3)}=6\ge5$, true; $\{4,6,6,6\}$ needs $d_{(4)}=6\ge7$, false, so it survives.)

### 2026-09-19, entry 4: side facts

- **Coefficient field (Proved).** In any 5-unit decomposition of $T^{\otimes6}$, the units are linearly independent. Otherwise 4 of them would suffice, contradicting $\nu(T^{\otimes6})\ge5$. So the coefficients are unique and lie in $\mathbb Q(\omega)$. With $\mu_8$ phases they are, up to relabelling $a\leftrightarrow b$, real numbers $\rho_k=p_k+\sqrt2q_k\in\mathbb Q(\sqrt2)$.
- **Galois count (Proved).** Write $c_k=x_k+\omega y_k$ with $x_k,y_k\in\mathbb Q(i)$. Then
$$\mathrm{cat}_6+iD_6\ (\cong\mathrm{cat}_7)=\sum_k\big[(x_k+iy_k)a_k+i(x_k+y_k)b_k\big].$$
Hence $c_7\le r+\#\{k:\ i(x_k+y_k)/(x_k+iy_k)\notin\mu_4\cup\{0,\infty\}\}$. For real $\rho_k$ the good ones are exactly $\rho_k\in\mathbb Q\cdot\{1,\sqrt2,\sqrt2-1,\sqrt2(\sqrt2-1)\}$. In particular $\nu_{\mathbb Q(i)}(T^{\otimes6})\ge c_7=6$ (route 08 1.5b). This is weaker than entry 2 and is not needed there.
- **Why the cheap sets of $\nu(T^{\otimes7})\le5$ and $\chi(\mathrm{cat}_7)\le5$ coincide (1666 signed Paulis, 1088 groups in both logs; Heuristic explanation).** For odd $n$, $T^{\otimes n}=L'_n(\mathrm{cat}_n)$ with the real-linear map $L'_n\psi=\psi+\omega i^{(n-1)/2}X^{\otimes n}\bar\psi$ (route 08 1.5c). This map sends $\mu_8$ stabilizer terms to units, and a term's stabilizers that commute with $X^{\otimes n}$ become the agreement subgroup of the unit. All cheap $T^{\otimes7}$ classes have even $X$-weight, so they commute with $Z^{\otimes7}$, which matches the 6-qubit picture of $\mathrm{cat}_7$. Not checked element by element.
- **Plain $\nu(T^{\otimes6})\in\{5,6\}$ remains open.** It is now irrelevant to the exponent: without $\mu_8$ phases, 5 units give only $\log_25/5=0.464$.

## Small computation that would settle what is left (not run)

1. The plain $\nu(T^{\otimes6})\le5$ (round-13 `nu_exact2 6 5`). This is of academic interest only.
2. A1 $\{4,6,6,6\}$ at $n=7$ (round 18, lead 2), which is now also the only heir of the bump.

## Verdict

- **Parity bump (route 08 Thm 4.3): re-verified, Proved.** $\mu_8$ 5 units for $T^{\otimes6}$ would indeed give $\alpha=\log_25/6\approx0.387$ and $\chi(T^{\otimes8})\le10$.
- **Main result (Proved).**
  - Lemma 2.1: for even $n$, the conjugation lift $L_n$ sends $\mu_8$ units to $\mu_8$ units, so $\nu_8(T^{\otimes2j})=\nu_8(T^{\otimes(2j+1)})$.
  - Theorem 2.2: hence $\nu_8(T^{\otimes6})=\nu_8(T^{\otimes7})\ge\nu(T^{\otimes7})=6$. **Lead 1 is closed negatively.** This uses round 13's exact computer theorem $\nu(T^{\otimes7})=6$ and nothing else computational.
- **Structural (Proved, Thm 3.1).** Every $\mu_8$ identity at size $n$ becomes, after $L_n$, a *linear* stabilizer-map identity at size $n+1$ with savings $2\lceil d_j/2\rceil$. The bump is therefore not a new mechanism. All of route 08's bumped $n=6$ survivors die at $n=7$ by descent, Fibonacci, or round 13, **except** $\{4,5,5,5\}$, $\{4,5,5,6\}$ and $\{4,5,6,6\}$. These all become route 03's A1 $\{4,6,6,6\}$ at $n=7$. So lead 1 merges into lead 2.
- Bonus: QPG's 3-pair $T^{\otimes5}$ is the $L_4$-lift of the $\mu_8$ 3-unit $T^{\otimes4}$. The data fit **Conjecture** $\nu_8(T^{\otimes n})=c_{n+1}$.
- **Not done.** No hand proof of plain $\nu(T^{\otimes6})=6$, and none is needed for the exponent.
- **Confidence.**
  - Lemma 2.1 and Thm 3.1: 90%. They are sign and phase bookkeeping, checked on $n=0,2,4$.
  - Theorem 2.2: 88%. It inherits the round-13 computation.
  - That lead 1 could still beat QPG: under 2% (only through A1).
