# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s42217-a

## Referee report on S42217 (referee A)

Card: `ledger/cards/S42217-reduction-EXT-lin-implies-fixed-error-superquadratic-rank.md`.
Proof: `attacks/auto-S42216-linear-extent/README.md#01-reductions`, Lemmas 1, 2 and Theorem A.
Date: 2026-12-02. Written independently; no other referee report was read.

### 1 Verdict

Verdict: Correct

The Statement (parts (i), (ii) and "EXT_lin implies [[S41800]]") is proved by Lemmas 1, 2 and Theorem A of
`README.md#01-reductions`. Every step checks against the ledger definitions. Only wording issues were found (Section 4).

### 2 Sources read

- The card S42217 and the proof file `attacks/auto-S42216-linear-extent/README.md#01-reductions` (Lemmas 1, 2, Theorem A;
  Theorem B was read but is not part of this card).
- S42216 (EXT_lin, the hypothesis), S41800 (the goal, the conclusion).
- S0001 (definition of $\chi$, $|T\rangle$), S0040 (definitions of $\mathrm{cap}_M$, $\chi_\delta$, $F=\mathrm{cap}_1$),
  S2301 (definition of $\Lambda_S$ and $\xi=\Lambda_S^2$), S2305 (the Sinha-Lovitz fidelity argument this card adapts).
- Literature fact: multiplicativity of stabilizer fidelity for products of states on at most three qubits
  (Bravyi, Browne, Calpin, Campbell, Gosset, Howard, Quantum 3, 181 (2019), arXiv:1808.00128, Proposition 1),
  as already used in the refereed card S2305(3). I checked the one-qubit value $F(|T\rangle)$ by hand (below).

### 3 Step-by-step check

**Definitions.** S0040: $\mathrm{cap}_M(\psi)=\max_\Sigma\|P_\Sigma\psi\|^2$ over sets $\Sigma$ of $M$ stabilizer states,
$\chi_\delta(\psi)=\min\{M:\mathrm{cap}_M(\psi)\ge1-\delta^2\}$, $F=\mathrm{cap}_1$. For a unit stabilizer state $s$,
$\|P_{\{s\}}w\|^2=|\langle s,w\rangle|^2$, so $F(w)=\max_s|\langle s,w\rangle|^2$, as in the proof file. S2301:
$\Lambda_S(v)=\inf\sum_i|c_i|$ over $v=\sum_ic_is_i$ with (normalised) stabilizer states $s_i$, and $\xi=\Lambda_S^2$.
The proof file uses exactly these. $\Lambda_S(v)<\infty$ since the computational basis consists of stabilizer states.
$\xi$ is homogeneous of degree 2, so $\xi(\hat v)=\xi(v)/\|v\|^2$ and EXT_lin applied to $v$ or to $\hat v$ says the same.

**Lemma 1.** For any decomposition $v=\sum_ic_is_i$: $|\langle v,w\rangle|\le\sum_i|c_i||\langle s_i,w\rangle|\le(\sum_i|c_i|)\sqrt{F(w)}$,
since each $|\langle s_i,w\rangle|^2\le F(w)$. Infimum over decompositions, then squaring (both sides nonnegative), gives
$|\langle v,w\rangle|^2\le\xi(v)F(w)$. Correct, and it needs no unit-norm assumption on $v$.

**Lemma 2.** $r=\chi_\delta(w)$ is a minimum of a nonempty set of integers (nonempty: $\mathrm{cap}_{2^n}(w)=1$ via the
computational basis), so $\mathrm{cap}_r(w)\ge1-\delta^2$. The max in $\mathrm{cap}_r$ is over a finite family (there are
finitely many $n$-qubit stabilizer states), so it is attained by some $\Sigma$ with $|\Sigma|=r$. Since $\delta<1$,
$\|P_\Sigma w\|^2\ge1-\delta^2>0$, so $v=P_\Sigma w\ne0$: the edge case $v=0$ cannot occur. $v\in\mathrm{span}\,\Sigma$ is a
combination of at most $r$ stabilizer states, so $\chi(v)\le r$. $\langle v,w\rangle=\langle P_\Sigma w,w\rangle=\|P_\Sigma w\|^2$
($P_\Sigma$ an orthogonal projector), hence $|\langle\hat v,w\rangle|^2=\|v\|^4/\|v\|^2=\|v\|^2\ge1-\delta^2$. Correct.

**Theorem A (i).** Let $n_0$ be the threshold of EXT_lin. For $n\ge n_0$ and $r=\chi_\delta(w)\le n^{2+\epsilon}$, Lemma 2
gives unit $\hat v$ with $\chi(\hat v)\le r\le n^{2+\epsilon}$; EXT_lin gives $\xi(\hat v)\le2^{\theta'n}$; Lemma 1 gives
$1-\delta^2\le|\langle\hat v,w\rangle|^2\le2^{\theta'n}F(w)$. So $F(w)\ge(1-\delta^2)2^{-\theta'n}$. The threshold $n_0$ in (i) does
not depend on $\delta$ or $w$, which is stronger than the Statement requires. Non-integer $n^{2+\epsilon}$ is harmless:
$\chi$ and $\chi_\delta$ are integers, so the conditions mean $\le\lfloor n^{2+\epsilon}\rfloor$, and EXT_lin is applied with
the same real bound. $\delta=0$: then $\chi_0=\chi$ and (i) reads $F(w)\ge2^{-\theta'n}$; the argument goes through unchanged.

**Theorem A (ii).** One-qubit value: among the six one-qubit stabilizer states, $|\langle0|T\rangle|^2=|\langle1|T\rangle|^2=\frac12$,
$|\langle\pm|T\rangle|^2=\frac{|1\pm e^{i\pi/4}|^2}4=\frac{2\pm\sqrt2}4$, $|\langle+i|T\rangle|^2=\frac{|1+e^{-i\pi/4}|^2}4=\frac{2+\sqrt2}4$ and
$|\langle-i|T\rangle|^2=\frac{|1+e^{3i\pi/4}|^2}4=\frac{2-\sqrt2}4$. So $F(|T\rangle)=\frac{2+\sqrt2}4=\cos^2\frac\pi8$ and
$\theta=\log_2\frac4{2+\sqrt2}\approx0.2284$, matching the file. The multiplicativity of BBC+19 gives
$F(T^{\otimes n})=\cos^{2n}\frac\pi8=2^{-\theta n}$. Only "$\le$" is used, which is the nontrivial direction of
multiplicativity (the "$\ge$" direction is trivial via product stabilizer states); it is the literature input, the same
one used in the refereed S2305(3), so it is acceptable as cited. If $\chi_\delta(T^{\otimes n})\le n^{2+\epsilon}$ and $n\ge n_0$,
(i) gives $2^{-\theta n}\ge F(T^{\otimes n})\ge(1-\delta^2)2^{-\theta'n}$, i.e. $2^{(\theta-\theta')n}\le1/(1-\delta^2)$, false once
$n>\log_2(1/(1-\delta^2))/(\theta-\theta')$ since $\theta-\theta'>0$. So (ii) holds for $n>\max(n_0,\log_2(1/(1-\delta^2))/(\theta-\theta'))$.
At $\delta=0$ the second threshold is $0$.

**Conclusion matches S41800.** S41800 asks for some $0<\delta<1$ and $\epsilon>0$ with $\chi_\delta(T^{\otimes n})\ge n^{2+\epsilon}$
for all large $n$. (ii) gives the strict inequality for every $\delta\in[0,1)$, with the $\epsilon$ of EXT_lin; take e.g.
$\delta=\frac12$. Quantifier order is right: $\epsilon,\theta'$ fixed by the hypothesis, then $\delta$, then $n$ large. Correct.

**Genuine implication or restatement?** It is a genuine implication, not a restatement of S41800: EXT_lin is a
statement about the extent of all low-rank vectors and does not mention $T$; S41800 is about one state family. But it
is worth recording how close (i) is to the hypothesis. By norm duality the dual of $\Lambda_S$ is
$w\mapsto\max_s|\langle s,w\rangle|=\sqrt{F(w)}\|w\|$, so $\xi(\hat v)=\max_w|\langle\hat v,w\rangle|^2/F(w)$ (Lemma 1 is the "$\le$" half).
Also $\mathrm{cap}_k(w)=\max\{|\langle\hat v,w\rangle|^2:\chi(\hat v)\le k\}$ (unit vectors of rank $\le k$ are exactly the unit
vectors of $k$-stabilizer spans, padding with extra states when fewer than $k$ are used). Hence, with $k=\lfloor n^{2+\epsilon}\rfloor$,
EXT_lin at size $n$ is equivalent to $\mathrm{cap}_k(w)\le2^{\theta'n}F(w)$ for all unit $w$, and that is equivalent to (i) holding
for all $\delta\in[0,1)$ simultaneously (take $1-\delta^2=\mathrm{cap}_k(w)$ when it is less than 1). So part (i) is a
reformulation of EXT_lin (a uniform capture-fidelity bound, the qubit-dependent form of S2305(1)), and the
content of the card is the specialisation to $w=T^{\otimes n}$ through the fidelity $2^{-\theta n}$. This does not affect
correctness; it says EXT_lin is far stronger than S41800 (it constrains every state, not only $T$ powers).

### 4 Problems found

No fatal problem and no gap.

1. Wording issue. The Statement places "for every fixed $0\le\delta<1$ and all sufficiently large $n$" in front of both (i)
   and (ii). For (i) the threshold is the EXT_lin threshold and is uniform in $\delta$; only (ii) needs $n$ to depend on
   $\delta$. The Statement as written is true (it claims less); a remark in the Description would be more informative.
2. Wording issue. EXT_lin with $\theta'\le0$ is false (every decomposition has $\sum|c_i|\ge\|v\|$, so $\xi(v)\ge\|v\|^2$), so
   the hypothesis implicitly has $0<\theta'<\theta$. Harmless for an implication; S42216 could say $0<\theta'<\theta$.
3. Wording issue. The literature input is used in its nontrivial direction ($F(T^{\otimes n})\le\cos^{2n}\frac\pi8$). The
   card says "only the upper bound is used", which is accurate, but a reader might think the upper bound is the easy
   half; it is the hard half (BBC+19, Proposition 1, for products of states on at most three qubits). Since the
   refereed S2305 relies on the same fact, citing it is fine.
4. Observation, not a defect: by the duality in Section 3, part (i) over all $\delta$ is equivalent to EXT_lin itself. The
   card's Description could say so, which would make clear that the only loss in the reduction is the choice $w=T^{\otimes n}$.

### 5 Recommendation

Accept the proof. S42217 may be marked `refereed`, with this file in `referees`. Optional edits outside the immutable Statement: add to the Description that the
threshold in (i) is uniform in $\delta$ and that (i) for all $\delta$ is equivalent to EXT_lin by norm duality; and state
$0<\theta'$ in S42216's Description.

# 03-referee-s42217-b

## Referee report on S42217 (referee B)

### 1 Verdict

Verdict: Correct

Card S42217 (Statement as of `statement_sha: 04d1443fa423b507`), checked independently on 2026-12-02. Lemmas 1, 2 and
Theorem A of `README.md#01-reductions` prove parts (i) and (ii) at every $0\le\delta<1$, and (ii) gives [[S41800]] exactly as that
card states it, with the same $\epsilon$. The problems found are wording issues only (Section 4).

### 2 Sources read

- `ledger/cards/S42217-reduction-EXT-lin-implies-fixed-error-superquadratic-rank.md` (the card).
- `attacks/auto-S42216-linear-extent/README.md#01-reductions` (Context, Lemma 1, Lemma 2, Theorem A; Theorem B read but not refereed).
- `ledger/cards/S42216-Conj-EXT-lin-linear-exponent-extent-at-superquadratic-rank.md` (hypothesis).
- `ledger/cards/S41800-Conj-fixed-error-superquadratic-rank-of-T-powers.md` (conclusion).
- `ledger/cards/S0001-stabilizer-rank.md` ($\chi$, $|T\rangle$), `ledger/cards/S0040-capture-and-approximate-rank.md`
  ($\mathrm{cap}_M$, $\chi_\delta$, $F$), `ledger/cards/S2301-pauli-block-elimination-and-rank-extent-bound.md` ($\Lambda_S$, $\xi$, $\mathcal S(k)$).
- `ledger/cards/S2305-uniform-span-capture-and-robust-rank-fidelity-bound.md` (the model argument).
- Literature fact taken as given: multiplicativity of stabilizer fidelity for products of one-qubit states
  (Bravyi et al., Quantum 3, 181 (2019), arXiv:1808.00128, Prop. 1), also cited by refereed [[S2305]](3).
- Not read: other referee reports in this directory (by instruction); [[S41811]] and [[S42206]] (only named in Description).

### 3 Step-by-step check

**3.1 The constant $\theta$.** $\cos^2\frac\pi8=\frac{1+\cos(\pi/4)}2=\frac{2+\sqrt2}4\approx0.853553$, so
$1/\cos^2\frac\pi8=\frac4{2+\sqrt2}=4-2\sqrt2\approx1.171573$ and $\theta=\log_2(4-2\sqrt2)=\ln(1.171573)/\ln2\approx0.158348/0.693147\approx0.22845$.
This matches the proof file. Check of $F(|T\rangle)$: the Bloch vector of $|T\rangle$ is $(1/\sqrt2,1/\sqrt2,0)$; the six one-qubit
stabilizer states have Bloch vectors $\pm e_j$, and $|\langle s|T\rangle|^2=(1+\vec s\cdot\vec t)/2$ is maximal at $(1+1/\sqrt2)/2=\cos^2\frac\pi8$.

**3.2 Definitions.** [[S0040]]: $\mathrm{cap}_M(\psi)=\max_S\|P_S\psi\|^2$ over sets of $M$ stabilizer states,
$\chi_\delta(\psi)=\min\{M:\mathrm{cap}_M(\psi)\ge1-\delta^2\}$, $F=\mathrm{cap}_1$. For a unit stabilizer state $s$, $\|P_{\{s\}}w\|^2=|\langle s,w\rangle|^2$,
so $F(w)=\max_s|\langle s,w\rangle|^2$ as in the proof file. [[S2301]]: $\xi=\Lambda_S^2$, $\Lambda_S$ the least $\ell_1$ norm of coefficients over
stabilizer decompositions; the proof file uses the same (infimum; it is attained since the dictionary is finite, not needed).
The restatement of EXT_lin in `README.md#01-reductions` agrees word for word with the Statement of [[S42216]].
$\chi_\delta(w)$ is finite: the $2^n$ computational basis states give $\mathrm{cap}_{2^n}(w)=1$.

**3.3 Lemma 1.** For $v=\sum_ic_is_i$: $|\langle v,w\rangle|\le\sum_i|c_i||\langle s_i,w\rangle|\le(\sum_i|c_i|)\sqrt{F(w)}$, using
$|\langle s_i,w\rangle|^2\le F(w)$ for unit $s_i$. Infimum over decompositions, then square: $|\langle v,w\rangle|^2\le\xi(v)F(w)$. Correct.
It needs no unit-norm or rank hypothesis on $v$; $\Lambda_S$ is $1$-homogeneous, so $\xi(cv)=|c|^2\xi(v)$.

**3.4 Lemma 2.** Since $\chi_\delta(w)=r$ is a minimum, $\mathrm{cap}_r(w)\ge1-\delta^2$, and the max over the finite family of
$r$-sets is attained by some $\Sigma$. $v=P_\Sigma w$ lies in $\mathrm{span}\,\Sigma$, so $\chi(v)\le|\Sigma|=r$. As $P_\Sigma$ is a Hermitian
idempotent, $\langle v,w\rangle=\langle P_\Sigma w,w\rangle=\|P_\Sigma w\|^2=\|v\|^2$, so $|\langle\hat v,w\rangle|^2=\|v\|^4/\|v\|^2=\|v\|^2\ge1-\delta^2$. Correct.
Edge case "approximant zero": excluded, because $\|v\|^2\ge1-\delta^2>0$ for $\delta<1$. At $\delta=1$ the lemma would fail
($\chi_1=0$ or $v=0$), and the card rightly restricts to $\delta<1$.

**3.5 Theorem A (i).** Let $N_0$ be the threshold of EXT_lin and $n\ge N_0$. If $r=\chi_\delta(w)\le n^{2+\epsilon}$, Lemma 2 gives unit
$\hat v$ with $\chi(\hat v)\le r\le n^{2+\epsilon}$; $\hat v\ne0$, so EXT_lin applies: $\xi(\hat v)\le2^{\theta'n}$. Lemma 1:
$1-\delta^2\le|\langle\hat v,w\rangle|^2\le2^{\theta'n}F(w)$. Correct, with threshold $N_0$ independent of $\delta$ and $w$.
Non-integer $n^{2+\epsilon}$: both the hypothesis of (i) and that of EXT_lin read "$\le n^{2+\epsilon}$" on integer ranks, i.e.
$\le\lfloor n^{2+\epsilon}\rfloor$; they match, so no rounding is lost.

**3.6 Theorem A (ii) and the threshold.** The direction of multiplicativity used, $F(T^{\otimes n})\le\cos^{2n}\frac\pi8=2^{-\theta n}$, is the
nontrivial one (the lower bound is the product stabilizer state); it is the cited literature fact, also used in refereed
[[S2305]](3). Suppose $n\ge N_0$ and $\chi_\delta(T^{\otimes n})\le n^{2+\epsilon}$. Then (i) gives $2^{-\theta n}\ge F(T^{\otimes n})\ge(1-\delta^2)2^{-\theta'n}$,
i.e. $(\theta-\theta')n\le\log_2\frac1{1-\delta^2}$. Since $\theta-\theta'>0$, this is false for
$n>\max\{N_0,\ \log_2(1/(1-\delta^2))/(\theta-\theta')\}$. I recomputed this threshold and it is the one in the proof file, with
$N_0$ added (the proof file carries $N_0$ only through "large enough for EXT_lin" in (i)). Examples: $\delta=0$ gives
threshold $\max\{N_0,0\}=N_0$ (then $\chi_0=\chi$, exact rank, and (ii) is $\chi(T^{\otimes n})>n^{2+\epsilon}$); $\delta=\frac12$, $\theta'=0.2$ gives
$\log_2\frac43/0.02845\approx0.415/0.02845\approx14.6$.
Edge case $\theta'<0$: then EXT_lin is false (every nonzero $v$ has $\Lambda_S(v)\ge\|v\|$ by the triangle inequality, so
$\xi(v)\ge\|v\|^2>2^{\theta'n}\|v\|^2$), and the implication is vacuous. Edge case $\delta=0$: covered above, no division by zero.

**3.7 Match with S41800.** [[S41800]]: there are $0<\delta<1$ and $\epsilon>0$ with $\chi_\delta(T^{\otimes n})\ge n^{2+\epsilon}$ for all large $n$.
Take any $\delta\in(0,1)$ (e.g. $\frac12$) and the $\epsilon$ of EXT_lin; (ii) gives the strict inequality $>$, hence $\ge$.
The quantifiers are in the right order: $\epsilon,\theta',N_0$ come from the hypothesis; for each $\delta$ the threshold depends
on $\delta,\theta',N_0$ only; $\delta$ is fixed before $n\to\infty$. The conclusion is stronger than [[S41800]] (every $\delta$).

**3.8 Context paragraph.** (a) For every $n$-qubit $v$: $v=\sum_xv_x|x\rangle$ with $|x\rangle$ stabilizer states, so
$\Lambda_S(v)\le\sum_x|v_x|\le2^{n/2}\|v\|$ by Cauchy-Schwarz over $2^n$ entries; squaring, $\xi(v)\le2^n\|v\|^2$. Correct.
(b) At $k=\lfloor n^{2+\epsilon}\rfloor\ge n^2$ (as $n^2$ is an integer $\le n^{2+\epsilon}$), $\log_2(2k)\ge1$ gives
$12\sqrt{k\log_2(2k)}\ge12\sqrt k\ge12n>n$, so $\mathcal S(k)>2^n$ for every $n\ge1$; the other bound of [[S2301]](2), $2^k-1\ge2^{n^2}-1$,
is no better for $n\ge2$. Correct. The phrase "no bound better than the trivial one is carded" is a claim about the ledger which I did not
audit; it is not part of the Statement.

### 4 Problems found

No fatal problem and no gap. Wording issues:

1. (wording) Proof of (ii) in `README.md#01-reductions`: "This fails once $n>\log_2(1/(1-\delta^2))/(\theta-\theta')$" omits the EXT_lin
   threshold $N_0$; the correct threshold is $n>\max\{N_0,\log_2(1/(1-\delta^2))/(\theta-\theta')\}$. The Statement says "all
   sufficiently large $n$", so it is unaffected.
2. (wording) Card Description step 2: "Every decomposition of $\hat v$ bounds $|\langle\hat v,w\rangle|\le\Lambda_S(\hat v)\sqrt{F(w)}$". Each
   decomposition gives the bound with its own $\sum_i|c_i|$; the bound with $\Lambda_S$ follows after the infimum (as Lemma 1
   says correctly).
3. (wording) Remark after Theorem A: "the analogue for $\phi^{\otimes n}$ ... with $\theta$ replaced by $\log_2(1/F(\phi))$" needs EXT_lin
   with $\theta'<\log_2(1/F(\phi))$. This follows from EXT_lin as stated only when $F(\phi)\le\cos^2\frac\pi8$; otherwise it is a
   different hypothesis. Not part of the Statement.
4. (note, not a defect) The Statement does not say $\theta'\ge0$; for $\theta'<0$ the hypothesis is false (Section 3.6), so
   nothing breaks.
5. (not checked) The comparison "of [[S41811]] with a weaker hypothesis" in the Description; I did not read [[S41811]].

### 5 Recommendation

Accept: I confirm the Statement of S42217 as proved by Lemmas 1, 2 and Theorem A of `README.md#01-reductions`, together with the
cited multiplicativity of stabilizer fidelity (Bravyi et al. 2019, Prop. 1). This report may be added to `referees`.
Optionally fix wording issues 1 and 3 in the proof file and 2 in the Description (none touches the immutable Statement).
The reduction is sound but shallow: all the difficulty of reaching [[S41800]] this way sits in the hypothesis [[S42216]].

# 04-referee-s42218

## Referee report on S42218 (EXT_gamma implies EXT_lin)

### 1 Verdict

Verdict: Correct

The Statement of [[S42218]] is true and Theorem B of `README.md#01-reductions` proves it. The only points worth a note are
wording issues: the Statement and the proof take $\gamma>0$ for granted (the hypothesis forces it, see 3.1), and the
Description says "follows from [[S42120]]" where [[S42120]] is a question (read: from a positive answer to it). The
remark that [[S42121]] and [[S42126]] conclude [[S39565]] is correct.

### 2 Sources read

- `ledger/cards/S42218-reduction-EXT-gamma-implies-EXT-lin.md` (the card).
- `attacks/auto-S42216-linear-extent/README.md#01-reductions`, notation, Lemma 1 and Theorem B.
- `ledger/cards/S39565-Conj-EXT-gamma-rank-extent-exponent-below-one-half.md` (hypothesis; definition of $\mathcal S_{\rm opt}$).
- `ledger/cards/S42216-Conj-EXT-lin-linear-exponent-extent-at-superquadratic-rank.md` (conclusion).
- `ledger/cards/S0001-stabilizer-rank.md` ($\chi$), `ledger/cards/S2301-pauli-block-elimination-and-rank-extent-bound.md` ($\xi=\Lambda_S^2$).
- `ledger/cards/S42121-reduction-polynomial-rank-extent-gives-exponential-fixed-error-rank.md`,
  `ledger/cards/S42126-reduction-MESO-implies-EXT-gamma.md`, `ledger/cards/S42125-Conj-MESO-square-rank-extent-below-trivial.md`.
- `ledger/dossiers/dossier-S39565.md` (only to locate the file of S42126 and to see the statuses of S42120, S42121, S42126).

### 3 Step-by-step check

Notation: $\theta=\log_2(1/\cos^2\frac\pi8)=\log_2(4-2\sqrt2)\approx0.2284>0$, so the interval $(0,\theta)$ is nonempty.

3.1 The constants. Assume $\log_2\mathcal S_{\rm opt}(k)\le Ck^\gamma$ for all $k\ge1$, with $\gamma<\frac12$.
- $C\ge0$: every nonzero $v$ has $\Lambda_S(v)\ge\|v\|$ (triangle inequality, stabilizer states are unit), so
  $\xi(v)\ge\|v\|^2$ and $\mathcal S_{\rm opt}(1)\ge1$, hence $0\le C\cdot1^\gamma=C$. (If one did not want this, the case
  $C\le0$ is immediate anyway: then $\xi(v)\le\|v\|^2\le2^{\theta'n}\|v\|^2$.)
- $\gamma>0$ is forced: $\mathcal S_{\rm opt}$ is unbounded. By Lemma 1 of `README.md#01-reductions` with $w=\hat v$,
  $\xi(v)/\|v\|^2\ge1/F(\hat v)$, and $F(T^{\otimes m})\le\cos^{2m}\frac\pi8$ ([[S4550]], used the same way in [[S42121]]),
  while $\chi(T^{\otimes m})\le2^m$. So $\mathcal S_{\rm opt}(2^m)\ge(4-2\sqrt2)^m\to\infty$. If $\gamma\le0$, then $Ck^\gamma\le C$
  for $k\ge1$, a contradiction. Hence the hypothesis can only hold with $\gamma\in(0,\frac12)$, and for $\gamma\le0$ the
  Statement is vacuously true. The card's Description also cites $\mathcal S_{\rm opt}(k)\ge k^{0.576}/O(1)$ in [[S39565]].
- $\epsilon=\frac12(\frac1\gamma-2)$: for $0<\gamma<\frac12$, $\frac1\gamma>2$, so $\epsilon>0$. Checked.
- Identity: $(2+\epsilon)\gamma=2\gamma+\frac\gamma2(\frac1\gamma-2)=2\gamma+\frac12-\gamma=\gamma+\frac12$. Checked, and
  $\gamma+\frac12<1$ because $\gamma<\frac12$.

3.2 Monotonicity of $\mathcal S_{\rm opt}$. The set $\{v:\chi(v)\le k\}$ (over all $n\ge1$) grows with $k$, so the supremum
is nondecreasing. Checked. In fact the proof does not need it: since $\chi(v)$ is an integer and
$\chi(v)\le n^{2+\epsilon}$, already $\chi(v)\le k:=\lfloor n^{2+\epsilon}\rfloor$, so $v$ lies in the set defining
$\mathcal S_{\rm opt}(k)$ and $\xi(v)\le\mathcal S_{\rm opt}(k)\|v\|^2$ by definition of the supremum.

3.3 Rounding and $k\ge1$. For $n\ge1$, $n^{2+\epsilon}\ge1$, so $k=\lfloor n^{2+\epsilon}\rfloor\ge1$ and the hypothesis,
stated for all $k\ge1$, applies. The vector $v$ is on $n\ge1$ qubits and nonzero, as the supremum requires. Checked.

3.4 The chain of inequalities. $\xi(v)\le\mathcal S_{\rm opt}(k)\|v\|^2\le2^{Ck^\gamma}\|v\|^2$. Since $\gamma>0$ and
$k\le n^{2+\epsilon}$, $k^\gamma\le n^{(2+\epsilon)\gamma}=n^{\gamma+1/2}$, and with $C\ge0$ this gives
$2^{Ck^\gamma}\le2^{Cn^{\gamma+1/2}}$. Both uses of the signs of $\gamma$ and $C$ are justified by 3.1. Checked.

3.5 The threshold. Fix $\theta'\in(0,\theta)$. Then $Cn^{\gamma+1/2}\le\theta'n$ iff $n^{1/2-\gamma}\ge C/\theta'$, i.e. for all
$n\ge N(\theta'):=\max\{1,(C/\theta')^{2/(1-2\gamma)}\}$. The exponent $\frac12-\gamma$ is positive and $\theta'>0$, so the
threshold is finite; it depends on $\theta'$, $C$ and $\gamma$ only, not on $v$. Checked.

3.6 Match with [[S42216]]. [[S42216]] asks for some $\epsilon>0$ and some $\theta'<\theta$ such that for all sufficiently
large $n$ every nonzero $n$-qubit $v$ with $\chi(v)\le n^{2+\epsilon}$ has $\xi(v)\le2^{\theta'n}\|v\|^2$. Theorem B
supplies $\epsilon=\frac12(\frac1\gamma-2)>0$ and, for each $\theta'\in(0,\theta)$, the threshold $N(\theta')$ of 3.5;
taking any one such $\theta'$ (say $\theta/2$) gives exactly the existential statement. The quantifier order
("there are $\epsilon,\theta'$; then for all large $n$; then for every $v$") is respected: $N$ is chosen after
$\epsilon,\theta'$ and before $v$. The objects agree: $\chi$ of [[S0001]], $\xi=\Lambda_S^2$ of [[S2301]] in both
[[S39565]] and [[S42216]]. The restriction $\theta'>0$ loses nothing: $\theta'\le0$ is impossible for $n\ge1$, since
$|T\rangle\otimes|0\rangle^{\otimes(n-1)}$ has rank 2 and extent above 1.

3.7 The Description's remark.
- [[S42121]] (refereed twice) concludes [[S39565]]: its part 1 gives, for every $\gamma\in(0,\frac12)$, a $C'$ with
  $\xi(v)\le2^{C'k^\gamma}\|v\|^2$ whenever $\chi(v)\le k$, i.e. $\log_2\mathcal S_{\rm opt}(k)\le C'k^\gamma$ for all $k\ge1$.
  Its hypothesis is a positive answer to the question [[S42120]]. Its front matter lists `concludes: [S39565, ...]`.
- [[S42126]] (refereed twice) concludes [[S39565]] from [[S42125]] with the same $\epsilon\in(0,1)$ that [[S42125]]
  quantifies over, for every $\gamma\in(\frac{1-\epsilon}{2-\epsilon},\frac12)$; this interval is nonempty because $\epsilon>0$,
  and its $\gamma$ are positive. Its front matter lists `concludes: [S39565]`.
- Composing with S42218 gives EXT_lin from a positive answer to [[S42120]] and from [[S42125]]. Correct.

### 4 Problems found

1. Wording issue. The Statement and Theorem B write $\epsilon=\frac12(\frac1\gamma-2)$ for the constant $\gamma<\frac12$ of
   [[S39565]], and the proof uses $k^\gamma\le n^{(2+\epsilon)\gamma}$, both of which need $\gamma>0$ (for $\gamma<0$ the
   formula gives $\epsilon<0$, for $\gamma=0$ it is undefined). Nothing is wrong, because the hypothesis cannot hold
   with $\gamma\le0$ ($\mathcal S_{\rm opt}$ is unbounded, 3.1), so those cases are vacuous. A sentence in the proof
   file ("necessarily $0<\gamma$, since $\mathcal S_{\rm opt}$ is unbounded; and $C\ge0$ since $\mathcal S_{\rm opt}(1)\ge1$")
   would close it. The Statement itself need not change.
2. Wording issue. The Description says EXT_lin "follows from [[S42120]]"; [[S42120]] is a question, so the precise
   reading is "from a positive answer to [[S42120]]", as [[S42121]] puts it.
3. Wording issue (no effect). The proof invokes monotonicity of $\mathcal S_{\rm opt}$, which is true but not needed:
   $\chi(v)$ is an integer, so $\chi(v)\le\lfloor n^{2+\epsilon}\rfloor$ directly (3.2).

No fatal problem and no gap.

### 5 Recommendation

Record this verdict (Correct) in the History of [[S42218]] and list this file under `referees`. Optionally add the
one-line remark of problem 1 to Theorem B in `README.md#01-reductions` and the words "a positive answer to" to the card's
Description (Description edits are allowed; the Statement stays as is).
