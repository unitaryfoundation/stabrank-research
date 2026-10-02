# Route 68: referee of `63-halfplus-proof.md` (consolidated conditional $\tfrac12+c/\log n$ proof)

Read/Write/Edit only; pure reasoning. Verdicts: **Correct** / **Gap-fixable** / **Wrong**. I re-derived every [new] step and every inequality in §§3–7. The [ref] inputs (routes 23, 33, 39, 46, 56) I take as refereed. The [62] items I checked against my own route-62 verdict.

## 1. §1–2 (setting, moves, rates, (Fact), (BC)): **Correct**

- **Move table.**
  - R5 on even terms has $X$-part of even weight, so $\lvert a\rvert\ge4$ gives $(\ge2,3)$ with no drift, and $\lvert a\rvert=2$ gives $(\ge2,2)$ with drift 1.
  - The cross kill drifts by $\le3$: in Lemma 1.1 with $t=2$, all three of $a_k$, $a_l$, $a_k+a_l$ have weight 2.
  - The block double kill is the same.
  - So **$\lvert\Delta\gamma\rvert\le1$ per deleted vertex** and every rate is $\ge\tfrac23$. ✓
- **(Fact).** $2^{-d_k/2}<2^{-\log_2(2r)}=\theta$ for $d_k>D_0=2\log_2(2r)$. ✓
- **(BC)** needs "no cross kill" only. ✓

## 2. §3 run-based reset [new]: **Correct**

- **At each stage** take *some* optimal decomposition of the current $\psi_{m',\gamma'}$. If it admits a move, apply it: $\chi(\psi_{x,\gamma})\ge k+\chi(\psi_{x-j,\gamma''})$ is an inequality between ranks. Otherwise the run ends in case (i). ✓
- **Drift.** $\lvert\gamma'\rvert\le m-m'$, which is $\le m'$ while $m'\ge m/2$. So every structural theorem in case (i) sees $\lvert\gamma\rvert\le m'$, their hypothesis. ✓
- **Reset.** $D^{m'}_2=\psi_{m',\gamma'}-\gamma'\delta_0$ gives $\chi(\psi_{m',\gamma'})\ge\chi(D^{m'}_2)-1$ for any $\gamma'$. ✓ This replaces route 56's schedule and uses only the drift bound. The $O(\log n)$ cost appears as the $C_2\log_2m$ term of $h$; see §5.
- **Case (iii)** ($m'<m_0$ with $m'\ge m/2$) can only happen for $m<2m_0$. It is absorbed by taking the base range of the induction up to $2m_0$. This is worth one sentence, since the text says "$m<m_0$".

## 3. §4 (Thms 4.2, 4.4, Lemma 4.1): **Correct** (a faithful re-write of refereed results)

**Lemma 4.1 with constant 2.**
- For term $k$, charge each active large block $A$ once: $\max(\binom{\lvert A\rvert}2,\lvert A\rvert\lvert B'\rvert)\le s_0\lvert A\rvert$. A large block not active in $k$ splits into singletons there.
- Each large block is active in $\le2$ terms (Lemma 5.1), so $\sum x_k\le2s_0m_L$. ✓ (Route 21's 3 was loose.)

**Thm 4.2.**
- Step 1: $\tfrac m4h\ge(\tfrac14-\tfrac\epsilon2)m^2-\tfrac m2-\tfrac m4r$ gives $h\ge(\tfrac12-3\epsilon)m-2$, so there are $\le4\epsilon m+2$ others. ✓
- Step 2: $4\epsilon m=0.08\,m/\ln m\approx0.115\,m/\log_2m<m/(8\log_2m)$, and windows end below $m/4$. ✓
- Step 4: $\mu_H\le r^22^{-g}\le2^{-6}$. ✓
- Step 5: $\lVert c_H\rVert^2\le(N+\lvert\gamma\rvert^2)/(\tfrac12-2^{-6})\le2.07(N+m^2)$. ✓
- Steps 6–7: $\lvert H\rvert\ge\tfrac{N^2/4}{2.07\cdot7.03\,(N+m^2)}\approx m^2/350$. ✓

**Thm 4.4.**
- The number of others becomes $4\epsilon m+2+8s_0$. The condition $4c_2+8c_1<\tfrac18$ holds for $c_1,c_2\le1/300$. ✓
- Step 6 uses $e_k\le m+x_k$. ✓

## 4. §5–6 (Lemma 5.1, Theorem 6.1 [62], (SL$_\kappa$))

- **Lemma 5.1:** matches route 21 Lemma 15.1 as refereed by route 56. ✓
- **"Fewer than $\log_2m/c_1$ huge blocks":** they are disjoint. ✓
- **Theorem 6.1:** every "(check)" item is exactly what route 62 verified:
  - the slice identity $\binom{4+w}2\equiv\binom w2$;
  - the parity choice of $T$ (four points of the larger colour, or three plus one);
  - the tightness count;
  - the step-5 edge accounting.

  **All Correct.** Two of route 62's three fixes are already in 63:
  - the log base is uniformly $\log_2$, and the others-count $(c_3+2c_4)m/\log_2m+1$ against $\approx m/(11\log_2m)$ windows is consistent with $c_3+2c_4<1/12$;
  - $c=\min(c_2,c_4,\tfrac1{12})/2$ includes $c_4$.

  **Still to add (fix (i) of route 62):** the carrier bullet "one carrier, or two carriers of different moduli" should also list two carriers on **different cosets**, and two carriers of **equal modulus with ratio $\notin\{\pm1\}$**. Both force all $y$-edges to be covered, giving $b-5$. **The status mark [62] can be changed to [ref].**
- **(SL$_\kappa$):** correctly stated, with thresholds exactly complementary to Theorems 4.4 and 6.1 on the current size $m'$. Correctly labelled open.

## 5. §7 Theorem 7.1 (induction) [new]: **Correct**

- **Moves.** $\varphi'(t)=\tfrac12+\tfrac c{\log_2t}-\tfrac c{\ln2\,\log_2^2t}\le\tfrac12+\tfrac c{\log_2t}$, and $c/\log_2t$ is decreasing, so
  $$\varphi(x)-\varphi(x-j)\le j\Big(\tfrac12+\tfrac c{\log_2(x-j)}\Big).$$
  This is $\le1,2,2$ for $j=1,2,3$ once $c/\log_2(x-3)\le\tfrac16$, true since $c\le1/24$. Moves occur at $x\ge m/2$. Telescoping gives $\chi(D^m_2)\ge\varphi(m)-\varphi(m')+\chi(\psi_{m',\gamma'})$. ✓
- **Case (ii).** $\chi\ge\varphi(m)-\varphi(m')+h(m')-1=\varphi(m)-C_1-\log_2m'-1\ge h(m)$, since $m'<m/2$ gives $\log_2m'\le\log_2m-1$. ✓ Induction applies because $m'<m$. For $m'$ below the base range, $h(m')\le0\le\chi$.
- **Case (i).**
  - *No huge block:* $(\tfrac12+\tfrac{c_2}{\log_2m'})m'\ge\varphi(m')$ since $c\le c_2/2$. ✓
  - *Near-global:* Thm 6.1 with $c\le c_4/2$. ✓ It takes precedence if a second huge block also exists; that is possible when $c_1<c_3$, and harmless.
  - *Middle:* (SL$_\kappa$) and induction on $b,m'-b<m$ give $h(b)+h(m'-b)-\kappa$. Then:
    $$h(b)+h(m'-b)-h(m')=\big[\varphi(b)+\varphi(m'-b)-\varphi(m')\big]-C_1-\big(\log_2b+\log_2(m'-b)-\log_2m'\big)-\kappa,$$
    where $\log_2\tfrac{b(m'-b)}{m'}\le\log_2m'-2$. The surplus is
    $$\ge cs\Big(\tfrac1{\log_2s}-\tfrac1{\log_2m'}\Big)\ge\frac{cs}{\log_2s\,\log_2m'}\ge\frac{cs}{\log_2^2m'},$$
    using $s\le m'/2$, and then $s\ge\min(c_1,c_3)m'/\log_2m'$.
    - **The $s\gtrsim\log^3m$ requirement.** The surplus must beat $C_1+\log_2m'+\kappa$, i.e. $s\ge(C_1+\kappa+\log_2m')\log_2^2m'/c=\Theta(\log^3m')$.
    - This is the only place where the reset's $\log$ term costs anything, and it is met with room to spare since $s=\Omega(m'/\log m')$.
    - The $C_2\log_2m$ term also makes case (ii) close with exactly $C_2=1$. ✓
  - Finally $\chi(D^m_2)\ge\varphi(m)-\varphi(m')+h(m')\ge h(m)$, because $\log_2m'\le\log_2m$. ✓

**Final statement.** Theorem 7.1 proves $\chi(D^m_2)\ge(\tfrac12+\tfrac c{\log_2m})m-C_1-\log_2m$ for all $m\ge2$. That is $\ge(\tfrac12+\tfrac c{\log_2n})n-C\log_2n$ with $C=C_1+1$ for $n\ge2$. For $n=1$, $\varphi$ is undefined because $\log_21=0$: state "for $n\ge2$". So **"(SL$_\kappa$) implies $\chi(D^n_2)\ge(\tfrac12+c/\log_2n)n-C\log_2n$" is exactly what is proved**, now that Thm 6.1 is refereed.

**Remark "unconditional along every path":** informal, since a path depends on choices of optimal decompositions. It would be better phrased as: "the proof uses (SL$_\kappa$) only in case (i) with a middle-size huge block".

## Verdict

- **§1–2 (moves, rates, drift $\le1$ per vertex, (Fact), (BC)): Correct.**
- **§3 run-based reset [new]: Correct.** Optimal decompositions are chosen stage by stage, and $\lvert\gamma'\rvert\le m-m'\le m'$ throughout a run. The reset is $\chi(\psi)\ge\chi(D)-1$. Add that the base range must cover $m<2m_0$.
- **§4 (Lemma 4.1 with constant 2, Thms 4.2, 4.4): Correct**, consistent with routes 21/56 as refereed.
- **§5 Lemma 5.1: Correct. §6 Theorem 6.1: Correct.**
  - It matches my route-62 verdict item by item. Two of the three route-62 fixes are already incorporated (log base, $c_4$ in $c$).
  - Add fix (i): carriers on different cosets, and equal moduli with ratio $\notin\pm1$.
  - Change [62] to [ref].
- **§7 Theorem 7.1 [new]: Correct.**
  - The move margins hold for $c\le1/24$.
  - Case (ii) closes with $C_2=1$.
  - The middle case needs $s\gtrsim\log^3m$, which is met because $s=\Omega(m/\log m)$.
- **The final statement is exactly what is proved:** under (SL$_\kappa$), $\chi(D^n_2)\ge(\tfrac12+c/\log_2n)\,n-C\log_2n$ for all $n\ge2$.
- **Paper-ready modulo (SL$_\kappa$)** after four cosmetic edits:
  - the base range up to $2m_0$;
  - route 62's fix (i);
  - "$n\ge2$";
  - rephrasing the "unconditional along every path" remark.
