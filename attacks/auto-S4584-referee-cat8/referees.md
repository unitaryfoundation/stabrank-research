# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s4584

## Referee report: S4584 ($\chi(\mathrm{cat}_8) = 6$)

Proof checked: `attacks/auto-S4584-referee-cat8/README.md#01-proof-s4584`.

Referee: independent agent (not the prover), 2026-12-02. Cards read: S0001, S0002, S0007, S0012, S4584.

### 0. Statement and convention (S0002)

- S0002 defines $|\mathrm{cat}_m\rangle\propto\sum_{|x|\text{ even}}i^{|x|/2}|x\rangle$. This is the even-weight part of
  $T^{\otimes m}\propto\sum_x\omega^{|x|}|x\rangle$, $\omega=e^{i\pi/4}$, since $\omega^{|x|}=i^{|x|/2}$ for even $|x|$. The proof's
  $c_m$ is exactly this unnormalised vector, and $c_m\ne0$.
- $\chi$ (S0001) is invariant under nonzero scalars, so $\chi(c_m)=\chi(\mathrm{cat}_m)$, and S0007, S0012 (stated for
  $\mathrm{cat}_6$, $\mathrm{cat}_7$) apply to $c_6$, $c_7$.
- The card's Statement "$\chi(\mathrm{cat}_8)=6$" with this convention is exactly what the proof concludes. Match: yes.

### 1. Facts F1, F2 about stabilizer states

**F1 (projection of one qubit).** Checked.
- Dehaene–De Moor: a stabilizer state is, up to a scalar, $\sum_{x\in A}i^{\ell(x)}(-1)^{q(x)}|x\rangle$ with $A$ affine;
  conversely every such vector is a stabilizer state. Both directions are needed and both are standard.
- Fixing $x_p=b$: $A\cap\{x_p=b\}$ is empty (if $A\subseteq\{x_p=1-b\}$), giving $0$, or an affine subspace $A'$
  (all of $A$ or a hyperplane in it). Correct.
- Deleting coordinate $x_p$ on $A'$ is injective because $x_p$ is constant there; the image is affine in $\mathbb F_2^Q$.
- Pullback of the phase. Small imprecision in the text: "pulled back remain linear and quadratic (up to
  constants)". The pullback of $\ell$ under an affine map is linear over $\mathbb F_2$, but the exponent of $i$ is read in
  $\mathbb Z_4$, and the $\mathbb Z_4$ lift of an XOR differs from the sum of lifts by an even quadratic term:
  $\mathrm{lift}(a_1\oplus\dots\oplus a_k)\equiv\sum a_j-2\sum_{j<l}a_ja_l\pmod 4$ (checked for $t$ ones, $t=0..4$:
  $t-t(t-1)\equiv t\bmod 2$ in $\mathbb Z_4$). So the correction is a term $2\cdot(\text{quadratic})$, absorbed into
  $(-1)^{q}$, not a constant. The class $\{\ell+2q\}$ of $\mathbb Z_4$-valued functions is closed under affine pullback,
  which is the standard fact used; the conclusion of F1 is right. Presentation remark, not a gap.
- (Alternative check: $\langle b|_p$ is a Pauli-$Z$ projection followed by discarding a qubit in a product state, and
  post-selected Pauli measurement maps stabilizer states to stabilizer states or $0$. Same conclusion.)

**F2 (contraction with a two-qubit stabilizer bra).** Checked.
- $s\otimes s'$ is a stabilizer state on $Q\cup\{p,q\}\cup Q'$ (product of stabilizer states).
- The contracting bra $\langle00|-i\langle11|$ is $\sqrt2\,\langle\varphi_0|$ with $\varphi_0$ a normalised stabilizer state; a
  two-qubit Clifford $U$ with $U|00\rangle=\varphi_0$ exists (stabilizer states are the Clifford orbit of $|00\rangle$). The
  text writes $U|00\rangle=|\varphi\rangle$ ignoring the factor $\sqrt2$; harmless, scalars do not matter.
- $U^\dagger_{pq}(s\otimes s')$ is a stabilizer state; applying $\langle0|_p$ then $\langle0|_q$ uses F1 twice (after the
  first step the vector is $0$ or a stabilizer state; F1 is stated for any qubit, not only the last). Correct.

### 2. Restriction map and monotonicity

- $(I\otimes\langle0|_m)c_m=\sum_{|x|\text{ even},\,x_m=0}i^{|x|/2}|x'\rangle$ with $x=(x',0)$, $|x|=|x'|$. As $x'$ ranges over
  $\mathbb F_2^{m-1}$, the condition is $|x'|$ even, phase $i^{|x'|/2}$. So the image is exactly $c_{m-1}$. Correct
  (for $m\ge2$; at $m=8$ the image is $c_7$).
- Linearity: from $c_m=\sum_j a_js_j$, $c_{m-1}=\sum_ja_j(I\otimes\langle0|)s_j$; each term is a stabilizer state or $0$ by
  F1; dropping the zero terms gives a decomposition of $c_{m-1}$ with at most $r$ terms. Hence
  $\chi(c_{m-1})\le\chi(c_m)$. Correct.
- With S0012 ($\chi(\mathrm{cat}_7)=6$, refereed, taken as given): $\chi(\mathrm{cat}_8)\ge6$. Correct.
- Note for the record: only the lower half $\chi(\mathrm{cat}_7)\ge6$ of S0012 is used, and it rests on the
  floating-point exhaustive search described on S0012 (no exact certificate). That is inherited, not a defect of
  this proof; the card's Evidence already says so.

### 3. Gluing computation

Setup: $c_m$ on qubits $1..m$, $c_{m'}$ on $m+1..m+m'$, contract $p=m$, $q=m+1$ with $\langle00|-i\langle11|$.
- Bra: the conjugate of $c_2=|00\rangle+i|11\rangle$ is $\langle00|+\bar i\langle11|=\langle00|-i\langle11|$. Correct, and $c_2$ is a
  stabilizer state ($S$ on one qubit of $|00\rangle+|11\rangle$).
- $(\langle00|-i\langle11|)|a\,b\rangle=\delta_{a0}\delta_{b0}-i\,\delta_{a1}\delta_{b1}$, so only $a=b$ survives.
- $a=b=0$: $x=(x',0)$, $y=(0,y')$ even means $|x'|,|y'|$ even; amplitude $i^{|x'|/2}i^{|y'|/2}=i^{(|x'|+|y'|)/2}$
  (integer exponents, so the product rule is valid). Correct.
- $a=b=1$: $|x'|+1$, $|y'|+1$ even, so $|x'|,|y'|$ odd; amplitude
  $(-i)\,i^{(|x'|+1)/2}\,i^{(|y'|+1)/2}=(-i)\,i^{(|x'|+|y'|+2)/2}=(-i)(i)\,i^{(|x'|+|y'|)/2}=i^{(|x'|+|y'|)/2}$, using
  $(-i)\cdot i=1$; all exponents integers. Correct.
- Coverage: for $z=(x',y')\in\mathbb F_2^{m-1}\times\mathbb F_2^{m'-1}$, $|z|$ even iff $|x'|\equiv|y'|\pmod2$; exactly one of the
  two cases applies, and $z$ determines $(x',y')$ and $a=b$ uniquely, so each even-weight $z$ appears exactly once,
  with amplitude $i^{|z|/2}$. Odd-weight $z$ get nothing. Length $m+m'-2$. So the contraction maps
  $c_m\otimes c_{m'}$ to $c_{m+m'-2}$ exactly (no extra scalar). Correct. For $m=6$, $m'=4$: $c_8$.
- Rank transfer: by bilinearity $c_{m+m'-2}=\sum_{j,k}a_jb_k\langle\varphi|_{pq}(s_j\otimes s'_k)$, each term stabilizer or
  $0$ by F2, so $\chi(c_{m+m'-2})\le\chi(c_m)\chi(c_{m'})$. Correct.

### 4. Two-term decomposition of cat_4

- Target: $c_4$ has amplitude $i^0=1$ at $0000$, $i^1=i$ at each of the $\binom42=6$ weight-2 strings, $i^2=-1$ at
  $1111$, and $0$ at odd weight. Matches the left side of the displayed identity.
- First term: $(|00\rangle+i|11\rangle)^{\otimes2}=|0000\rangle+i|0011\rangle+i|1100\rangle+i^2|1111\rangle$; $i^2=-1$. Correct.
- Second term: $(|01\rangle+|10\rangle)^{\otimes2}=|0101\rangle+|0110\rangle+|1001\rangle+|1010\rangle$, times $i$. Correct.
- Entry by entry: $0000\mapsto1$ (first only); $0011,1100\mapsto i$ (first only); $0101,0110,1001,1010\mapsto i$
  (second only); $1111\mapsto-1$ (first only); the two supports are disjoint and their union is all even-weight
  strings; no odd-weight string occurs. All 8 entries match.
- Both terms are tensor products of two-qubit stabilizer states ($|00\rangle+i|11\rangle$, and
  $|01\rangle+|10\rangle=(X\otimes I)(|00\rangle+|11\rangle)$), hence stabilizer states. So $\chi(c_4)\le2$. Correct.

### 5. Conclusion

- Upper: S0007 gives $\chi(c_6)\le3$ (refereed, taken as given; scale invariance per section 0); section 4 gives
  $\chi(c_4)\le2$; section 3 with $m=6$, $m'=4$ gives $\chi(c_8)\le6$.
- Lower: section 2 with S0012 gives $\chi(c_8)\ge\chi(c_7)=6$.
- Hence $\chi(\mathrm{cat}_8)=6$, which is the card's Statement under the S0002 convention.
- The proof uses exactly the cards in the card's `uses` (S0001, S0002, S0007, S0012); nothing else is needed.

Remarks for the coordinator (no effect on the verdict):
1. Card S4584's `proofs` field points at `writeup/tclass/note.tex`, which the proof file reports is no longer in the
   repository; it should point at `attacks/auto-S4584-referee-cat8/README.md#01-proof-s4584` (plus the QPG citation).
2. F1's sentence "pulled back remain linear and quadratic (up to constants)" should say that the $\mathbb Z_4$ lift of the
   pulled-back linear part changes by an even quadratic term, absorbed into $(-1)^q$ (section 1).
3. The lower bound inherits the floating-point status of S0012.

Verdict: Correct
