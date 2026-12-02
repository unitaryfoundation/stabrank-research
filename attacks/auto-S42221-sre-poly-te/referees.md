# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee

## Referee report: S42222, S42223, S42224 (and the Description of S42221)

Referee: fresh-context referee agent, 2026-12-02. Proof file checked:
`attacks/auto-S42221-sre-poly-te/README.md#01-lipschitz-and-te`. Every step was re-derived
by hand; no step was taken on trust from the proof file.

### Verdict per card

- **S42222** (lemma, $\Psi_q$ is $4q$-Lipschitz): **Correct.**
- **S42223** (reduction S42221 $\Rightarrow$ S41583 with $B=2$): **Correct.**
- **S42224** (reduction S42120 $\Rightarrow$ S42221 with degree $4C$): **Correct with minor
  fixes.** The mathematics is right. The frontmatter lists the open conjecture S39565 in `uses`,
  which makes the card's effective status `stated` (Issue 1).
- **S42221** (question, Description only): no false claim. There is one premature wording,
  "refereed chain" (Issue 2), and one optional sharpening (Issue 3).

### Checks performed

#### S42222 (Lemma 1)

1. *Setting.* $P_{a,b}=i^{a\cdot b}X^aZ^b$ is Hermitian:
   $(X^aZ^b)^\dagger=(-1)^{a\cdot b}X^aZ^b$ and $\overline{i^{a\cdot b}}(-1)^{a\cdot b}=i^{a\cdot b}$.
   So $x_P=\langle v|P|v\rangle\in[-1,1]$ is real. The $4^n$ operators satisfy
   $\mathrm{tr}(PQ)=2^n\delta_{PQ}$ and form a basis of all $2^n\times2^n$ matrices.
2. *Mean value step.* For $s,t\in[0,1]$ and real $q\ge1$, the function $u\mapsto u^{2q}$ is
   $C^1$ on $[0,1]$, so $|s^{2q}-t^{2q}|=2q\,\theta^{2q-1}|s-t|$ for some $\theta$ between $s$
   and $t$. Then $\theta^{2q-1}\le\max(s,t)^{2q-1}\le\max(s,t)$, because $2q-1\ge1$ and
   $\max\le1$. Also $\max(s,t)\le\sqrt{s^2+t^2}$ and $\big||x|-|y|\big|\le|x-y|$. This gives
   (a) exactly.
3. *Cauchy-Schwarz.* $\sum_P\sqrt{x_P^2+y_P^2}\,|x_P-y_P|\le(\sum_P(x_P^2+y_P^2))^{1/2}
   (\sum_P(x_P-y_P)^2)^{1/2}$. Correct.
4. *Parseval.* The matrices $\{2^{-n/2}P\}$ are an orthonormal basis for the Hilbert-Schmidt
   inner product. So $\sum_P|\mathrm{tr}(PX)|^2=2^n\mathrm{tr}(X^\dagger X)$, which is
   $2^n\mathrm{tr}X^2$ for Hermitian $X$. With $\mathrm{tr}\rho^2=\mathrm{tr}\sigma^2=1$:
   $\sum(x_P^2+y_P^2)=2^{n+1}$ and $\sum(x_P-y_P)^2=2^n\|\rho-\sigma\|_2^2$. Correct.
5. *Projector distance.* $\|\rho-\sigma\|_2^2=2-2a^2$ with $a=|\langle v|w\rangle|\in[0,1]$.
   Then $2-2a^2=2(1-a)(1+a)\le4(1-a)\le4(1-\mathrm{Re}\langle v|w\rangle)=2\|v-w\|^2$, because
   $\|v-w\|^2=2-2\mathrm{Re}\langle v|w\rangle$ for unit vectors. So
   $\|\rho-\sigma\|_2\le\sqrt2\|v-w\|$. Correct.
6. *Constant.* $2^{-n}\cdot2q\cdot2^{(n+1)/2}\cdot2^{n/2}\cdot\sqrt2\|v-w\|=4q\|v-w\|$. The powers
   of $2^n$ cancel exactly, so the constant does not depend on $n$. The Statement (every
   $n\ge1$, real $q\ge1$, unit $v,w$) is exactly what is proved.

Remark, not an issue: $\Psi_q$ is invariant under phases, so the bound also holds with
$\min_\theta\|v-e^{i\theta}w\|$. Nothing downstream needs this.

#### S42223 (Theorem 2)

1. *Definitions (S0040).* $\chi_\epsilon(\psi)=\min\{M:\mathrm{cap}_M(\psi)\ge1-\epsilon^2\}$,
   where $\mathrm{cap}_M$ is the maximum of $\|P_S\psi\|^2$ over sets $S$ of $M$ stabilizer
   states. At $\epsilon=2^{-2m}$ the number $M$ is finite, and some set $S$ of $M$ stabilizer
   states has $\|P_ST^{\otimes m}\|^2\ge1-2^{-4m}>0$. So $v=P_ST/\|P_ST\|$ is well defined.
2. *The projection $v$.* $v\in\mathrm{span}\,S$, so $v$ is a combination of the $M$ states and
   $1\le\chi(v)\le M$. Also
   $\langle v|T^{\otimes m}\rangle=\langle P_ST|T\rangle/\|P_ST\|=\|P_ST\|^2/\|P_ST\|=\|P_ST\|$,
   which is real and positive. Then
   $\|v-T^{\otimes m}\|^2=2-2\|P_ST\|\le2-2\sqrt{1-\epsilon^2}=2\epsilon^2/(1+\sqrt{1-\epsilon^2})
   \le2\epsilon^2$. So $\|v-T^{\otimes m}\|\le\sqrt2\,\epsilon$. Correct.
3. *Lipschitz step.* By S42222 at $q=2$ (constant 8), and with
   $\Psi_2(T^{\otimes m})=(\frac12+\frac14)^m=(\frac34)^m$ (S41400(1)):
   $\Psi_2(v)\le(\frac34)^m+8\sqrt2\cdot2^{-2m}$. Since $\frac14\le\frac34$, this is at most
   $(1+8\sqrt2)(\frac34)^m$, and $1+8\sqrt2=12.3137<13$. Also $2^{-\lambda m}=(\frac34)^m$ for
   $\lambda=\log_2\frac43=0.41504$. Correct.
4. *Using the hypothesis.* $v$ is a unit vector on $m$ qubits, and $C>0$ with $\chi(v)\le M$
   gives $\chi(v)^{-C}\ge M^{-C}$. So $A^{-1}M^{-C}\le\Psi_2(v)<13\cdot2^{-\lambda m}$, which
   gives $M>(13A)^{-1/C}2^{\lambda m/C}$. Correct.
5. *Large $m$.* $m\ge m_0=\lceil2\log_2(13A)/\lambda\rceil$ gives $\log_2(13A)\le\lambda m/2$,
   which is equivalent to $(13A)^{-1/C}\ge2^{-\lambda m/(2C)}$. So
   $M>2^{\lambda m/(2C)}\ge2^{c'm}$, because $c'\le\lambda/(2C)$. Correct.
6. *Small $m$.* $A\ge1$ gives $m_0\ge\lceil2\log_213/\lambda\rceil=\lceil17.83\rceil=18$. If
   $M=1$, a single stabilizer state $s$ would have $|\langle s|T^{\otimes m}\rangle|^2\ge
   1-2^{-4m}\ge\frac{15}{16}$. I could not open the card S4550 (no directory listing was
   available in this session). Its content as used here, $|\langle s|T^{\otimes m}\rangle|^2\le
   \cos^{2m}\frac\pi8$, is used in the same way by S42121, which two referees checked. I also
   checked the weaker fact needed here, $F(T^{\otimes m})\le F(T)=\cos^2\frac\pi8$, from first
   principles. For an $m$-qubit stabilizer state $s$, the reduced state on qubit 1 is either
   pure, and then a one-qubit stabilizer state, or $I/2$. If it is pure, then
   $s=s_1\otimes s'$ and $|\langle s|T^{\otimes m}\rangle|^2\le|\langle s_1|T\rangle|^2\le
   \cos^2\frac\pi8$. If it is $I/2$, then $|\langle s|T\otimes\phi\rangle|^2\le\langle T|\rho_1
   |T\rangle=\frac12$ for every unit $\phi$. Either way the overlap is at most $0.8536<\frac{15}
   {16}$, so $M\ge2$. And $2\ge2^{m/m_0}\ge2^{c'm}$, since $m<m_0$ and $c'\le1/m_0$. Correct.
7. *Matching S41583.* The Statement of S41583 asks for constants $B>0$ and $c'>0$ with
   $\chi_{2^{-Bm}}(T^{\otimes m})\ge2^{c'm}$ for every $m\ge1$. The theorem gives $B=2$ and
   $c'=\min(\lambda/(2C),1/m_0)>0$ for every $m\ge1$ (both cases together cover all $m$). The
   quantifiers match, and the constants depend only on $A$ and $C$.
8. *Description and downstream claim.* By S41584 (refereed), TE gives
   $\chi_\delta(T^{\otimes n})\ge n^K$ for every $\delta\le\frac14$, every $K$ and
   $n\ge n_0$. That is S41800 at $\delta=\frac14$ with any $\epsilon$. The claim is right. The
   `uses` list (S0001, S0040, S4550, S41400, S42222) covers every ingredient, and none of
   these cards is open.

#### S42224 (Proposition 3)

1. *$\mathcal S_{\rm opt}$.* Both S39565 and S42120 define $\mathcal S_{\rm opt}(k)=\sup\{\xi(v)/
   \|v\|^2:\chi(v)\le k\}$, and the definitions are identical. For unit $f$ with $k=\chi(f)$
   (finite and at least 1), $\xi(f)\le\mathcal S_{\rm opt}(k)\le Ak^C$. Correct.
2. *S41480(3).* For every unit $|f\rangle=\sum_{j=1}^sc_j|\phi_j\rangle$, the card gives
   $\Psi_q\ge F_S^{2q}\ge\xi^{-2q}$. Every unit $f$ has such a decomposition with $s=\chi(f)$,
   and the middle inequality is $F_S\ge\xi^{-1}$. This is the standard bound: with
   $f=\sum c_j\phi_j$ and $\|c\|_1^2=\xi$, $1=|\langle f|f\rangle|\le\sum|c_j||\langle\phi_j|f
   \rangle|\le\sqrt{\xi F_S}$. $F_S$ here is the squared overlap; see S2305, where
   $|\langle\phi,v\rangle|^2\le F_S\xi$.
3. *S41400(4) at $q=2$.* $F_S^4\le\Psi_2$. This is the same $F_S$, since S41400's Description
   points to S2305 for the fidelity.
4. *Chain.* $\Psi_2(f)\ge F_S^4\ge\xi^{-4}\ge(Ak^C)^{-4}=A^{-4}\chi(f)^{-4C}$. The constants
   $A^4\ge1$ and $4C>0$ have the form S42221 requires, so the conclusion is a positive answer
   to S42221. Correct.
5. *Bookkeeping.* `uses: [S39565, S41400, S41480]`. S39565 is an open conjecture, cited only
   for the definition of $\mathcal S_{\rm opt}$. Under the ledger README ("Effective status"),
   listing it makes S42224 effectively `stated`, and the local dossier of S42221 already shows
   S42224 as "stated (declared proved)". See Issue 1.

#### S42221 (Description claims)

1. "A positive answer gives S41583 with $B=2$ (S42223), hence S41800 with every exponent
   through S41584": true (see S42223, items 7 and 8).
2. "Implied by S42120 with degree $4C$ (S42224)": true.
3. "Best unconditional bound $\Psi_2\ge2^{-4\sqrt{2sL_s}-8}$ (S41401(1))": matches the
   Statement of S41401(1), with $L_s=\log_2(2s)$. The bound is subexponential, so it is right
   to call it that.
4. "S41166 ($2^{-Cs^\gamma}$, $\gamma<\frac12$) does not give S41583 by this route": true. The
   argument of S42223 then gives only $CM^\gamma\ge\lambda m-O(1)$, that is
   $M\ge\Omega(m^{1/\gamma})$, which is polynomial in $m$, not exponential.
5. "Any admissible degree is at least $\log_2(686/65)=3.40$": true. By S41480(2a),
   $|f_6^-\rangle^{\otimes k}$ has $\chi\le2^k=s$ and $\Psi_2=s^{-\log_2(686/65)}$. So
   $A^{-1}s^{-C}\le A^{-1}\chi^{-C}\le s^{-3.3997}$ for all $k$, which forces $C\ge3.3997$.
   The value $\log_2(686/65)=3.39970$ rounds to 3.40.
6. "$\Psi_2^{q-1}\le\Psi_q\le\Psi_2$ for $q\ge2$, so the question has the same answer for every
   fixed $q\ge2$": true. This is S41400(4) with $q_1=2$ and $q_2=q$, and $q=2$ is trivial. A
   polynomial bound for $\Psi_2$ with $(A,C)$ gives one for $\Psi_q$ with
   $(A^{q-1},C(q-1))$. Conversely, a bound for $\Psi_q$ passes to $\Psi_2\ge\Psi_q$. (The same
   holds for every $q>1$; see Issue 3.)
7. "$|\sqrt{F_S(v)}-\sqrt{F_S(w)}|\le\|v-w\|$": true. $F_S$ is the maximum over stabilizer $s$
   of $|\langle s|v\rangle|^2$ (S2305), so $\sqrt{F_S(v)}=\max_s|\langle s|v\rangle|$. Each map
   $v\mapsto|\langle s|v\rangle|$ is 1-Lipschitz, because
   $\big||\langle s|v\rangle|-|\langle s|w\rangle|\big|\le|\langle s|v-w\rangle|\le\|v-w\|$,
   and a maximum of 1-Lipschitz functions is 1-Lipschitz. "The same argument works": with
   $F_S(T^{\otimes m})=\cos^{2m}\frac\pi8$, it gives $\sqrt{F_S(v)}\le(1+\sqrt2)\cos^m\frac\pi8$,
   so the argument goes through. "A polynomial bound on $F_S$ implies the $\Psi_2$ form"
   follows from $\Psi_2\ge F_S^4$. True.
8. "Mechanism: a span capturing $T^{\otimes m}$ to error $2^{-2m}$ contains a unit vector with
   $\Psi_2=O((3/4)^m)$": true (S42223, item 3).

### Issues

1. **(Minor, bookkeeping; affects effective status.) S42224 lists the open conjecture S39565 in
   `uses`.** It is cited only for the definition of $\mathcal S_{\rm opt}$. The Statement of
   S42120, which is in `assumes`, defines the same function, and $\xi$ comes from S2301. Under
   the README rule, S42224 is effectively `stated` while this is in `uses`. Fix: in the
   frontmatter (which is not sealed), replace S39565 in `uses` with S2301, and keep S39565
   under `related`. The Statement's reference "as in S39565" is harmless, since the two
   definitions are identical, and it can stay.
2. **(Cosmetic.) S42221 Description: "on a refereed chain to the goal".** When the card was
   written, S42223 was only `proved`. The phrase becomes accurate once S42223 is refereed.
   Until then, write "on a proved chain to the goal", or update it when the status changes.
3. **(Optional sharpening, not an error.) S42221 Description, $q$-independence.** S41400(4) gives
   the same equivalence for every real $q>1$, not only $q\ge2$. For $1<q<2$: $\Psi_q\ge\Psi_2$,
   and $\Psi_q^{1/(q-1)}\le\Psi_2$. The stated range $q\ge2$ is correct as written.
4. **(Note, no change needed.) S4550 was not opened.** The card file could not be located
   without a directory listing in this session. The fact used, that a stabilizer state has
   squared overlap at most $\cos^2\frac\pi8<\frac{15}{16}$ with $T^{\otimes m}$, was checked
   independently (S42223, item 6). S42121, which is refereed twice, uses S4550 for the same
   fact.

No gaps found. The Lipschitz constant $4q$, the bound $\|v-T^{\otimes m}\|\le\sqrt2\cdot2^{-2m}$,
the constants $13$, $m_0$ and $c'$, the small-$m$ case, the match with S41583's quantifiers, and
the chain in S42224 all check out.
