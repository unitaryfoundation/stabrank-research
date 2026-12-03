# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 03-referee

## 03-referee

Fresh-context referee of section "# 01-flr-to-esr" (and a falsity check of "# 02-descent") in `README.md`, and of the cards S43620, S43621, S43622.

### Verdicts

- **S43621** (FLR implies ESR): **Correct.** One optional wording fix to the title (below).
- **S43622** (the goal S41800 implies ESR): **Correct.**
- **S43620** (Conjecture ESR), checked at remark level: the Statement is well posed. The Description has **two wrong claims**: the comparison with TE, and the qubit count for distillation. A third claim needs a qualifier. Fixes are given below. Neither error affects S43621 or S43622.
- Section 02: no false mathematical claim, but the accounting is loose in one place and one citation needs a qualifier.

Inputs checked: S0001, S0040, S4550, S42132, S41800, S2305, S41579, S41581, S41583, S41584, S42820, S42821.

### Lemma 1

**(a) Correct.** Let $s$ be an $m$-qubit stabilizer state and $H$ its stabilizer group. Then $|H|=2^m$, $-I\notin H$ and $P_H=|s\rangle\langle s|$. [[S4550]] with $\ell=m$ gives $|\langle s,v_m\rangle|^2=\|P_Hv_m\|^2\le F_T^{\,m}$. For $T$ the Bloch vector is $(\cos\frac\pi4,\sin\frac\pi4,0)$, so $F_T=\frac12(1+2^{-1/2})=\cos^2\frac\pi8$, and the bound is $2^{-\theta m}$ as claimed. (Equality holds, so $F(v_m)=2^{-\theta m}$, as S42132 says.)

The rest of the proof checks out line by line:
- $\langle s,P_Wv\rangle=\langle s,v\rangle-\langle s,P_{W^\perp}v\rangle$ and $\|P_{W^\perp}v\|^2=1-\|P_Wv\|^2\le\delta^2$.
- By Cauchy-Schwarz, $|\langle s,P_Wv\rangle|\le2^{-\theta m/2}+\delta$.
- $F(\phi)=\max_s|\langle s,P_Wv\rangle|^2/\|P_Wv\|^2\le(2^{-\theta m/2}+\delta)^2/(1-\delta^2)$.
- $\phi$ is well defined because $\|P_Wv\|^2\ge1-\delta^2>0$, and $\phi\in W$.

### Theorem 2 and S43621

**(b) Correct.**
- **Witness.** $\chi_{\delta_m}(v_m)=M\le m^{2+\epsilon}$ gives, by [[S0040]], a set $S$ of $M$ stabilizer states with $\|P_Sv_m\|^2\ge1-\delta_m^2$. The vector $\phi\in\mathrm{span}\,S$ is a unit vector with $\chi(\phi)\le M$ ([[S0001]]). FLR at $n=m$ then gives $F(\phi)\ge2^{-cm}$.
- **Constants.** With $\delta_m=\frac12 2^{-cm/2}$ the numerator is $2^{-cm}\bigl(2^{-(\theta-c)m/2}+\frac12\bigr)^2\le\frac9{16}2^{-cm}$ once $2^{-(\theta-c)m/2}\le\frac14$, which needs $c<\theta$. The denominator is at least $\frac9{10}$ once $\frac14 2^{-cm}\le\frac1{10}$, which needs $c>0$. So $F(\phi)\le\frac58 2^{-cm}<2^{-cm}$, a contradiction. Every large $m$ works: above the FLR threshold $n_0$ and the two thresholds just given.
- **WLOG remark.** Correct. FLR with $c$ implies FLR with every $c'\ge c$, because $2^{-cn}\ge2^{-c'n}$. The assumption $c>0$ is needed: at $c=0$ we get $\delta_m^2=\frac14>\frac1{10}$, and at $c<0$ we get $\delta_m\ge1$, outside Lemma 1. Read literally, "ESR($\epsilon,c$) holds" is not proved for $c\le0$. The parenthesis and the remark after the proof handle this, so it is a wording point only.
- **Card Statement.** It follows. For $c'\in(0,\theta)$ with $c'\ge c$, FLR holds with $(\epsilon,c')$, and Theorem 2 with $c'$ gives the claim. Such $c'$ exist because $c<\theta$. ESR($\epsilon,c'$) has $0<c'<\theta$, so S43620 follows.
- **Card Description.** The bound $|\langle s,\phi\rangle|\le(2^{-\theta m/2}+\delta_m)/\sqrt{1-\delta_m^2}$ is right. It tends to $\frac12 2^{-c'm/2}<2^{-c'm/2}$.
- **Optional fix.** The title says "with the same constants". That is exact only when $c>0$. Suggested title: "with the same eps and any c' in (0,theta) with c' >= c". `uses` (S0001, S0040, S4550) is complete.

### Proposition 3 and S43622

**(c) Correct.**
- **Monotonicity.** By [[S0040]], $\chi_\delta(\psi)=\min\{M:\mathrm{cap}_M(\psi)\ge1-\delta^2\}$. Increasing $\delta$ lowers the threshold $1-\delta^2$, so the admissible set of $M$ grows and its minimum cannot increase. This needs no monotonicity of $\mathrm{cap}_M$ in $M$.
- **The bound.** $c>0$ gives $\delta_m\to0$, so $\delta_m<\delta_0$ for large $m$. Then $\chi_{\delta_m}(T^{\otimes m})\ge\chi_{\delta_0}(T^{\otimes m})\ge m^{2+\epsilon}$ by S41800 for large $m$. For $m\ge2$ this exceeds $m^{2+\epsilon/2}$. Halving $\epsilon$ correctly turns S41800's "$\ge$" into ESR's "$>$".
- **Card.** The Statement, the Description and the remark that refuting ESR refutes S41800 are all right. `uses: [S0040]` is enough.

### Remarks and S43620

**(d) Statement of S43620.** It is well posed. One presentational point: $\delta_m=2^{-cm/2-1}$ is defined before $c$ is quantified. Suggested order: "There are constants $\epsilon>0$ and $0<c<\theta$ such that, with $\delta_m=2^{-cm/2-1}$, ...". ESR($\epsilon,c$) is monotone in $c$: a larger $c$ gives a smaller $\delta_m$ and so a larger $\chi$. So "some $c<\theta$" is weakest as $c\to\theta$.

**Distance $\sqrt2\,\delta_m$.** Correct.
- $\langle\phi,v_m\rangle=\|P_Wv_m\|$ is real.
- So $\|\phi-v_m\|^2=2-2\|P_Wv_m\|\le2-2\sqrt{1-\delta_m^2}\le2\delta_m^2$, using $\sqrt x\ge x$ on $[0,1]$. The true value is about $\delta_m^2$, so the radius is $\approx\delta_m$ and $\sqrt2\delta_m$ is a safe upper bound.
- Every unit $\psi$ in the ball of radius $\sqrt2\delta_m$ has $|\langle s,\psi\rangle|\le2^{-\theta m/2}+2^{-1/2}2^{-cm/2}$. This is below $2^{-cm/2}$ once $2^{-(\theta-c)m/2}<1-2^{-1/2}$.
- Location: README Remarks, bullet 1. The text says this follows "by Lemma 1's computation". It is the triangle inequality, not Lemma 1. Suggested: "by the triangle inequality, as in Lemma 1".

**"ESR is FLR restricted to a small ball"** (README Log, Remarks bullet 1, S43620 Description). This is true only up to a factor $\sqrt2$ in the radius, and the text should say so.
- One direction holds: FLR on the ball of radius $\sqrt2\delta_m$ implies ESR($\delta_m$).
- The converse holds at radius $\delta_m$. If a unit $\phi$ with $\chi(\phi)\le M$ has $\|\phi-v_m\|\le\delta_m$, the span of its terms captures $|\langle\phi,v_m\rangle|^2\ge(1-\delta_m^2/2)^2\ge1-\delta_m^2$.
- Every vector in the ball has fidelity below $2^{-cm}$. So "FLR on the ball" just says "no unit vector of rank at most $m^{2+\epsilon}$ lies in the ball".
- Suggested wording: "ESR is, up to a factor $\sqrt2$ in the radius, the statement that no unit vector of rank at most $m^{2+\epsilon}$ lies within $\delta_m$ of $T^{\otimes m}$, that is, FLR restricted to that ball".

**Known bound (S2305).** Correct. [[S2305]](3) gives $\Omega_\delta(m^2/\log m)$ at each fixed $\delta<1$. Monotonicity in $\delta$ then gives it at $\delta_m$. S2305(2) applied directly at $\delta_m$ gives the same order.

**Exactness (S41579).** Correct. Its bound certifies $\chi_\delta>r$ only when $\lceil\log_2(1/\delta)/m\rceil-1\ge r+1$, that is $\delta<2^{-m(r+1)}$. At $\delta_m$, $\log_2(1/\delta_m)/m\approx c/2<1$ and it gives nothing.

**Distillation (S41581): wrong qubit count.**
- Locations: README Remarks bullet 2, and the S43620 Description, paragraph 2.
- **The claim.** Moving error $2^{-cm/2}$ to constant error needs $15^{\Theta(m/\log m)}$ qubits.
- **Why it is wrong.** With $N=15^\ell m$, the $\delta_\ell$ of S41581 is $7\delta\,56^{\ell/2}15^{\ell(\ell-1)/2}/N^\ell=7\delta\,56^{\ell/2}\,15^{-\ell(\ell+1)/2}\,m^{-\ell}$. So $\log_2(1/\delta_\ell)=\frac{\log_215}2\ell^2+\ell\log_2m-O(\ell)$.
- **The correct count.** $\delta_\ell\le\delta_m$ needs only $\ell\approx\sqrt{cm/\log_215}$. That is $N=15^{\Theta(\sqrt m)}$ qubits, not $15^{\Theta(m/\log m)}$. The $\ell^2$ term was dropped, which is the error.
- This matches the "$\ell\approx\sqrt k$" note in S41581 and the square-root dictionary of [[S42081]] and [[S42082]].
- **Conclusion still holds.** ESR then gives $\chi_\delta(T^{\otimes N})>\frac12m^{2+\epsilon}$ with $m=\Theta(\log^2N)$, which is polylogarithmic in $N$. So ESR does not give S41800 this way.
- Also, by S42082, the failure of S41800 only caps $\chi_{2^{-Ak}}(T^{\otimes k})$ at $2^{\kappa\sqrt k}$, which ESR does not contradict.
- **Fix.** Replace "$15^{\Theta(m/\log m)}$" with "$15^{\Theta(\sqrt m)}$ (depth $\ell\approx\sqrt{cm/\log_215}$)".

**TE comparison (S41583): wrong.**
- Location: the S43620 Description, last sentence.
- **The claim.** ESR "is weaker than TE [[S41583]] only when TE's error is at least $\delta_m$, which TE does not promise."
- **Why it is false.** TE with any constants $B,c'$ implies S41800 by [[S41584]], which is refereed and has S41800 in its `concludes`. S41800 implies ESR by S43622. So TE implies ESR for every $B$.
- The direct monotonicity argument is only the case $B<\theta/2$: there $2^{-Bm}\ge\delta_m$ for some $c\in(2B,\theta)$, and $\chi_{\delta_m}\ge\chi_{2^{-Bm}}\ge2^{c'm}>m^{2+\epsilon}$.
- The dossier of S43620 already lists S41583 among the open cards that would settle it.
- **Fix.** "TE [[S41583]] implies ESR for every $B$, through [[S41584]] and [[S43622]], and directly by monotonicity in $\delta$ when $B<\theta/2$. ESR is strictly weaker as stated."

The other Description claims are right:
- S41800 implies ESR (S43622), and so does FLR (S43621).
- "Above the fidelity scale": $\delta_m^2=\frac142^{-cm}\gg2^{-\theta m}$, since $c<\theta$.
- "Not known to give S41800": true. The reason is the corrected qubit count above.

### Section 02

**(e) No false mathematical claim.** Two points of precision.

1. **Dichotomy step: correct.**
   - $A$ and $H$ lie in the stabilizer group of each state of $K$, so $A'$ is a stabilizer group. $h'\ge1$ because $H\not\subseteq A$ (this needs $K\ne\emptyset$).
   - $\|Q_gw\|^2=\frac12(\|w\|^2-\langle w,gw\rangle)$. Its average over $A'$ is $\frac12(\|w\|^2-\|\Pi_{A'}w\|^2)$. If (b) fails, some $g$ has $\|Q_gw\|^2\ge\frac{1-\alpha}2\|w\|^2>0$, so $g\notin A$.
   - $g$ fixes every state of $K$, so $Q_g$ kills them.
   - Products of commuting Pauli projectors send stabilizer states to multiples of stabilizer states. The cumulative projector is a code projector, since $g$ commutes with $A$.
   - The end-of-descent bound $F(\phi)\ge$ retained mass is right.
   - A remark: $\phi\in\mathrm{span}\,\mathcal L$ with $\mathcal L$ in the code of $A$ gives $w=\phi$. Harmless.
2. **Accounting: loose.**
   - Location: section 02, "Accounting".
   - **The claim.** "An (a) step about one bit." Its real cost is $\log_2\frac2{1-\alpha}$ with $\alpha=2^{-\theta'h'}$. An (a) step follows the failure of (b), and that can happen at $h'=1$.
   - **The real cost.** With $\theta'<\theta\approx0.2284$ this is at least $\log_2\frac2{1-2^{-\theta}}\approx3.8$ bits, not about one.
   - **Fix.** The sufficient condition should read "(a) steps at most $(\theta-\theta')n/\kappa$, with $\kappa=\log_2\frac2{1-2^{-\theta'}}$" (or choose $\alpha$ per step). The qualitative conclusion of the section does not change.
3. **"Where it stops": add a qualifier.**
   - The "$4n+1$" bound is (3) of S40641, used as in [[S42821]]. That card counts $g\psi=\pm\psi$, a superset of the fixed states, so the bound transfers.
   - [[S42820]] gives span extent $\le\frac43(L+1)$, hence $F\ge\frac3{4t}$, only for a suitable choice of the forms $\ell_j$, not for every list of S40641.
   - **Fix.** "its span" should be "for the choice of [[S42820]], its span".
   - "No better than the trivial $2^{-n}$" is a statement about the worst-case guarantee of this descent, not a bound on $F$. It is acceptable as an attempt record.

### Justification

- Lemma 1, Theorem 2 and Proposition 3 are short NORM-BASED arguments. Every inequality and threshold was recomputed above, and the cited inputs (S4550, S0040, S0001, S41800) say exactly what is used.
- The two errors are both in commentary (the README Remarks and the S43620 Description), not in the proved cards:
  - the qubit count $15^{\Theta(\sqrt m)}$;
  - TE does imply ESR.
- S43621: **Correct**. S43622: **Correct**. S43620: the Statement is well posed; the Description needs the two corrections and the $\sqrt2$ qualifier.
