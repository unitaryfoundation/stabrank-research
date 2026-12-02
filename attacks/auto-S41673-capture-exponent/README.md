# Claim: the capture exponent of T powers, and polynomial capture (S41673, weak form)

Agent D, 2026-12-02 (run 12). Card ids reserved: S42940 to S42979.

## Card and link to the goals

S41673 (SA_T, live; refereed chains S41671 to S41800 and S41812 to S41810) asks for
$\mathrm{cap}_W(T^{\otimes n})\le F^n\dim W$ for every stabilizer span $W$. Write
$f^*(d)=\sup_n\sup_{\dim W=d}\mathrm{cap}_W(T^{\otimes n})/F^n$ (as in S42900, PR 87). SA_T is
$f^*(d)\le d$.

The weak form attacked here is polynomial capture, CAP_poly: $f^*(d)\le Ad^C$.

Hypothesis, to be proved and carded:
- CAP_poly implies TE (S41583), hence S41800 through the refereed S41584.
- CAP_poly with $C\le16$ implies S41810, since $\beta/16=0.01428>0.014$ with
  $\beta=\log_2(1/F)$.
- S42122 (rank-extent of degree 16) implies CAP_poly with $C=16$, and S42120 implies CAP_poly.

So CAP_16 would be a $T$-specific hypothesis, weaker than both SA_T and S42122, that reaches
both goals.

## Method

1. Tensor-power trick, which is $T$-specific. Capture of $T^{\otimes n}$ is exactly multiplicative
   on tensor products of spans, so $f^*$ is supermultiplicative and nondecreasing. Hence a bound
   $f^*(d)\le Ad^C$ improves to $f^*(d)\le d^C$, and the capture exponent
   $a^*=\sup_{d\ge2}\log f^*(d)/\log d$ is the least admissible $C$. (Extent is not known to be
   multiplicative, so this step has no analogue for $\mathcal S_{\rm opt}$.)
2. Derive $\chi_\delta(T^{\otimes m})\ge(1-\delta^2)^{1/a^*}2^{\beta m/a^*}$ for every $\delta<1$.
   From this get TE, S41800, and, for $a^*\le16$, S41810.
3. Card the conjecture CAP_poly and CAP_16, the structure theorem, and the reductions. Then a fresh
   referee.

## Log

- 2026-12-02: claim opened (PR 89).
- 2026-12-02: `README.md#01-capture-exponent` proves Theorem A, Lemma B and R1 to R6. The cards:
  - conjectures CAP_poly (S42940) and CAP_16 (S42941);
  - the structure theorem S42942;
  - reductions CAP_poly to TE (S42943), CAP_16 to S41810 (S42944), CAP_16 to CAP_poly (S42945),
    S42122 to CAP_16 (S42946), S42120 to CAP_poly (S42947), SA_T to CAP_16 (S42948).

  The build seals all nine statements; a fresh referee was started.
- Literature, 2026-12-02. I ran two web searches.
  - Query "stabilizer rank approximate magic state projection onto span of stabilizer states
    fidelity bound tensor power multiplicative capture". It found:
    - arXiv:2503.04101 (Barnes-Wall lattices, rank-fidelity bound $\Omega(n/\log n)$);
    - arXiv:2610.06819 (Sinha-Lovitz, $\Omega(n^2/\log n)$);
    - Qassim-Pashayan-Gosset (submultiplicativity of rank).
    None defines a capture exponent or polynomial capture for $T^{\otimes n}$.
  - Query "stabilizer extent is not multiplicative". It found Heimendahl et al. (Quantum 2021),
    now cited in the Remarks.

  The tensor-power trick itself is standard.
- 2026-12-02: referee verdicts (`referees.md#02-referee-s42942-s42948`).
  - S42943, S42944, S42945 and S42947: Correct.
  - S42942, S42946 and S42948: Correct with minor fixes, applied. S42940 was moved from `uses` to
    `related` (it only defines $f^*$), and the $a^*=\infty$ convention was added.
  - S42940's Description was corrected ($f^*(1)=1$, $f^*(2)=2$ from S41819(1), $\beta$ defined).
    S42941's Description is fine. Both stay stated.
  - All seven proved cards are now refereed.
  - Citation: the referee recalled arXiv:2011.11651 (Heimendahl, Heinrich, Gross) for
    non-multiplicativity of extent. My search found the paper titled "Stabilizer extent is not
    multiplicative" to be arXiv:2007.04363, Quantum 5, 400 (2021), by Heimendahl,
    Montealegre-Mora, Vallentin and Gross, so the Remarks keep that citation. It is not part of any
    Statement.
- What remains open, and is the real question: any finite upper bound on $a^*$. The only bound
  is $2^{O(\sqrt{d\log d})}$ (S2305(1)). The merging method of PR 87 gives $2^{O(d\log d)}$ and
  the cluster methods of PR 85 give SA_T only for far spans.

# 01-capture-exponent

### The capture exponent of $T^{\otimes n}$

**Notation.**
- $|T\rangle=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$, $F=\cos^2(\pi/8)=(2+\sqrt2)/4$, and $\beta=\log_2(1/F)=0.2284467\ldots$
- For a subspace $W$, $\mathrm{cap}_W(\psi)=\|P_W\psi\|^2$. A *stabilizer span* is the span of a set of stabilizer states.
- For $d\ge1$ let
  $$f^*(d)=\sup_{n\ge1}\ \sup_W\ \frac{\mathrm{cap}_W(T^{\otimes n})}{F^n},$$
  the inner supremum over $n$-qubit stabilizer spans $W$ with $\dim W=d$. Values of $n$ with $2^n<d$ contribute nothing.
- $\chi_\delta$ and $\mathrm{cap}_M$ are as in [[S0040]]: $\chi_\delta(\psi)$ is the least $M$ such that some $M$ stabilizer states span a space $W$ with $\mathrm{cap}_W(\psi)\ge1-\delta^2$.

Two facts are used throughout.
- (F1) $|\langle s|T^{\otimes n}\rangle|^2\le F^n$ for every stabilizer state $s$, with equality for $s=|+\rangle^{\otimes n}$. This is [[S4550]] with $\ell=n$; $P_H=|s\rangle\langle s|$ for the stabilizer group $H$ of $s$.
- (F2) $|\langle+|T\rangle|^2=|\langle{+i}|T\rangle|^2=F$ and $|\langle+|{+i}\rangle|^2=\frac12$. Direct computation: $\langle+|T\rangle=(1+e^{i\pi/4})/2$ and $\langle{+i}|T\rangle=(1+e^{-i\pi/4})/2$, both of squared modulus $(1+\cos\frac\pi4)/2=F$, and $\langle+|{+i}\rangle=(1+i)/2$.

#### Theorem A (structure of $f^*$)

1. $1\le f^*(d)\le2^{12\sqrt{d\log_2(2d)}}$ for every $d\ge1$. Also $f^*(2)\ge2$.
2. $f^*$ is nondecreasing.
3. $f^*(d_1d_2)\ge f^*(d_1)f^*(d_2)$ for all $d_1,d_2\ge1$.
4. If there are $A>0$ and real $C$ with $f^*(d)\le Ad^C$ for every $d\ge1$, then $C\ge1$ and $f^*(d)\le d^C$ for every $d\ge1$.
5. Let $a^*=\sup_{d\ge2}\log_2f^*(d)/\log_2d\in[1,\infty]$. Then:
   - $f^*(d)\le d^{a^*}$ for every $d$;
   - $a^*=\lim_{k\to\infty}\frac1k\log_2f^*(2^k)$;
   - $a^*$ is the least $C$ for which some $A$ satisfies (4).
6. For every $m\ge1$ and $0\le\delta<1$, $\chi_\delta(T^{\otimes m})^{a^*}\ge(1-\delta^2)F^{-m}$. That is, $\chi_\delta(T^{\otimes m})\ge(1-\delta^2)^{1/a^*}2^{\beta m/a^*}$ when $a^*<\infty$.

*Proof of (1).*
- *Lower bound $f^*(d)\ge1$.* Take $n$ with $2^n\ge d$. The $2^n$ product states $\{|+\rangle,|{+i}\rangle\}^{\otimes n}$ are a basis, since $|+\rangle,|{+i}\rangle$ is a basis of $\mathbb C^2$. Let $W$ be the span of $d$ of them, including $|+\rangle^{\otimes n}$. Then $\mathrm{cap}_W\ge|\langle+^n|T^{\otimes n}\rangle|^2=F^n$ by (F1).
- *Upper bound.* Every $d$-dimensional stabilizer span is spanned by $d$ stabilizer states. [[S2305]](1) gives $\mathrm{cap}_W(\phi)\le2^{12\sqrt{d\log_2(2d)}}F_S(\phi)$, and $F_S(T^{\otimes n})=F^n$ by (F1).
- *$f^*(2)\ge2$.* For $j\ge1$ let $W_j=\mathrm{span}(|+\rangle^{\otimes j},|{+i}\rangle^{\otimes j})$. Let $x$ be the vector of the two overlaps with $T^{\otimes j}$ and $G$ the Gram matrix. By (F2), $|x_1|^2=|x_2|^2=F^j$ and $|G_{12}|=2^{-j/2}$. So
  $$\mathrm{cap}_{W_j}=x^*G^{-1}x\ge\|x\|^2/\lambda_{\max}(G)=2F^j/(1+2^{-j/2}).$$
  Hence $f^*(2)\ge\sup_j2/(1+2^{-j/2})=2$. With the refereed [[S41819]](1), which gives $\mathrm{cap}_W\le2F^n$ in dimension 2, this is an equality: $f^*(2)=2$.

*Convention.* $a^*$ may be $\infty$. Then $x^{a^*}$ is read as $1$ for $x=1$ and as $\infty$ for $x\ge2$; parts (5) and (6) hold under this reading.

*Proof of (2).* Let $W$ be an $n$-qubit stabilizer span with $\dim W=d$.
- If $d<2^n$, some stabilizer state $s\notin W$ exists, because stabilizer states span $(\mathbb C^2)^{\otimes n}$. Then $W'=W+\mathbb Cs$ has dimension $d+1$ and $\mathrm{cap}_{W'}\ge\mathrm{cap}_W$.
- If $d=2^n$, first pass to $W\otimes|+\rangle$ on $n+1$ qubits. It is a stabilizer span of dimension $d<2^{n+1}$, and
  $$\mathrm{cap}_{W\otimes|+\rangle}(T^{\otimes(n+1)})=\mathrm{cap}_W(T^{\otimes n})\,|\langle+|T\rangle|^2=\mathrm{cap}_W(T^{\otimes n})F,$$
  so the ratio to $F^{n+1}$ is unchanged. Then apply the first case.

Either way some $(d+1)$-dimensional stabilizer span has ratio at least $\mathrm{cap}_W/F^n$. Take suprema.

*Proof of (3).* Let $W_1$ ($n_1$ qubits, dimension $d_1$) and $W_2$ ($n_2$ qubits, dimension $d_2$) be stabilizer spans, spanned by stabilizer states $s_i$ and $t_k$.
- $W_1\otimes W_2$ is spanned by the stabilizer states $s_i\otimes t_k$, and has dimension $d_1d_2$.
- $P_{W_1\otimes W_2}=P_{W_1}\otimes P_{W_2}$ and $T^{\otimes(n_1+n_2)}=T^{\otimes n_1}\otimes T^{\otimes n_2}$.

So $\mathrm{cap}_{W_1\otimes W_2}=\mathrm{cap}_{W_1}\mathrm{cap}_{W_2}$, and dividing by $F^{n_1+n_2}$ multiplies the ratios. Take suprema over $W_1$ and $W_2$.

*Proof of (4).*
- *$C\ge1$.* By (3) and (1), $f^*(2^k)\ge f^*(2)^k\ge2^k$. So $2^k\le A2^{Ck}$ for every $k$, which forces $C\ge1$.
- *Removing $A$.* Fix $d$ and $j\ge1$. By (3), $f^*(d)^j\le f^*(d^j)\le Ad^{Cj}$, so $f^*(d)\le A^{1/j}d^C$. Let $j\to\infty$.

*Proof of (5).*
- *$f^*(d)\le d^{a^*}$.* For $d\ge2$ this is the definition of $a^*$. For $d=1$, a one-dimensional span is $\mathbb Cs$ with $s$ a stabilizer state, so $f^*(1)\le1$ by (F1), and $f^*(1)=1$ by (1).
- *$a^*\ge1$.* This follows from $f^*(2)\ge2$.
- *$a^*$ is the least admissible $C$.* If $f^*\le Ad^C$, then (4) gives $f^*(d)\le d^C$, so $a^*\le C$. Conversely $C=a^*$, $A=1$ is admissible.
- *The limit.* Let $g(k)=\log_2f^*(2^k)$. It is finite by (1) and superadditive by (3). By Fekete's lemma, $\lim_kg(k)/k=\sup_kg(k)/k=:a_2\le a^*$. Conversely, for $d\ge2$ and $j\ge1$ put $k_j=\lceil j\log_2d\rceil$. By (3), (2) and the definition of $a_2$,
  $$j\log_2f^*(d)\le\log_2f^*(d^j)\le g(k_j)\le a_2k_j,$$
  so $\log_2f^*(d)\le a_2(\log_2d+1/j)$. Letting $j\to\infty$ gives $a^*\le a_2$.

*Proof of (6).* Let $M=\chi_\delta(T^{\otimes m})$. By [[S0040]] there are $M$ stabilizer states whose span $W$ has $\mathrm{cap}_W\ge1-\delta^2$. Put $d=\dim W$, so $1\le d\le M$. Then, using the definition of $f^*$, then (2), then (5),
$$1-\delta^2\le\mathrm{cap}_W\le f^*(d)F^m\le f^*(M)F^m\le M^{a^*}F^m.$$
(If $M=1$ the last step reads $f^*(1)=1$.) $\square$

#### Lemma B ($f^*$ below the rank-extent function)

$f^*(d)\le\mathcal S_{\rm opt}(d)$ for every $d$, with $\mathcal S_{\rm opt}$ as in [[S42120]]. NORM-BASED.

*Proof.*
- First, $\mathrm{cap}_W(\psi)=\max\{|\langle v|\psi\rangle|^2:v\in W,\|v\|=1\}$, attained at $v=P_W\psi/\|P_W\psi\|$.
- Let $v\in W$ be a unit vector and $v=\sum_ic_it_i$ any decomposition into normalised stabilizer states. By the triangle inequality and (F1), $|\langle v|T^{\otimes n}\rangle|\le\|c\|_1F^{n/2}$.
- Taking the infimum over decompositions gives $|\langle v|T^{\otimes n}\rangle|^2\le\xi(v)F^n$, with $\xi=\Lambda_S^2$ the extent of [[S2301]].
- $W$ has a basis of $d$ stabilizer states, so $\chi(v)\le d$, and hence $\xi(v)\le\mathcal S_{\rm opt}(d)$.

This is the argument of [[S2305]](1), with $\mathcal S_{\rm opt}$ in place of $\mathcal S$. $\square$

#### The two conjectures and the reductions

- **CAP_poly.** There are $A>0$ and $C$ with $f^*(d)\le Ad^C$ for every $d\ge1$. By Theorem A(5) this is the same as $a^*<\infty$.
- **CAP_16.** There is $A>0$ with $f^*(d)\le Ad^{16}$ for every $d\ge1$. By Theorem A(4)-(5) this is the same as $a^*\le16$.

**Proposition R1 (CAP_poly implies TE, [[S41583]]).** If $f^*(d)\le Ad^C$ for every $d$, then $\chi_{2^{-2m}}(T^{\otimes m})\ge2^{\beta m/(2C)}$ for every $m\ge1$. So TE holds with $B=2$ and $c'=\beta/(2C)$.

*Proof.*
- By Theorem A(4)-(5), $C\ge1$ and $a^*\le C$.
- Apply A(6) with $\delta=2^{-2m}$, so that $1-\delta^2\ge\frac{15}{16}$:
  $$\chi_\delta(T^{\otimes m})^C\ge\chi_\delta(T^{\otimes m})^{a^*}\ge\tfrac{15}{16}\,2^{\beta m}.$$
  (The first inequality holds because $\chi_\delta\ge1$.)
- Hence $\chi_\delta\ge(15/16)^{1/C}2^{\beta m/C}$. This is at least $2^{\beta m/(2C)}$ when $\beta m/2\ge\log_2(16/15)$. That holds for every $m\ge1$, since $\beta/2=0.11422>0.09311=\log_2(16/15)$. $\square$

With the refereed [[S41584]], R1 gives $\chi_\delta(T^{\otimes n})\ge n^K$ for every $\delta\le\frac14$, every $K$ and all large $n$. In particular [[S41800]] holds. A(6) also gives this directly: $\chi_\delta(T^{\otimes m})\ge(1-\delta^2)^{1/C}2^{\beta m/C}$ at every fixed $\delta<1$.

**Proposition R2 (CAP_16 implies [[S41810]]).** If $f^*(d)\le Ad^{16}$ for every $d$, then $\chi(T^{\otimes n})\ge2^{\beta n/16}\ge2^{7n/500}$ for every $n\ge1$.

*Proof.*
- By Theorem A(4)-(5), $a^*\le16$.
- Theorem A(6) at $\delta=0$ gives $\chi(T^{\otimes n})^{16}\ge F^{-n}=2^{\beta n}$. (At $\delta=0$, $\chi_0=\chi$: a span capturing all of $T^{\otimes n}$ contains it.)
- Finally $\beta/16=0.0142779\ldots>0.014=7/500$. $\square$

The argument works for any degree $C<\beta/0.014=16.3176\ldots$

**Proposition R3.** CAP_16 implies CAP_poly. (Take $C=16$.)

**Proposition R4 ([[S42122]] implies CAP_16).**
- [[S42122]] says $\xi(v)\le Ak^{16}\|v\|^2$ whenever $\chi(v)\le k$. That is, $\mathcal S_{\rm opt}(k)\le Ak^{16}$.
- Lemma B then gives $f^*(d)\le Ad^{16}$. $\square$

**Proposition R5 ([[S42120]] implies CAP_poly).** A positive answer to [[S42120]] gives $\mathcal S_{\rm opt}(k)\le Ak^C$. Lemma B gives $f^*(d)\le Ad^C$. $\square$

**Proposition R6 ([[S41673]] implies CAP_16).** SA_T is $f^*(d)\le d$, which is CAP_16 with $A=1$ (indeed $a^*=1$). $\square$

#### Remarks

- **Why this is $T$-specific.** Theorem A(3) uses that capture of a product vector by a tensor product of spans is exactly multiplicative. The rank-extent function $\mathcal S_{\rm opt}$ has no such property on record. Extent is only submultiplicative, $\xi(v\otimes w)\le\xi(v)\xi(w)$, and it is not multiplicative in general (Heimendahl, Montealegre-Mora, Vallentin and Gross, Quantum 5, 400 (2021), arXiv:2007.04363). So $\mathcal S_{\rm opt}(k_1k_2)\ge\mathcal S_{\rm opt}(k_1)\mathcal S_{\rm opt}(k_2)$ does not follow. So the constant-removal A(4) and the exponent $a^*$ have no known analogue for [[S42120]].
- **Where CAP_16 sits.** It is implied by SA_T ($a^*=1$) and by [[S42122]], and it reaches both goals: [[S41810]] directly (R2), and [[S41800]] through TE (R1, then [[S41584]]).
- **CAP_poly versus CAP_gamma (S42900, PR 87).** CAP_poly is a special case of CAP_gamma, the subexponential form $\log_2f^*(d)\le Cd^\gamma$ with $\gamma<\frac12$, and it gives more: exponential rather than superquadratic approximate rank.
- **No upper bound on $a^*$ is known.** [[S2305]](1) gives only $\log_2f^*(d)=O(\sqrt{d\log d})$. The known upper bounds on $\chi_\delta(T^{\otimes m})$ (sparsification) give only $a^*\ge1$, which A(1) already has.
