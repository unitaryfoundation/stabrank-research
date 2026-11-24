# Round 60, referee 10: line 05 (AND exponent)

Status: DONE (2026-11-23). Every PROVED claim of line 05 was re-derived. No card is Wrong. S39561 and S39562 are Correct. S39560, S39563, S39566 and S39567 are Correct with fixes. The open cards S39564 and S39565 are well posed, and both duplicate existing statements (§2.3). One reading is wrong. Twists do **not** block the AND transfer at a tower step: the twist cost comes from pairing with a fixed bra, and a random Hadamard–diagonal frame on $R$ removes it at a loss of $\log_2|T|$ (new card S39720, PROVED). S39562 is consistent with line 02's split S39446. The same vacuity mechanism shows that SBP$_a$ is TG$'$ modulo AND (new cards S39721 and S39722, PROVED). New cards S39720–S39722 are in `cards-10/`; S39723–S39749 are unused. No ledger edits, no numerics.

## 0 Inputs read

- Read in full: `00-brief.md`; `05-and-exponent.md`; cards S39560–S39567; ledger S2300–S2303, S2305, S2306, S0023, S0039, S0067, S4454, S4455, S38251, S38330, S39220; `writeup/qup2.tex`; round 51 `21-fs-zero-state.md`, `26-referee-10.md`, `00-brief.md`, `30-wave4-brief.md`.
- Read in part: round 51 `91-rank-extent.md` (§0–1.4, §3.3–6), line 01 `01-formulation.md` §1.1–1.6, line 02 `02-full-support-reduction.md` §0–Claim 7(c).
- Read as INDEX rows only: S4476, S4517 (via round 51's summary), S4552, S38190, S38191.
- Not read: `writeup/dicke-proxy/`, `attacks/dicke-program/`. I did not read the Bravyi et al. paper (no web), so the citation in S39566 is checked against memory and against S2305(3) only.

## 1 Verdicts per card

### S39562 (conversion barrier): Correct

**Exact hypothesis.** A representation of the *whole tower* $W_m^{\otimes J}|_{O^J}$ as a combination of $K'$ phases on the affine space $O^J$. This is the same as line 02's $K_{\rm eff}=\sum_tQ(c_t)$, where $c_t$ is the full codimension of a term in $O^J$, so cross-block codimension $\kappa_t$ and twists' $X$-parts are included. The loss is $K'\le m^\theta\chi(W_m^{\otimes J})$, for infinitely many $m$, at any $J=J(m)\ge1$.

**Exact conclusion.** $c_Q=\inf_N\log_2\mathrm{fs}(N)/N=0$, i.e. $\mathrm{fs}$ is subexponential. This contradicts the exponential ($\mathbb Z_4$) QUP. It does **not** contradict AND$_{2+\epsilon}$.

Re-derivation (PROVED):
- (1) This is S39560 with $A=O^J$, $d=(m-1)J$, $S=E^J$, $|S|=m^J$.
- (2) By S0030 and submultiplicativity, $\chi\le\lceil m/2\rceil^J\le m^J$. For $m\ge8$ we have $m-1-\log_2m\ge m/2$, so $w=\lfloor(m-1-\log_2m)J\rfloor\ge mJ/2-1\ge mJ/4$. The bound $\mathrm{fs}(a+b)\le\mathrm{fs}(a)\mathrm{fs}(b)$ holds by tensoring decompositions (a tensor product of phases is a phase, and $\delta_0\otimes\delta_0=\delta_0$). Fekete's lemma then gives $c_Q=\inf$, so $c_Q\le(\theta+J)\log_2m/(mJ/4)\le4(\theta+1)\log_2m/m\to0$. The hypothesis can even be weakened to $K'\le2^{o(m)}\chi$.
- (3) An even term of an optimal decomposition is killed by $\frac12(1-Z^{\otimes C_i})$, which fixes the (odd) target, so all terms lie in $O^J$ ([[S0316]]). Write $N=(m-1)J$. Then $N-w=\lceil J\log_2m\rceil$, because $N$ is an integer. If every term had support dimension $d_0>N-w$, then S39561 with $\tau=N-d_0<w$ would give $\chi\ge E'(w,\tau)\ge E_\infty(d_0-\lceil J\log_2m\rceil)$. The second inequality holds because $E(\cdot,d)$ is nonincreasing in the number of qubits (round 51 S9006, refereed in `26-referee-10.md`). The bound follows.

Sharpening (optional, PROVED). Replace the union-bound flat by the transversal slice $\Lambda_u=\{x\in O^J:x_{b,u_b}=1\ \forall b\}$, which has dimension $(m-2)J$ and meets $E^J$ in one point (line 02, S39441(a)). Then (1) becomes $K'\ge\mathrm{fs}((m-2)J)$, and the dimension bound in (3) improves to $J+\frac Jc\log_2\lceil m/2\rceil$ (codimension of a term in $\Lambda_u$ is at most $N-d_0$). As written, S39562(1) is dominated by S39441(a); `related` should cite it.

### S39560 (point target universal): Correct with fixes

Re-derivation (PROVED). Translate a point of $S$ to $0$. A nonzero vector lies in exactly a fraction $(2^w-1)/(2^d-1)$ of the $w$-dimensional subspaces (ratio of Gaussian binomials $[{d-1\atop w-1}]/[{d\atop w}]$). With $2^w\le2^d/|S|$:
$$(|S|-1)(2^w-1)\le2^d-2^d/|S|-|S|+1<2^d-1,$$
because $|S|+2^d/|S|>2$ unless $d=0$. The restriction of a $\mathbb Z_4$ phase to a linear or affine subspace is a phase. For the $\mathbb Z_4$-linear part, $x_i=y_1\oplus\dots\oplus y_r$ lifts to $\sum y_j-2\sum_{j<k}y_jy_k \pmod 4$, which is quadratic. Lower example: $\delta_0^{(w^*)}\otimes1$. The equivalence clause holds in both directions, as written.

**Fix.** The proof shows that every $g$ has $\log_2(2^d/|\mathrm{supp}\,g|)<w^*(K)+1$. It does not show this for the supremum: $U(K)$ is a supremum over infinitely many $d$, and deficits might accumulate at $w^*+1$. So "$U(K)<w^*(K)+1$" must read "$U(K)\le w^*(K)+1$". I could neither prove nor refute strictness in general. It holds at $K=2$, because level sets of a $\mathbb Z_4$-quadratic phase have density at most $\frac34$, so $U(2)=2$. The equivalence clause is unaffected.

**Duplicate.** Line 01's S39401(i) states $A(s)\le U(s)\le A(s)+1$ (with $\le$), proved by random restriction. Recommendation: adopt S39401, add S39560's union-bound proof as a second pointer, and do not adopt S39560's statement.

### S39561 (pinned restriction) and the definition of $E'$: Correct

**Definition.** $E'(w,\tau)$ is the least number of $w$-qubit stabilizer states, each with support codimension at most $\tau$, whose span contains $|0^w\rangle$. This is round 51's $E'(m,\tau)$ (S9004), where codimension is $\dim(L_s\cap\Lambda_Z)$, the number of independent $Z$-type stabilizers. So:
- $E'(w,0)=\mathrm{fs}(w)$;
- $E'(w,\tau)=E(w,w-\tau)$;
- $E'$ is nonincreasing in $\tau$;
- $E'(w,\tau)\ge E_\infty(w-\tau)$, because $E(m,d)$ is nonincreasing in $m$ (S9006 item 1: tensor every member with $|0\rangle$).

All consistent with the card.

**Proof re-derived (PROVED, coefficient-free).**
- A flat $D\ni x_0$ of dimension $w$ inside $A$ with $D\cap S=\{x_0\}$ exists by the S39560 count, so $f|_D=f(x_0)\delta_{x_0}$.
- If $\mathrm{supp}\,s_k\cap A$ has dimension at least $d-\tau$ and meets $D$, then the intersection has dimension at least $(d-\tau)+w-d$ (two affine subspaces of $A$).
- Restriction to an affine subspace keeps stabilizer functions.
- Affine relabelling $D\to\mathbb F_2^w$ is a CNOT/$X$ circuit, so it preserves support dimensions.

**Optional generalisation (PROVED, same proof).** For *every* affine $D\subseteq A$ with $|D\cap\mathrm{supp}\,f|=1$, $K\ge E'(\dim D,\tau)$. For $W$ this gives $w=m-2$ via $\Gamma_u=\{x\in O:x_u=1\}$, and $(m-2)J$ via $\Lambda_u$, instead of $\lfloor m-1-\log_2m\rfloor$ and $\lfloor(m-1-\log_2m)J\rfloor$. This improves S39562 and S39567 by $\log_2m-1$ dimensions per block. Not needed for any conclusion.

### S39567 (tower-step slice transfer): theorem Correct; barrier reading Wrong (fix: S39720)

**Theorem re-derived (PROVED).**
- $\langle b|_R(W_m\otimes\Psi)=\langle b|\Psi\rangle W_m$.
- By [[S38330]](b), $\langle b|_Rt$ is $0$ or a stabilizer state supported on $P_t\cap\tau_t^{-1}(\Lambda)=\tau_t^{-1}(\Lambda\cap I_t)$, with $\dim I_t=r_t$. So its codimension in $P_t$ is at most $r_t$.
- By [[S39220]](a), $\dim P_t=n_t+\dim B_t-1\ge n_t-1$, so $\mathrm{codim}_{O_C}P_t\le m-n_t$. The case $n_t=0$ is trivial.
- Apply S39561 with $A=O_C$, $|S|=m$.

**Consequences.**
- (a) Correct, and the NORM-BASED label is right. It rests on round 51 S9006 item 2: $E(m,d)=\Omega(d^2/\log d)$ uniformly. That card is refereed in `26-referee-10.md`, where the referee asks for the label "coefficient-based", but it is not in the ledger.
- (b) Correct as a conditional. Note that the $E$-form $E_\infty(d)\ge cd^{2+\epsilon}$ is a priori *stronger* than AND$_{2+\epsilon}$, since $E_\infty\le\mathrm{fs}$. The card should say so.
- (c) The citation of [[S38251]](e) is exact.
- (d) Correct under its hypothesis.

**What is wrong is the reading.** Consequence (c), the title, §1.8(c),(d) and the hand-back all say that the twist $r_t$ "is what blocks" the AND transfer, and that the transfer "is exactly as hard as bounding $\max_t[(m-n_t)+r_t]$" (SKETCH). This is false in its strong form. The twist cost comes from pairing with one fixed bra $b$.

Average instead over the frames $H_RD_B$, where $D_B$ is a diagonal Clifford with uniform symmetric $B$. This is line 02's Claim 3(a), which I re-derived in S39720's proof. Then each term's support codimension exceeds its $C$-marginal codimension by at most $\lfloor\log_2|T|\rfloor+1$, for some $B$, simultaneously for all terms. The result is S39720:
$$|T|\ \ge\ E'\big(m-2,\ \tau_0+\lfloor\log_2|T|\rfloor+1\big)\quad\text{whenever every term meeting }\Gamma_u\text{ has }C\text{-marginal codimension}\le\tau_0,$$
with **no condition on $r_t$**.

So:
- (a) and (b) hold for fat $C$-marginals alone, with an $O(\log m)$ loss in the window.
- The contrapositive (d) forces *thin* terms, with $\dim P_t=O(\log^2m)$, not "thin or maximally twisted".
- At the whole tower, S39562(3) already gives a thin term (total support dimension $O(J\log m)$) with no twist alternative.

Corrected reading: the AND transfer to a tower step is blocked only by the incomplete (thin-marginal) terms. These are at most $17\Delta/\eta$ of them by S38251(e), and under the exponential $E$-form at least one exists for every $u$.

Line 02's S39443 is the price-form twin: $\sum_t\sigma_t\ge\frac12Q(m-2)$, also twist-free. It cannot reproduce (a), because $Q(m-2)/Q(\eta m)$ is not known to be large. S39720 is the $E'$-form that does.

### S39566 (EXT$_\gamma\Rightarrow$S0023): Correct with fixes

**Re-derivation (PROVED).** Let $\beta=\log_2\xi(T)$.
- $F_S(T)=|\langle+|T\rangle|^2=\frac{2+\sqrt2}4=\cos^2\frac\pi8$, so $\xi(T)=4/(2+\sqrt2)=4-2\sqrt2\approx1.1716$ and $\beta\approx0.2284$.
- Then $\beta n=\log_2\xi(T^{\otimes n})\le\log_2\mathcal S_{\rm opt}(\chi(T^{\otimes n}))\le C\chi^\gamma$.
- Hence $\chi(T^{\otimes n})\ge(\beta n/C)^{1/\gamma}$, and $1/\gamma>2$. So S0023 holds with every $\epsilon<1/\gamma-2$.

The bookkeeping is right.

**Citation.** Bravyi, Browne, Calpin, Campbell, Gosset, Howard, Quantum 3 (2019) 181, Proposition 1: extent is multiplicative on products of 1-, 2- and 3-qubit states. This is as I recall it; I did not re-read it (no web). Only $\xi(T^{\otimes n})\ge\xi(T)^n$ is used, and that follows from two facts:
- $\xi\ge1/F_S$, by Cauchy–Schwarz: $1\le\|c\|_1\sqrt{F_S}$;
- $F_S(T^{\otimes n})=F_S(T)^n$, the same paper's fidelity multiplicativity, already cited by refereed [[S2305]](3).

So the citation is adequate either way.

**Fixes.**
- (i) `proofs` contains a non-file string ("literature: ..."). The ledger rule wants file pointers, so move the citation to Evidence.
- (ii) The robust form, marked "SKETCH, not checked", is in fact immediate (PROVED). By the argument of S2305(1), $\chi_\delta(T^{\otimes n})\le k$ gives $1-\delta^2\le F_S(T)^n\,\mathcal S_{\rm opt}(k)$, hence $\beta n\le Ck^\gamma+\log_2\frac1{1-\delta^2}$.
- (iii) A weaker hypothesis suffices for the exact form. FID$_\gamma$: $\sup\{\log_2(1/F_S(v)):\|v\|=1,\chi(v)\le k\}\le Ck^\gamma$ (round 51's fidelity ladder $\gamma(K)$, S9092). EXT$_\gamma\Rightarrow$FID$_\gamma$ since $\xi\ge1/F_S$, and FID$_\gamma\Rightarrow$S0023 by fidelity multiplicativity.
- (iv) **Duplicate**: this is round 51 S9877, Prop. 1.4(1) of `attacks/round51-restriction/91-rank-extent.md` ("$\mathcal S(k)\le2^{Ck^\alpha}$ gives $\chi(T^{\otimes n})\ge(\beta n/C)^{1/\alpha}$"). It is not in the ledger. Adopt one card with both pointers.

### S39563 (twisted-translation recursion): Correct with a minor fix

**Re-derivation (PROVED, coefficient-free).**
- With $\psi_j=\phi_j\bar\phi_*$ of class $C_j$, the class rule gives $\psi_j(x+y)/\psi_j(x)=\frac{\psi_j(y)}{\psi_j(0)}(-1)^{(C_jy)\cdot x}$, so $\epsilon_j\in\mu_4$ and $z_j=C_jy$.
- $P\delta_0=\phi_*(y)\overline{\phi_*(0)}\delta_y$.
- $(1-P)\delta_0$ restricted to $H=\ker\lambda$ is $\delta_0^H$.
- Moved terms with $z_j\in\{0,\lambda\}$ restrict to one phase (or $0$); the other moved terms restrict to two phases.
- (1) and (2) are arithmetic.

"Every Pauli with nonzero $X$-part" is right:
- $P=DX^yD^\dagger$ with $D=\mathrm{diag}(\phi_*)$.
- By [[S2321]], $B_*y$ is arbitrary, so every $Z^\beta X^y$ arises.
- Scalars in $\mu_4$ are absorbed by changing $\phi_*$: $i^{x_k}$ with $y_k=1$ contributes a factor $-i(-1)^{x_k}$, and real quadratic terms shift $z$ by $B_qy$ with a sign $(-1)^{q(y)}$.

Tightness on the tower: translating $x_1\vee x_2$ by $e_1$ gives ratio $-(-1)^{x_2}$, so $z=e_2$, and $\lambda\cdot e_1=1$ excludes $\lambda=e_2$. Checked.

**Fixes.**
- $\phi_*$ must be unimodular (a Clifford phase). The card's convention ("nonzero multiples") allows $|\phi_*|\ne1$, and then $\epsilon_j\notin\mu_4$, $|\omega|\ne1$ and the fixed set is empty. The inequality survives, but the clause "$\epsilon_j\in\{\pm1,\pm i\}$" is false.
- `uses` should add [[S4454]]. The operator, the fixed/moved split and "$(1-P)g$ is $\le2\tau$ phases" are S4454's. The new part is the restriction to $\ker\lambda$, which turns S4454(3)'s norm bound into the recursion $\mathrm{fs}(n-1)\le2|M|$.

Novelty modest; no count beyond the known one, as the card says.

### Open cards: restatement checks

**S39564 (AND$_{2+\epsilon}$).** Well posed; not refuted (upper bound $7^{\lceil n/6\rceil}$). It is implied by [[S0067]] at $\epsilon<\frac12$ ([[S0039]] Description; line 01 S39409). Duplicates:
- Line 01's **S39404** (QUP$_\gamma$, support form). Equivalent by S39401/S39560 with $\gamma=1/(2+\epsilon)$.
- Line 02's **S39445** (AND$_A$, parametric in $A$). S39564 $\equiv\exists A>2$: S39445$(A)$.

Notation trap for the merge: S2303(3)'s "$Q(n)$" is the *real*-phase rank $R_2(\mathrm{AND}_n)\ge\mathrm{fs}$, while line 02's $Q$ and round 51's $Q$ are the $\mathbb Z_4$ fs. The merged card must say $\mathbb Z_4$ (the real version is then implied).

**S39565 (EXT$_\gamma$).** Well posed; $\mathcal S_{\rm opt}(k)<\infty$ by S2301. It is **the same statement** as round 51's target $\log_2\mathcal S(k)\le Ck^\gamma$. Round 51 (`91-rank-extent.md`, brief item Z2, S9877) defines $\mathcal S(k)=\sup\{\xi(v):\|v\|=1,\chi(v)\le k\}$, over all $n$. That equals $\sup\xi(v)/\|v\|^2$ because $\xi$ is 2-homogeneous. It is not in the ledger.

Not refuted: the known lower bounds are polynomial, namely S9883 ($\frac7{16}k^{1.1926}$) and a later round-51 $\frac38k^{1.415}$ (from the round-51 record, not re-read). Round 51's exponential "restricted extent" (S12900) concerns a different quantity; I did not read it.

The $S2306$ reduction to full-support phases (with $k\mapsto2k-1$) is right: $\mathcal S_{\rm opt}(k)\le\mathcal S_{\rm fs}(2k-1)\le\mathcal S_{\rm opt}(2k-1)$, and $\xi$ is Clifford-invariant.

## 2 Strategic verdict and duplicates

### 2.1 S39562 versus line 02's split S39446: consistent

There is no conflict. The two statements constrain different quantities.

**What S39562 constrains.** The whole-tower full-support count: every term is converted at price $Q(c_t)$, where $c_t$ is its full codimension in $O^J$ (all blocks plus cross-block $\kappa_t$). The loss is polynomial over $\chi$, at any heights, for infinitely many $m$. The conclusion is $c_Q=0$.

**What SBP$_a$ (S39444) constrains.** The mean *single-block* price $\sigma_{t,b}$ of S39443, and only at stall parameters. That price differs from S39562's in three ways:
- (i) it uses one block;
- (ii) it sees only the $C$-marginal, so twists and $\kappa_t$ are free;
- (iii) it is survival-weighted over $u$, with an averaged $H_RD_B$ frame on $R$.

SBP$_a$ does not supply the hypothesis of S39562(2), and S39562 does not refute SBP$_a$. Line 05's sentence "AND + line-02 conversion is not a split of the goal unless QUP fails" is accurate for the $K_{\rm eff}$ conversion of the brief. It does not apply to S39446.

**The same mechanism applies to SBP$_a$ (card S39721, PROVED).** Claim 4 (S39443) gives $\frac12Q(m-2)\le\sum_t\sigma_{t,b}$. So a *non-vacuous* instance of SBP$_a$ at $m$ forces
$$Q(m-2)\le2(1+\delta)m^{2+\epsilon+a},$$
i.e. $\mathrm{fs}$ is polynomially small at $m-2$. Conversely (reduction card S39722, PROVED), TG$'$ with constants $(\delta,\epsilon'')$ implies SBP$_a$ with $(\delta,\epsilon)$ vacuously, for every $\epsilon<\epsilon''$, every $a$, and $m\ge\max(m_0'',(1+\delta)^{1/(\epsilon''-\epsilon)})$. Hence SBP$_a\wedge$AND$_A$ lies between TG$'(\epsilon'')\wedge$AND$_A$ and TG$'(\epsilon)\wedge$AND$_A$. **The split is correct, but it is TG$'$ modulo AND, not a separation.**

Line 02 records "TG$'\Rightarrow$SBP$_a$ vacuously" (its check 1); the polynomial-$Q$ dichotomy and the $\epsilon$ shift are new here.

The same holds for line 01's CMP$_{\rm abs}$ (S39405), by S39401 (PROVED, one line). A decomposition with $|T|<m^{2+\epsilon}$ and the compressed $D$ gives $\mathrm{fs}(m)\le K^D_{\rm eff}<m^{2+\epsilon+\zeta(m)}$. So CMP$_{\rm abs}$ is either vacuous (goal-type) or anti-AND.

**General lesson (SKETCH reading).** Every hypothesis of the form "every decomposition below $m^{2+\epsilon}$ admits a cheap reduction to a point problem" is, given AND, equivalent to "no decomposition below $m^{2+\epsilon}$". S39562 is the first instance of this; S39721 is the second.

### 2.2 Peak half versus extent half

**Does S0023 need EXT$_\gamma$? No.**
- EXT$_\gamma$ is a sufficient, base-uniform statement, stronger than S0023 in the sense of [[S39264]].
- S0023 also follows from TG$'$ (S38191) and from the other reductions on FRONTIER, none of which passes through EXT.
- Even among full-support statements, EXT$_\gamma$ is not the weakest sufficient one: FID$_\gamma$ (§1, S39566 fix (iii)) suffices and is implied by it.

So line 05's "what more S0023 needs: the extent half" should read "the full-support statement that would suffice: FID$_\gamma$ or EXT$_\gamma$".

**Is an implication between AND and EXT known? No; I agree.** Checked:
- The only general link from extent to values is $\xi(|g\rangle)\ge|g(x)|^2$ (witness $|x\rangle$), which loses $2^n$.
- $\xi(|0^n\rangle)=1$, and $T^{\otimes n}$ has peak ratio $1$.
- Round 51's rank-2 separations $v_d\propto|0^d\rangle-|+^d\rangle$ have bounded extent.

The common root claimed in §1.9 is right (PROVED by combining S2303(2) and S2306(2)). The proof of S2306(2) uses its hypothesis only on $A_v=2^{n/2}\mathrm{diag}(Fv)$, which lies in the span of diagonal Cliffords. So a *diagonal* Clifford rank–norm bound implies both EXT$_\gamma$ and the peak form.

**Wording fix.** "AND is the peak half" overstates. The peak half (span-uniform peak bound) *implies* AND, and by line 05's own §1.2 it is equivalent to the fidelity-$\frac12$ point problem $\mathrm{fs}_{1/2}$ (S0067-type). Exact AND is a priori weaker.

I re-derived §1.2(a)–(c): the averaging over $w$-subspaces through $0$ is right, and so is the monotonicity step. The same sup-versus-max caveat as in S39560 applies to the half-open interval in (a).

### 2.3 Duplicates for the coordinator to merge

- **AND$_{2+\epsilon}$:** S39564 (line 05) = S39404 (line 01, support form, via S39401) = $\exists A>2$ S39445 (line 02, parametric). Keep one card and one parametric definition. It must say $\mathbb Z_4$.
- **Point reduction:** S39560 (line 05) = S39401(i) (line 01). Keep S39401 (correct "$\le$"), and add S39560's proof as a second pointer.
- **EXT$_\gamma$:** S39565 = round 51 target ($\mathcal S(k)$ of `91-rank-extent.md`, S9877 hypothesis). **EXT$\Rightarrow$S0023:** S39566 = round 51 S9877 Prop. 1.4(1). Neither is in the ledger; adopt one pair with both pointers.
- **Conversion lower bound:** S39562(1) is dominated by line 02's S39441(a) (slice $\Lambda_u$, dimension $(m-2)J$). Keep both; S39562's content is items (2) and (3).
- **Twist-free transfer:** S39567 (with bra) versus S39443 (price form) versus S39720 (new, $E'$ form). They are compatible; S39720 supersedes S39567's reading but not its statement.

### 2.4 What line 05 changes for the round

Two things are solid:
- the AND case is all of support uncertainty (S39401/S39560);
- the AND case transfers to towers only through supports (S39561), and whole-tower polynomial conversion is anti-QUP (S39562).

After S39720 the obstruction is sharper than line 05 says. It is the *thin-marginal* terms only. Under an exponential $E$-form, every optimal decomposition at tower heights has, for every unit $u$, a term meeting $\Gamma_u$ whose $C$-marginal has dimension $O(\log^2m)$. No exponent moved.

## 3 Fixes

Line 05's cards are not in the ledger yet, so the coordinator can apply these before adoption. Nothing below changes a conclusion of the line except item 4's reading.

1. **S39560.** Change "$w^*(K)\le U(K)<w^*(K)+1$" to "$\le w^*(K)+1$", or state the strict bound per $g$. Better: do not adopt; merge into S39401 (§2.3).
2. **S39561.** None required. Optional generalisation to any affine $D\subseteq A$ with $|D\cap\mathrm{supp}\,f|=1$.
3. **S39562.** None required. Add S39441 to `related`. Optional: use $\Lambda_u$ to get $\mathrm{fs}((m-2)J)$ in (1), and $J+\frac Jc\log_2\lceil m/2\rceil$ in (3).
4. **S39567.**
   - Retitle: drop "twists r_t are what block the AND case at a stall".
   - Add to the Description that the twist hypothesis is an artefact of the fixed bra, and that S39720 holds without it (loss $\lfloor\log_2|T|\rfloor+1$).
   - Replace "thin or maximally twisted" in (d) by "thin" (S39720(d), S39562(3)).
   - Note in (b) that the $E$-form is a priori stronger than AND$_{2+\epsilon}$.
   - The same corrections apply to §1.8(c),(d), §2(C) and the hand-back of `05-and-exponent.md`. Line 05's files are not edited here.
5. **S39566.**
   - Move the literature citation from `proofs` to Evidence.
   - Mark the robust form PROVED (one line via S2305(1)).
   - Mention that FID$_\gamma$ already suffices for the exact form.
   - Record the duplicate S9877 (round 51).
6. **S39563.** Require $\phi_*$ unimodular (Clifford phase) in the Statement. Add S4454 to `uses`.
7. **S39564.** Merge with S39404 and S39445 (§2.3). Say "$\mathbb Z_4$ phases" explicitly.
8. **S39565.** Record that it is round 51's target ($\mathcal S(k)$, S9877) and that FID$_\gamma$ is its weaker sufficient twin. Replace "the only full-support statement that finishes" (report §1.9, §2(B)) by "a sufficient full-support statement".
9. **Report §1.9 and hand-back.**
   - "What more S0023 needs: the extent half" should read "what would suffice from the full-support side: FID$_\gamma$ or EXT$_\gamma$".
   - "AND is the peak half" should read "AND is implied by the peak half; the peak half is the fidelity-$\frac12$ point problem".

Unchecked by me:
- the Bravyi et al. paper itself;
- round 51 S12900 and the $\frac38k^{1.415}$ bound;
- line 02's Claim 4 beyond the frame computation, which S39721 uses;
- S0316's exact wording; the parity-projection argument was re-derived directly.

## Hand-back

Referee 10 of round 60 (line 05). Report `attacks/round60-skeleton-uncertainty/10-referee-05.md`. New cards in `attacks/round60-skeleton-uncertainty/cards-10/`: S39720, S39721, S39722; S39723–S39749 unused. No exponent moved.

Verdicts on `cards-05/`:
- `S39562-conversion-barrier-...-subexponential-point-rank.md`: **Correct**. Hypothesis: a whole-tower full-support representation on $O^J$ at loss $m^\theta$ over $\chi$, for infinitely many $m$. Conclusion: $c_Q=0$ (anti-QUP, not anti-AND). (1) is dominated by S39441(a).
- `S39560-point-target-universal-...-phase-sums.md`: **Correct with fixes**. The sup bound "$<w^*+1$" is unproved; "$\le$" holds. Duplicate of line 01's S39401: merge.
- `S39561-pinned-restriction-...-transverse-point-rank.md`: **Correct**; $E'$ = round 51 S9004 definition, $E'\ge E_\infty(w-\tau)$.
- `S39567-tower-step-slice-transfer-...-E-prime-many-terms.md`: theorem **Correct**, NORM-BASED (a) right. The reading "twists block the transfer" is **Wrong**. New `cards-10/S39720-twist-free-tower-step-slice-transfer.md` (PROVED): an averaged $H_RD_B$ frame removes twists at loss $\log_2|T|$, so only thin-marginal terms block.
- `S39566-EXT-gamma-implies-superquadratic-chi-T-n.md`: **Correct with fixes**. $\xi(T)=4-2\sqrt2$, $\beta\approx0.228$, citation adequate (only $\xi\ge1/F$ and fidelity multiplicativity are needed). The robust form is now PROVED; the `proofs` entry is not a file. Duplicate of round 51 S9877.
- `S39563-twisted-translation-recursion-...-n-minus-1-terms.md`: **Correct with fixes**. $\phi_*$ must be unimodular; S4454 should be in `uses`.

Open cards:
- `S39564-Conj-AND-...` = S39404 (line 01) = $\exists A>2$ S39445 (line 02): merge, $\mathbb Z_4$.
- `S39565-Conj-EXT-gamma-...` = round 51's target $\log_2\mathcal S(k)\le Ck^\gamma$ (S9877). FID$_\gamma$ is a weaker sufficient twin.

S39562 versus S39446: **consistent**. New `cards-10/S39721-single-block-price-vacuity-SBP-is-TG-prime-modulo-AND.md` (PROVED): a non-vacuous SBP$_a$ at $m$ forces $Q(m-2)\le2(1+\delta)m^{2+\epsilon+a}$. Plus `cards-10/S39722-TG-prime-implies-SBP-a-vacuously.md`: TG$'(\epsilon'')\Rightarrow$SBP$_a(\epsilon)$. So S39446 is TG$'$ modulo AND. CMP$_{\rm abs}$ behaves the same way.

Peak/extent: S0023 does not need EXT$_\gamma$; it is sufficient, and FID$_\gamma$ suffices too. No AND$\leftrightarrow$EXT implication is known; I agree. Their common root is a diagonal Clifford rank–norm bound.
