# Round 61, referee 07: line 03 (many flats, norms)

**Status:** done. Every PROVED claim of line 03 re-derived by hand.
- **S39980:** Correct.
- **S39981:** Correct with fixes. The statement holds, but the stated mechanism is the wrong one: the real reason is point extremality (new card S40160), not intensivity under direct sums.
- **S39982:** Correct with fixes (wording of (a)).
- **S39983:** restatement check Correct.
- **S39984:** restatement check Correct with fixes. The block bound loses a needless factor 2. Line 03 also missed that the relative form contains a robust-versus-exact comparison for the point (S40161). I propose the robust form RDS (S40162) as the norm target: it is weaker than S39984 and still gives FSW.

New cards S40160–S40162 in `cards-07/`.

**Inputs read:** brief `00-brief.md`; report `03-many-flats-norm.md` (all); `cards-03/` S39980–S39984; ledger S2300, S2301, S2302, S2303, S4460, S4461, S4483, S4484, S39063, and `INDEX.md` rows 1760–1815 and 2700–2757. Not read: `writeup/dicke-proxy/`, `attacks/dicke-program/`. No code, no numerics, no 2-adic depth.

Notation as in line 03 §0. $\mathcal R=\{P,1/F_{\rm fs},R_{\rm fs},R_C,R_{\rm W}\}$. $q(m)$ = the least size of a phase span $V$ on $\mathbb F_2^m$ with $K_V(0)\ge2^m/m$ (robust point rank, S40161).

## 1 Verdicts per card

### S39980 (norm profile): Correct

Re-derived each item.
- (a) $\|W\|_\infty=1$ and $\mathbb E|W|^2=m2^{-m}$; the pullback point has sup 1 and mean square $2^{-c}$.
- (b) $|\mathbb E\bar\varphi W|=2^{-m}|\sum_i\bar\varphi(e_i)|\le m2^{-m}$, with equality at $\varphi=1$; the ratio is $m^24^{-m}/(m2^{-m})$.
- (c) $\hat W(z)=2^{-m}\sum_i(-1)^{z_i}=2^{-m}(m-2|z|)$, so $\sum_z|\hat W(z)|=\mathbb E|S_m|\le\sqrt m$. Characters are phases ($a=2z\cdot x$), and every phase is the diagonal of a diagonal Clifford.
- (d) Upper bound by the Walsh expansion of $\delta_0$. Lower bounds: $\Lambda\ge\|\cdot\|_\infty$ and $\Lambda_C\ge\|\cdot\|_{\rm op}$.

Side remark (PROVED): $\mathbb E|S_m|\sim\sqrt{2m/\pi}$, so $R_{\rm fs}(W_m)\le(\frac2\pi+o(1))2^m$. That is still above $2^{m-1}$, so the extent cap cannot be lowered to $Q(m-1)$ without the true value of $\Lambda_{\rm fs}(W_m)$, which is unknown.

### S39981 (scalar-certificate barrier): Correct with fixes

Every statement clause is correct. Re-derived:
- (a): trivial.
- (b): the witnesses $\delta^{(c)}_0\otimes\mathbf 1$ with $c=\lceil m-\log_2m\rceil\le m-1$ for $m\ge2$, then $\delta^{(m)}_0$ and $\delta_{e_1}$. Translation and phase-multiplication invariance hold: $\varphi(x+p)$ is a constant times $\varphi$ times a character, because $\oplus$ lifts to $a+b-2ab$ in $\mathbb Z_4$.
- (c): the binary-digit subcubes are dyadic-aligned intervals, hence disjoint subcubes with the modulus multiset of $W_m$.
- (d): $\Lambda_{\rm fs}$, $\Lambda_C$ and the Walsh $\ell^1$ are submultiplicative under $\otimes$, and $Q(mk)\le Q(m)^k$. For fixed $H_i$ and any $\Psi$, the vectors for $W$ and $\delta^{(m)}_0$ coincide: $H_i$ is linear, contains $e_i$, and every scalar is translation-invariant on $H_i$.

The precise class covered is in §2.2. The fixes concern the Description and the report, not the Statement (§3: F1–F4):
- The report's "(or for families chosen freely by the certificate)" in Theorem 3(ii) is false as stated. It needs a fixed family of flats with a common point $p$, each meeting $\mathrm{supp}\,W$ in one point; then the witness is $\delta_p$. Without that, a non-monotone $\Psi$ encodes the target. The card (d) states only the $H_i$ and is fine.
- "Every location-free scalar certificate" (Status line, Hand-back) overclaims. $\mathrm{fs}$ itself is location-free. The operative hypothesis is point extremality (S40160).
- The "Why" paragraph and report §1.4: see §2.1.
- "Not covered: Gram-type scalars ($\lambda_{\min}$, S4461)" is too modest. Every $\lambda_{\min}$ certificate that ends in a statement about the target is covered (S40160(c), §2.3).

### S39982 (pinned leverage): Correct with fixes

Re-derived each clause.
- (a) $V|_{H_i}$ is a phase span on $H_i\cong\mathbb F_2^{m-1}$: composition of a $\mathbb Z_4$-quadratic form with an injective linear map is one, since $\bigoplus_ky_k\equiv\sum_ky_k-2e_2(y)\pmod4$. Then S4460(e) on $H_i$. And $W|_{H_i}=\delta_{e_i}$, because $e_j\in H_i$ iff $j=i$.
- (b) Summing the $m$ inequalities gives $\sum_i|g(e_i)|^2\ge\sum_x|g(x)|^2$, so $g$ vanishes off the units and every inequality is an equality.
- (c) Restriction to $H_1$ gives $u\ge Q(m-1)$. The lines $\{e_{2k-1},e_{2k}\}$ and $\{e_m,e_m+e_1\}$ meet $H_i$ only in $e_i$ for both of their units. A line indicator has codimension $m-1$, so it costs $Q(m-1)$ (S4483). Multiplying by $i^{k\cdot x}$ gives the $\mathbb Z_4$-twisted ball.

Fix, F5: Statement (a) says the maximum of $\Psi$ "is attained ... exactly when $V\in\mathcal U_m$". This is false for $\Psi$ that is nondecreasing but not strictly increasing; a constant $\Psi$ is a counterexample. The conclusion, that the certificate certifies at most $u(m)$, needs only "is attained on $\mathcal U_m$", because $\beta(u(m))\ge\Psi(2^{m-1},\dots,2^{m-1})$. Correct the statement before adoption; if the card is already built, write a successor card.

Fix, F6: report §1.3 says S39063-type circularity "does apply to every location-sensitive leverage certificate". Read **pinned** location-sensitive certificates. §2 of the same report correctly exempts SOFT-LEV.

### S39983 (UNIT-SEP): restatement check Correct

All bullets re-derived.
- $Q(m-1)\le u(m)\le\mathrm{fs}(W_m)$, and $u(m)\le\lceil m/2\rceil Q(m-1)$, as above.
- A stabilizer term with $A\cap H_i=\{e_i\}$ has $\dim A\le1$, because $A\cap H_i$ is $A$ or a hyperplane of $A$. It serves unit $j$ only if $e_j\in A$, so it serves at most two units.
- Covering: $x$ lies in no $H_i$ iff all $x_i$ are equal and $|x|-x_i$ is odd, i.e. iff $x=1^m$ with $m$ even. So $\bigcup_iH_i\supseteq\mathbb F_2^m\setminus\{1^m\}$, with equality for even $m$.
- Mod-4 calibration (PROVED): $e_i+e_a+e_b+e_c+e_d$ with $a,b,c,d\ne i$ lies in $H_i$, so the condition reads weight 5.

Plausibility: as plausible as GAIN, and strictly stronger in form. It is an exact count statement with no hidden content: no construction is known that relates $u$ to $Q$ alone. It belongs to the direct-sum line (02), not to norms. No circularity found.

### S39984 (SOFT-LEV): restatement check Correct with fixes

Checked as asked.
- **Implies GAIN$_\eta$:** yes, $W\in V$ gives $K_V(e_i)\ge2^m/m$.
- **Not pinned:** yes. The threshold $2^m/m$ is below $2^m$, and it is met by block functions that each serve at most $\lfloor\log_2m\rfloor$ units, whereas S39982(b) forces one function serving all units to be a unimodular ball function. So S39063 does not apply.
- **Not capped by S39981:** yes. The units have affine dimension $m-1$, and every capped quantity is location-free; see S40160 and the affine remark in S40162.
- **Block construction:** correct, but $\delta^{([m]\setminus B)}_0\otimes\mathbf 1_B$ costs $Q(m-|B|)\le Q(m-1)$, not $Q(m)$. So $v(m)\le\lceil m/\lfloor\log_2m\rfloor\rceil Q(m-1)$, without the factor 2 (F7, S40161(c)). "False for $\eta\ge1$" stands.

**Missed content (F8).** Translating one robust span to each unit gives $q(m)\le v(m)\le m\,q(m)$ (S40161(a)). So relative SOFT-LEV$_\eta$ implies $q(m)\ge m^{\eta-1}Q(m-1)$: the robust point rank must be within $m^{1-\eta}$ of the exact rank. This explains line 03's remark that "even $v\ge Q(m-1)$ is open": at $\eta=0$ it already contains this comparison.
- A norm argument cannot prove the comparison without an upper bound on $Q$.
- It can fail only at $m$ where $Q(m-1)\ge m^{3-\eta-o(1)}$, and there FSW holds anyway.

So SOFT-LEV is not circular, but its relative form can be false for reasons unrelated to the goal. Its norm content is RDS (S40162): $v\ge m^\eta q$. RDS is implied by SOFT-LEV and gives FSW directly. Keep S39984 as stated, with these bullets added; brief RDS as the target.


## 2 Strategic note and barrier scope

### 2.1 Why the caps hold: point extremality, not direct sums (PROVED, NORM-BASED; S40160)

Every $R\in\mathcal R$ satisfies $1\le R(g)\le2^n$ on $\mathbb F_2^n$, and $R(\delta^{(c)}_0\otimes\mathbf 1)=2^c$.
- $P$: $\|g\|_\infty^2\le2^n\mathbb E|g|^2$.
- $1/F_{\rm fs}$: Parseval over the characters, which are phases.
- $R_C\le R_{\rm fs}\le R_{\rm W}\le2^n$: Cauchy–Schwarz plus Parseval.

So by S39981(a), with the witness on $\lceil\log_2R(g)\rceil$ bits, every certificate built on $\mathcal R$ certifies at most $Q(\lceil\log_2R(g)\rceil)\le Q(n)$, for **every** target $g$ on $n$ bits and every envelope. For $W_m$, $n=m$, this gives the extent cap $Q(m)\le2Q(m-1)$ with no computation of $W_m$'s values. S39980 is needed only for the sharper peak and fidelity cap $Q(m-1)$.

Is "no growth under direct sums" the right explanation? The displayed inequalities of report §1.4 are correct (re-derived). But they are a consequence of point extremality, not its cause, and alone they do not yield the caps:
- Along the actual assembly $W_m=W_{m-1}\oplus\delta^{(m-1)}_0$ (glue on $x_m$), the inequality $R(g\oplus h)\le4\max(R(g),R(h))$ gives $R(W_m)\le2^{m+1}$ at best. Iterated over the $m-1$ glues it gives nothing.
- The gloss "gluing $m$ problems moves $\log_2R$ by at most $\log_2m+O(1)$ bits" is not what the displayed inequality gives for extents. An $m$-fold glue with the inequality gives $R\le m^2\max R_j$, i.e. $2\log_2m$ bits. The correct sharp form is point extremality: $\log_2R\le$ ambient dimension $=n+\lceil\log_2m\rceil$ (F3).

The lesson for lines 02 and 04: a gain certificate must use a quantity on which $W_m$ beats every function of rank below the target, in particular $\delta^{(m)}_0$. Every uncertainty-type scalar of one function is maximized by point indicators, so it is useless for gain above $Q(m)/Q(m-1)$.

### 2.2 Exact scope of S39981 and S40160, and Sinha–Lovitz

PROVED: the cap holds for
- each $R\in\mathcal R$, and anything point-extremal, with any envelope over any class containing the point pullbacks;
- modulus-profile scalars at fixed $n$, with gain $O(\log m)$ (S39981(c)). Sharper: $(\lceil\log_2(m+1)\rceil+1)Q(m-1)$, since only a $k_j=0$ digit costs $Q(m)$.
- These derived objects:
  - tensor powers; more generally $g\otimes h$ with fixed $h$. Here $R(g\otimes h)\le R(g)R(h)$, so the witness $\delta^{(c)}_0\otimes\mathbf 1\otimes h$ with $c=\lceil\log_2R(g)\rceil$ costs at most $Q(c)\,\mathrm{fs}(h)$, and dividing by $\mathrm{fs}(h)$ leaves $Q(c)$;
  - translations and phase multiplication;
  - the $S_m$-symmetric and odd-coset classes;
  - padding $g\mapsto g\otimes\mathbf 1$ or $A\mapsto A\otimes I$. The ratios do not increase: $\Lambda$ does not grow under padding, and for $F_{\rm fs}$, $|\mathbb E_{x,y}\bar\varphi(x,y)g(x)|\le\mathbb E_y|\mathbb E_x\bar\varphi(x,y)g(x)|$;
  - any $\Psi$ of the vector over a fixed family of flats with a common point, each flat meeting $\mathrm{supp}\,W$ in one point; the $H_i$ are such a family.

What Sinha–Lovitz-type arguments use, and whether the cap reaches it:
- **Covered.** The final step of S2302/S2303: $R_C(\mathrm{diag}\,g)\le\mathcal B$, the peak and support corollaries, and every full-support extent DP (S4271, S4394) used as an envelope (PROVED).
- **Covered, SKETCH.** The operator stable rank $\mathrm{sr}(A)$ of operators $A$ derived from $W$ by Clifford-rank-non-increasing maps (padding, $\otimes$, Clifford multiplication). The extremal object is a rank-one operator, and the least Clifford rank $\chi_C^{(1)}(N)$ of a rank-one operator on $N$ qubits is submultiplicative and at most $Q(N)$. So the cap is $\chi_C^{(1)}(m)\le Q(m)$.
- **Not covered, (i).** Running the clustering and elimination of S2300/S2301 *on the decomposition of $W_m$* with location-sensitive bookkeeping, e.g. tracking which terms serve which unit.
- **Not covered, (ii).** Class-restricted envelopes. By Lemma 2 the class then carries the content; line 03 is right.
- **Not covered, (iii).** Combinatorial certificates of decompositions (Gauss covers S4476, twisted depth S4474, covering S4490, translates S4487). These are not norm scalars, and S4455 caps their point versions at order $n^2$.
- **Not covered, (iv).** Location-sensitive span quantities (§2.4).

### 2.3 Gram-type quantities and S4461 (PROVED, NORM-BASED)

In the known arguments (S4460, S4461, S39063), Gram quantities enter rank bounds through $K_V(x)\le s/\lambda_{\min}(G)$ (S4460(c), after rescaling the list to value 1 at $x$) or through the frame bound $s\,F_{\rm fs}(g)\ge\lambda_{\min}(G)$ (the full-support form of S39063(a)). Both are certificates on $P$ or $1/F_{\rm fs}$ (S40160(c)). Hence:
- **List-level $\lambda_{\min}$, uniform over all lists:** S4461 already caps it ($\Lambda(s)\le2^{-(s-1)}$). It certifies only $s\gtrsim\log_2(2^m/m)$, which is linear and below $Q(m-1)$. S4461's barrier applies to $W_m$ verbatim.
- **$\lambda_{\min}$ over optimal decompositions or chosen bases of the span:** this escapes S4461, whose ill-conditioning is a property of the list, not the span. It does not escape S40160: the certified gain is at most 1. On $W_m$ itself it is pinned, since $\lambda_{\min}\le s\,m2^{-m}$ for every spanning list; that is the S39063 pattern.
- **Location-free span scalars,** e.g. $\max_xK_V$: capped, gain $\le1$.
- **Not capped by either:** location-sensitive Gram objects. The natural one is the unit Gram $M=P_UP_VP_U$, $U=\mathrm{span}\{\delta_{e_i}\}$, with $K_V(e_i)=2^mM_{ii}$ (S40162). Neither S4461 nor S40160 says anything about it.

### 2.4 The open door: which leverage statement to aim at

How the targets relate (arrows PROVED):
- UNIT-SEP (S39983) $\Rightarrow$ GAIN $\Rightarrow$ FSW.
- SOFT-LEV (S39984) $\Rightarrow$ GAIN.
- SOFT-LEV $\Rightarrow$ RDS (S40162) $\Rightarrow$ FSW, by S40161(b): $q(m)\ge(m-\log_2m)^2/(288\log_2m+O(1))$.
- SOFT-LEV $\Rightarrow$ RE: $q(m)\ge m^{\eta-1}Q(m-1)$.
- GAIN and RDS are incomparable as far as known.

Sandwich (S40161): $q\le v\le m\,q$ and $v\le\lceil m/\lfloor\log_2m\rfloor\rceil Q(m-1)$.

Assessment:
- **RDS** is the cleanest norm statement. It compares robust with robust, contains no RE, and gives FSW without passing through $Q$. Its content is the affine spread of the units: points inside a flat of dimension $d$ with $2^d\le m$ are all served by one span of cost $Q(m-d)$.
- **Plausibility (SKETCH).** Function-level scalars are intensive. Span-level $K$, however, is additive over orthogonal sums at a fixed point (S4460(f), S4451, S4464), so spans are the right objects for an additive law. RDS needs the analogue across *different* points: a span cannot serve $m$ affinely spread points robustly at much below $m^\eta$ times the price of one. Neither a mechanism for that nor a construction beating $m/\log_2m$ is known.
- **Not circular.** None of the three open cards is circular in the S39063 sense. SOFT-LEV's relative form carries RE (F8); UNIT-SEP and RDS carry nothing beyond their statements.
- **Mod-4 calibration.** All three read weight $\ge5$: the $\ell^2$ mass for SOFT-LEV and RDS, and $H_i$ contains weight-5 points for UNIT-SEP.

Recommendation: brief RDS as the norm line, and UNIT-SEP to line 02 as its exact counterpart.

### 2.5 What S4484 blocks here

Line 03's reading is right. At $k=1$, S4484(1) and S0030 give: a gain $g$ over $Q(m)$ forces $\lceil m/2\rceil=\chi(W_m)\ge g$. So $G\le\lceil m/2\rceil Q(m)/Q(m-1)$. It is a consistency bound on the value, not on methods; it blocks no $G\le m/2$ and none of the open cards. Every method cap in this round sits far below it.


## 3 Fixes

Fixes to line 03's files, for the coordinator to apply; I did not edit them. None changes a proved conclusion. With F1–F6 applied, S39980–S39982 can be marked refereed with this file as referee.

- **F1** (report Theorem 3(ii)). Delete "(or for families chosen freely by the certificate)". Replace it with "or any fixed family of flats with a common point $p$, each meeting $\mathrm{supp}\,W_m$ in exactly one point (witness $\delta_p$)". For freely chosen families a non-monotone $\Psi$ can encode the target.
- **F2** (report Status line and Hand-back; S39981 Description, first sentence). "Every location-free scalar certificate" and "every single-function uncertainty argument" should read "every certificate built on peak, fidelity, the three extent ratios, or any point-extremal scalar (S40160)". Location-free alone does not suffice: $\mathrm{fs}$ is location-free.
- **F3** (S39981 "Why"; report §1.4, last paragraph). Replace the mechanism by point extremality, $1\le R\le2^n$ with the point at the top (S40160(a)). The displayed direct-sum inequalities are correct but derivative. "$\log_2m+O(1)$ bits" is not what they give for the extent ratios ($2\log_2m$ for an $m$-fold glue). The sharp statement is $\log_2R\le$ ambient dimension.
- **F4** (S39981 Scope; report §1.5 and Hand-back, "Not covered: Gram-type"). Gram and $\lambda_{\min}$ certificates are covered (S40160(c)): those uniform over lists are capped at linear by S4461, and the others at gain $\le1$ by S40160. Only location-sensitive Gram objects (the unit Gram $M$) are not covered.
- **F5** (S39982 Statement (a)). "is attained, on spans containing $W_m$, exactly when $V\in\mathcal U_m$" is false for monotone $\Psi$ that are not strict. Replace it with "equals, on spans containing $W_m$, its value on every $V\in\mathcal U_m$, which is the maximum". Statements are immutable once built, so fix this before adoption, or adopt a successor card. Also add S39401 to `uses` (restriction of phases to flats).
- **F6** (report §1.3, "Reading"). "every location-sensitive leverage certificate" should read "every pinned location-sensitive leverage certificate".
- **F7** (S39984 Description; report §2). Block bound: $v(m)\le\lceil m/\lfloor\log_2m\rfloor\rceil\,Q(m-1)$, since each block function costs $Q(m-|B|)\le Q(m-1)$.
- **F8** (S39984 Description, restatement check). Add a bullet. "Sandwich $q(m)\le v(m)\le m\,q(m)$ (S40161). So SOFT-LEV$_\eta$ implies the robust-versus-exact comparison $q(m)\ge m^{\eta-1}Q(m-1)$, which needs an upper bound on $Q$ to prove and can fail only where $Q$ is superquadratic. The robust form S40162 (RDS) is implied by SOFT-LEV and suffices for FSW." Replace "QUP does not imply it" by this sharper explanation.
- **F9** (optional, S39981(c)). The bound improves to $(\lceil\log_2(m+1)\rceil+1)Q(m-1)$, since only a $k_j=0$ digit costs $Q(m)$.


## Hand-back

Referee 07, round 61, line 03 (norms). Report: `attacks/round61-gain/07-referee-03.md`. All PROVED claims re-derived by hand; no numerics.

Verdicts (`attacks/round61-gain/cards-03/`):
- `S39980-norm-profile-of-W-m-against-points.md`: **Correct.**
- `S39981-scalar-certificate-barrier-norm-certificates-certify-gain-at-most-2.md`: **Correct with fixes.** All four clauses hold: gain ≤1 for peak and fidelity, ≤2 for the three extents, $O(\log m)$ for modulus profiles; tensor powers, translations, symmetric and odd-coset classes, any $\Psi$ over the fixed $H_i$. Fixes: "families chosen freely" (report) is false; "every location-free scalar" overclaims. The direct-sum explanation is derivative, and its bit count is off ($2\log_2m$, not $\log_2m$, for extents). The real reason is point extremality.
- `S39982-location-sensitive-leverage-is-pinned-restatement-of-counts.md`: **Correct with fixes.** "exactly when" in Statement (a) fails for non-strict $\Psi$; "every" should read "every pinned" in report §1.3.
- `S39983-Conj-UNIT-SEP-separated-unit-membership-costs-a-polynomial-gain.md`: restatement check **Correct**. $Q(m-1)\le u\le\lceil m/2\rceil Q(m-1)$ verified; exact, not circular, a line-02 count statement.
- `S39984-Conj-SOFT-LEV-multi-point-leverage-law-for-phase-spans.md`: restatement check **Correct with fixes**.
  - Implies GAIN, not pinned, not capped: all verified.
  - The block bound holds without the factor 2.
  - Missed: $q\le v\le mq$, so relative SOFT-LEV contains the robust-versus-exact comparison $q(m)\ge m^{\eta-1}Q(m-1)$. It is not circular, but it may be false for reasons unrelated to the goal.

New cards (`attacks/round61-gain/cards-07/`):
- `S40160-point-extremality-caps-sinha-lovitz-scalars-and-gram-certificates-at-Q-of-ambient-dimension.md` (PROVED, NORM-BASED): all five scalars lie in $[1,2^n]$ with the point at the top, so they certify at most $Q(\lceil\log_2R\rceil)\le Q(n)$ for **any** $n$-bit target. $\lambda_{\min}$ and frame-bound certificates reduce to peak or fidelity and are capped too.
- `S40161-leverage-sandwich-v-m-between-robust-point-rank-and-m-times-it.md` (PROVED): $q\le v\le mq$; $v\le\lceil m/\lfloor\log_2m\rfloor\rceil Q(m-1)$; $\mathcal B(q)\ge2^m/m$.
- `S40162-Conj-RDS-robust-direct-sum-for-multi-point-leverage.md` (OPEN, NORM-BASED, restatement-checked): $v(m)\ge m^\eta q(m)$. It is implied by SOFT-LEV and gives FSW directly; live range $0<\eta\le1$.

Scope:
- S4461 caps $\lambda_{\min}$ uniform over lists at linear for $W_m$ verbatim. Every other Gram certificate that ends in a statement about the target is capped by S40160.
- Uncovered: location-sensitive span quantities (unit Gram $M=P_UP_VP_U$), decomposition-dependent Sinha–Lovitz runs, class-restricted envelopes.
- S4484 blocks nothing below $m/2$.

Recommendation: brief RDS as the norm line, and UNIT-SEP to line 02.
