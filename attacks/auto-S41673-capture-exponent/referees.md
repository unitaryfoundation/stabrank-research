# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s42942-s42948

## Referee report: S42942 to S42948 (and Descriptions of S42940, S42941)

Referee: fresh-context agent, 2026-12-02. Proof file: `attacks/auto-S41673-capture-exponent/README.md#01-capture-exponent`.

### Summary

All seven proved cards are mathematically correct: every Statement clause is proved, with the right quantifiers and constants. The fixes are bookkeeping and conventions only, and none touches a sealed Statement:
- **Bookkeeping in `uses`.** S42942, S42946 and S42948 list the open conjecture S42940 in `uses`, only because it defines $f^*$. Under the README's "Effective status" rule an open conjecture in `uses` counts as `stated`. So these three cards, and S42943, S42944 and S42947 through them, will show as conditional even after refereeing. Suggested fix (the frontmatter is not sealed): move S42940 to `related` and keep the citation in the Statement as the place where $f^*$ is defined, or card the definition of $f^*$ separately.
- **Convention for $a^*=\infty$.** S42942(5)-(6) write $d^{a^*}$ and $M^{a^*}$ although $a^*=\infty$ is allowed. The Statement is right under the conventions $1^\infty=1$ and $x^\infty=\infty$ for $x\ge2$. The proof uses exactly these (its "If $M=1$" remark). The Description should state them.
- **S42940 Description.** "The only proved upper bound" overlooks the refereed S41819(1), which with A(1) gives $f^*(2)=2$ exactly.

### Citations checked

Every citation matches what the cited card's Statement says.
- S0001: $\chi$ is the least number of stabilizer terms, so $\chi_0=\chi$, as R2 uses.
- S0040: $\mathrm{cap}_M$ is a maximum over sets of $M$ stabilizer states, and $\chi_\delta=\min\{M:\mathrm{cap}_M\ge1-\delta^2\}$. This is used correctly in A(6), with $W=\mathrm{span}\,S$ and $1\le\dim W\le M$; $W\neq0$ because $\delta<1$.
- S4550 at $\ell=n$, with $H$ the stabilizer group of $s$ ($|H|=2^n$, $-I\notin H$, $P_H=|s\rangle\langle s|$), gives $|\langle s|T^{\otimes n}\rangle|^2\le F_T^n$. The Bloch vector of $T$ is $(2^{-1/2},2^{-1/2},0)$, so $F_T=\frac12(1+2^{-1/2})=\cos^2(\pi/8)$. Correct.
- S2305(1) applies to spans of at most $k$ stabilizer states. A $d$-dimensional stabilizer span has a basis of $d$ stabilizer states, and $F_S(T^{\otimes n})=F^n$ by (F1). Correct.
- S2301: $\xi=\Lambda_S^2$, with $\Lambda_S$ the least $\ell_1$ norm of coefficients over decompositions into normalised stabilizer states. Lemma B bounds by any decomposition and then takes the infimum, so its direction is right.
- S42120: $\mathcal S_{\rm opt}(k)=\sup\{\xi(v)/\|v\|^2:\chi(v)\le k\}$, with $A\ge1$ and $C>0$; S42947 only needs $A>0$. S42122: $\xi(v)\le Ak^{16}\|v\|^2$ whenever $\chi(v)\le k$, which is $\mathcal S_{\rm opt}(k)\le Ak^{16}$. Correct.
- S41583 (TE) asks for $B>0$ and $c'>0$ with $\chi_{2^{-Bm}}(T^{\otimes m})\ge2^{c'm}$ for every $m\ge1$, which R1 delivers with $B=2$.
- S41584 needs TE and gives $n^K$ for every $\delta\le\frac14$. That gives S41800 at $\delta=\frac14$, $K=3$.
- S41810 asks for $\chi(T^{\otimes n})\ge2^{7n/500}$ for every $n\ge1$, which matches R2.
- S41673 asks whether $\mathrm{cap}_W(T^{\otimes n})\le F^n\dim W$ for every $n\ge1$ and every stabilizer span. That is $f^*(d)\le d$, which matches R6.
- S41671 and S41812: at $a^*=1$, A(6) reads $\chi_\delta\ge(1-\delta^2)F^{-m}$. This is S41671's lower bound combined with SA_T, and at $\delta=0$ it is S41812's $\chi\ge F^{-n}$. Both are as described.
- S42121 and S42123 are cited only as analogues. S42944's remark that S42123's hypothesis (S42122) implies CAP_16 through S42946 is correct.

### S42942

Checked against Theorem A of the proof file.

**(1), lower bound.** The states $\{|+\rangle,|{+i}\rangle\}^{\otimes n}$ form a product basis of stabilizer states. Take $2^n\ge d$ and let $W$ be the span of $d$ of them, including $|+\rangle^{\otimes n}$. Then $\mathrm{cap}_W\ge|\langle+^n|T^{\otimes n}\rangle|^2=F^n$. Correct.

**(1), upper bound.** S2305(1) with $k=d$. Correct.

**(1), $f^*(2)\ge2$.** I recomputed (F2): $\langle{+i}|T\rangle=(1-ie^{i\pi/4})/2=(1+e^{-i\pi/4})/2$, and $|\langle+|{+i}\rangle|^2=\frac12$.
- With $G_{ik}=\langle s_i|s_k\rangle$ and $x_i=\langle s_i|\psi\rangle$, one has $\mathrm{cap}_W=x^*G^{-1}x\ge\|x\|^2/\lambda_{\max}(G)$.
- Here $\lambda_{\max}=1+2^{-j/2}$ and $\|x\|^2=2F^j$.
- The supremum over $j\ge1$ gives $2$. It is not attained, which is fine for a supremum.
- Remark, not needed: the refereed S41819(1) gives $\mathrm{cap}_W\le2F^n$ for every 2-dimensional stabilizer span, so in fact $f^*(2)=2$.

**(2).** For $d<2^n$, adjoin a stabilizer state outside $W$; it exists because stabilizer states span the space. For $d=2^n$:
- $W\otimes|+\rangle$ is spanned by the states $s_i\otimes|+\rangle$, and $P_{W\otimes+}=P_W\otimes|+\rangle\langle+|$;
- so its capture is $\mathrm{cap}_W\cdot F$, and the ratio to $F^{n+1}$ is unchanged;
- its dimension is $2^n<2^{n+1}$, so the first case applies.

Correct.

**(3).** Products of stabilizer states are stabilizer states, and $\dim(W_1\otimes W_2)=d_1d_2$. Since $P_{W_1\otimes W_2}=P_{W_1}\otimes P_{W_2}$, capture of a product vector is multiplicative. The supremum of a product of nonnegative families is the product of the suprema. Correct.

**(4).**
- $C\ge1$: $2^k\le f^*(2)^k\le f^*(2^k)\le A2^{Ck}$ for all $k$ forces $(1-C)k\le\log_2A$ for all $k$, so $C\ge1$.
- Removing $A$: $f^*(d)^j\le f^*(d^j)\le Ad^{Cj}$, then take $j$-th roots and let $j\to\infty$. The case $d=1$ is included.

Correct.

**(5).**
- $f^*(d)\le d^{a^*}$ holds by definition for $d\ge2$. For $d=1$, $f^*(1)=1$: a 1-dimensional stabilizer span is $\mathbb Cs$, so (F1) gives $f^*(1)\le1$, and (1) gives $f^*(1)\ge1$.
- $a^*\ge1$ follows from $f^*(2)\ge2$.
- Least admissible $C$: (4) gives $f^*\le d^C$, hence $a^*\le C$; and $(A,C)=(1,a^*)$ is admissible when $a^*<\infty$.

Correct.

**(5), the limit.** $g(k)=\log_2f^*(2^k)$ is finite, nonnegative and superadditive.
- Fekete's lemma in its extended form gives $\lim g(k)/k=\sup g(k)/k=a_2$, possibly $+\infty$.
- $a_2\le a^*$, since $g(k)/k=\log_2f^*(2^k)/\log_2 2^k$.
- Converse, with $k_j=\lceil j\log_2d\rceil\le j\log_2d+1$: $j\log_2f^*(d)\le\log_2f^*(d^j)\le g(k_j)\le a_2k_j$, by (3), then (2) with $d^j\le2^{k_j}$, then the supremum. This uses $a_2\ge0$, which holds since $g\ge0$. Letting $j\to\infty$ gives $a^*\le a_2$.

Correct.

**(6).** The chain is $1-\delta^2\le\mathrm{cap}_W\le f^*(d)F^m\le f^*(M)F^m\le M^{a^*}F^m$, with $d=\dim W\in[1,M]$. Each step is justified: the definition of $f^*$ (for $W$ an $m$-qubit stabilizer span), then (2), then (5).
- At $M=1$ the bound holds through $f^*(1)=1$ for every $a^*$, including $a^*=\infty$ under $1^\infty=1$.
- For $a^*=\infty$ and $M\ge2$ it is trivial.

Correct.

**Fixes.**
- The Statement uses $d^{a^*}$ and $M^{a^*}$ although $a^*\in[1,\infty]$ is allowed. Add to the Description: "for $a^*=\infty$ read $x^{a^*}$ as $1$ at $x=1$ and $\infty$ at $x\ge2$". With that reading every clause is true.
- `uses` contains the open S42940, which is only needed for the definition of $f^*$; see the Summary.

Verdict: Correct with minor fixes (state the convention for $a^*=\infty$ in the Description; move S42940 from `uses` to `related` so that the effective status is not capped at `stated`)

### S42943

Checked against R1.
- By S42942(4)-(5), $C\ge1$ (so $c'>0$) and $a^*\le C$.
- At $\delta=2^{-2m}$, $1-\delta^2=1-2^{-4m}\ge\frac{15}{16}$ for $m\ge1$.
- $\chi^C\ge\chi^{a^*}$ because $\chi\ge1$ and $C\ge a^*$. So $\chi\ge(15/16)^{1/C}2^{\beta m/C}$.
- That is at least $2^{\beta m/(2C)}$ exactly when $\beta m/2\ge\log_2(16/15)$, after raising to the power $C>0$.

Numerics: $\beta=\log_2(4-2\sqrt2)=\log_2 1.1715729=0.2284467$, so $\beta/2=0.1142234$. And $\log_2(16/15)=0.0931094$. So the inequality holds for every $m\ge1$.

The conclusion matches S41583 exactly: $B=2>0$, $c'=\beta/(2C)>0$, for every $m\ge1$. The Description's routes to S41800 (through S41584 at $\delta=\frac14$) and the direct bound at fixed $\delta$ are correct.

Verdict: Correct

### S42944

Checked against R2.
- By S42942(4)-(5), $a^*\le16$.
- $\chi_0=\chi$: a span with capture $1$ contains $T^{\otimes n}$. Conversely, the $\chi$ states of an optimal decomposition span such a space.
- S42942(6) at $\delta=0$ gives $\chi^{16}\ge\chi^{a^*}\ge2^{\beta n}$.
- $\beta/16=0.0142779>0.014=7/500$, and $\beta/0.014=16.3176$.

The conclusion holds for every $n\ge1$ with no constant, which is exactly S41810's Statement.

Verdict: Correct

### S42945

CAP_16 with constant $A$ is literally CAP_poly with $(A,16)$.

Verdict: Correct

### S42946

Checked against Lemma B.
- $\mathrm{cap}_W(\psi)=\max_{v\in W,\|v\|=1}|\langle v|\psi\rangle|^2$, by Cauchy-Schwarz. It is attained at $P_W\psi/\|P_W\psi\|$, and it is $0$ when $P_W\psi=0$.
- For any decomposition $v=\sum c_it_i$ into normalised stabilizer states, the triangle inequality and (F1) give $|\langle v|T^{\otimes n}\rangle|\le\|c\|_1F^{n/2}$. The $t_i$ need not lie in $W$.
- Taking the infimum gives $\le\Lambda_S(v)F^{n/2}$, so $|\langle v|T^{\otimes n}\rangle|^2\le\xi(v)F^n$.
- $W$ has a basis of $d$ stabilizer states, so $\chi(v)\le d$, and $\xi(v)\le\mathcal S_{\rm opt}(d)\|v\|^2$ by the definition in S42120.

Every inequality points the right way. The consequence is also right: S42122 is $\mathcal S_{\rm opt}(k)\le Ak^{16}$ for all $k$, which gives $f^*(d)\le Ad^{16}$, CAP_16 with the same $A$.

Fix: `uses` lists the open S42940 (for the definition only); see the Summary.

Verdict: Correct with minor fixes (move S42940 from `uses` to `related`)

### S42947

By the first sentence of S42946, $f^*(d)\le\mathcal S_{\rm opt}(d)\le Ad^C$, which is S42940 with the same $(A,C)$. Its `uses` is S42946, so it inherits that card's bookkeeping issue.

Verdict: Correct

### S42948

SA_T (S41673: every $n\ge1$, every stabilizer span) is exactly $\mathrm{cap}_W\le F^n\dim W$, that is $f^*(d)\le d\le d^{16}$. So CAP_16 holds with $A=1$. The proof file's "(indeed $a^*=1$)" is right too: $f^*\le d$ gives $a^*\le1$, and $a^*\ge1$ always.

Fix: `uses` lists the open S42940 (for the definition only); see the Summary.

Verdict: Correct with minor fixes (move S42940 from `uses` to `related`)

### S42940 (Description)

- "Same as finiteness of $a^*$, and then $f^*(d)\le d^{a^*}$": true by S42942(4)-(5).
- "Implies TE through S42943, hence S41800, with $\chi_\delta\ge(1-\delta^2)^{1/a^*}2^{\beta m/a^*}$": true. However, $\beta$ is not defined in this card (it is defined in S42942 and S42943).
- "Implied by S42120 (S42947) and by CAP_16 (S42945)": true.
- "Known: $a^*\ge1$, and SA_T is $a^*=1$": true.
- "The only proved upper bound is $\log_2f^*(d)\le12\sqrt{d\log_2(2d)}$": inaccurate as written. The refereed S41819(1) gives $f^*(2)\le2$, so $f^*(2)=2$ exactly, and $f^*(1)=1$. It is the only bound valid for all $d$.
- "Polynomial case of CAP_gamma (S42900, PR 87)": S42900 is not in this checkout, so I could not check it. With CAP_gamma as the proof file describes it ($\log_2f^*(d)\le Cd^\gamma$, $\gamma<\frac12$), CAP_poly implies CAP_gamma for every $\gamma>0$. "Special case" is loose but not false.

Description: needs fixes (say "the only proved bound for general $d$" and add $f^*(1)=1$, $f^*(2)=2$ from S41819(1); define $\beta=\log_2(1/F)$)

### S42941 (Description)

- "Same as $a^*\le16$, then $f^*(d)\le d^{16}$": true by S42942(4)-(5).
- "Implies S41810 with $\beta/16=0.01428>7/500$; any degree below $\beta/0.014=16.32$ would do": true. The figures are $0.0142779$ and $16.3176$.
- The implications to S42940 and TE, and from S42122 and SA_T: true.
- "Weaker than both": true in the sense of "implied by both". No strict separation is known, and the sentence does not claim one. $\beta$ is again undefined here (cosmetic).

Description: fine

### Notes on the proof file (not part of any Statement)

- **Remark "extent is not multiplicative in general".** This agrees with the literature as I recall it: Heimendahl, Heinrich and Gross (arXiv:2011.11651) show that stabilizer extent is not multiplicative in general. Extent is known to be multiplicative for products of states on at most 3 qubits (Bravyi et al., 2019).
  - The README dates the citation "Quantum 2021". I believe the paper appeared in J. Math. Phys. (2022); check the venue.
  - The README also says it is "now cited in the Remarks", but the Remarks of `README.md#01-capture-exponent` give no citation. Add it.
  - The inference drawn is sound. Supermultiplicativity of $\mathcal S_{\rm opt}$ would need $\xi(v\otimes w)\ge\xi(v)\xi(w)$, which fails in general. So there is no analogue of A(4) for S42120 on record.
- **Remark "known upper bounds on $\chi_\delta$ give only $a^*\ge1$".** Correct. Sparsification gives $\chi_\delta\le O(\delta^{-2})F^{-m}$, since $\xi(T)=1/F$, and against A(6) this forces only $a^*\ge1$.
- **A(1), $f^*(2)\ge2$.** It could note that S41819(1) makes this an equality.
