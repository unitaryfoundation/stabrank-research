# Route 69: referee of the (G2) partial results (routes 57 Part 3, 66, 56 Part 4–5, 64)

Read/Write/Edit only; pure reasoning. Verdicts: **Correct** / **Gap-fixable** / **Wrong**.

**Standing inputs:**
- block-coherence and Lemma 5.1 (route 63);
- route 51 Thm 2.1 (refereed in `60`);
- route 25's grid count $M_b(d)$;
- $\gamma(t,m-t)\ge\lfloor\tfrac{t-1}2\rfloor+\lfloor\tfrac{m-t-1}2\rfloor+1\ge\tfrac m2-1$ for $1\le t\le m-1$.

## 0. A reformulation that matters for all of them

In `63` Thm 7.1, (SL$_\kappa$) is used only in the chain "$\chi(\psi_{m',\gamma'})\ge h(b)+h(m'-b)-\kappa\ge h(m')$". So the induction needs only the weaker direct statement

> **(T)** In case (i) with a middle-size huge block: $r\ge\big(\tfrac12+\tfrac{c_T}{\log_2m}\big)m-C$,

with $c\le c_T/2$ added to the minimum defining $c$ (the same way Thms 4.4 and 6.1 enter). (SL$_\kappa$) together with the induction implies (T). (T) is strictly weaker, and it is what route 64 targets. **Recommendation:** state the hypothesis of `63` as (T). Below, "closes (G2) in a regime" means proves (T) there.

## 1. Route 56 Lemma 15.1$^\ast$ (random parity kill): **Correct**

- $\tfrac12(1-Z^{1_T})$ kills exactly the terms with $1_T\in(U_k+\langle p_k\rangle)^\perp$. For uniform $T$ this has probability $2^{-\delta_k}$.
- It maps the target to $K_{T,T^c}$ ($\delta_0$ dies). ✓
- Excluding $T\in\{\emptyset,[m]\}$ costs $\le r2^{1-m}$ in expectation. ✓
- Checks: $D^6_2$ gives $2+2\cdot2^{-5}+2^{-1}$, so $r\ge3$ ✓; $D^5_2$ ✓.
- **Consequence:** at most $2^{D+1}(\epsilon m+1)$ terms have $d\le D$ when $r\le(\tfrac12+\epsilon)m$. ✓ It holds for **all** decompositions (no move-freeness needed).
- **§18–19 (weighted kills):**
  - the exact formula $P_k(q)=\lvert W_k\rvert^{-1}\sum_w(-1)^{\varphi_B(w)}\rho^{\lvert w\rvert}$ ✓;
  - Lemma 19.1(a) by pairing the cosets of $\ker\varphi_B$ ✓, and (b) ✓;
  - the limit $\sum P_k\le\max_TK(T)$ ✓, and "near-tight implies no common annihilator" ✓.

## 2. Route 57 Part 3 (§6–7): **Correct**, with one caveat on Prop 7.2

**Lemma 6.1.**
- Even terms have constant $B$-parity unless $U_k$ has an odd–odd vector, so pure/mix/$S_{oo}$ is a partition and $r=r_{oo}+\lvert\mathrm{pure}\rvert$. ✓
- (a): $S_{oo}=\{\lvert x_B\rvert\text{ odd}\}$ restricts the target to $W_B\otimes W_O$. ✓
- (c) ✓.
- (d): both faces lie in $S_{ee}$, face-meeting terms are among the $r_{ee}=\lvert\mathrm{pure}\rvert+\lvert\mathrm{mix}\rvert$, and inclusion–exclusion gives $f(b)+f(m-b)-\lvert O_F\rvert\le\lvert\mathrm{pure}\rvert+\lvert\mathrm{mix}\rvert$. Combine with (b). ✓

**Cor 6.2** ✓. The DS($\kappa$) remark holds up to $+2$ in $\kappa$ ($f$ versus $\chi$).

**Prop 7.1** ✓. Zipper lines lie in $S_{ee}$, so each costs $+1$ over $\gamma\ge\tfrac m2-1$.

**Prop 7.2.**
- (i)–(iii) are correct. (iii): a weight-2 odd–odd direction $e_a+e_c$ would put $c$ in the block $B$ of $a$.
- **Caveat.** "$\Delta=f(b)+f(m-b)-\gamma=O(m/\log m)$" needs an **upper** bound on $f$, which is unknown ($f$ may be quadratic).
- Fix: read the statement with the induction values $h$ in place of $f$, i.e. for (T) or for "SL with $h$". Then $\Delta\le\tfrac{cm}{\log_2m}+O(1)$ is correct, and so are $\lvert\mathrm{mix}\rvert\ge\tfrac m4-o(m)$ and (iv).

## 3. Route 66: **Correct**

- **Lemma 1.1:** the $C_{oo}$ restriction is $W_B\otimes W_{B^c}$. ✓
- **Lemma 2.1:** $C_{ee}$-supported terms contribute nothing there. ✓
- **Thm 3.1:** `51` Thm 2.1 with $T=\lfloor s/8\rfloor$ gives $r>b(m-b)/(4(T-1))\ge b(m-b)/(s/2)\ge m$ unless $\ge(m-b)/4$ terms have $B$-shadow $\ge T$, and symmetrically. So $\ge\max(b,m-b)/4\ge m/8$ terms have dimension $\ge T-1$. ✓
  - The "high zippers" structure is right: classless on $B$, and the shadow differences $e_a+e_{a'}$ come with nonzero $B^c$-parts.
- **Thm 4.1** (conditional on an empty window):
  - a flat's cross edges are $\le M_b(d)$ (grid count on $C_{oo}$);
  - so $L$ covers $\le rM_b(T_0)\le ms/4$ when $T_0+2\le\sqrt s$ and $r<m$;
  - $\lvert E'\rvert\ge b(m-b)-ms/4\ge ms/4$;
  - $H$ is far ($d>D_0$), $G_{HH}\succeq\tfrac12$, leakage $\le r^22^{-g}\le2^{-6}$, and $\lVert c_H\rVert^2\le\tfrac{64}{31}\cdot\tfrac32m^2$;
  - fidelity then gives $\lvert H\rvert\ge(ms/4)^2/(21.8\,m^2)\ge s^2/350$. ✓
  - $s\ge19\sqrt m$ gives $r\ge m$. ✓
- **Cor 4.2** ✓ (contrapositive).
- **Conjecture 5.1** is correctly labelled, and the diagnosis is right: no count controls medium terms.

## 4. Route 64 (§0–1 so far): **Correct**, with one range caveat

- **§0 reformulation:** exactly my §0. ✓
- **Theorem 1.1 (no product pieces).**
  - Charging: type (i) gives $\le c_k$ outside edges. Type (ii) with small parts gives $\le c_k+\tfrac m2$; a singleton count that includes vertices of non-active large blocks is fine. A large part matched with a small part gives $\le2\lvert A\rvert$.
  - Each large block is active in $\le2$ terms, so $\sum X_k\le4m$. And $c_k\le\tfrac12(1-S)m$.
  - So $N_{\rm out}\le\tfrac{(2-S)m}2r+4m$, with $N_{\rm out}\ge\tfrac{(1-Q)m^2-m}2$. ✓
  - The identity $\tfrac{1-Q}{2-S}-\tfrac12=\tfrac{S-2Q}{2(2-S)}$ ✓.
  - **Caveat:** the last form "$\ge\tfrac m2+\tfrac{S(1-2\beta_{\max})}4m-9$" uses $S-2Q\ge0$, i.e. it is valid for $\beta_{\max}\le\tfrac12$. That is the only range where it is used.
- **Cor 1.2.** If $S-2Q\ge C/\log m$ then $r\ge\tfrac m2+\tfrac{Cm}{4\log m}-9$, which is (T). Otherwise $\beta_{\max}(1-2\beta_{\max})\le S-2Q<C/\log m$ forces $\beta_{\max}\ge\tfrac12-C'/\log m$, provided $C<c_h/2$ and $C'>2C$. ✓

## 5. Does the combination close (G2)? **Partly: yes in a large regime, not in general**

Combining the refereed pieces (all in case (i): move-free, block-coherent, $\lvert\gamma\rvert\le m$, a huge block present), (T) is now **proved** in these regimes:
1. **No term has a product piece, and every large block has size $\le(\tfrac12-C'/\log m)m$.** By route 64 Cor 1.2. This covers the whole "lower-middle" range $c_1m/\log m<b<(\tfrac12-C'/\log m)m$, absent product pieces.
2. **A single-carrier or monochromatic huge block of size $\ge(\tfrac12+c/\log m)m+4$.** By route 57 Cor 2.2 (corrected): $r\ge b-4$.
3. **Near-global blocks $b\ge m-c_3m/\log m$** (Thm 6.1, already in `63`).
4. **Any decomposition with an empty dimension window in $[D_0,\sqrt s-2-g]$.** Route 66 Thm 4.1 gives $r\ge m$.
5. **$\ge\Delta$ pure terms** (route 57 Lemma 6.1(b) and Prop 7.1), e.g. $\Theta(m/\log m)$ zipper lines.

**Still open**, i.e. a potential counterexample must have all of the following:
- (a) either a **product piece**, meaning two large blocks active in one type-(ii) term (possible only among the $O(\log m)$ huge-block carriers, but covering up to $\Theta(m^2)$ cross edges), or an **upper-middle** dominant block $(\tfrac12-C'/\log m)m\le b<m-c_3m/\log m$;
- (b) if the block is single-carrier or monochromatic, then $b<(\tfrac12+c/\log m)m+4$, a thin band. Otherwise it is **bichromatic**;
- (c) medium terms in every window of $[D_0,\sqrt s]$ (route 66). Lemma 15.1$^\ast$ **cannot** supply an empty window: it controls only dimensions $\le\log_2(1/\epsilon)+O(1)$;
- (d) fewer than $\Delta$ pure terms and $\ge\tfrac m4-o(m)$ mixed terms with odd–odd directions of weight $\ge4$ (route 57, in $h$-form).

So **(SL$_\kappa$)/(T) is not closed in general**, but it is closed in the lower-middle, no-product-piece regime and in the regimes 2–5. The residual is the upper-middle bichromatic block, or product pieces, with a dense medium-dimension profile.

## Verdict

- **Reformulation:** `63` needs only (T) (a direct $(\tfrac12+c/\log m)m$ bound in the middle-huge-block case), not (SL$_\kappa$). Restate the hypothesis accordingly.
- **Route 56 Lemma 15.1$^\ast$ and §18–19: Correct.**
- **Route 57 Part 3:**
  - Lemma 6.1, Cor 6.2, Prop 7.1: Correct.
  - **Prop 7.2: Gap-fixable.** $\Delta=O(m/\log m)$ holds only with the induction values $h$ in place of $f$ (the target (T)), since no upper bound on $f$ is known.
- **Route 66:**
  - Lemmas 1.1 and 2.1, Thm 3.1, Thm 4.1 ($r\ge s^2/350$ under an empty window), Cor 4.2: **Correct.**
  - Conjecture 5.1 open.
- **Route 64:**
  - Theorem 1.1: **Correct.** The final displayed form needs $\beta_{\max}\le\tfrac12$.
  - Cor 1.2: **Correct.**
- **Combined:** (T), hence the Main Theorem's hypothesis, is **proved** except when some term has a product piece, or when there is an upper-middle dominant block $(\tfrac12-O(1/\log m))m\le b<m-c_3m/\log m$ that is bichromatic (or single/mono within a thin band around $m/2$). In both residual cases the decomposition must also have a dense medium-dimension profile, fewer than $\Delta$ pure terms and $\Omega(m)$ mixed terms. **(G2) is not closed in general.**
