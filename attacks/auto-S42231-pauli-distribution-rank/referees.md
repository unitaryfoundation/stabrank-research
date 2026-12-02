# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s42231

## Referee report on S42231 (Pauli-distribution rank: relaxation, rigidity, marginals)

Referee: independent agent, 2026-12-02. Scope: the `## Statement` of
`ledger/cards/S42231-pauli-distribution-rank-relaxation-and-rigidity.md`, against the proof in
`attacks/auto-S42231-pauli-distribution-rank/README.md`, section 01, and `sign_patterns.py`.

### Summary

Every clause re-derived independently; all are correct as stated, with no missing hypothesis.
The only issue is a citation: the invariance of $\chi$ under Pauli operators (used for
$\chi^\Xi_0(T^{\otimes n})=\chi(T^{\otimes n})$) is attributed to [[S0001]], which is a bare
definition and does not state it (F1, minor). F2 and F3 are optional remarks.

### Preliminaries: $\Xi_f$ is a probability distribution

- $P_{a,b}=i^{a\cdot b}X^aZ^b$ is Hermitian: $(X^aZ^b)^\dagger=Z^bX^a=(-1)^{a\cdot b}X^aZ^b$ and
  $\overline{i^{a\cdot b}}(-1)^{a\cdot b}=i^{a\cdot b}$. With $a\cdot b$ the integer inner product,
  $P_{a,b}=\bigotimes_k i^{a_kb_k}X^{a_k}Z^{b_k}$, a tensor product of $I,X,Y,Z$ (as $iXZ=Y$). If $a\cdot b$
  were read mod 2 or mod 4 the operator changes at most by a sign, which $\Xi$ does not see (F2).
- $\langle f|P|f\rangle\in\mathbb R$, so $\Xi_f(P)\ge0$; Pauli Parseval for Hermitian $\sigma$,
  $\sum_P\mathrm{tr}(P\sigma)^2=2^n\mathrm{tr}\,\sigma^2$, with $\sigma=|f\rangle\langle f|$ gives $\sum_P\Xi_f(P)=1$. Correct.

### Clause 1

TV bound. With $a_P=\mathrm{tr}(P\rho)$, $b_P=\mathrm{tr}(P\sigma)$:
$\|\Xi_v-\Xi_w\|_1=2^{-n}\sum_P|a_P-b_P|\,|a_P+b_P|\le2^{-n}\big(\sum(a_P-b_P)^2\big)^{1/2}\big(\sum(a_P+b_P)^2\big)^{1/2}$.
Parseval gives $\sum(a_P-b_P)^2=2^n\|\rho-\sigma\|_F^2$ and $\sum(a_P+b_P)^2=2^n\|\rho+\sigma\|_F^2=2^n(2+2|\langle v|w\rangle|^2)\le4\cdot2^n$.
So $\|\Xi_v-\Xi_w\|_1\le2\|\rho-\sigma\|_F$, $\mathrm{TV}\le\|\rho-\sigma\|_F$. Frobenius identity:
$\|\rho-\sigma\|_F^2=\mathrm{tr}\rho^2+\mathrm{tr}\sigma^2-2\mathrm{tr}(\rho\sigma)=2-2|\langle v|w\rangle|^2$. Hence
$\mathrm{TV}\le\sqrt2\sqrt{1-|\langle v|w\rangle|^2}$. Correct. (Keeping the exact $\|\rho+\sigma\|_F$ gives the
sharper $\mathrm{TV}\le\sqrt{1-|\langle v|w\rangle|^4}$; F3, optional.)

Relaxation, $0\le\delta<1$. By [[S0040]], $M=\chi_\delta(\psi)$ has $\mathrm{cap}_M(\psi)\ge1-\delta^2$; the max in
$\mathrm{cap}_M$ is attained (finitely many stabilizer states up to phase), giving $V=\mathrm{span}\,S$, $|S|=M$, with
$\|P_V\psi\|^2\ge1-\delta^2>0$. Then $v=P_V\psi/\|P_V\psi\|$ is a well-defined unit vector in $V$, so $\chi(v)\le M$, and
$\langle v|\psi\rangle=\langle P_V\psi|\psi\rangle/\|P_V\psi\|=\|P_V\psi\|$ (as $P_V$ is an orthogonal projector), so
$|\langle v|\psi\rangle|^2\ge1-\delta^2$ and $\mathrm{TV}(\Xi_v,\Xi_\psi)\le\sqrt2\delta$. So $v$ is admissible in
$\chi^\Xi_{\sqrt2\delta}(\psi)$ and $\chi^\Xi_{\sqrt2\delta}(\psi)\le\chi(v)\le\chi_\delta(\psi)$. Correct; $\delta=0$ is included
($V\ni\psi$, $v=\psi$).

Relaxation, $\delta\ge1$. Then $1-\delta^2\le0$, so $\chi_\delta(\psi)=1$ ($M\ge1$ in [[S0040]]). Any stabilizer unit
vector $f$ has $\mathrm{TV}(\Xi_f,\Xi_\psi)\le1\le\sqrt2\delta$ and $\chi(f)=1$, so $\chi^\Xi_{\sqrt2\delta}(\psi)=1\le\chi_\delta(\psi)$.
Correct. (Also, $\chi^\Xi_t$ is a minimum over a nonempty set, $f=\psi$, of positive integers, so it is well defined.)

### Clause 2

- Marginal formula. Write $P=\sigma\otimes Q$ ($\sigma$ at qubit $j$) and $A_\sigma=\mathrm{tr}_j((\sigma\otimes I)|f\rangle\langle f|)$.
  Then $\langle f|\sigma\otimes Q|f\rangle=\mathrm{tr}((\sigma\otimes Q)|f\rangle\langle f|)=\mathrm{tr}(Q A_\sigma)$. $A_\sigma$ is Hermitian:
  $A_\sigma^\dagger=\mathrm{tr}_j(|f\rangle\langle f|(\sigma\otimes I))=\mathrm{tr}_j((\sigma\otimes I)|f\rangle\langle f|)$, by cyclicity of the
  partial trace for operators supported on the traced qubit. Parseval on $n-1$ qubits:
  $m_j(\sigma)=2^{-n}\sum_Q\mathrm{tr}(QA_\sigma)^2=2^{-n}2^{n-1}\|A_\sigma\|_F^2=\frac12\|A_\sigma\|_F^2$. Correct.
- Purity. $A_I=\rho_{\bar j}$, the reduced state on the other qubits; for a pure $f$ the two reduced states
  share their nonzero spectrum (Schmidt), so $\mathrm{tr}\rho_{\bar j}^2=\mathrm{tr}\rho_j^2$ and $m_j(I)=\frac12\mathrm{tr}\rho_j^2$. Correct.
- T marginal. On $|T\rangle$: $\langle X\rangle=\cos\frac\pi4$, $\langle Y\rangle=\sin\frac\pi4$, $\langle Z\rangle=0$, so
  $\Xi_T=\frac12(1,\frac12,\frac12,0)=(\frac12,\frac14,\frac14,0)$ on $(I,X,Y,Z)$. $\Xi_{T^{\otimes n}}=\Xi_T^{\otimes n}$ because
  $\langle T^{\otimes n}|\bigotimes P_k|T^{\otimes n}\rangle=\prod_k\langle T|P_k|T\rangle$; so its marginal at $j$ is $\Xi_T$. Correct.
- From TV to coordinates. For any event $E$, $|p(E)-q(E)|\le\mathrm{TV}(p,q)$. With $E=\{P_j=I\}$:
  $\frac12\mathrm{tr}\rho_j^2\ge\frac12-t$, i.e. $\mathrm{tr}\rho_j^2\ge1-2t$. With $E=\{P_j=Z\}$: $m_j(Z)\le0+t$. Correct.
  (The proof routes this through TV-contraction of marginals, which is also valid; the event bound is
  the direct form.) No hypothesis on $t$ is needed; the purity bound is vacuous for $t\ge\frac14$, which the
  card does not claim otherwise.

### Clause 3

- Forward direction. $t=0$ in clause 2 gives $\mathrm{tr}\rho_j^2\ge1$, so every $\rho_j$ is pure. A pure $f$ with pure
  $\rho_1$ has Schmidt rank 1 across $1|\bar1$, so $f=|a_1\rangle\otimes|g\rangle$; the reduced state of $g$ on qubit 2
  equals $\rho_2$ of $f$, hence is pure, and induction gives $f=\bigotimes_j|a_j\rangle$ up to phase. Then
  $\Xi_f=\bigotimes_j\Xi(a_j)$ (expectations factor, and $2^{-n}=\prod2^{-1}$), and the marginal at $j$ of a product of
  probability distributions is the $j$-th factor, so $\Xi(a_j)=(\frac12,\frac14,\frac14,0)$:
  $\langle Z\rangle=0$, $\langle X\rangle^2=\langle Y\rangle^2=\frac12$. A pure qubit state has a unit Bloch vector, so it is
  $(\pm\frac1{\sqrt2},\pm\frac1{\sqrt2},0)$, i.e. $(|0\rangle+e^{i\varphi}|1\rangle)/\sqrt2$ with $\varphi\in\{\pm\frac\pi4,\pm\frac{3\pi}4\}$ (four
  states, matching the four sign choices). Correct.
- Pauli images. $ZT$ has $\varphi=\frac\pi4+\pi\equiv-\frac{3\pi}4$; $XT=(e^{i\pi/4}|0\rangle+|1\rangle)/\sqrt2\propto\varphi=-\frac\pi4$;
  $YT\propto XZT$ has $\varphi=\frac{3\pi}4$. So $\{I,X,Y,Z\}T$ give all four phases, each up to a global phase. Correct.
- Converse. For a Pauli string $Q$, $Q^\dagger PQ=\pm P$, so $\langle QT^{\otimes n}|P|QT^{\otimes n}\rangle=\pm\langle T^{\otimes n}|P|T^{\otimes n}\rangle$
  and the squares agree; a global phase changes nothing. Correct.
- $\chi^\Xi_0(T^{\otimes n})=\min_Q\chi(QT^{\otimes n})=\chi(T^{\otimes n})$ because a Pauli string (indeed any Clifford) maps
  stabilizer states bijectively to stabilizer states, so it preserves $\chi$. True, but see F1 on the citation.
- Numerical check. I did not rerun `sign_patterns.py` (no shell in this review) but checked its logic: it uses
  only $P\in\{I,X,Y\}^n$ (correct, since $\Xi_T$ vanishes on every Pauli containing $Z$) with $|\langle P\rangle_T|=2^{-w(P)/2}$;
  $\mathrm{tr}\rho_s=1$ and $\mathrm{tr}\rho_s^2=2^{-n}\sum_{P}2^{-w(P)}=2^{-n}(1+2\cdot\frac12)^n=1$, so PSD iff pure, as claimed. The
  reported 16 PSD patterns for $n=2$ equal $4^2$, the number of distinct rays $(\bigotimes P_j)T^{\otimes2}$, consistent
  with the analytic result. The check is corroborating, not load-bearing.

### Findings

- F1 (minor, citation). Clause 3's last step cites [[S0001]] for "Paulis are Cliffords and preserve
  $\chi$". S0001 is only the definition of $\chi$; its Statement does not assert Clifford (or Pauli)
  invariance. Fix: add one sentence to the proof (a Pauli string maps each stabilizer state to a
  stabilizer state and is invertible, so $\chi(Q\psi)=\chi(\psi)$), or cite a card that states it.
- F2 (remark, no change needed). The convention $P_{a,b}=i^{a\cdot b}X^aZ^b$ should read $a\cdot b$ as the integer
  inner product so that $P_{a,b}$ is exactly a tensor product of $I,X,Y,Z$ (used in clauses 2 and 3). Any
  other reading changes $P_{a,b}$ by a sign only, which $\Xi$ ignores, so nothing breaks.
- F3 (remark, optional). The TV bound can be sharpened to $\mathrm{TV}(\Xi_v,\Xi_w)\le\sqrt{1-|\langle v|w\rangle|^4}$
  by keeping $\|\rho+\sigma\|_F^2=2+2|\langle v|w\rangle|^2$; the stated bound is weaker and true.
- Out of scope (Description, not Statement): the sentence "every lower bound on $\chi_\delta$ obtained from a
  function of $\Xi$ continuous in TV is in fact a lower bound on $\chi^\Xi$" is a heuristic, not a consequence
  of clause 1, which only gives $\chi^\Xi_{\sqrt2\delta}\le\chi_\delta$. It is not under review.

Nothing in the Statement goes beyond what the proof establishes, and no hypothesis is missing.

Verdict: Correct with minor fixes

# 02-referee-s42233-a

## Referee report on S42233 (PDR implies S41800), referee a

Fresh-context referee, 2026-12-02. Only the `## Statement` of S42233 is under review; the proof is
`attacks/auto-S42231-pauli-distribution-rank/README.md`, section "02 PDR implies S41800 (S42233)".

### Summary

The reduction is correct. Each of the three steps applies a cited card within its hypotheses,
the constant $K_\ell$ is transcribed correctly from [[S41581]], and the conclusion is exactly the
Statement of [[S41800]] with $\delta=\frac14$ and exponent $\epsilon/2$. The only points are
presentational: the floor estimate in Step 3 is stated without its one-line reason and silently
needs $m_0\ge1$, and the threshold $m_1(C)$ in Step 2 is in fact unnecessary. Neither affects the
Statement.

### Checks

**C1. Hypothesis matches S42232.** S42233 assumes $C>0$, $\epsilon>0$, $m_0$ with
$\chi^\Xi_{m^{-C}}(T^{\otimes m})\ge m^{2+\epsilon}$ for all $m\ge m_0$. This is the Statement of [[S42232]]
("for all sufficiently large $n$") with the threshold named. OK.

**C2. Step 1, clause 1 of S42231.** Clause 1 gives $\chi^\Xi_{\sqrt2\delta}(\psi)\le\chi_\delta(\psi)$ for every unit
$\psi$ and every $\delta\ge0$. With $\delta=m^{-C}/\sqrt2$ one has $\sqrt2\delta=m^{-C}$, so
$\chi_{m^{-C}/\sqrt2}(T^{\otimes m})\ge\chi^\Xi_{m^{-C}}(T^{\otimes m})\ge m^{2+\epsilon}$ for $m\ge m_0$. OK.
(Clause 1 is taken as given; I nevertheless re-derived it: $\|\Xi_v-\Xi_w\|_1=2^{-n}\sum_P|a_P^2-b_P^2|
\le2^{-n}(2^n\|\rho-\sigma\|_F^2)^{1/2}(2^n\|\rho+\sigma\|_F^2)^{1/2}\le2\|\rho-\sigma\|_F$ since
$\|\rho+\sigma\|_F^2=2+2|\langle v|w\rangle|^2\le4$; then $v=P_V\psi/\|P_V\psi\|$ has $\chi(v)\le M$ and
$|\langle v|\psi\rangle|^2=\|P_V\psi\|^2\ge1-\delta^2$. It checks.)

**C3. Step 2, hypotheses of S41581.** S41581 needs $m,\ell\ge1$, $n=15^\ell m$, $0<\delta\le\frac14$. Here
$\delta=\frac14$, $\ell=\lceil C\rceil+1\ge2$ (as $C>0$), $m\ge m_0$ a positive integer, and $n=15^\ell m$ by
definition. All within the hypotheses. OK.

**C4. Formula for $\delta_\ell$ and $K_\ell$.** S41581: $\delta_\ell=7\delta\,56^{\ell/2}15^{\ell(\ell-1)/2}n^{-\ell}$. At
$\delta=\frac14$ this is $\frac74\,56^{\ell/2}15^{\ell(\ell-1)/2}n^{-\ell}$, and $n^{-\ell}=15^{-\ell^2}m^{-\ell}$, so
$\delta_\ell=K_\ell m^{-\ell}$ with $K_\ell=\frac74\,56^{\ell/2}15^{\ell(\ell-1)/2-\ell^2}=\frac74\,56^{\ell/2}15^{-\ell(\ell+1)/2}$.
Matches the README. OK.

**C5. $K_\ell m^{-\ell}\le m^{-C}/\sqrt2$.** Equivalent to $m^{\ell-C}\ge\sqrt2K_\ell$, and $\ell-C\ge1$ because
$\lceil C\rceil\ge C$; so it holds for $m\ge m_1:=\max(1,(\sqrt2K_\ell)^{1/(\ell-C)})$. OK. In fact
$K_\ell$ is decreasing in $\ell$ and $K_2=\frac74\cdot56\cdot15^{-3}=\frac{98}{3375}<0.03<\frac1{\sqrt2}$, so the
inequality holds for every $m\ge1$ (see F2).

**C6. Monotonicity in $\delta$.** By [[S0040]], $\chi_\delta=\min\{M:\mathrm{cap}_M\ge1-\delta^2\}$; increasing
$\delta$ weakens the condition, so $\chi_\delta$ is nonincreasing in $\delta$. With $\delta_\ell\le m^{-C}/\sqrt2$:
$\chi_{\delta_\ell}(T^{\otimes m})\ge\chi_{m^{-C}/\sqrt2}(T^{\otimes m})$. Combined with S41581,
$\chi_{1/4}(T^{\otimes n})\ge\frac12\chi_{\delta_\ell}(T^{\otimes m})\ge\frac12m^{2+\epsilon}$ for $m\ge\max(m_0,m_1)$. OK.

**C7. Step 3, monotonicity in qubits (S41577).** The Statement of S41577 ends with "In particular
$\chi_\delta(T^{\otimes m})$ is nondecreasing in $m$", under its hypothesis $\delta_1+\epsilon\le1$; here it is used
at $\delta=\frac14$ with $\epsilon=0$. The particular case is sound: $|T\rangle=TH|0\rangle$ up to phase, so
$\tau_0(T^{\otimes k})\le k$, and the main inequality with $\psi=T^{\otimes k}$, $\epsilon=0$ gives
$\chi_{1/4}(T^{\otimes n})\ge\chi_{1/4}(T^{\otimes n'})$ for $n\ge n'$. OK.

**C8. Floor and final bound.** With $x=n/15^\ell\ge\max(m_0,m_1)\ge1$, $m=\lfloor x\rfloor\ge x/2$ (for
$x\in[k,k+1)$, $k\ge1$: $k\ge(k+1)/2>x/2$). So $m\ge\max(m_0,m_1)$ and
$\chi_{1/4}(T^{\otimes n})\ge\frac12(2\cdot15^\ell)^{-(2+\epsilon)}n^{2+\epsilon}$, which is $\ge n^{2+\epsilon/2}$ once
$n^{\epsilon/2}\ge2(2\cdot15^\ell)^{2+\epsilon}$. OK.

**C9. Conclusion versus S41800.** S41800: there are $0<\delta<1$ and $\epsilon'>0$ with
$\chi_\delta(T^{\otimes n})\ge n^{2+\epsilon'}$ for all sufficiently large $n$. S42233 gives $\delta=\frac14\in(0,1)$,
$\epsilon'=\epsilon/2>0$, for all $n\ge N(C,\epsilon,m_0)$. Same quantifiers, same $\chi_\delta$ ([[S0040]]). OK.

**C10. Bookkeeping.** `uses: [S0040, S42231, S41581, S41577]` lists exactly what the proof cites;
`assumes`/`concludes` match; the proof anchor `README.md#02-reduction` exists.

### Findings

- **F1 (minor, proof text only).** Step 3 asserts $\lfloor n/15^\ell\rfloor\ge n/(2\cdot15^\ell)$ without the reason
  ($\lfloor x\rfloor\ge x/2$ for $x\ge1$), and this uses $\max(m_0,m_1)\ge1$, which is implicit (the
  number of qubits $m$ is a positive integer). One sentence in the README would make it explicit.
  The Statement is unaffected.
- **F2 (minor, remark).** The threshold $m_1(C)$ in Step 2 is unnecessary: $K_\ell\le K_2=\frac{98}{3375}$ for
  $\ell\ge2$, so $K_\ell m^{-\ell}\le m^{-C}/\sqrt2$ for every $m\ge1$. Harmless as written.
- No gap. Every step uses a refereed card (S41581, S41577, S0040) within its hypotheses, plus
  clause 1 of S42231 (proved, refereed separately; re-derived here as a check, C2).

Verdict: Correct

# 03-referee-s42233-b

## Referee B: S42233 (PDR implies S41800)

Second referee, fresh context, 2026-12-02. Did not read any other referee file. Inputs: the Statements of
S42233, S42232, S41800, S0040, S42231 (taken as given), S41581, S41577, and
`attacks/auto-S42231-pauli-distribution-rank/README.md`, section 02.

### Summary

The reduction is correct. Each of the three steps uses only the Statement of a cited card or the definition in
[[S0040]], every monotonicity goes the right way, the constant $K_\ell$ is right, and the conclusion is exactly
[[S41800]] with $\delta=\frac14$ and exponent $\epsilon/2$. Two cosmetic points about the written proof (F1, F2); nothing
in the Statement needs to change.

### Independent derivation

Hypothesis: $\chi^\Xi_{m^{-C}}(T^{\otimes m})\ge m^{2+\epsilon}$ for $m\ge m_0$ ($C,\epsilon>0$). This is [[S42232]] with fixed constants
("for all sufficiently large $n$" and "for all $m\ge m_0$" are the same quantifier).

1. *Relaxation.* [[S42231]](1) with $\psi=T^{\otimes m}$, $\delta=m^{-C}/\sqrt2$ gives $\chi^\Xi_{m^{-C}}\le\chi_{m^{-C}/\sqrt2}$, so
   $\chi_{m^{-C}/\sqrt2}(T^{\otimes m})\ge m^{2+\epsilon}$ for $m\ge m_0$. Direction right: $\chi^\Xi$ is the smaller quantity.
2. *Monotonicity in $\delta$.* From [[S0040]], $\chi_\delta=\min\{M:\mathrm{cap}_M\ge1-\delta^2\}$; if $\delta'\le\delta''$ the set for
   $\delta'$ is contained in the set for $\delta''$, so $\chi_{\delta'}\ge\chi_{\delta''}$ (smaller error, larger rank).
3. *Error reduction.* [[S41581]] with $\delta=\frac14$ (allowed, the hypothesis is $0<\delta\le\frac14$), $\ell\ge1$, $m\ge1$,
   $n=15^\ell m$: $\chi_{\delta_\ell}(T^{\otimes m})\le2\chi_{1/4}(T^{\otimes n})$ with
   $\delta_\ell=\frac74\,56^{\ell/2}15^{\ell(\ell-1)/2}(15^\ell m)^{-\ell}=K_\ell m^{-\ell}$,
   $K_\ell=\frac74\,56^{\ell/2}15^{\ell(\ell-1)/2-\ell^2}=\frac74\,56^{\ell/2}15^{-\ell(\ell+1)/2}$.
   Take any integer $\ell>C$ (e.g. $\ell=\lceil C\rceil+1\ge2$). Then $\delta_\ell\le m^{-C}/\sqrt2$ iff
   $m^{\ell-C}\ge\sqrt2K_\ell$, true for $m\ge m_1:=\lceil(\sqrt2K_\ell)^{1/(\ell-C)}\rceil$. By step 2,
   $\chi_{1/4}(T^{\otimes15^\ell m})\ge\frac12\chi_{\delta_\ell}(T^{\otimes m})\ge\frac12\chi_{m^{-C}/\sqrt2}(T^{\otimes m})\ge\frac12m^{2+\epsilon}$ for
   $m\ge\max(m_0,m_1)$. Only the main inequality of S41581 is used, not its "Consequently" clause.
4. *Monotonicity in the number of qubits.* [[S41577]], last sentence: $\chi_\delta(T^{\otimes m})$ is nondecreasing in $m$
   (from the main clause with $\psi=T^{\otimes n'}$, $\epsilon=0$, $\tau_0(T^{\otimes n'})\le n'$ since $|T\rangle=TH|0\rangle$; the
   side condition $\delta_1+\epsilon=\frac14\le1$ holds). For $n\ge15^\ell\max(m_0,m_1,2)$ put $m=\lfloor n/15^\ell\rfloor$,
   $n'=15^\ell m\le n$: $\chi_{1/4}(T^{\otimes n})\ge\chi_{1/4}(T^{\otimes n'})\ge\frac12m^{2+\epsilon}$, and $m\ge n/15^\ell-1\ge n/(2\cdot15^\ell)$
   because $n/15^\ell\ge2$. Direction right: more qubits, larger rank.
5. *Exponent.* $\frac12(2\cdot15^\ell)^{-(2+\epsilon)}n^{2+\epsilon}\ge n^{2+\epsilon/2}$ iff $n^{\epsilon/2}\ge2(2\cdot15^\ell)^{2+\epsilon}$, true for large
   $n$ ($\ell$ depends only on $C$).

So $\chi_{1/4}(T^{\otimes n})\ge n^{2+\epsilon/2}$ for all large $n$, which is the S42233 Statement, and S41800 holds with
$\delta=\frac14\in(0,1)$ and exponent $\epsilon/2>0$, exactly its Statement.

### Comparison with the written proof

The README section 02 follows the same three steps with the same $\ell$, $\delta_\ell$ and $K_\ell$ (I recomputed
$K_\ell$ from the S41581 formula and it agrees). No fact outside S0040, S42231, S41581, S41577 is used: the
monotonicity in $\delta$ is the one-line consequence of the S0040 definition, stated as such in the proof, and the
monotonicity in $m$ is the "in particular" clause of S41577. The `uses` list of the card is exactly these four cards.

### Findings

- F1 (minor, proof file only). Step 3 sets the threshold $n\ge15^\ell\max(m_0,m_1)$ and then uses
  $m=\lfloor n/15^\ell\rfloor\ge n/(2\cdot15^\ell)$, which needs $n\ge2\cdot15^\ell$; if $\max(m_0,m_1)=1$ this is not
  implied. Harmless since the claim is for large $n$; add $2$ to the max.
- F2 (minor, cosmetic). Any integer $\ell>C$ works; $\ell=\lceil C\rceil+1$ is one valid choice (it is $\ge2$, so the
  hypothesis $\ell\ge1$ of S41581 holds). No change needed. Note also that $\delta=\frac14$ sits at the boundary of the
  S41581 hypothesis $\delta\le\frac14$, which is allowed.

No major finding. The Statement of S42233 is correct as written.

Verdict: Correct with minor fixes
