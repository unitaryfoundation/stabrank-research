# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s42220-a

## Referee report on S42220 (referee A)

Card: `ledger/cards/S42220-reduction-SRE-poly-gives-c-T-at-least-0.014.md`.
Proof: `attacks/auto-S42219-sre-polynomial/README.md#01-reduction`, Theorem A, Corollary B, Remarks 1-5.
Referee: independent agent, 2026-12-02. Not the prover.

### Verdict

**Correct.** Theorem A and Corollary B are proved as written, the statement of S42220 matches
them, and S42219 together with S42220(2) gives exactly the second ("equivalently") form of the
goal S41810, $\chi(|T\rangle^{\otimes n})\ge2^{7n/500}$ for every $n\ge1$. All numerical constants were
recomputed and are right. The issues below are wording and citation points in Remark 3 and in
the Description of S42219; none touches the statement or the proof of S42220.

### Checks performed

1. *Definition of $\Psi_q$.* The note's $\Psi_q(f)=2^{-n}\sum_{a,b}|\langle f|X^aZ^b|f\rangle|^{2q}$ is the
   definition of S41400 (the phase $i^{a\cdot b}$ there does not change absolute values). For unit
   $f$ and $q=1$, Parseval gives $\Psi_1\equiv1$, so $\lambda_1=0$ and $q>1$ is the right range.
2. *Multiplicativity.* The $(n+m)$-qubit operators $X^{(a,a')}Z^{(b,b')}$ are exactly
   $X^aZ^b\otimes X^{a'}Z^{b'}$, expectations factor on $f\otimes g$, $|xy|^{2q}=|x|^{2q}|y|^{2q}$, and
   $2^{-(n+m)}=2^{-n}2^{-m}$, so the double sum factors. Correct (also S41400(1)).
3. *$\Psi_q(T)$, computed afresh.* The Bloch vector of $|T\rangle$ is
   $(\langle X\rangle,\langle Y\rangle,\langle Z\rangle)=(\cos\frac\pi4,\sin\frac\pi4,0)$. The four
   one-qubit operators are $I,Z,X,XZ=-iY$, with $|\langle\cdot\rangle|=1,0,2^{-1/2},2^{-1/2}$. Hence
   $\Psi_q(T)=\frac12(1+0+2^{-q}+2^{-q})=\frac12+2^{-q}$, and $\lambda_q=-\log_2(\frac12+2^{-q})
   =\log_2\frac2{1+2^{1-q}}$ (the two forms in the note agree). $\Psi_2(T)=\frac34$,
   $\Psi_4(T)=\frac9{16}$; with item 2, $\Psi_q(T^{\otimes N})=2^{-\lambda_qN}$.
4. *Step 1 of Theorem A.* From $2^{-\lambda_qN}\ge A^{-1}\chi^{-C}$ with $\chi\ge1$, $C>0$:
   $\chi^C\ge A^{-1}2^{\lambda_qN}$, so $\chi\ge A^{-1/C}2^{\lambda_qN/C}$. Correct; only the
   hypothesis at $f=T^{\otimes N}$ is used.
5. *Step 2 (tensor-power removal of $A$).* $\chi(T^{\otimes mn})\le\chi(T^{\otimes n})^m$ holds because
   a tensor product of stabilizer states is a stabilizer state, so the product of two optimal
   decompositions is a decomposition with $r_1r_2$ terms. With $\rho=2^{\lambda_qn/C}/r$:
   $r^m\ge A^{-1/C}2^{\lambda_qmn/C}$ gives $\rho^m\le A^{1/C}$ for all $m$, impossible if $\rho>1$.
   So $\rho\le1$. Correct, and the same argument as S42123.
6. *Corollary B constants.* $\lambda_2=\log_2(4/3)=0.4150375$; $\lambda_2/29=0.0143116>0.014=7/500$.
   So $\chi(T^{\otimes n})\ge2^{\lambda_2n/29}\ge2^{7n/500}$ for every $n\ge1$. The hypothesis of
   Theorem A at $q=2$, $C=29$ is word for word the statement of S42219.
7. *Match with S41810.* S41810 asks for $c_T\ge7/500$, "equivalently" $\chi(T^{\otimes n})\ge2^{7n/500}$
   for every integer $n\ge1$. S42220(2) proves the latter form verbatim, for all $n$, with no
   additive or multiplicative loss; any reading of $c_T$ as a liminf or infimum of
   $\frac1n\log_2\chi(T^{\otimes n})$ follows. The front matter `assumes: [S42219]`,
   `concludes: [S41810]` is right.
8. *Card text.* S42220(1) states Theorem A with the same quantifiers ($q>1$, $A\ge1$, $C>0$, all
   $n$, all unit $f$). The Description's numbers ($0.014311$, thresholds $29.64$, $59.29$) are right.
   `uses: [S0001, S41400]` covers the inputs; submultiplicativity of $\chi$ is elementary.

### Issues

1. *(minor, wording; Remark 3 and S42219 Description)* "The two targets are incomparable as
   stated" claims more than is shown. Remark 3 proves only that the fidelity route turns S42122
   into degree 64, not 29, and observes that nothing in the note gives S42122 from S42219. No
   non-implication is proved. Suggested text: "neither is known to imply the other". The
   Description of S42219 is not immutable, so this can be fixed in place.
2. *(cosmetic, citation; S42219 Description)* "through $\Psi_2\ge F^4\ge\xi^{-4}$ ([[S41400]](4))":
   S41400(4) gives only $\Psi_2\ge F_S^4$. The step $F_S\ge\xi^{-1}$ is S41480(3) (or the two-line
   argument of Remark 3). Cite both.
3. *(cosmetic; S42219 Description)* "$\Psi_2$ is an explicit degree-4 polynomial of $f$": it is
   $2^n\|P_{\mathcal B_n}f^{\otimes4}\|^2$, of degree 4 in $f$ and 4 in $\bar f$ (degree 8 over the
   reals). Say "degree $(4,4)$" or "a quadratic form in $f^{\otimes4}$".
4. *(cosmetic; S42219 Description, "Not refuted")* The threshold "rank around 40" is right under
   its implicit assumptions, and I recomputed it: a refutation from $g^{\otimes k}$ that bounds
   $\chi(g^{\otimes k})\le\chi(g)^k=r^k$ needs $\Psi_2(g)<r^{-29}$, while
   $\Psi_2(g)\ge F_S^4\ge\xi^{-4}\ge(2^r-1)^{-4}$ (S2301(2), S41480(3)). That forces
   $4\log_2(2^r-1)>29\log_2r$, which first holds at $r=39$ ($156>153.3$; at $r=38$, $152<152.2$).
   The sentence should say that it assumes the trivial bound $r^k$ on the tensor-power ranks. If
   $\chi(g^{\otimes k})$ grows more slowly than $r^k$, the count does not apply as written.
   This is not used by S42220.
5. *(observation, no fix)* Theorem A uses the hypothesis only at $f=T^{\otimes N}$. Restricted to
   those $f$, the hypothesis is the goal itself up to the constant $A$. So S42220 is a correct
   reduction, but all of S42219's content beyond the goal is in its universality over $f$. This
   is how the conjecture should be read, not a defect.

### Remarks checked

1. *Remark 1 (thresholds).* Correct. Theorem A gives $\chi(T^{\otimes n})\ge2^{\lambda_qn/C}$, and
   $\lambda_q/C\ge0.014$ iff $C\le\lambda_q/0.014$. $\lambda_2/0.014=29.6455$;
   $\lambda_4=\log_2\frac{16}9=4-2\log_23=0.830075$ and $\lambda_4/0.014=59.2911$. The card's
   "$C\le29.64$" and "$C\le59.29$" round down, which is the safe direction. "29 is the largest
   integer" (S42219) is right.
2. *Remark 2 (floor).* Correct. $|f_6^-\rangle^{\otimes k}$ is a unit vector with $\chi\le2^k$ and
   $\Psi_2=(65/686)^k$ (S41480(2a), refereed; multiplicativity). The hypothesis gives
   $(65/686)^k\ge A^{-1}\chi^{-C}\ge A^{-1}2^{-Ck}$ for all $k$, hence $C\ge\log_2(686/65)$.
   Recomputed: $686/65=10.553846$, $\ln=2.356490$, $\log_2=3.399697$. The order-$q$ floor
   $C\ge2q-1$ follows the same way from $\Psi_q^{\min}(2^k)\le2^{k(1-2q)}$ (S41480(1), $q>1$): the
   hypothesis gives $\Psi_q^{\min}(s)\ge A^{-1}s^{-C}$. Windows $[3.40,29.6]$ at $q=2$ and $[7,59.3]$
   at $q=4$ are right; 7 is a proven floor, not claimed to be the best one at $q=4$. Closing point:
   $2q-1=\lambda_q/0.014$ with $\lambda_q\to1$ gives $q\approx36.2$ ($\lambda_{36}/0.014=71.43$
   against $2q-1=71$ at $q=36$, $73$ at $q=37$). "Near $q=36$" is right.
3. *Remark 3 (S42122 via fidelity).* The computation is correct. With $\sum_i|c_i|=\sqrt{\xi(f)}$
   (the minimum is attained, the stabilizer set being finite) and $|\langle f|s_i\rangle|\le\sqrt{F}$,
   $F=\max_s|\langle f|s\rangle|^2$: $1\le\sqrt{\xi F}$, so $F\ge1/\xi$. Independently,
   $\Psi_2\ge F^4$ holds: summing only over the $2^n$ signed stabilizers of the best $s$ and using
   Jensen gives $\Psi_q\ge(2^{-n}\sum_{P\in S}\pm\langle f|P|f\rangle)^{2q}=|\langle f|s\rangle|^{4q}=F^{2q}$.
   Then S42122 ($\xi\le Ak^{16}$) gives $\Psi_2\ge A^{-4}\chi^{-64}$, degree $64>29.6$, which does not
   reach the goal. Only the closing word "incomparable" overclaims (Issue 1).
4. *Remark 4 (orders).* Correct. S41400(4) with $q_1=2$, $q_2=4$ gives exponent
   $(4-1)/(2-1)=3$: $\Psi_2^3\le\Psi_4\le\Psi_2$ (checked on $T$: $0.4219\le0.5625\le0.75$; re-derived
   by Jensen for $Y=|\langle P\rangle|^2$ under $p(P)=2^{-n}Y$, with $Y\le1$ for the upper bound). So
   degree $C$ at $q=4$ gives degree $C$ at $q=2$, and degree $C$ at $q=2$ gives degree $3C$ (with
   constant $A^3$) at $q=4$. This is consistent with Remark 1: going through $q=4$ needs
   $3C\le59.29$, i.e. $C\le19.76$, so $q=2$ is the better order for the reduction.
5. *Remark 5.* It quotes S41401(1) exactly; the bound $2^{-4\sqrt{2sL_s}-8}$ is subexponential
   and not polynomial in $s$. Correct.

The Description of S42219 relies on Remarks 2 and 3. Its numbers ($3.3997$, $29.6$, $0.01431$,
degree 64, $\log_2\xi(T)=\log_2(4-2\sqrt2)=0.2284$) are all right; see Issues 1-4 for wording.

# 03-referee-s42220-b

## Referee report on S42220 (second referee, b)

Referee: independent agent, fresh context, 2026-12-02. Card:
`ledger/cards/S42220-reduction-SRE-poly-gives-c-T-at-least-0.014.md`; proof:
`attacks/auto-S42219-sre-polynomial/README.md#01-reduction`. Assumes S42219, concludes S41810.

### Verdict

**Correct.** Both parts of the Statement of S42220 hold, and the proof (Theorem A, Corollary B) is
complete: Part 2 gives exactly $\chi(|T\rangle^{\otimes n})\ge2^{7n/500}$ for every $n\ge1$, which
is the Statement of S41810. No fix to the Statement, the proof or the card's Description is needed.

The issues below concern the Remarks of `README.md#01-reduction` and the Description of S42219, not
S42220. One of them (Issue 1) is a real error in S42219's "Not refuted" paragraph and should be
corrected before S42219 is cited for how plausible it is.

### Checks performed

**(a) Definition and multiplicativity.** $\Psi_q(f)=2^{-n}\sum_{a,b\in\mathbb F_2^n}
|\langle f|X^aZ^b|f\rangle|^{2q}$, as in S41400 (the phase $i^{a\cdot b}$ there does not change the
modulus). The $4^{n+m}$ Paulis on $n+m$ qubits are $X^{(a,a')}Z^{(b,b')}=X^aZ^b\otimes
X^{a'}Z^{b'}$, the expectation in $f\otimes g$ factors, the modulus to the power $2q$ factors, and
$2^{-(n+m)}=2^{-n}2^{-m}$, so the double sum factors: $\Psi_q(f\otimes g)=\Psi_q(f)\Psi_q(g)$.
Sanity: a stabilizer state has $2^n$ Paulis of modulus 1 and the rest 0, so $\Psi_q=1$.

**(b) $\Psi_q(|T\rangle)$.** With $|T\rangle=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$:
$\langle X\rangle=\frac12(e^{i\pi/4}+e^{-i\pi/4})=\cos\frac\pi4=2^{-1/2}$,
$\langle Y\rangle=\sin\frac\pi4=2^{-1/2}$, $\langle Z\rangle=0$, and $XZ=-iY$ has modulus
$2^{-1/2}$. So $\Psi_q(T)=\frac12(1+0+2^{-q}+2^{-q})=\frac12+2^{-q}$; $\Psi_2(T)=\frac34$,
$\Psi_4(T)=\frac9{16}$. By (a), $\Psi_q(T^{\otimes N})=2^{-\lambda_qN}$ with
$\lambda_q=-\log_2(\frac12+2^{-q})=\log_2\frac2{1+2^{1-q}}$ (the two forms agree);
$\lambda_2=2-\log_23=0.4150375$, $\lambda_4=\log_2\frac{16}9=0.8300750=2\lambda_2$.

**(c) Theorem A, including removal of $A$.** Step 1: the hypothesis at the unit vector
$f=T^{\otimes N}$ gives $2^{-\lambda_qN}\ge A^{-1}\chi^{-C}$, so $\chi(T^{\otimes N})^C\ge
A^{-1}2^{\lambda_qN}$ and, as $C>0$, $\chi(T^{\otimes N})\ge A^{-1/C}2^{\lambda_qN/C}$. Step 2:
fix $n$, $r=\chi(T^{\otimes n})\ge1$. A tensor product of stabilizer states is a stabilizer state,
so multiplying out $m$ optimal decompositions gives $\chi(T^{\otimes mn})\le r^m$. With Step 1 at
$N=mn$: $r^m\ge A^{-1/C}2^{\lambda_qmn/C}$, i.e. $\rho^m\le A^{1/C}$ for
$\rho=2^{\lambda_qn/C}/r$ and all $m\ge1$. If $\rho>1$ the left side is unbounded; so $\rho\le1$,
i.e. $\chi(T^{\otimes n})\ge2^{\lambda_qn/C}$ with no constant. The argument is the same as the
refereed S42123. $q>1$ is used only to make $\lambda_q>0$ (at $q=1$, $\Psi_1\equiv1$ and
$\lambda_1=0$, so the statement is empty but true). $A\ge1$ is not needed; $A>0$ suffices.

**(d) Arithmetic and match with S41810.** $\lambda_2/29=0.4150375/29=0.0143116>0.014=7/500$
(since $29\cdot0.014=0.406<0.41504$). Hence $2^{\lambda_2n/29}\ge2^{7n/500}$ for every $n\ge1$,
which is word for word the "equivalently" form of S41810's Statement. Thresholds:
$\lambda_2/0.014=29.6455$ and $\lambda_4/0.014=59.2911$, so the card's "$C\le29.64$" and
"$C\le59.29$" are correct (rounded down). S42219's hypothesis is exactly Part 1's hypothesis at
$q=2$, $C=29$ (all $n\ge1$, all unit $f$, $A\ge1$), so Part 2 follows from Part 1.

**Observation (not an issue).** The proof uses the hypothesis only at $f=T^{\otimes N}$. Conversely
S42219 restricted to $T$-powers says $\chi(T^{\otimes N})\ge A^{-1/29}2^{\lambda_2N/29}$, which by
Step 2 is equivalent to $c_T\ge\lambda_2/29=0.014312$. So the $T$-power instance of S42219 is
the goal with a slightly larger constant; S42219 is only useful as a route through general
states. This is the same situation as S42122/S42123 and is no defect of the reduction.

### Issues

1. **(Moderate; S42219 Description, not S42220.)** The "Not refuted" paragraph of S42219 says
   that since rank-2 states have $\Psi_2\ge3^{-4}$, "a tensor-power refutation needs a base state of
   rank around 40 or more". This silently assumes $\chi(g^{\otimes k})=\chi(g)^k$. Rank is only
   submultiplicative, and a tensor-power refutation from base $g$ needs
   $\log_2\Psi_2(g)^{-1}>29\,c_g$ with $c_g=\lim_k k^{-1}\log_2\chi(g^{\otimes k})$, not
   $>29\log_2\chi(g)$. The rank-2 base $g=|T\rangle$ has $\log_2\Psi_2(T)^{-1}=\lambda_2=0.415$,
   so $T^{\otimes k}$ refutes S42219 exactly when $c_T<\lambda_2/29=0.01431$. That is open: the
   best proved bound is $c_T>0.0134620017$ (S41816), below $0.01431$. So rank-2 tensor powers are
   not excluded, and the most natural candidate refutation is the goal itself. Suggested fix:
   replace the sentence by "a tensor-power refutation from a base $g$ needs
   $\log_2\Psi_2(g)^{-1}>29c_g$; for rank-2 bases ($\Psi_2\ge3^{-4}$) this needs $c_g<0.219$, and
   for $g=T$ it is equivalent to $c_T<0.01431$, which is open." (Even with $\chi(g^{\otimes
   k})=s^k$ the threshold "around 40" comes from $\xi\le2^s-1$ of S2301(2), and S41401(1) pushes
   it to about 155; neither is stated in the card.)
2. **(Minor; Remark 3 of `README.md#01-reduction`.)** "an optimal decomposition $f=\sum_ic_is_i$" must be
   an extent-optimal one ($\|c\|_1^2=\xi(f)$), not a rank-optimal one, for
   $\sum_i|c_i|\le\sqrt{\xi}$ to hold. The inequality $F\ge1/\xi$ is already carded as
   S41480(3) ($\Psi_q\ge F_S^{2q}\ge\xi^{-2q}$) and can be cited.
3. **(Minor; citation in S42219's Description.)** "$\Psi_2\ge F^4\ge\xi^{-4}$ ([[S41400]](4))":
   S41400(4) gives only $F_S^{4}\le\Psi_2$; the step $F\ge\xi^{-1}$ is S41480(3) (or Remark 3).
4. **(Minor; wording.)** "The two targets are incomparable as stated" (Remark 3 and S42219) should
   read "neither is known to imply the other"; no separation is proved.
5. **(Cosmetic.)** S42220 has `uses: [S0001, S41400]`; the submultiplicativity step is elementary
   and S42123 is cited in the Description only, which is fine. Part 1 does not need $A\ge1$.

### Remarks checked

- **Remark 1 (thresholds).** Checked in (d): $29.6455$ at $q=2$, $59.2911$ at $q=4$. Correct.
- **Remark 2 (floor $\log_2(686/65)$).** Recomputed S41480(2) at $r=6$ from its closed formula:
  $2^{-r/2}=\frac18$; terms $\frac1{64}$, $2\cdot\frac{63}{64}(\frac37)^4=\frac{5103}{76832}$,
  $\frac{(63/64)(31/32)}{2^7(7/8)^4}=\frac{1953}{153664}$; sum $\frac{2401+10206+1953}{153664}
  =\frac{14560}{153664}=\frac{65}{686}$. Sanity check of the formula at $r=2$: it gives
  $\frac14+0+\frac34=1$, and indeed $|00\rangle-|{+}{+}\rangle=\frac12\sum_x(-1)^{x_1\vee
  x_2}|x\rangle$ is a stabilizer state. With $\chi(f_6^{-\otimes k})\le2^k$ (submultiplicativity)
  and multiplicativity of $\Psi_2$: $A^{-1}2^{-Ck}\le A^{-1}\chi^{-C}\le(65/686)^k$ for all $k$
  forces $2^C\ge686/65$, i.e. $C\ge\log_2(686/65)=3.3997$. Correct. The order-$q$ floor $C\ge2q-1$
  from $\Psi_q^{\min}(2^k)\le2^{k(1-2q)}$ (S41480(1)) is correct by the same argument; it gives
  $C\ge3$ at $q=2$ (weaker) and $C\ge7$ at $q=4$. "Closes near $q=36$": $2q-1=\lambda_q/0.014$
  with $\lambda_q\to1$ gives $q\approx36.2$. Correct. The windows are between the known floors and
  the thresholds; they are not proved optimal floors.
- **Remark 3 ($F\ge1/\xi$, degree 64).** With $F=\mathrm{cap}_1$ the squared overlap (S0040) and an
  extent-optimal decomposition: $1=\langle f|f\rangle\le\sum_i|c_i||\langle f|s_i\rangle|\le
  \|c\|_1\sqrt F=\sqrt{\xi F}$. So $F\ge\xi^{-1}$ (see Issue 2). With $\Psi_2\ge F^4$ (S41400(4) at
  $q=2$; directly: Hölder over the $2^n$ Paulis of a stabilizer group $S$ of $s$ gives
  $2^{-n}\sum_{P\in S}|\langle P\rangle|^{4}\ge|\langle s|f\rangle|^{8}=F^4$) and S42122's
  $\xi\le A\chi^{16}$: $\Psi_2\ge A^{-4}\chi^{-64}$. Degree 64 is correct and exceeds 29.6, so
  S42122 does not give S42219 by this route. Correct (wording: Issue 4).
- **Remark 4 ($\Psi_2$ versus $\Psi_4$).** Put $p(P)=2^{-n}|\langle P\rangle|^2$, a probability
  distribution (Parseval), and $Y=2^np(P)\in[0,1]$; then $\Psi_q=\mathbb E_p[Y^{q-1}]$. So
  $\Psi_4=\mathbb E Y^3\le\mathbb EY=\Psi_2$ and $\Psi_4\ge(\mathbb EY)^3=\Psi_2^3$ (Jensen), as in
  S41400(4) with $(q_2-1)/(q_1-1)=3$. Hence degree $C$ at $q=4$ gives degree $C$ at $q=2$, and
  degree $C$ at $q=2$ gives $\Psi_4\ge A^{-3}\chi^{-3C}$, degree $3C$ at $q=4$. Correct.
- **Remark 5.** Matches S41401(1) verbatim: $\Psi_2\ge2^{-4\sqrt{2sL_s}-8}$, $L_s=\log_2(2s)$.
- **S42219: rank-2 states have $\Psi_2\ge3^{-4}$.** S2301(2) gives $\xi\le(2^k-1)\|v\|^2$, so
  $\xi\le3$ at rank 2; then $\Psi_2\ge F^4\ge\xi^{-4}\ge3^{-4}$. Correct. The conclusion drawn from
  it in S42219 is not (Issue 1).
- **S42219: $\log_2\xi(T)=0.228$.** $\xi(T)=1/F(T)=1/\cos^2(\pi/8)=4-2\sqrt2=1.1716$,
  $\log_2=0.2284$, matching S42122's threshold $16.317$. Correct.
