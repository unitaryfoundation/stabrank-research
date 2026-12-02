# Referee report on S41584

Card: `ledger/cards/S41584-reduction-TE-implies-superpolynomial-approximate-rank-at-constant-delta.md`
(reduction: TE (S41583) implies $\chi_\delta(T^{\otimes n})\ge n^K$ for every $K$ at every constant $\delta\le\frac14$).

**Verdict: Correct.**

The reduction is proved as stated, given the Statements of S41577 and S41581. S41577 I refereed separately (`01-referee-S41577.md`, Correct). S41581 I used as stated and did not re-referee (see "Not done").

## What I read

- The card S41584 (all sections and frontmatter).
- `attacks/round64-spectral-point/03-error-reduction-and-approximate-goal.md`: Sections 0 to 3 in full (Section 3.3 is the proof pointer), Section 4 for context.
- Statements of the cards in `uses`, `assumes`, `concludes`: S0001, S0040, S41577, S41581, S41583, S0023, S41800.
- `attacks/round64-spectral-point/30-referee-error-reduction.md`, claims C1 to C4 (the earlier referee of S41581), read after my own check of the steps below.
- `ledger/INDEX.md`, lines 3058 to 3074, for declared and effective statuses.

## Statements involved

- S0040: $\chi_\delta(\psi)=\min\{M:\mathrm{cap}_M(\psi)\ge1-\delta^2\}$. Two facts follow at once. (a) $\chi_\delta$ is nonincreasing in $\delta$: if $\delta\le\delta'$ then $1-\delta^2\ge1-\delta'^2$, so $\chi_\delta\ge\chi_{\delta'}$. (b) $\chi_0=\chi$.
- S41577 (last sentence): $\chi_\delta(T^{\otimes m})$ is nondecreasing in $m$, for each fixed $\delta$.
- S41581: for $k,\ell\ge1$, $N=15^\ell k$, $0<\delta\le\frac14$: $\chi_{\delta_\ell}(T^{\otimes k})\le2\chi_\delta(T^{\otimes N})$ with $\delta_\ell=7\delta\cdot56^{\ell/2}15^{\ell(\ell-1)/2}/N^\ell$.
- S41583 (TE): there are $B>0$, $c'>0$ with $\chi_{2^{-Bm}}(T^{\otimes m})\ge2^{c'm}$ for every $m\ge1$.

## The proof, step by step

Fix $B,c'$ from TE, $0<\delta\le\frac14$, $K>0$. Put $\ell=\lceil BK/c'\rceil+2$ (a constant), and for each $n$: $m=\lceil(K\log_2n+1)/c'\rceil$, $k=\lfloor n/15^\ell\rfloor$, $n'=15^\ell k$.

**Step 1.** $\chi_\delta(T^{\otimes n})\ge\chi_\delta(T^{\otimes n'})$.
Check: $n'\le n$, and $n'\ge1$ once $n\ge15^\ell$. This is S41577 (monotonicity in the number of qubits) at the fixed $\delta\le\frac14\le1$. Direction right: fewer qubits, smaller rank. Correct.

**Step 2.** $\chi_\delta(T^{\otimes n'})\ge\frac12\chi_{\delta_\ell}(T^{\otimes k})$ with $\delta_\ell=7\delta\cdot56^{\ell/2}15^{\ell(\ell-1)/2}/n'^{\ell}$.
Check: this is S41581 with its $(m,n)$ equal to $(k,n')$. Its hypotheses are $k\ge1$, $\ell\ge1$, $n'=15^\ell k$, $0<\delta\le\frac14$. All hold for $n\ge15^\ell$; $\ell\ge3$ because $BK/c'>0$. The range $\delta\le\frac14$ in the Statement of S41584 is exactly the range of S41581. Correct.

**Step 3.** $\delta_\ell=O_\ell(n^{-\ell})$.
Check: $n'>n-15^\ell\ge n/2$ for $n\ge2\cdot15^\ell$, so with $A_\ell=\frac74\cdot56^{\ell/2}15^{\ell(\ell-1)/2}2^\ell$ (using $\delta\le\frac14$): $\delta_\ell\le A_\ell\,n^{-\ell}$. Correct, and uniform in $\delta\le\frac14$. Note that the denominator in S41581 is $n'$, not $n$; the card writes $n$, which is right up to the factor $2^\ell$.

**Step 4.** For large $n$: $\delta_\ell\le2^{-Bm}$.
Check: $m<(K\log_2n+1)/c'+1$, so $Bm<\frac{BK}{c'}\log_2n+\frac B{c'}+B$ and
$$2^{-Bm}>2^{-B(1+1/c')}\,n^{-BK/c'} .$$
Since $\ell\ge BK/c'+2$: $\delta_\ell\le A_\ell n^{-BK/c'-2}$. So $\delta_\ell\le2^{-Bm}$ as soon as $n^2\ge A_\ell\,2^{B(1+1/c')}$. Correct. The card's parenthesis "the right side is $n^{-BK/c'}$ up to a constant" is right, and the constant is $2^{-B(1+1/c')}$ at worst. (One spare level: $\ell=\lceil BK/c'\rceil+1$ would also do. $\ell=\lceil BK/c'\rceil$ would not in general, when $BK/c'$ is an integer.)

**Step 5.** For large $n$: $m\le k$.
Check: $m=O(\log n)$ and $k=\lfloor n/15^\ell\rfloor$ grows linearly. Also $m\ge1$ because $(K\log_2n+1)/c'>0$. Correct.

**Step 6.** $\chi_{\delta_\ell}(T^{\otimes k})\ge\chi_{2^{-Bm}}(T^{\otimes k})\ge\chi_{2^{-Bm}}(T^{\otimes m})$.
Check: the first inequality is fact (a) with $\delta_\ell\le2^{-Bm}$ (smaller error, larger rank; direction right). The second is S41577 at fixed error $2^{-Bm}<1$ with $k\ge m$ (direction right). The card merges the two into one inequality; both halves hold. Correct.

**Step 7.** $\chi_{2^{-Bm}}(T^{\otimes m})\ge2^{c'm}\ge2n^K$.
Check: the first is TE at this one $m\ge1$, with the error exactly $2^{-Bm}$ and the same number of qubits $m$, as S41583 states it. The second: $c'm\ge K\log_2n+1$ by the ceiling, so $2^{c'm}\ge2n^K$. Correct; the "$+1$" in $m$ is what absorbs the factor $\frac12$ of Step 2.

**Conclusion.** $\chi_\delta(T^{\otimes n})\ge\frac12\cdot2n^K=n^K$ for all $n\ge n_0$, where $n_0$ is any integer with: $n_0\ge2\cdot15^\ell$; $n^2\ge A_\ell2^{B(1+1/c')}$ for $n\ge n_0$; and $\lfloor n/15^\ell\rfloor\ge(K\log_2n+1)/c'+1$ for $n\ge n_0$. $n_0$ depends on $B,c',K$ only.

## Is the Statement what the proof proves

Yes. Quantifiers in the Statement: for given $B,c'$ (from TE), every $0<\delta\le\frac14$, every $K>0$, there is $n_0$, and the bound holds for all $n\ge n_0$ (all $n$, not only multiples of $15^\ell$). The proof gives exactly this; the passage to all $n$ is Step 1. The proof gives slightly more than stated: $n_0$ does not depend on $\delta\in(0,\frac14]$.

## Hypothesis and conclusions

- Hypothesis. TE is used once, at $m=\lceil(K\log_2n+1)/c'\rceil$, in the form "$\chi_{2^{-Bm}}(T^{\otimes m})\ge2^{c'm}$", which is the Statement of S41583 verbatim. Only $m\to\infty$ is used, so "for all large $m$" would suffice; S41583 says "every $m\ge1$", which is stronger. No hidden strengthening of the hypothesis.
- S41800 ("there are $0<\delta<1$ and $\epsilon>0$ with $\chi_\delta(T^{\otimes n})\ge n^{2+\epsilon}$ for all sufficiently large $n$"): follows with $\delta=\frac14$, $K=3$, $\epsilon=1$. Correct.
- S0023 ("there is $\epsilon>0$ with $\chi(T^{\otimes n})\ge n^{2+\epsilon}$ for all large $n$ (exact stabilizer rank); the approximate version asks the same for $\chi_\delta$ at some fixed $\delta>0$"): the exact clause follows because $\chi=\chi_0\ge\chi_{1/4}\ge n^3$ (fact (a) and (b)); the approximate clause is S41800. Correct as worded. See the Frontmatter note: S0023 is no longer an open card.

## Frontmatter

- `uses: [S0001, S0040, S41577, S41581]`: exactly what the proof invokes. Monotonicity in $\delta$ is immediate from S0040 and needs no card. S41583 is rightly absent from `uses`.
- `assumes: [S41583]`: right.
- `concludes: [S0023, S41800]`: both follow. S0023 is now `kind: theorem`, `status: proved` (exact form, through S41570 and S41571, since 2026-11-27), and its approximate clause is tracked on S41800. Listing S0023 is logically correct but no longer a reduction to an open card; the title's "hence the approximate form of S0023" now means S41800. Cosmetic; frontmatter is not sealed, so S0023 could be dropped from `concludes` if the coordinator wants only open targets there.
- `proofs` and `## Evidence`: the file exists; Section 3.3, second bullet, is a one-line version of the argument (with the correct order: levels first from $n$ qubits, then discard qubits). The full proof is in the card's Description. Adequate for `proved`.
- Declared statuses of the cards in `uses`:
  - S0001: `stated`, definition (sound by protocol).
  - S0040: `stated`, definition (sound by protocol).
  - S41577: `proved`, no referee file before this round. My report `01-referee-S41577.md` says Correct.
  - S41581: declared `refereed` (referee file `attacks/round64-spectral-point/30-referee-error-reduction.md`, claim C3). Its effective status in `INDEX.md` is `proved`, and the weak link listed there is S41577. S41581 uses S0001, S0040, S41577 (declared `proved`) and S41580 (declared `refereed`, effective `refereed`, uses only S0001).
- Consequence: once S41577 is marked refereed, S41581 becomes effectively refereed, and then nothing in the `uses` cone of S41584 blocks an effective status of `refereed` for S41584.

## Remarks

1. Order of operations matters and the card has it right. Running the $\ell$ levels from $15^\ell m$ qubits would give error $(\log n)^{-\ell}$ only. The proof runs them from $n'\approx n$ qubits, lands on $k\approx n/15^\ell$ qubits at error $O(n^{-\ell})$, and then drops to $m$ qubits by monotonicity. This is why S41577 is needed twice (Steps 1 and 6).
2. Wording in the card's proof: "$\delta_\ell=O_\ell(n^{-\ell})$" hides that S41581 has $n'$ in the denominator; "$\chi_{\delta_\ell}(T^{\otimes n'/15^\ell})\ge\chi_{2^{-Bm}}(T^{\otimes m})$" is two monotonicities in one step (in $\delta$, then in the number of qubits). Neither is a gap.
3. The Description's remark on $\ell\sim\log n$ levels checks at the level of exponents: with $\ell=\epsilon\log_{15}n$, $0<\epsilon<1$, S41581 gives $\log_2\delta_\ell=-\ell^2\log_2(15)\,(\frac1\epsilon-\frac12)+O(\ell)=-\Theta(\log^2n)$ on $k\approx n^{1-\epsilon}$ qubits, so $m=\Theta(\log^2n)$ is admissible and TE gives $\chi_\delta(T^{\otimes n})\ge n^{\Omega(\log n)}$. This is not part of the Statement.
4. The hypothesis $\delta\le\frac14$ is inherited from S41581. By the earlier referee's remark on S41581 the argument extends to every fixed $\delta<1/\sqrt2$ with a different constant; that is outside the sealed Statement and I did not check it.
5. The reduction is not a restatement of the goal: TE is at error $2^{-Bm}$ with $B$ arbitrary, the conclusion is at constant error. The whole content is S41581.

## Not done

- I did not re-referee S41581 (Theorem 2.2 of the proof file) or S41580 (Lemma 2.1). I used the Statement of S41581 as sealed. I read its proof and the earlier referee report and recomputed only the product $\prod_{j<\ell}\sqrt{56}\,15^j/n=56^{\ell/2}15^{\ell(\ell-1)/2}/n^\ell$, which matches. The correctness of S41584 is conditional on S41581 as stated.
- I did not check the last two paragraphs of the Description (the $2^{n^a}$ comment, the two routes with S41576, the robust gap at radius $2^{-BN}$ implying TE); they are not part of the Statement.
- I did not read the related card S41576.
- No computation was run. I did not run `ledger/build.py` or check `statement_sha`.
- Novelty against the literature was not examined.
