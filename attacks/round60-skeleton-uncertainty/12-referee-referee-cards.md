# Round 60, referee 12: independent check of the wave-1 referee cards

Status: DONE (2026-11-23). Every PROVED claim of the eleven cards was re-derived.
- **Correct:** S39720, S39722, S39661, S39690, S39691, S39692, S39630. S39630 is a duplicate of S39441(a),(b).
- **Correct with fixes:** S39721, S39662.
- **Restatement check confirmed with fixes:** S39660.
- No Gap, no Wrong.

Findings:
- S39720's frame-averaging argument and its bound hold.
- The obstruction it leaves can be sharpened (S39780): only incomplete terms *through* the unit, or linearly many thin crossing terms, block.
- Excluding that obstruction at stalls is TG$'$ modulo the E-form of AND (S39782, S39783, S39784).
- TG and TG$'$ are equivalent as existential conjectures (S39781), so the TG-strength versus TG$'$-strength distinction in referee 08's cards is about constants only.
- No exponent moved.

Scope: S39720, S39721, S39722 (cards-10), S39660-S39662 (cards-08),
S39690-S39692 (cards-09), S39630 (cards-07). Pure reasoning, Read/Write/Edit only.

## 0 Inputs read

- `00-brief.md`, `README.md`; referee reports `07-referee-04.md` (§0, §1.5-§1.8, §2-Hand-back), `08-referee-02.md`, `09-referee-03.md`, `10-referee-05.md` in full.
- All eleven cards under review; line cards S39441, S39443, S39444 (`cards-02/`). S39567 and S39561 were not opened: their content is quoted in `10-referee-05.md` §1 and in S39720, and every step of S39720 that uses them is re-derived below from definitions.
- Ledger cards in full: S2300, S2301, S2303, S38019, S38190, S38251. INDEX rows: S2300-S2306, S2320-S2324, S38016-S38019, S38130-S38222, S38250-S38252, S38601-S38606, S38641-S38643, S38721-S38725, S39060-S39065.
- Not read: `writeup/dicke-proxy/`, `attacks/dicke-program/`, round 51's S9006 proof (used only by NORM-BASED consequence (a) of S39720).

Notation: $Q(N)=\mathrm{fs}(|0^N\rangle)$ with $\mathbb Z_4$ phases; $E'(w,\tau)$, $E_\infty(d)$ as in S39561/S39720; $\Gamma_u=\{x\in O_C:x_u=1\}$; $S_t=\{i:e_i\in P_t\}$, $n_t=|S_t|$; $\hat c_{t,u}=\mathrm{codim}_{\Gamma_u}(P_t\cap\Gamma_u)$.

## 1 Verdicts per card

### 1.1 S39720 (twist-free tower-step slice transfer): **Correct** (PROVED; cosmetic fixes; reading sharpened by S39780)

Re-derivation, step by step.
- *Restriction.* $W_m$ meets $\Gamma_u$ only in $e_u$ ($e_i$ has $x_u=0$ for $i\ne u$); $\dim\Gamma_u=m-2$ since $O_C$ has points with $x_u=0$ and $x_u=1$. Restricting $x_C$ to $\Gamma_u$ is a condition on $C$ only, so the $C$-marginal of $\mathrm{supp}\,t\cap(\Gamma_u\times\mathbb F_2^R)$ is exactly $P_t\cap\Gamma_u$. The affine relabelling of $\Gamma_u$ acts on $C$-coordinates only and keeps marginals.
- *Marginal codimension $=e$.* For a stabilizer state $s$ with $Z$-code $Z_s$ ($c=\dim Z_s$), the $X$-parts of $G_s$ form $X_s=Z_s^\perp$ and $\mathrm{supp}\,s=x_0+X_s$. In $\mathbb F_2^\Gamma$ the annihilator of $\pi_\Gamma(X_s)$ is $Z_s\cap\mathbb F_2^\Gamma$, so the marginal codimension is $e=\dim(Z_s\cap\mathbb F_2^\Gamma)$. Checked.
- *Frame count.* $D_B=\prod_kS_k^{B_{kk}}\prod_{i<j}CZ_{ij}^{B_{ij}}$ conjugates $X^aZ^w$ to $\pm X^aZ^{w+Ba}$; $H_R$ then swaps $X$ and $Z$ on $R$, so the image is $Z$-type iff $a\subseteq R$ and $(w+Ba)_R=0$. Elements with $a=0$: $Z_s\cap\mathbb F_2^\Gamma$, $2^e$ of them, for every $B$. For $0\ne a\in X_s\cap\mathbb F_2^R$ (dimension $|R|-\dim\pi_RZ_s=|R|-c+e$) the $2^c$ elements over $a$ each survive with probability $2^{-|R|}$, because $Ba$ is uniform for uniform symmetric $B$ (fix $k$ with $a_k=1$: the $B_{ik}$, $i\ne k$, randomize $(Ba)_i$ and $B_{kk}$ randomizes $(Ba)_k$; this is S2321). Sum: $2^e+2^{c-|R|}(2^{|R|-c+e}-1)=2^{e+1}-2^{c-|R|}$. Checked; it is line 02's S39442 with $S=R$.
- *Markov and union.* $\Pr[c'\ge e+k]\le\mathbb E2^{c'}/2^{e+k}<2^{1-k}$. With $k=\lfloor\log_2|T_u|\rfloor+2$, $|T_u|\,2^{1-k}=|T_u|/2^{\lfloor\log_2|T_u|\rfloor+1}<1$. So one $B$ gives $c'_t\le\hat c_{t,u}+\lfloor\log_2|T_u|\rfloor+1\le\tau_1$ for all $t\in T_u$ at once. Checked.
- *Target.* The quadratic form of $D_B$ restricted to $x=0$ is a diagonal Clifford $D'$ on $R$, so $H_RD_B(\delta_0\otimes\Psi)=\delta_0\otimes H_RD'\Psi\ne0$ (unitary). Slicing at $y_0$ with $\Psi'(y_0)\ne0$: a nonempty slice of a flat of dimension $n'-c'$ has dimension $\ge m-2-c'$, so codimension $\le c'$. Checked.
- *Conclusion.* $|0^{m-2}\rangle$ is in the span of $\le|T_u|$ states of codimension $\le\tau_1$, so $|T_u|\ge E'(m-2,\tau_1)$. The $|T|$-form in the brief follows because $E'$ is nonincreasing in $\tau$. $E'(w,\tau)\ge E_\infty(w-\tau)$ holds because $E(w,d)$ is nonincreasing in $w$ (tensor with $|0\rangle$), and $E_\infty$ is nondecreasing in $d$. Checked.
- *Step 7.* $P_t\cap\Gamma_u$ is $P_t$ or a hyperplane section of it, so $\hat c_{t,u}\le\mathrm{codim}_{O_C}P_t$; and $P_t$ contains the affine hull of $\{e_i:i\in S_t\}$, of dimension $n_t-1$. So $\hat c_{t,u}\le m-n_t$. This needs only the affine-hull fact, not S39220. Checked.

Consequences.
- (a) NORM-BASED, correct given round 51's $E_\infty(d)=\Omega(d^2/\log d)$ (S9006 item 2, refereed in round 51, not in the ledger; I did not re-read it). The case split $|T|\le m^3$ / $|T|>m^3$ is right.
- (b) Correct as a conditional. Fix: the hypothesis $E_\infty(d)\ge cd^{2+\epsilon}$ is a priori **stronger** than AND$_{2+\epsilon}$ (S39445). The exact price (S39440) gives only $E(w,d)\ge Q(w)/Q(w-d)$, which is $O(1)$ when $Q$ is polynomial. Referee 10 made this remark for S39567(b); it applies verbatim here.
- (d) Correct: with $\tau_0=\max_{T_u}\hat c_{t,u}$, either $\tau_1\ge m-2$ (then $m-2-\tau_0\le1+\log_2|T|$) or $\log_2|T|\ge c(m-3-\tau_0-\log_2|T|)$. The term attaining $\tau_0$ has $\dim(P_t\cap\Gamma_u)\le1+(1+\frac1c)\log_2|T|$. ($T_u\ne\emptyset$ because the target is nonzero on $\Gamma_u$.) The labels skip (c): cosmetic.

**The reading "only thin $C$-marginals block".** True: the bound sees a term only through $\hat c_{t,u}$, and twists never enter. But it can be sharpened (S39780, PROVED, §3). A thin term whose marginal misses $e_u$ costs only one dimension: cut $\Gamma_u$ by a hyperplane through $e_u$ that avoids its marginal. So the genuine blockers at $u$ are thin terms **through** $e_u$ ($u\in S_t$, hence $n_t<m-\tau_0$: incomplete terms in the sense of S38251(e)), or linearly many thin terms crossing $\Gamma_u$. Calibration: $W_m$'s pair decomposition and pair products have a thin term through every unit, as they must.

S39720 does not supersede S39567's *statement*. S39567 has no $\log_2|T|$ loss, so it is better when $\max_tr_t<\log_2|T|$, e.g. for untwisted terms. Referee 10 says the same.

### 1.2 S39721 (single-block price vacuity): **Correct with fixes** (PROVED)

- Re-derived. After the parity projection of $C_b$ an optimal $T$ has no zero term (else fewer terms would span), so S39443 applies with $C=C_b$, $\Psi=W_m^{\otimes j}$: $\frac12Q(m-2)\le\sum_t\sigma_{t,b}\le|T|m^a<(1+\delta)g_jm^a<(1+\delta)m^{2+\epsilon+a}$. Checked.
- Fix 1. "SBP$_a$ asserts ... no stall or $Q(m-2)<\dots$" should read "SBP$_a$ **implies** ...". The disjunction is weaker than SBP$_a$.
- Fix 2. The card is written for the uncapped S39444, which S39660 supersedes. For S39660's capped steps $|T|<m^{2+\epsilon}$, so the conclusion improves to $Q(m-2)<2m^{2+\epsilon+a}$. Add S39660 to `related` and state both.
- Fix 3. "the rest [of S39443] was read, not refereed" is outdated: S39443 is now refereed (referee 08, Correct with fixes). Its frame step is also re-derived in §1.1 above.
- The CMP$_{\rm abs}$ sentence (Description) I did not check; I did not read S39405's definition of $K^D_{\rm eff}$.

### 1.3 S39722 (TG$'$ implies SBP$_a$ vacuously): **Correct** (PROVED)

- Re-derived. S39444 ranges over the same $j$ as TG$'$ ($1\le j\le3\log_2m/\log_2(1+\delta)$) and assumes $\epsilon\in(0,1]$. At an S39444-step, $\chi_{j+1}<(1+\delta)g_j$, so TG$'(\delta,\epsilon'')$ forces $\chi_{j+1}\ge m^{2+\epsilon''}$. Then $m^{2+\epsilon''}<(1+\delta)m^{2+\epsilon}$, i.e. $m<(1+\delta)^{1/(\epsilon''-\epsilon)}$. Checked.
- Consequence the card does not state (it bears on referee 08's verdict, §2.2). Both TG$'$ and S39444 are existential in their constants. So "TG$'$ implies S39444" **is true** as an implication between the conjectures; it fails only at equal $\epsilon$. Referee 08's "restatement check 1 of S39444 is false" holds at fixed constants only.
- Fixes (wording): add `related: S39660, S39781`; for S39660 the implication needs no $\epsilon$-shift (a capped stall contradicts TG$'$ at the same $\epsilon$).

### 1.4 S39660 (Conj SBP$_a^{\rm cap}$): **restatement check confirmed, with fixes**

- Well posed. Ranges are those of TG$'$. $\sigma_{t,b}$ depends only on $P_t$ and $C_b$. After parity projection an optimal $T$ has no zero term, so the mean is over $|T|=\chi_{j+1}$ terms. By S38850(b) a capped step has $g_j\le\chi_{j+1}<m^{2+\epsilon}$, so every capped step is an S39444-step. Hence S39444$(a,\delta,\epsilon)\Rightarrow$S39660$(a,\delta,\epsilon)$.
- Check 1, first half: correct. A capped step at $\epsilon\le\epsilon_1$ contradicts TG$'(\delta,\epsilon_1)$.
- Check 1, second half ("S39660 alone does not imply TG$'$"): **unproved**. The reason given ("if $Q(N)=N^{2+o(1)}$, S39443 certifies only $m^{2-a+o(1)}$") shows only that S39661's proof needs $A>2+a+\epsilon$. Relabel SKETCH, or reword as "S39661 needs AND$_A$ with $A>2+a+\epsilon$".
- Check 2: correct at fixed constants. Under S39445 with $A>2+a+\epsilon$: S39660$(a,\delta,\epsilon)$ ⇔ TG$'(\delta,\epsilon)$ for large $m$. By S39662(a), every capped step refutes S39660's conclusion. So S39660 holds exactly when there are no capped steps. Direction: TG$'$ modulo AND.
- Check 3: correct. S39660 is not of the witness/collapse form of S38721 (no admissible map). It is a marginal-price property of one block, and twists are free.
- Check 4: correct. Complete terms and $P_t=O$ have $\sigma=1$. Pair and product decompositions are not stall steps ($j\ge1$: products grow by $\ge3/2$, S38724).
- Check 5: correct as a reading (SKETCH, as labelled via S39447).
- "Why the correction": "S39444 is TG-strength" is true at fixed constants only. Existentially TG ⇔ TG$'$ (S39781), and S39444 is implied by TG$'$ (S39722). S39660 is still the right card: it removes the $\epsilon$-shift and makes check 1 literal.

### 1.5 S39661 (S39660 ∧ AND$_A$ ⇒ TG$'$): **Correct** (PROVED)

- Re-derived. Suppose TG$'$ fails at $(m,j)$ in range. Then the step is capped, so S39660 gives $T$ and $C_b$ with $K=|T|<m^{2+\epsilon}$ and $Km^a\ge\frac12Q(m-2)\ge\frac{c_0}2(m-2)^A$. That exceeds $m^{2+\epsilon+a}$ for $m\ge m_0'$, a contradiction. Then S38191 gives S0023.
- Base-general clause: S38850(a)'s parity projection and S39443 hold for every $\Psi\ne0$. The case $\chi(\Psi)\ge m^{2+\epsilon}$ is trivial, since $\chi(W_m\otimes\Psi)\ge\chi(\Psi)$. Checked against the INDEX title of S39261 only.

### 1.6 S39662 (under AND$_A$, expensive marginals below the cap): **Correct with fixes** (PROVED)

- (a) $\sum_t\sigma_t\ge\frac12Q(m-2)$ is independent of $|T|$. Dividing by $|T|<(1+\delta)m^{2+\epsilon}$ gives a mean $>m^a$ once $\frac{c_0}2(m-2)^A>(1+\delta)m^{2+\epsilon+a}$. This holds whether or not zero terms are counted, so "dropping zero vectors only raises the mean" is true but unnecessary.
- (b) and (c): checked; they follow from (a) at fixed $(\delta,\epsilon)$.
- Fix to the Meaning. "S39444 is a TG-strength target" and "in any world where S39445 holds and TG fails, S39444 is false for every choice of constants that S39446 can use" are **wrong unless "TG fails" means it fails for all constants**. Referee 08's example of such a world (TG$'$ holds but the tower crosses the cap by a factor below $1+\delta$) has TG holding at $\epsilon/2$ (S39781). There S39444 holds at $\epsilon/2$ (S39722) and S39446 can use it whenever $A>2+a+\epsilon/2$. If TG fails for all constants, then so does TG$'$ (S39781), and the statement is the trivial one.

### 1.7 S39690 (stabilizer residuals suffice): **Correct** (PROVED, NORM-BASED)

- $\Pi_\alpha P=0$ gives $P\Pi_\alpha=0$, so $\mathrm{range}\,\Pi_\alpha\subseteq\ker P$ and $\Pi_\alpha(I-P)=\Pi_\alpha$. With $W_\alpha$ isometric on the range, $X_\alpha=\|\Pi_\alpha s\|$.
- Trace step: $d=\mathrm{Tr}(I-P)=\sum\lambda_\alpha\mathrm{Tr}(W_\alpha\Pi_\alpha)$, and $|\mathrm{Tr}(W_\alpha\Pi_\alpha)|\le R_\alpha$ (rank $R_\alpha$, norm $\le1$). So $\sum|\lambda_\alpha|R_\alpha\ge d$.
- 2-design moments: $\mathbb EX^2=R_\alpha/M$ and $\mathbb EX^4=(R_\alpha^2+R_\alpha)/(M(M+1))$. Hölder with exponents $(\frac32,3)$ gives $(\mathbb EX^2)^3\le(\mathbb EX)^2\mathbb EX^4$, hence $\mathbb EX_\alpha\ge R_\alpha\sqrt{M+1}/(M\sqrt{R_\alpha+1})\ge R_\alpha/\sqrt{M(R+1)}$.
- $Y=0$ forces $X_\alpha=0$. Cauchy–Schwarz on $\{Y>0\}$ gives $\mathbb E[\rho_s1_{Y>0}]\ge(\mathbb ES)^2/\mathbb EY\ge d/(R+1)$, and the maximum is at least the mean. Checked.
- Code clause: a code projector orthogonal to $P\ne0$ is proper, so $R\le M/2$ and $d/(R+1)\ge2(1-2^{-h})/(1+2^{1-N})$. Checked. The scope sentence is accurate.

### 1.8 S39691 (RC$_a$ at the stop scale = absolute form): **Correct** (PROVED)

- (ii): $(2s)^{Cr^a}=2^{CLr^a}$ and $Lr^a\ge L(s/L)^{a/(1+a)}=s^{a/(1+a)}L^{1/(1+a)}$; every hull has dimension $\le2^n$. Checked.
- (i): constants re-checked against S39480(ii). $\log_2M\le\log_2(2s(2s)^{Cr^a})\le(1+C)Lr^a$; $r\le2(s/L)^{1/(1+a)}$ gives $Lr^a\le2^as^{a/(1+a)}L^{1/(1+a)}$; and $2s/r\le2s^{a/(1+a)}L^{1/(1+a)}$ with $\rho=4$. The left side for $1_{E^J}$ is $\log_2(2^n/m^J)=J(m-\log_2m)$. The tree argument itself is S39487's proof, which referee 09 re-derived. I checked only that the hull hypothesis enters solely through $\log_2M$, as the referee's §1 says.
- (iii): $\log_2(s+1)\le L\le s^{a/(1+a)}L^{1/(1+a)}$ (as $L\le s$ for $s\ge1$), and $n\le3J(m-\log_2m)$ for $m\ge3$ ($m=3$: $1.415\ge1$). Checked.
- The reading "S39487 is a restatement" is right in the sense stated (the used hypothesis is equivalent to the conclusion). Strictly, RC$_a$ is *stronger* than the conclusion, so S39487 is a valid reduction from a harder statement.

### 1.9 S39692 (one step of any code-valued identity costs 2 at a separated target): **Correct** (PROVED, NORM-BASED)

- $\|u\|^2=\langle f,(I-P)f\rangle=\sum\lambda_\alpha\langle\Pi'_\alpha f,M_\alpha f\rangle$, since $M_\alpha f\in\mathcal C'_\alpha$. Then Cauchy–Schwarz.
- Projector bound re-derived from scratch. Each $g\in G'$ maps functions on a coset $x+U'$ to functions on the same coset. $Z$-type elements of $G'$ have $w\perp U'$, so they are scalar on each coset. A code vector has $|\varphi|$ constant on a coset, so the code restricted to a coset has dimension $\le1$, spanned by a unimodular $e$. Cauchy–Schwarz on $\mathrm{supp}f\cap(x+U')$ gives $\|\Pi'f\|^2\le(\sigma_{U'}(f)/|U'|)\|f\|^2$. Checked.
- Special case: a nontrivial $\pm Z^w\in G'$ confines code vectors to a hyperplane, so a code containing a full-support phase has $G'_Z=\{I\}$ and $|U'|=2^n/\dim\ge2$. Tightness at $\delta_0$: $\|P\delta_0\|^2=2^{-h}$ for graph-type $H$. Checked.
- Note (not a flaw): for a $Z$-type $g$, $Q_g$ has $|U'|=1$ and the bound degenerates. "Limits" says so.

### 1.10 S39630 (summed slice inequality): **Correct; duplicate of S39441(a),(b)** (PROVED)

- Re-derived. S39520 at each $q$ (with $R=\emptyset$), summed over the $m^J$ slices. $1\le Q(c)\le Q(J(m-2))$ by monotonicity of $Q$: restrict a decomposition of $|0^{c+1}\rangle$ to $x_{c+1}=0$. Covering: every slice meets some term, since the target's slice is nonzero. Pair-product calibration: $2^J$ point slices per term, bound $(m/2)^J=|T|$. Full-support calibration: $\Lambda_t=m^J$. All checked.
- **Duplicate.** S39630's slice $E^J_q$ (bra $\langle1|$ on $q_b$) is line 02's $\Lambda_u=\{x\in O^J:x_{b,u_b}=1\}$ with $u=q$, and its cost is the same $Q(c)$. So $\Lambda_t=m^J\pi_t$, and S39630's main inequality *is* S39441(a). Its pair calibration is S39441(b). Referee 07 did not read line 02.
- New in S39630: only the covering corollary $|T|\ge m^J/\max_t\mu_t$ and the corner reading.
- Recommendation: adopt S39441 (with referee 08's fixes), add the covering corollary and S39630's reading to its Description, and do not adopt S39630 separately. Notation clash: S39630's $\Lambda_t$ (a cost) versus S39441's $\Lambda_u$ (a flat).

<!-- VERDICTS-END -->

## 2 Strategic note

### 2.1 Does S39720 change the picture? It moves the obstruction, not the class

What S39720 changes (PROVED):
- The AND transfer to one tower step needs no twist control. The obstruction is a property of the $C$-marginals of one block only. It is base-uniform: $\Psi$ enters only through $y_0$.
- S39720 is the $E'$-form twin of S39443 (price form), and both are twist-free. With the cut refinement S39780 the obstruction at a unit $u$ is one of two things:
  - **through-terms**: a term with $u\in S_t$ and $\hat c_{t,u}>\tau_0$, hence $n_t<m-\tau_0$ (incomplete in the sense of S38251(e));
  - **crossing mass**: more than $m-2-\tau_1-d^*$ terms whose marginal meets $\Gamma_u$ thinly away from $e_u$. Here $d^*$ is the support dimension at which $E_\infty$ reaches $|T|$.
- Under an E-form AND bound $E_\infty(d)\ge c_0d^A$ with $A>2+\epsilon$ (S39784), the contrapositive of S39780 holds for every sub-cap decomposition of $W_m\otimes\Psi$ ($|T|<(1+\delta)m^{2+\epsilon}$), any $\Psi$, and every unit $u$ of the new block. At each $u$, either a through-term has $n_t<(1-\eta)m$, or at least $(1-\eta)m-O(m^{(2+\epsilon)/A})$ incomplete terms cross $\Gamma_u$ thinly. For the tower this holds on every block. Under the exponential E-form, "thin" means marginal dimension $O(\log^2m)$ (S39720(d)).

What it does not change: the strategic class. The obstruction is *forced* under E-AND at every unit of every block of every sub-cap decomposition. So any statement that excludes it somewhere at stalls excludes stalls outright, given E-AND. That is the vacuity mechanism of S39721 and S39662(a).

### 2.2 The smallest open statement, and its type

**INC$_\eta$ (S39782, OPEN).** At every capped stall step (as in S39660), some optimal decomposition, some block $C_b$ and some unit $u\in C_b$ satisfy, after the parity projection of $C_b$:
- (i) no through-term: every $t$ with $u\in S_t$ has $n_t\ge(1-\eta)m$;
- (ii) little crossing mass: at most $(1-2\eta)m$ terms $t$ with $u\notin S_t$, $P_t\cap\Gamma_u\ne\emptyset$ and $\hat c_{t,u}>\eta m$.

Reduction (S39783, PROVED):
- INC$_\eta$ ∧ E-AND$_A$ with $A>2+\epsilon$ ⇒ TG$'$.
- TG$'$ ⇒ INC$_\eta$, vacuously.

So **yes: it is TG$'$ modulo AND again**, more precisely modulo the E-form of AND. That E-form is a priori stronger than S39445 in the polynomial regime (S39784 implies S39445, since $E_\infty(N)\le E(N,N)=Q(N)$; the converse is unknown). INC is the fourth instance of the pattern, after S39407 (CMP$_{\rm stall}$), S39524 (SC) and S39660 (SBP$^{\rm cap}$).

Why nothing smaller of this kind exists. The condition is already local: one decomposition, one block, one unit. Under E-AND its negation holds at *every* unit.

Restatement checks of INC:
- It is never witnessed by pair or product decompositions: every unit lies in a pair term with $n_t=2$.
- It is consistent with S38251(e), which allows $17\Delta/\eta$ incomplete terms. INC asks that they avoid one unit and cross it thinly fewer than $(1-2\eta)m$ times.
- It is not of the witness or collapse form (S38721).

### 2.3 Where a non-vacuous lever would have to come from (SKETCH)

S39720/S39780 split each unit into a **fat** case, which AND pays for, and a **through** case. Excluding the through case is vacuous, so a lever must *charge* through-terms without excluding them. That is a covering count. The only one known is the narrow corner of S39441/S39630, which is slice-multiplicity counting (NS, S37976): tower-rank content, not uncertainty. This agrees with referee 07's wide/narrow dichotomy. S39720 places the dividing line exactly: block-marginal incompleteness through the unit, not cross-block codimension or twist.

### 2.4 TG and TG$'$ are the same conjecture (S39781, PROVED)

TG$'(\delta,\epsilon'')$ implies TG$(\delta,\epsilon)$ for every $0<\epsilon<\epsilon''$ once $m\ge(1+\delta)^{1/(\epsilon''-\epsilon)}$. If $g_j<m^{2+\epsilon}$, then $(1+\delta)g_j<m^{2+\epsilon''}$, so the minimum in TG$'$ is $(1+\delta)g_j$. Together with TG ⇒ TG$'$ (S38191), S38019 and S38190 are equivalent as existential conjectures.

Consequences:
- The ledger's "weaker than TG" (S38190 title) holds at fixed constants only.
- Referee 08's TG-strength versus TG$'$-strength distinction (S39444 versus S39660, S39662) is an $\epsilon$-shift. It does not weaken the case for S39660, which is the cleaner card.

### 2.5 The other cards

- S39690–S39692 stand. They close the step-cost lever only in the three classes referee 09 lists, and I agree with that scope.
- S39691 confirms that RC$_a$'s operative part is the absolute form.
- S39630 adds nothing beyond S39441.
- No card here moves an exponent.

## 3 Fixes

For the coordinator. I edited none of the cards under review.

| card | fix | kind |
|---|---|---|
| S39720 | Relabel consequences (a), (b), (d) as (a), (b), (c). In (b), add that $E_\infty(d)\ge cd^{2+\epsilon}$ is a priori stronger than AND$_{2+\epsilon}$; S39440 gives only $E(w,d)\ge Q(w)/Q(w-d)$. Step 7 needs only $\dim\mathrm{aff}\{e_i:i\in S_t\}=n_t-1$, not S39220. Reading: "thin $C$-marginals" → "thin terms through $e_u$, or linearly many thin terms crossing $\Gamma_u$" (S39780); add `related: S39780`. | wording, sharpening |
| S39721 | "SBP$_a$ asserts" → "SBP$_a$ implies". Add S39660: there $Q(m-2)<2m^{2+\epsilon+a}$. S39443 is now refereed (referee 08). The CMP$_{\rm abs}$ remark is unchecked here. | wording |
| S39722 | Add `related: S39660, S39781`. Note that this card makes "TG$'$ ⇒ S39444" true existentially, and that for S39660 no $\epsilon$-shift is needed. | wording |
| S39660 | Check 1, second half ("does not imply TG$'$"): label SKETCH, or reword as "S39661 needs $A>2+a+\epsilon$". "Why the correction": "TG-strength" holds at fixed constants only (S39781, S39722). | label, wording |
| S39661 | None. | — |
| S39662 | Meaning, bullet 1: "TG-strength" and "false for every choice of constants that S39446 can use" hold only if TG fails for all constants, which is the same as TG$'$ failing (S39781). In referee 08's example world, S39444 holds at $\epsilon/2$. "Dropping zero vectors only raises the mean" is unnecessary: (a) needs only $|T|<(1+\delta)m^{2+\epsilon}$. | scope of reading |
| S39690 | None. | — |
| S39691 | Optional: "restatement" → "the used hypothesis is equivalent to the conclusion; RC$_a$ itself is stronger". | wording |
| S39692 | None. | — |
| S39630 | Duplicate of S39441(a),(b): $\Lambda_t=m^J\pi_t$, same slices, same price. Do not adopt separately; move the covering corollary and the corner reading into S39441, and cite S39630's proof file as a second pointer. Rename its $\Lambda_t$ (it clashes with S39441's $\Lambda_u$). | duplicate |
| S38190 (ledger) | For a later round with the user's OK: the title's "weaker than TG" is true only at fixed constants; existentially TG ⇔ TG$'$ (S39781). | ledger note |

**New cards** (`attacks/round60-skeleton-uncertainty/cards-12/`, ids S39780–S39784; S39785–S39809 unused):
- S39780 (theorem, PROVED): cut refinement of S39720. Thin terms missing $e_u$ cost one dimension each, so only through-terms and crossing mass block.
- S39781 (theorem, PROVED): TG$'(\delta,\epsilon'')$ ⇒ TG$(\delta,\epsilon)$ for $\epsilon<\epsilon''$. So S38019 ⇔ S38190 existentially.
- S39782 (conjecture, OPEN): INC$_\eta$, no through-term and little crossing mass at one unit of one block at capped stalls.
- S39783 (theorem, PROVED): INC$_\eta$ ∧ E-AND$_A$ ($A>2+\epsilon$) ⇒ TG$'$; TG$'$ ⇒ INC$_\eta$ vacuously. So INC is TG$'$ modulo E-AND.
- S39784 (conjecture, OPEN): E-AND$_A$, $E_\infty(d)\ge c_0d^A$. It implies S39445 at the same $A$, and is the hypothesis of S39720(b), S39567(b) and S39783.

## Hand-back

Referee 12, round 60: second check of the wave-1 referee cards. Report: `attacks/round60-skeleton-uncertainty/12-referee-referee-cards.md`. Every PROVED claim was re-derived. No card is Wrong or has a Gap, and no exponent moved. No ledger edits, no numerics.

Verdicts (paths relative to `attacks/round60-skeleton-uncertainty/`):
- `cards-10/S39720-twist-free-tower-step-slice-transfer.md`: **Correct.** The frame count $2^{e+1}-2^{c-|R|}$, the Markov/union step and the bound $|T|\ge E'(m-2,\tau_0+\lfloor\log_2|T|\rfloor+1)$ were re-derived. Fixes: (b)'s E-form is a priori stronger than AND; the consequence labels skip (c). The "thin marginals" reading is right but sharpened by S39780: thin terms missing $e_u$ cost one dimension each.
- `cards-10/S39721-single-block-price-vacuity-SBP-is-TG-prime-modulo-AND.md`: **Correct with fixes.** "asserts" should read "implies"; add the capped S39660 form, $Q(m-2)<2m^{2+\epsilon+a}$.
- `cards-10/S39722-TG-prime-implies-SBP-a-vacuously.md`: **Correct.** It shows TG$'$ ⇒ S39444 existentially, so referee 08's "Gap" on S39444 is about constants only.
- `cards-08/S39660-Conj-SBP-cap-single-block-price-at-capped-W-tower-stall-steps-is-at-most-m-to-the-a.md`: restatement check **confirmed with fixes**. It is well posed, TG$'$ modulo AND, and not an S38721 form. "Does not imply TG$'$ alone" is SKETCH, and "TG-strength" holds only at fixed constants.
- `cards-08/S39661-SBP-cap-and-AND-A-with-A-above-2-plus-a-plus-eps-imply-TG-prime.md`: **Correct.**
- `cards-08/S39662-under-AND-A-every-decomposition-below-the-cap-has-expensive-marginals-on-every-block-uncapped-SBP-gives-TG.md`: **Correct with fixes.** (a)–(c) hold. The Meaning's "false for every choice of constants" is wrong in referee 08's example world.
- `cards-09/S39690-fixed-elimination-identities-cost-at-least-two-already-on-single-stabilizer-residuals.md`: **Correct** (NORM-BASED).
- `cards-09/S39691-RC-a-at-the-stop-scale-is-equivalent-to-the-absolute-uncertainty-bound-for-the-W-tower.md`: **Correct.**
- `cards-09/S39692-one-step-of-any-code-valued-elimination-identity-at-a-separated-sparse-target-costs-two.md`: **Correct** (NORM-BASED).
- `cards-07/S39630-summed-slice-inequality-all-unit-slices-of-a-W-tower-decomposition-give-sum-of-slice-costs-at-least-m-to-J-times-AND-tight-on-products.md`: **Correct, but a duplicate of line 02's S39441(a),(b)** ($\Lambda_t=m^J\pi_t$). Merge it into S39441.

New cards in `cards-12/` (S39785–S39809 unused):
- `S39780-cut-refinement-of-twist-free-slice-transfer-only-thin-terms-through-the-unit-or-linear-crossing-mass-block.md` (PROVED)
- `S39781-TG-prime-with-larger-cap-implies-TG-so-TG-and-TG-prime-are-equivalent-conjectures.md` (PROVED): TG ⇔ TG$'$ existentially.
- `S39782-Conj-INC-eta-at-capped-stalls-some-unit-has-no-incomplete-term-through-it-and-little-thin-crossing-mass.md` (OPEN)
- `S39783-INC-eta-and-E-AND-A-with-A-above-2-plus-eps-imply-TG-prime-and-TG-prime-implies-INC-vacuously.md` (PROVED)
- `S39784-Conj-E-AND-A-support-dimension-form-of-AND-E-infinity-of-d-at-least-d-to-the-A.md` (OPEN; implies S39445)

Strategic: S39720 moves the obstruction from twists to block marginals: incomplete terms through a unit, or linear thin crossing mass. Under E-AND it is forced at every unit of every sub-cap decomposition. So the smallest excluding statement, INC$_\eta$ (S39782), is again **TG$'$ modulo (E-form) AND** (S39783), the fourth instance after S39407, S39524 and S39660. A non-vacuous lever must charge through-terms by covering, which is tower-rank content.
