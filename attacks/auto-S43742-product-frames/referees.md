# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 03-referee-s44100

## 03 Referee report on S44100 (quasi-polynomial frames for block-product lists)

Referee: independent agent, 2026-12-03. Read: the card S44100, its proof `README.md#01-qp-frames`, and the
cards S0001, S2301, S40887, S43860 (statement of S43860 taken as given). No other card, attack or
git history was read.

### Verdict

**Correct.** Every claim of the `## Statement` follows from the proof in `README.md#01-qp-frames`, with the
constants as stated. No required issue; the optional issues below are presentation only.

### Checked

1. **(F1).** For unit stabilizer states $a,a'$ on $m$ qubits, either some Pauli lies in the group
   of $a$ with one sign and in that of $a'$ with the other (overlap $0$), or
   $|\langle a|a'\rangle|=2^{-s/2}$ with $2^{m-s}$ the order of the common (sign-consistent)
   subgroup. $s=0$ means equal groups with equal signs, i.e. proportional states. So
   non-proportional letters have $|\langle w|w'\rangle|\le2^{-1/2}$. Correct.
2. **Active sets.** Proportionality is an equivalence relation on nonzero vectors, so outside $A_g$
   every member's letter is proportional to that of $r_g$ directly from the definition (no
   invariant needed), and $E(g,h)$ does not depend on the choice of references.
3. **Merge identity.** Blocks of $A_g$ (resp. $A_h$) already carry a non-proportional pair inside
   $g$ (resp. $h$). Outside $A_g\cup A_h$ the members of $g\cup h$ carry only the letters of $r_g$
   and $r_h$ up to scalars, so a non-proportional pair exists exactly on $E(g,h)$. Hence
   $A_{g\cup h}=A_g\cup A_h\cup E(g,h)$, and with $e(g,h)\le M-1$ and disjoint $g,h$:
   $|A_{g\cup h}|\le(|g|-1+|h|-1+1)(M-1)=(|g\cup h|-1)(M-1)$. Singletons have $A=\emptyset$.
   At most $k-1$ merges; the loop stops exactly when $e(g,h)\ge M$ for all final $g\ne h$.
4. **Factorisation.** $\phi_i=\omega_i\beta_i\otimes\rho_g$ with $\beta_i$ the tensor of the letters on
   $A_g$; $m_g\le b|A_g|\le b(k-1)(M-1)<bkM$. S43860 applies to the list $(\beta_i)_{i\in g}$ for
   the partition $A_g$ of these $m_g$ qubits (including $m_g=0$), giving an orthonormal
   block-product family of size $\le\sum_{i\le\min(d,m_g)}\binom{m_g}i$, $d=d_b(|g|)\le d_b(k)$.
5. **Binomial step.** $\binom mi\le m^i\le\binom di m^i$ for $i\le d$, so
   $\sum_{i\le d}\binom mi\le(m+1)^d$ (also for $d=0$ and $m=0$). Hence
   $|U|\le k(bkM+1)^{d_b(k)}$, at most $k$ groups. $(\ast)$ is exactly
   $\log_2k+d_b(k)\log_2(bkM+1)\le M/2-1$.
6. **Cross overlaps.** $E(g,h)$ is defined with the final active sets and lies outside
   $A_g\cup A_h$ by definition, so there $u=x\otimes\rho_g$ carries the letters of $r_g$ and $u'$ those
   of $r_h$. Both vectors are products across the cut ($E$-blocks | rest), the inner product
   factorises, the rest factor has modulus $\le1$, and (F1) gives $\le2^{-e/2}\le2^{-M/2}$.
   In particular $U_g\cap U_h=\emptyset$, so $U$ is a genuine set.
7. **Gram.** Each $U_g$ is orthonormal and nonempty, so a row of $E'=G-I$ has at most $|U|-1$
   nonzero entries, each $\le2^{-M/2}$; for Hermitian $E'$, $\|E'\|_{\rm op}\le$ max row sum
   $\le(|U|-1)2^{-M/2}<|U|2^{-M/2}\le\frac12$. Eigenvalues in $(\frac12,\frac32)$; $U$ is independent.
8. **Consequences.** $\|v\|^2=c^*Gc>\frac12\|c\|^2$; $\xi(v)\le\|c\|_1^2\le|U|\|c\|_2^2\le2|U|\|v\|^2$
   (unit stabilizer states, extent as in S2301). With $W=\mathrm{span}\,U$, $\dim W=|U|$ and $U$ a
   normalized stabilizer basis of $W\supseteq V$, the definition in S40887 gives
   $\tau_{\rm stab}(V)\le|U|/\lambda_{\min}<2|U|$. Tensor products of stabilizer states are stabilizer.
9. **$M_b(k)$ well defined and monotone.** The right side of $(\ast)$ is $O(\log M)$, so $M_b(k)$
   exists. For $k'\le k$, $M_b(k)$ satisfies $(\ast)$ for $k'$ ($d_b$ and $\log_2$ nondecreasing),
   so $M_b(k')\le M_b(k)$; this justifies "every bound is nondecreasing in $k$" in the Reduction.
10. **Constants.** $c_b\ge6$, so $X\ge6$, $bkX\ge6$, $Y\ge\log_26=2.585$.
    $bkM^*+1\le8bkXY+bk+1\le8(bkX)^2+2bk\le10(bkX)^2$ (uses $Y\le bkX$).
    $\log_210=3.322\le3.33\le1.29Y$ (needs $Y\ge2.582$; holds, tight), so $\log_2(bkM^*+1)\le3.29Y$.
    $d_b(k)\le\ln k/(-\ln\theta_b)\le c_b\ln k=c_b\ln2\,\log_2k\le0.694X$.
    $2\log_2(2k)\le X/3$ (as $c_b\ge6$) and $X/3\le0.13XY$ (needs $Y\ge2.565$).
    Right side of $(\ast)$ at $M^*$: $\le(0.13+2\cdot0.694\cdot3.29)XY=4.697XY\le M^*$, and $M^*\ge2$.
    So $M_b(k)\le M^*$ and $\log_2|U|\le M^*/2-1\le4XY-\frac12$. This is the title's
    $2^{4c_b\log_2(2k)\log_2(bkc_b\log_2(2k))}$. For $b=1$: $c_1=2^2+2=6$, $4XY=24\log_2(2k)\log_2(6k\log_2(2k))$.
    All recomputed; correct.
11. **No $n$.** Every quantity ($M$, $m_g\le bkM$, $d_b(k)$, $|U|$, $\lambda_{\min}$) is a function of
    $b,k$ only; $n$ enters only through the partition, never through a count.
12. **Edge cases.** $k=1$: $d_b(1)=0$, $M_b(1)=2$ (equality in $(\ast)$), $U=\{\phi_1/\|\phi_1\|\}$,
    $|U|=1=2^{M/2-1}$, $G=(1)$. Repeated or proportional states: removed by the Reduction; even
    without it they merge at once ($e=0$), so the Reduction is not needed. Singleton groups and
    groups with $A_g=\emptyset$: $m_g=0$, S43860 with $n=0$ gives $\{1\}$, so $U_g=\{\rho_g\}$.
    One final group: $E'=0$. $n=0$: all states are scalars, one group, $U=\{1\}$.
13. **Card vs proof.** The `## Statement` matches the Theorem of `README.md#01-qp-frames` word for word in
    content (hypotheses, $c_b$, $M_b(k)$, both inequalities, extent, $\tau_{\rm stab}$, $b=1$ bound).

### Issues

No required issue.

1. (optional) Normalisation. "$|\omega_i|=1$" and "unit" $U_g=\{x\otimes\rho_g\}$ need unit letters.
   Say once that letters are taken as unit stabilizer states (each $\phi_i$ is then unit up to a
   scalar), or replace $|\omega_i|=1$ by $\omega_i\ne0$. The span and all bounds are unaffected.
2. (optional) (F1) wording. "the number of generators of the stabilizer group of $a$ outside the
   group of $a'$" is loose; state $s=m-\log_2|S_a\cap S_{a'}|$ for the sign-consistent common
   subgroup, with overlap $0$ when some Pauli occurs with opposite signs.
3. (optional) Reduction. "Every bound is nondecreasing in $k$" silently uses that $M_b$ is
   nondecreasing (Checked 9); add the one-line reason, or drop the Reduction, since
   non-proportionality is never used (proportional states merge in the first round).
4. (optional) Card Description, Inside a cluster: "a frame of size $(bkM+1)^{d_b(k)}$" should read
   "of size at most". The sharper $m_g\le b(k-1)(M-1)$ is also available.
5. (optional) The Description cites [[S44101]] and [[S44102]], which are in neither `uses` nor
   `related`; this referee did not read them and does not vouch for them. Check that they exist
   (the build will flag a dangling link) and consider adding them to `related`.

### Remarks

- The proof is short and each step is elementary; the only external input is the statement of
  S43860, used for lists on $m_g\le bkM$ qubits, which is within its hypotheses ($m_g\ge0$,
  the active blocks form a partition of those qubits into blocks of at most $b$ qubits).
- The constant $3.29$ is tight against $Y\ge\log_26$ (margin about $0.005$), but it holds; the
  final $4.7XY$ against $8XY$ leaves ample room, so a cleaner write-up could use $\log_2(bkM^*+1)\le4Y$
  and still close with $(0.13+2\cdot0.694\cdot4)XY\le5.69XY\le8XY$.
- Sanity check: $|0^n\rangle,|{+}^n\rangle$ with $n\ge M$ stay in separate groups and $U$ is the pair,
  cross overlap $2^{-n/2}$; with $n<M$ they merge and S43860 gives $n+1<M+1$ vectors. Both
  consistent with the theorem and with the card's remark.
- The result is a quasi-polynomial ($2^{O(c_b\log k\log(bk))}$) instance of HF, not the polynomial
  HF of S43742; the card says so correctly.

# 04-referee-s44102

## 04 Referee report on S44102 (HF_qp implies EXT_gamma)

Referee: independent agent, 2026-12-03. Files read: the card [[S44102]], its proof
`README.md#02-hf-qp`, [[S44101]], [[S39565]], [[S0001]], [[S2301]]. No other cards, attacks or history.

### Verdict

**Correct.** The Statement of S44102 is proved by `README.md#02-hf-qp`. The issues below are optional.

### Checked

1. **Definition of $\mathcal S_{\rm opt}$.** S39565 defines $\mathcal S_{\rm opt}(k)$ as the supremum of
   $\xi(v)/\|v\|^2$ over all $n\ge1$ and all nonzero $v\in(\mathbb C^2)^{\otimes n}$ with $\chi(v)\le k$.
   HF_qp (S44101) has constants $A,a$ independent of $n$ and holds for every $n\ge1$, so the bound
   obtained for a single $v$ is uniform in $n$ and in $v$. The supremum is therefore at most
   $2^{2A\log_2^a(2k)}$, which in particular is finite.
2. **Rank to span.** By S0001, $\chi(v)\le k$ means $v=\sum_{i\le r}c_i\phi_i$ with $r=\chi(v)\le k$
   and $n$-qubit stabilizer states $\phi_i$. Since $v\ne0$, $r\ge1$, so HF_qp applies with $t=r\ge1$
   (it needs $t\ge1$). Normalisation of the $\phi_i$ is irrelevant, since only their span is used.
3. **Frame expansion.** $v\in\mathrm{span}\{s_i\}\subseteq\mathrm{span}\,U$, so $v=\sum_ub_uu$.
   $U$ is nonempty because $v\ne0$. $\lambda_{\min}(G(U))\ge2^{-A\log_2^a(2t)}>0$ makes $G(U)$
   positive definite, so $U$ is linearly independent (no repeated entries) and $b$ is unique.
   With $G_{uu'}=\langle u|u'\rangle$, $\|v\|^2=b^*G(U)b\ge\lambda_{\min}\|b\|_2^2$. Correct.
4. **Extent.** S2301 writes $\xi=\Lambda_S^2$; its description uses $\Lambda_S$ as the $\ell_1$
   (atomic) norm over decompositions into stabilizer states (triangle inequality, scaled stabilizer
   states). The only property needed is $\Lambda_S(\sum_ub_uu)\le\sum_u|b_u|$ for unit stabilizer
   states $u$, which holds by definition (phases of the $u$ can be absorbed into $b_u$). So
   $\xi(v)\le\|b\|_1^2$. See Issue 1 on where $\Lambda_S$ is defined.
5. **Cauchy-Schwarz.** $\|b\|_1\le\sqrt{|U|}\,\|b\|_2$, so $\|b\|_1^2\le|U|\,\|b\|_2^2$. Correct.
6. **Exponent.** Combining 3 to 5: $\xi(v)\le|U|\,\lambda_{\min}^{-1}\|v\|^2\le
   2^{A\log_2^a(2t)}\cdot2^{A\log_2^a(2t)}\|v\|^2=2^{2A\log_2^a(2t)}\|v\|^2$. The factor $2$ is right.
7. **Monotonicity in $t$.** For $1\le t\le k$: $1\le\log_2(2t)\le\log_2(2k)$, and $x\mapsto Ax^a$ is
   increasing on $x\ge1$ for $A,a\ge1$ (indeed for any $A,a>0$). So $2^{2A\log_2^a(2t)}\le2^{2A\log_2^a(2k)}$.
8. **Polylog to $k^\gamma$.** For fixed $\gamma>0$, $f(k)=2A\log_2^a(2k)/k^\gamma$ is continuous on
   $[1,\infty)$ with $f(k)\to0$, hence bounded; $C_\gamma=\sup_{k\ge1}f(k)<\infty$ and $C_\gamma\ge f(1)=2A$.
   The case $k=1$ is covered: $\log_2\mathcal S_{\rm opt}(1)\le2A\le C_\gamma$. (Directly, $\chi(v)=1$ gives
   $\xi(v)=\|v\|^2$, so the bound is far from tight there, but nothing depends on this.)
   The argument works for real $a\ge1$, not only integer $a$.
9. **Match with S39565.** S39565 asks for some $\gamma<\frac12$ and some $C$ with
   $\log_2\mathcal S_{\rm opt}(k)\le Ck^\gamma$ for all $k\ge1$. Item 8 gives this for every
   $\gamma\in(0,\frac12)$ (e.g. $\gamma=\frac14$, $C=C_{1/4}$). Quantifiers match; the card's Statement is
   stronger than needed and is exactly what the proof gives.
10. **Side claim: HF implies HF_qp with $a=1$.** For $A\ge1$, $C\ge0$, $t\ge1$:
    $(\log_2A+C)\log_2(2t)-(\log_2A+C\log_2t)=C+\log_2A\cdot\log_2t\ge0$, so
    $At^C\le2^{(\log_2A+C)\log_2(2t)}$. Applied to $|U|$ and to $1/\lambda_{\min}$ (with the larger pair of
    constants if HF uses different ones), this gives HF_qp with $a=1$ and $A'=\log_2A+C$. See Issue 2.

### Issues

1. (optional) The proof cites S2301 for "the definition of extent", but S2301 only writes
   $\xi=\Lambda_S^2$; the definition of $\Lambda_S$ is in the card S2301 itself uses (S2300), which this
   referee was not asked to read. The step needs only $\Lambda_S(\sum b_uu)\le\|b\|_1$ for unit stabilizer
   $u$, which is the defining property of the standard $\ell_1$ stabilizer norm and is how S2301 uses it.
   Suggest naming the source of the definition (S2300) or stating this one property in the proof.
2. (optional) Side claim in `README.md#02-hf-qp`, line 12. HF_qp requires $A\ge1$, but $A'=\log_2A+C$ can be
   below $1$ (e.g. $A=1$, $C<1$); take $A'=\max(1,\log_2A+C)$. Also, the exact form of HF (S43742) was
   outside the files this referee could read; the check in item 10 assumes HF bounds $|U|$ and
   $1/\lambda_{\min}$ by $At^C$ with constants independent of $n$, with unit stabilizer states and span
   containment as in HF_qp. The side claim is not part of the S44102 Statement, so this does not affect
   the verdict.

### Remarks

- The reduction is short and self-contained; every inequality is elementary and the constants are
  tracked correctly. NORM-BASED is the right tag (it uses the extent norm, not 2-adic depth).
- The Statement is stronger than S39565: it gives a polylogarithmic bound on $\log_2\mathcal S_{\rm opt}$,
  hence every $\gamma>0$, not only $\gamma<\frac12$.
- Consistency check against known lower bounds (S39565 Description): $\mathcal S_{\rm opt}(k)\ge
  k^{0.576}/O(1)$, i.e. $\log_2\mathcal S_{\rm opt}(k)\ge0.576\log_2k-O(1)$. The conclusion
  $\log_2\mathcal S_{\rm opt}(k)\le2A\log_2^a(2k)$ is compatible with this for $a\ge1$ and $A$ large, so
  the reduction does not make HF_qp self-refuting. (With $a=1$ it forces $\mathcal S_{\rm opt}$ to be
  polynomial in $k$, consistent with the polynomial lower bounds.)
- The card's Description line "With S41811 it gives the goal S41800" is outside the Statement and was
  not checked here.
