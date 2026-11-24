# Referee 08 on line 02 (round 60)

Status: done. Every PROVED claim of line 02 re-derived. Verdicts: S39440, S39441, S39443 Correct with fixes; S39442, S39446 Correct; S39447 Correct with fixes ((b) is a computation, its barrier reading is SKETCH). **S39444 (SBP$_a$) fails its own restatement check 1:** its stall hypothesis has no cap, so TG$'$ does not imply it. With AND$_A$ it gives TG (S38019), not just TG$'$, and under AND$_A$ it is false at every *cap-crossing stall*. Corrected cards S39660 (SBP$_a^{\rm cap}$) and S39661 (reduction), plus S39662 (what the uncapped form really says), are in `cards-08/`. S39445 is S39404 at $\gamma=1/A$; merge them. No exponent moved.

## 0 Inputs read

- `00-brief.md`, `README.md`; line 02's report `02-full-support-reduction.md` in full; the eight cards in `cards-02/` (S39440–S39447, file names in the Hand-back).
- Line 01 `01-formulation.md` §0–§1.8 (S39400–S39409; S39404 QUP$_\gamma$, S39407 CMP$_{\rm stall}$). Line 04 `04-embedding-adversary.md` §1.8–Hand-back (S39520 slice lemma, S39524 SC). Line 05 `05-and-exponent.md` §0–§1.3 (S39560).
- Ledger cards in full: S2303, S2306, S2322, S4483, S38019, S38190, S38251, S38253, S38330, S38333, S38850, S39220. INDEX rows: S2300–S2441, S4431–S4486, S38016–S38372, S38641–S39268.
- Novelty: `attacks/round51-restriction/23-codimension-ladder.md` in full (S9040–S9055).
- Not read: `writeup/dicke-proxy/`, `attacks/dicke-program/`. No Bash, Glob, Grep, web, code or numerics.

Notation as in line 02. $Q(N)=\mathrm{fs}(|0^N\rangle)$ is the $\mathbb Z_4$ (full-support stabilizer) version of S4483. A **cap-crossing stall** is a step with $\chi(W_m^{\otimes j})<m^{2+\epsilon}\le\chi(W_m^{\otimes(j+1)})<(1+\delta)\chi(W_m^{\otimes j})$. TG$'$ allows such steps; TG does not.

## 1 Verdicts per card

### S39440 exact price: Correct with fixes (PROVED)

- (a) $\le$ is S4483. $\ge$: the support $A$ has codimension $c$. Take a flat $B$ through $p\in A$ whose direction space has dimension $c$ and meets $\mathrm{dir}A$ only in $0$. Then $B\cap A=\{p\}$. Restricting a full-support decomposition to $B$ gives $s(p)\delta_p$ on $B\cong\mathbb F_2^c$, and each $\mathbb Z_4$ phase restricts to a $\mathbb Z_4$ phase (file 23, Lemma 1.1(c)). So $\mathrm{fs}(s)\ge Q(c)$. Re-derived; equality holds.
- **$Q$ must be the $\mathbb Z_4$ version.** Monomial Cliffords include $S$ gates, which send real phases to $\mathbb Z_4$ phases, so only the $\mathbb Z_4$ count is invariant. With real phases the price identity already fails at $c=0$: $i^{x_1}=\frac{1+i}2+\frac{1-i}2(-1)^{x_1}$ needs two real phases, while $Q^{\rm real}(0)=1$. The cards cite S4483, whose $Q$ is the $\mathbb Z_4$ one, which is right. S2303(3) uses the letter $Q$ for the real version ($\ge\mathrm{fs}$). Its bound $n^2/(288\log_2n)$ is stated for $\mathrm{fs}$ too, so every citation holds.
- (a) is not new. Every stabilizer state of codimension $c$ is monomial-Clifford equivalent to $|0^c\rangle|+^{N-c}\rangle$, so (a) is S9041 together with monomial invariance. The card says so.
- (b) The identity $c_t=\sum_bc_{t,b}+\kappa_t$ is $\dim O^J=(m-1)J$ together with the definition of $\kappa_t$. The equation $c_{t,b}=|M|-\dim B$ is S39220(a). The range $[1,|M|]$ holds because a code without weight-1 words is proper. If $S=\emptyset$, then $\dim B\ge1$ and the formula still holds. Re-derived.
- (c) $\kappa_t-\kappa_{t,b}$ is the cross-block codimension of $\pi_{-b}A$, so it is $\ge0$. Next, $\sum_b\kappa_{t,b}-\kappa_t=\dim A-\sum_b\dim(A_0\cap V_b)$, by $\dim\pi_{-b}A=\dim A-\dim(A_0\cap V_b)$, and this is $\ge0$ because the $V_b$ are independent. In the normal form, $U|\tau(x)\rangle$ is the Pauli $UX^{\tau(x)+\tau(x_0)}U^\dagger$ applied to $U|\tau(x_0)\rangle$, so the $R$-supports are $v(x)+s_0+L$ with $v$ affine. This gives $\dim\pi_RA=\dim L+\mathrm{rank}_L v$ and $\kappa_{t,b}=\mathrm{rank}_Lv\le\mathrm{rank}\,\tau=r_{t,b}$. $Z$-type twists have $v$ constant, so they cost nothing. Re-derived.
- Fixes. (i) "$X$-part of the twist $\tau_t$" should read: the $X$-part of $U_tX^{\tau_t(x)+\tau_t(x_0)}U_t^\dagger$. The twist $\tau_t$ lives in $U_t$-coordinates. (ii) The codimensions in (b) are taken in $O^J$. So "$K_{\rm eff}=\sum_tQ(c_t)$" prices phases on the domain $O^J$. On $\mathbb F_2^n$ the price is $Q(c_t+J)$. The Description should say which.

### S39441 tower slice: Correct with fixes (PROVED)

- At a fixed $u$: $\Lambda_u$ is $O^J$ cut by $J$ affine hyperplanes, of dimension $J(m-2)=n-2J$, and $E^J\cap\Lambda_u$ is the single point $(e_{u_b})_b$. Restriction gives $\delta_{pt}=\sum_{t|_\Lambda\ne0}c_tt|_\Lambda$. S4483 prices each restricted term at $Q(c^\Lambda_t)$, and translation invariance gives $Q(n-2J)\le\sum_t\mathbf 1[\cdot]Q(c^\Lambda_t)$. Averaging over $u$ gives (a).
- The sandwich $c_t-J\le c^\Lambda_t\le c_t$ follows from $\dim A-J\le\dim(A\cap\Lambda)\le\dim A$.
- (b) For pair products, survival has probability $(2/m)^J$ and a surviving slice is a point of codimension $n-2J$. So $\pi_t=(2/m)^JQ(n-2J)$ and $|T|\ge(m/2)^J$, which equals the product count for even $m$. For complete terms, $\pi_t=1$.
- (c) $Q(n-2J)=\mathrm{fs}(\delta_0)\ge f(n-2J)$, and $m-2\ge m-1-\log_2m$ for $m\ge2$. Re-derived.
- Novelty. At fixed $u$ this is line 04's slice lemma S39520: one bra $\langle1|$ per block, after parity projection. It is also the pinning of S9050(5). Only the average over $u$, with survival weights, is new. The two cards should cite each other.
- Fix. The Description says the bound is "exact ... for complete terms (Sinha–Lovitz order)". That is unproved. (b) gives only the lower bound $|T|\ge Q(n-2J)$, and no decomposition of $W_m^{\otimes J}$ into $O(Q(n-2J))$ complete terms is known. Delete "exact" there.

### S39442 partial-Hadamard frames: Correct (PROVED)

- $D_B$ conjugates $X^uZ^w$ to $X^uZ^{w+Bu}$ ($S$ gates on the diagonal, CZ off it). After $H_S$ the image is $Z$-type iff $u\subseteq S$ and $(w+Bu)_S=0$.
- Count the $Z$-type elements of $\Lambda_t$:
  - $u=0$ contributes $|Z_t\cap\mathbb F_2^{S^c}|=2^e$, for every $B$, which gives $c\ge e$.
  - Each $0\ne u\in X_t\cap\mathbb F_2^S$ contributes a coset of $Z_t$ ($2^c$ elements). Each element survives with probability $2^{-|S|}$, since $Bu$ is uniform by S2321.
  - $X_t=Z_t^\perp$, so $\dim(X_t\cap\mathbb F_2^S)=|S|-\dim\pi_S Z_t=|S|-c+e$.
- Summing gives $2^e+2^{c-|S|}(2^{|S|-c+e}-1)=2^{e+1}-2^{c-|S|}$.
- Checks: $S=[n]$ gives $2-2^{c-n}$ (S2322); $S=\emptyset$ gives $2^c$.
- The $Q$ bound follows from $Q(c')\le Q(e)2^{c'-e}$ (submultiplicativity and $Q(k)\le2^k$).
- (b) follows by integrality and from the support of $H_S$ applied to $\sum_y|y\rangle_{S^c}v_y$. Re-derived.
- Novelty. This is a one-parameter extension of S2322. Round 51 has full frames (S9044) and local frames (S9045), but no partial-Hadamard frames.
- Minor, not carded: the report's reading on $t_\sigma$ (Claim 3, second reading) gives $e\le1$, not $e=0$. The combination $\mathbf 1_{C\setminus S}$ (parity) plus $y_{\sigma(C\cap S)}$ avoids $S$ when $S\cap C'=\sigma(C\setminus S)$.

### S39443 single-block bound: Correct with fixes (PROVED; main result)

- Re-derivation. Fix $u$ and restrict $x_C$ to $\Gamma_u$, which is $O$ cut by $x_u=1$ and has dimension $m-2$. Each $t$ becomes $0$ or a stabilizer state $t_u$ on $\Gamma_u\times\mathbb F_2^R$, and $\pi_C\,\mathrm{supp}\,t_u=P_t\cap\Gamma_u$. The target becomes $\delta_{e_u}\otimes\Psi$. Coordinatize $\Gamma_u\cong\mathbb F_2^{C'}$ with $|C'|=m-2$.
- Let $Z$ be the $Z$-constraint code of $t_u$. Then $Z\cap\mathbb F_2^{C'}$ is exactly the annihilator of $\pi_{C'}\mathrm{supp}\,t_u$, since a form $(w,0)$ is constant on $\mathrm{supp}\,t_u$ iff $w$ is constant on its projection. So $e_{t_u}(R)=\hat c_{t,u}$.
- S39442(a) with $S=R$, on $m-2+|R|$ qubits, gives $\mathbb E_BQ(c(H_RD_Bt_u))\le2Q(\hat c_{t,u})$. Fix a $B$ at or below the mean.
- Now $D_B(\delta_{e'_u}\otimes\Psi)=$ phase $\cdot\,|e'_u\rangle\otimes D'\Psi$, with $D'=Z^{B_{RC'}e'_u}D_{B_{RR}}$ a diagonal Clifford on $R$. Hence $H_RD_B$ of the target is $|e'_u\rangle\otimes H_RD'\Psi\ne0$. Fix $y_0$ where it is nonzero.
- Expand each rotated term into $Q(c)$ full-support phases (S4483) and restrict to $y=y_0$; phases restrict to phases. This gives $Q(m-2)\le2\sum_{t_u\ne0}Q(\hat c_{t,u})$. Averaging over $u$ gives $\sum_t\sigma_t\ge\frac12Q(m-2)$.
- The extras check: $P_t\cap\Gamma_u$ is $P_t$ or a hyperplane of it, so $\hat c\in\{c-1,c\}$ and $\sigma_t\le Q(c_{t,C})$; and $P_t=O$ gives $\sigma_t=1$. **Correct.**
- The definition of $\sigma_t$ (survival weighting) matches the proof. The term $t$ contributes to slice $u$ iff $t_u\ne0$ iff $P_t\cap\Gamma_u\ne\emptyset$. Twists never enter, because $e_{t_u}(R)$ sees only the $C'$-marginal. Base-uniformity is genuine: $\Psi$ enters only through $y_0$.
- **Tightness: only the pair end is proved.**
  - Pairs: for $P_t=\{e_i,e_j\}$, $\sigma_t=\frac2mQ(m-2)$, so $\sum\sigma=Q(m-2)$, which is the bound times exactly 2. Odd $m$, with one singleton, gives the same.
  - The factor 2 comes from the $R$-frame. With $R=\emptyset$ the proof gives $\sum\sigma\ge Q(m-2)$ with no loss.
  - Complete terms: the bound reads $|T|\ge\frac12Q(m-2)$. A matching construction would need $W_m\otimes\Psi$ to be a combination of $O(Q(m-2))$ terms complete on $C$. At $\Psi=1$ that is $\mathrm{fs}$ of the radius-1 Hamming ball on $m-1$ bits ($W_m|_O$ in coordinates of $O$) being $O(Q(m-2))$. This is not known: S4482-type bounds give only $\mathrm{poly}(m)\,Q(m)$.
  - So "exact up to 2 ... for complete terms" (title, Readings, report Claim 4) is unproved and must be dropped.
- Notation fix. The card should say $Q=\mathrm{fs}$ ($\mathbb Z_4$, S4483) and cite S2303(3)'s fs clause for $(m-2)^2/(576\log_2m+O(1))$.
- **Novelty.**
  - Not a consequence of Sinha–Lovitz as stated. S2320/S2322 rotate all qubits and lose the sparse $C$-target, and S2303(2) needs a support bound on the whole rotated target. Pairing with a fixed bra on $R$ (S38333(a)) pays the twist and only $2^c$.
  - Not in round 51's ladder. S9040/S9041 are computational-frame statements, S9044 uses full frames and S9045 local frames, and S9050(5) pins without a frame. The $R$-only frame after pinning appears nowhere in file 23.
  - So S39443 is new as a form, elementary from S2322 + pinning (S9050(5), S39520) + S4483. Numerically it reproduces the known per-block order $m^2/\log m$ (S38333, S38253(ii), S37853) and nothing beyond. It beats that order only through a better lower bound on $Q$.

### S39446 reduction: Correct (PROVED), but it proves more than it says

- Proof re-derived. A non-stall step is handled by the unit bra (S38850(b)). At a stall, S39443 on $\Pi_{C_b}T$ gives $|T|\ge\frac{c_0}2(m-2)^Am^{-a}$, which exceeds $(1+\delta)m^{2+\epsilon}$ for $m\ge m_0'(c_0,N_0,A,a,\delta,\epsilon,m_0)$, uniformly in $j$.
- Exponent bookkeeping: the proof needs $A-a>2+\epsilon$, which is the card's condition $A>2+a+\epsilon$. SUP$_\gamma$ gives AND$_{1/\gamma}$, so the route needs $\gamma<1/(2+a+\epsilon)$. The window bottom $m^{4/3}$ (S37700) is not used, and none of the constants depends on $j$. Correct.
- **But S39444's hypothesis is TG's case hypothesis** ($\chi(W_m^{\otimes j})<m^{2+\epsilon}$ and $\chi(W_m^{\otimes(j+1)})<(1+\delta)\chi(W_m^{\otimes j})$). So the same proof gives $\chi(W_m^{\otimes(j+1)})\ge(1+\delta)\chi(W_m^{\otimes j})$ at every such step. That is **TG (S38019)**, which implies TG$'$. The base-general clause likewise gives uncapped UTG ($\ge(1+\delta)\chi(\Psi)$ whenever $\chi(\Psi)<m^{2+\epsilon}$).
- These implications are true, but they show that S39444 is a TG-strength target. See S39444 below and S39662.

### S39447 barrier: Correct with fixes; (a), (c), (d) PROVED, (b) computation PROVED, reading SKETCH

- (a) For $u\in S$, $P_t\cap\Gamma_u$ is the odd part of $\mathbb F_2^S$ with $x_u=1$. It has dimension $|S|-2=m-h-2$ (this uses $|S|\ge2$, guaranteed by $h\le m/2$ and $m\ge4$), so its codimension is $h$. For $u\in M$ the intersection is empty. So $\sigma_t=(1-\frac hm)Q(h)$. Re-derived.
- (c) The bounds hold: mean $\ge\frac12c_1h^A$ (using $h\le m/2$), and the certified bound is $\le\frac{C_1(m-2)^A}{c_1h^A}\le\frac{C_1}{c_1}(m/h)^A$. This is a correct conditional statement.
- (d) For even $m$, $P_t=\{e_1,\mathbf 1-e_1\}$ is a line in $O$. It is S39220-legal ($S=\{1\}$, $B=\langle\mathbf 1_M\rangle$, weight $m-1\ge2$) and has codimension $m-2$ in $O$. Slice $u=1$ meets it in $e_1$, and every slice $u\ne1$ in $\mathbf 1-e_1$; each is a point. So $\sigma_t=Q(m-2)$, which equals $Q(c_{t,C})$, the largest possible value. Re-derived.
- (b) If such a $T$ spans, S38251(a) is a theorem, so "$h|T|\le m\Delta$" is a *necessary condition* and not an "iff" one can choose. The $n_t$-clause of S38251(e) then holds trivially.
  - The claim that S38251(c),(d), S38252 and incoherence "put no further constraint on $P_t$" is plausible: $Z$-type twists can carry the entanglement and make the slice Paulis vary across terms. But it is asserted, not proved.
  - No spanning family of this kind is exhibited.
  - So the barrier reading — the refereed facts cannot prove SBP$_a$ — is SKETCH. It is the right reading, and it agrees with line 01's S39403(c) ("a support argument must control every term").

### S39445 AND$_A$: Correct as a statement; duplicate, merge

- By line 01's S39401 (= line 04's S39521 = line 05's S39560: the point reduction, proved three times), "S39445 at $A$" is equivalent to QUP$_{1/A}$. So "$\exists A>2$: S39445" is S39404, and it is line 05's question.
- The parametrized form is needed, because S39446 uses a specific $A>2+a+\epsilon$, while S39404 only gives some $\gamma<\frac12$.
- Recommendation: keep one card. Either S39445 with `related: [S39404, S39401, S39560]` and the sentence "S39445$(A)$ ⇔ S39404 at $\gamma=1/A$", or supersede it by a parametrized form of S39404. Its restatement check is correct: it is about $\delta_0$ alone, independent of the tower, and does not imply S0023.

### S39444 SBP$_a$: restatement check 1 FAILS (Gap); supersede by S39660

- Check 1 says "TG$'$ implies SBP$_a$ vacuously (no stall in the window)". **False as stated.** S39444's stall requires only $\chi(W_m^{\otimes j})<m^{2+\epsilon}$ and $\chi(W_m^{\otimes(j+1)})<(1+\delta)\chi(W_m^{\otimes j})$, and TG$'$ allows cap-crossing stalls. Explicitly, S38190's Description names the tower with $\chi=m^{2+\epsilon}-1$ followed by $m^{2+\epsilon}$.
- Worse (PROVED, S39662): if AND$_A$ holds with $A>2+a+\epsilon$, then at every cap-crossing stall with $m$ large, *every* decomposition of size $<(1+\delta)m^{2+\epsilon}$ has mean $\sigma>m^a$ on every block, by S39443. So S39444 fails at every cap-crossing stall.
- Hence S39444$(a,\delta,\epsilon,m_0)$ together with AND$_A$ ($A>2+a+\epsilon$) implies **TG** (S38019) with the same $(\delta,\epsilon)$. So in any world where AND$_A$ holds and TG fails (for instance, TG$'$ holds but the tower crosses the cap by a factor below $1+\delta$ at infinitely many $m$), S39444 is false for every choice of constants that S39446 can use. Being stronger than its stated use, the card is TG-strength, not TG$'$-strength.
- Fix: put the cap in the hypothesis, $\chi(W_m^{\otimes(j+1)})<\min\{(1+\delta)\chi(W_m^{\otimes j}),m^{2+\epsilon}\}$; this is the stall of S38721 that line 01 uses. It implies $\chi(W_m^{\otimes j})<m^{2+\epsilon}$ by S38850(b). This is S39660. The proof of S39446 goes through unchanged with $K<m^{2+\epsilon}$ (S39661). The tower-slice variant LP$_a$ (report Claim 6, not carded) has the same defect.
- The other checks (2–5) are correct. Calibrations re-checked: $t_\pi$, $f_4$, complete and $Z$-twisted terms have $\sigma=1$; pair and product decompositions are not stalls.
- **Plausibility (answer to the brief).** S39447 does not refute S39660. It shows that first-moment stall facts cannot prove it. In the regime where AND$_A$ holds, S39660 is equivalent to TG$'$: S39661 gives one direction, and TG$'$ makes S39660 vacuous. In the other regime it is useless. So its plausibility is exactly that of TG$'$, and there is no independent evidence for it.
  - In the exponential-$Q$ regime it demands that on one block *every* term of an optimal stall decomposition have block codimension $O(\log m)$ (weighted by survival), and that no spread term (S39447(d)) occur at all.
  - That is far beyond S38251(e), which allows linear missing units and $17\Delta/\eta$ exceptional terms.

## 2 Strategic verdict

1. **The conversion is right, and it ends at AND.** After the parity projection, a stall poses a phase-sum problem whose target is a point:
   - on one block, $\delta_{e_u}$ on $m-2$ bits, priced by the survival-weighted marginal price $\sigma_t$ (S39443);
   - on the whole tower, a point on $n-2J$ bits, priced by the full codimension, twists included (S39441).

   Line 02 confirms lines 01 and 04: direction 1 does not separate from direction 2. The point reduction is now proved three times (S39401, S39521, S39560); the coordinator should keep one card.
2. **$K_{\rm eff}/K=\mathbb E_tQ(c_t)$ exactly, termwise.** It is polynomial in the hull-type missing units and the $X$-twist rank iff $Q$ is polynomial. No refereed stall fact bounds a $Q$-moment of either, so the ratio is uncontrolled. This answers the brief's question for line 02.
3. **S39443 is the useful new tool.** It is base-uniform and twist-free, and pair-tight up to a factor 2. Read contrapositively, it says what a stall would have to look like if AND$_A$ holds (S39662(a)): on *every* block, every decomposition below $(1+\delta)m^{2+\epsilon}$ has mean marginal price at least $Q(m-2)/(2(1+\delta)m^{2+\epsilon})$. Since $\sigma_t\le Q(c_{t,C})$, if $Q(N)=\Theta(N^A)$ the block codimensions must have $L^A$-norm at least about $m^{(A-2-\epsilon)/A}$ over the terms. This holds on every block, and spread terms such as S39447(d) count as large codimension.
4. **The split is logically genuine, strategically "TG$'$ modulo AND".**
   - Corrected (S39660), SBP$_a$ is implied by TG$'$ only vacuously, and with AND$_A$ it implies TG$'$. So under AND$_A$ it is *equivalent* to TG$'$.
   - It belongs to the same class as line 01's CMP$_{\rm stall}$ (S39407) and line 04's SC (S39524). Every stall-form structural target that finishes with AND is of this kind (S38721).
   - What SBP$_a$ adds over CMP$_{\rm stall}$ and SC: one block instead of a global flat; twists, entanglement and the base free; $Q$-pricing, so a polynomial loss $m^a$ can be traded against $A$; and a base-general form at UTG strength.
   - What it lacks: any independent lever. S39447 shows that the refereed facts (first moments of missing units, lower bounds on entanglement) cannot reach it. In the exponential-$Q$ regime it asks that every term on one block be nearly complete, with no spread term at all, which nothing in the ledger suggests.
5. **The uncapped S39444 is the wrong card.** With AND it is TG-strength, and it is false at cap-crossing stalls (S39662). The merged one-line form (report check 2) is a restatement of TG$'$ only once the cap is in the stall definition. Without the cap it is also stronger than TG$'$.
6. **$\gamma$.** The route needs SUP$_\gamma$ with $\gamma<1/(2+a+\epsilon)$, so $\gamma<\frac12$ only at $a=0$. Line 01 gets $\gamma<1/(2a')$ with compression exponent $a'$. The two parametrizations are not comparable termwise, and both need $\gamma<\frac12$ at their best case.
7. **Recommendation.**
   - Adopt S39440, S39441, S39442, S39443 and S39447 with the fixes of §3.
   - Replace S39444 by S39660 and S39446 by S39661. S39446 may stay as a true implication; S39662 records that its hypothesis gives TG.
   - Merge S39445 with S39404.
   - The route's only exponent lever is AND$_A$ (line 05). SBP$_a$ should not get a line of its own unless someone finds a mechanism that makes stall terms nearly complete on one block; no such mechanism is in the ledger.

## 3 Fixes

For the coordinator (I did not edit line 02's files).

| card | fix | kind |
|---|---|---|
| S39440 | (c): "the $X$-part of $U_tX^{\tau_t(x)+\tau_t(x_0)}U_t^\dagger$" in place of "the $X$-part of the twist $\tau_t$". Description: the codimensions of (b) are in $O^J$, so the price $Q(c_t)$ is for phases on $O^J$, and $Q(c_t+J)$ on $\mathbb F_2^n$. Add `related: S9041` (file 23) and say $Q$ is the $\mathbb Z_4$ version, as S4483. | wording |
| S39441 | Add `related: S39520`; at fixed $u$ this is S39520 (and the pinning of S9050(5)), and only the survival-weighted average is new. Delete "exact ... for complete terms (Sinha–Lovitz order)" from the Description: only $|T|\ge Q(n-2J)$ is proved. | novelty, overclaim |
| S39442 | None to the card. Report Claim 3, $t_\sigma$ reading: $e\le1$ (not $0$) when $S\cap C'=\sigma(C\setminus S)$. | report only |
| S39443 | Title and Readings: replace "exact up to 2 for pairs and complete terms" by "exact up to 2 for pair decompositions; for complete terms it gives $|T|\ge\frac12Q(m-2)$, with no matching construction known". Cite the $\mathrm{fs}$ clause of S2303(3). Add `related: S39520, S2322, S39662`. | overclaim |
| S39444 | Supersede by S39660: the stall hypothesis needs the cap $\chi(W_m^{\otimes(j+1)})<m^{2+\epsilon}$. As stated, restatement check 1 is false, and with AND it is TG-strength (S39662). | Gap |
| S39445 | Add `related: S39404, S39401, S39560` and "S39445$(A)$ ⇔ S39404 at $\gamma=1/A$". Keep one canonical card. | duplicate |
| S39446 | True as stated, but its hypothesis S39444 gives TG (S38019), not only TG$'$. Re-point the route to S39661 (assumes S39660). If S39446 is kept, add `related: S38019, S39662`. | scope |
| S39447 | (b): "S38251(a) holds iff" → "S38251(a), valid for every spanning $T$, forces $h|T|\le m\Delta$". Label the sentence "put no further constraint on $P_t$" SKETCH: no spanning family is exhibited. | label |
| report | Claim 6 (LP$_a$, not carded) has the same missing cap as S39444. Claim 4 and Hand-back item 4: "tight up to 2 at both ends" holds only at the pair end. | report only |

**Cards written** (`attacks/round60-skeleton-uncertainty/cards-08/`, ids S39660–S39662; S39663–S39689 unused):
- `S39660-Conj-SBP-cap-single-block-price-at-capped-W-tower-stall-steps-is-at-most-m-to-the-a.md`: conjecture, stated. It is S39444 with the cap, and supersedes S39444.
- `S39661-SBP-cap-and-AND-A-with-A-above-2-plus-a-plus-eps-imply-TG-prime.md`: reduction S39660 ∧ S39445 ⇒ S38190 (and UTG in base-general form), PROVED.
- `S39662-under-AND-A-every-decomposition-below-the-cap-has-expensive-marginals-on-every-block-uncapped-SBP-gives-TG.md`: under S39445, mean $\sigma>m^a$ on every block for every decomposition below $(1+\delta)m^{2+\epsilon}$; so S39444 ∧ S39445 ⇒ TG (S38019), and S39444 fails at cap-crossing stalls. PROVED.

## Hand-back

Referee 08 on line 02 (round 60). Every PROVED claim was re-derived. No exponent moved. Files are in `attacks/round60-skeleton-uncertainty/`.

**Verdicts on `cards-02/`:**
- `S39440-full-support-price-of-a-term-is-Q-of-codim-block-codims-plus-X-twist-rank.md`: **Correct with fixes**. The price is exactly $Q(c)$, and $Q$ must be the $\mathbb Z_4$ version (S4483). $Z$-twists are free; $X$-parts add codimension. Part (a) is S9041. Fixes are wording: the twist's $X$-part is taken after $U_t$, and codimensions are measured in $O^J$.
- `S39441-tower-slice-every-W-tower-decomposition-is-priced-against-the-point-Q-n-minus-2J.md`: **Correct with fixes**. At fixed $u$ it is line 04's S39520; only the average is new. "Exact for complete terms" is unproved.
- `S39442-partial-Hadamard-frames-price-counts-Z-constraints-hidden-from-S.md`: **Correct**. It extends S2322.
- `S39443-single-block-bound-sum-of-block-prices-at-least-half-Q-m-minus-2-for-every-base.md`: **Correct with fixes**. $\sum\sigma\ge\frac12Q(m-2)$ holds for every $\Psi$, and it is twist-free. The factor 2 is tight only for pair decompositions; tightness for complete terms is unproved. It is new as a form (an $R$-only frame after pinning, absent from round 51 and Sinha–Lovitz), but numerically it only reproduces the per-block order $m^2/\log m$.
- `S39446-SBP-a-and-AND-A-with-A-above-2-plus-a-plus-eps-imply-TG-prime.md`: **Correct**. The exponent bookkeeping $A>2+a+\epsilon$ is right. Its hypothesis actually gives TG (S38019).
- `S39447-first-moment-stall-facts-allow-hull-type-missing-units-and-spread-small-support-terms-that-void-the-price.md`: **Correct with fixes**. (a), (c), (d) PROVED. (b) is a necessary-condition computation; its barrier reading is SKETCH, since no spanning family is exhibited.
- `S39444-Conj-SBP-a-single-block-price-of-an-optimal-stall-decomposition-is-at-most-m-to-the-a.md`: **Gap in restatement check 1.** Its stall hypothesis has no cap, so TG$'$ does not imply it. With AND$_A$ it gives TG, and it fails at every cap-crossing stall. Supersede by S39660.
- `S39445-Conj-AND-A-full-support-rank-of-the-point-at-least-N-to-the-A.md`: **correct statement, duplicate**. It is S39404 at $\gamma=1/A$ (via S39401/S39521/S39560) and line 05's question. Merge.

**New cards in `cards-08/` (S39663–S39689 unused):**
- `S39660-Conj-SBP-cap-single-block-price-at-capped-W-tower-stall-steps-is-at-most-m-to-the-a.md`: OPEN, SBP$_a$ with the cap.
- `S39661-SBP-cap-and-AND-A-with-A-above-2-plus-a-plus-eps-imply-TG-prime.md`: PROVED, S39660 ∧ S39445 ⇒ TG$'$, and UTG in base-general form.
- `S39662-under-AND-A-every-decomposition-below-the-cap-has-expensive-marginals-on-every-block-uncapped-SBP-gives-TG.md`: PROVED. Under AND$_A$ every decomposition below $(1+\delta)m^{2+\epsilon}$ has mean $\sigma>m^a$ on every block; S39444 ∧ S39445 ⇒ TG.

**Strategic verdict.** The conversion ends at the point problem, matching lines 01, 04 and 05. Under AND$_A$, SBP$_a^{\rm cap}$ is equivalent to TG$'$: it is "TG$'$ modulo AND", like S39407 and S39524. It is cleaner than those (single block, twist-free, base-uniform), but nothing in the ledger reaches it (S39447). The only exponent lever is AND (line 05).
