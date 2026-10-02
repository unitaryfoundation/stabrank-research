# 51 -- Referee report on 48-conj25.md

Status: DONE (2026-09-28). No Gap, no Wrong mathematics. Thm 1.3, Cor 1.2, Prop 1.5 Correct; rounding fixes in Cor 1.4, Cor 2.2, Cor 4.1 (plus a reference-form fix); §2.3 needs one sentence; Cor 3.1 is trivial from the definition of $A$ (constant 4), and its "new via Thm 1.3" novelty claim is wrong. See Hand-back.

## 1. Sharp bootstrapping

**Thm 1.1: Correct.** One step: Lemma 2.2 (39) with $h$, $h+\Delta$ and the monotonicity of $x\mapsto x(x+2^{-\Delta})$ gives (1.1) from a *lower bound* $L_k\le L(h_k)$; this is what the iteration uses. The invariant is in fact an equality, $L_k=L_0+(h_k-h_0)-k$. $L_k-2\ge2^k(L_0-2)$ is right. Counting: $\lfloor L_{k-1}\rfloor\ge2^{k-1}+2$, so $d-h_0\ge2^{k-1}+1$ and $k+1\le\log_2(d-h_0)+2\le2\log_2(d-h_0+2)$ (the last since $(x+2)^2-4x=x^2+4>0$). $h_0\ge1$ holds automatically ($\Gamma_p(0)=1>\frac18$), so Lemma 2.2's $h\ge1$ is satisfied.

**Thm 1.3: Correct** (the priority item). Checked line by line.
- (1.2): $\Delta\le L(h)-a$ gives $\Gamma(h)\le2^{-\Delta-a}$, hence $\Gamma(h+\Delta)\le\Gamma(h)2^{-\Delta}(1+2^{-a})$. Right.
- Warm-up: $3\to5$ at $h_0+3$, $5\to9$ at $h_0+8$; on $[h_0,h_0+3]$ one has $I\ge2$ (or $3$ at $\Delta=0$), on $[h_0+3,h_0+8]$ exactly $I\ge5+\Delta-1-(3+\Delta)=1$. So $I\ge1$ throughout.
- Main phase: $\Delta_k=\lfloor L'_k\rfloor-a_k\le L'_k-a_k$ is legal; $h$ grows by $\Delta_k$ and $L$ by $\Delta_k-\log_2(1+2^{-k-2})$, so $I$ drops exactly by the loss. Induction $L'_k\ge2^k+2k+6$: $L'_{k+1}\ge2L'_k-k-3-\log_2\frac54\ge2^{k+1}+3k+8.4$. Right. $\Delta_k\ge2^k+k+3>0$.
- A partial landing step at stage $k$ with $0\le\Delta\le\Delta_k$ also satisfies $\Delta\le L'_k-a_k$, so its loss is $\le\log_2(1+2^{-k-2})$. Total loss $\le\sum_{k\ge0}2^{-k-2}/\ln2=1/(2\ln2)<0.73$.
- Conclusion $I(d)>0.27$, i.e. in fact $\Gamma_p(d)\le2^{-0.27}2^{h_0-d}$. For $d<h_0$ the bound $2^{h_0-d}\ge1$ is trivial, so $\Gamma_p(d)\le2^{h_0-d}$ for **all** $d$.

**Cor 1.2: Correct.** Phase A: $2^{-\Delta_k}\le\eta_k/4$ and $\eta_k\le\frac12$ give $1-\frac54\eta_k$; each step costs $\le\log_2(4/\eta)+1=\log_2(8/\eta)$ since $\eta_k\ge\eta$. $K\le\lceil3.107(L'-1)\rceil\le3.11L'+1$. Phase B arithmetic: $\frac14+\frac1{64}=\frac{17}{64}<\frac{18}{64}$; $\frac{81+9}{1024}<\frac{128}{1024}$. Total: $(3.11L'+1)(L'+3)+10\le(3.11L'+4.34)(L'+3)$ because $3.34(L'+3)\ge13.36$; and $3.11L'+4.34\le4(L'+3)$. So $\Delta_\eta\le4\log_2^2(8/\eta)$. Unlike 39 Thm 2.3(2), no side condition $2^{-h_0}\le\eta/4$ is needed (steps are sized to $\eta_k$). The tail bound can be stated with Thm 1.3 instead of Thm 1.1: $\Gamma_p(d)\le2^{h_0+\Delta_\eta-d}$.

**Cor 1.4: Correct after a rounding fix.** $h_0$ is an integer, so the right inequality is $h_0(p)\le\lceil\log_2A(p)\rceil+3<\log_2A(p)+4$, not $\le\log_2A+3$. The left inequality $A\le2^{h_0}$ and the aside $A>2^{h_0-4}$ are right. Finiteness $A\le2^{3p}$: Warning on the $p$ phases (each $\Z_4$-quadratic is one linear plus one quadratic $\F_2$ function, degree sum $3$) gives fibre $\ge2^{d-3p}$; fine. The bullet equivalences (04 Conj 3.2 $\iff h_0\le2\log_2p+O(1)$; 39 Conj 2.5 $\iff\log_2A\le\mathrm{polylog}$) are right, since $h_0$ and $\log_2A$ differ by $O(1)$ and $\Gamma_p$ is monotone in $h$.

**Prop 1.5: Correct.** $P_{V_1\otimes V_2}=P_{V_1}\otimes P_{V_2}$ and $\delta_{(x_1,x_2)}=\delta_{x_1}\otimes\delta_{x_2}$; products of Clifford phases in disjoint variables are Clifford phases. $a(0)=0$, $a(t)\ge2t$ (gadget), $a(t)\le3\cdot2^t<\infty$, so Fekete applies and $\sigma=\sup_ta(t)/t\in[2,\infty]$.

*Readings after Prop 1.5.*
- "$\sigma=2\iff$ 04 Conj 3.2, with $C=1$ at powers of 2 and $C=4$ in general": Correct ($A(p)\le A(2^{\lceil\log_2p\rceil})\le4^{\lceil\log_2p\rceil}<4p^2$). This takes 04 Conj 3.2 as "$\Gamma_p(h)\le Cp^22^{-h}$ for all $p,h$", as 48 states it.
- "One family with $2^dc>p^{2+\eta}$ gives $\sigma\ge2+\eta$": Correct for **any** $p$, not only powers of 2. Use $A(p^s)\ge p^{(2+\eta)s}$ and $2^t\ge p^s$ with $t=\lceil s\log_2p\rceil$; then $a(t)/t\to2+\eta$. The consequence $h_0(P)\ge(2+\eta)\log_2P-O(1)$ holds with an $O(1)$ that depends on the family ($s=\lfloor t/\log_2p\rfloor$).
- The rest is interpretive and fine.

*Readings 1-4.* Correct. Reading 2's "47.1($\epsilon'$)" uses 47's statement $\Gamma_p(\lceil p^{\epsilon'}\rceil)\le\frac18$, and $6p^\epsilon\le p^{\epsilon'}$ for large $p$. In Reading 2, $4(p^{\epsilon/2}+3)^2=4p^\epsilon+O(p^{\epsilon/2})\le5p^\epsilon$ for large $p$, so $h+\Delta_\eta\le6p^\epsilon$. Right. In Reading 4, gadget $\otimes$ constants gives $\Gamma_p(h)\ge p^22^{-h}$ at powers of 2, so $h_0\ge2\log_2p+3$. Right.

## 2. Section 2

**§2.1 restriction-closed classes: Correct.** 39 Lemma 2.2 (both monotonicity and doubling) only restricts to subflats through $x$, so it holds for $\Gamma^{\mathcal C}$. Cor 1.2, Thm 1.3, Cor 1.4 transfer verbatim (Prop 1.5 would need tensor-closure, which is not claimed). Examples: form span $\le t$, rank diameter $\le\rho$, real phases are restriction-closed (restriction does not raise ranks or the dimension of the difference span). **Wording:** "phases with a fixed set of forms up to GL-action" is not restriction-closed as stated (restricted forms are not GL-images of the original set); drop it or say "forms in a fixed restriction-closed family".

**Cor 2.2: Correct after an integrality fix.** $h_0=(t+1)(\log_2p+3)$ is not an integer unless $p$ is a power of 2, and $\lfloor h/(t+1)\rfloor\ge\log_2p+3$ needs $\log_2p$ integral. Take $h_0=(t+1)(\lceil\log_2p\rceil+3)$; then $c_V(x)\le(8\cdot2^{\lceil\log_2p\rceil})^{t+1}2^{-d}\le(16p)^{t+1}2^{-d}$, and $(8p)^{t+1}$ exactly for $p$ a power of 2.

**§2.2 hierarchy: Correct**, with the same rounding.
- Item 1: base $h_0=\lceil(a\log_2p+3)/\epsilon\rceil$ gives $c\le2(8p^a)^{1/\epsilon}2^{-d}$ (factor 2 from the ceiling). Weak form $\Rightarrow\sigma\le a/\epsilon$; $\sigma<\infty\Rightarrow A(2^t)\le2^{\sigma t}$ for every $t$ (Fekete sup), hence $A(p)\le(2p)^\sigma$ for general $p$. "$c\le p^\sigma2^{-d}$ exactly" holds at powers of 2 only, as stated.
- Item 2: Correct (tensor-power argument above).
- Item 3: "47.1($\epsilon$) for all $\epsilon>0$ $\iff a(t)=2^{o(t)}$": both directions checked ($\log_2A\le h_0(p)\le\lceil p^\epsilon\rceil$; conversely $h_0(p)\le a(\lceil\log_2p\rceil)+4=p^{o(1)}$). The one-sided "$\Leftarrow a(t)\le2^{\epsilon_0t}/8$" is right for large $p$.
- Item 4 and the chain: Correct.
- Falsifiable prediction: Correct. $\sigma=2\iff a(t)\le2t$ for all $t$, since $\sigma=\sup_ta(t)/t$.

**§2.3 concentration: Correct, with one justification to add.**
- Bullet 1 as written (contrapositive of Cor 1.2 plus monotonicity) gives only *some* family at dimension $h$ with capture $>1-\eta$, not a restriction of the given counterexample. The third bullet ("any counterexample yields near-exact spikes **on some subflats**") needs one more sentence. Apply §2.1 to the restriction-closed class $\mathcal C_V$ of restrictions of the given $V$ to subflats through the given $x$. Lemma 2.1 applies inside $\mathcal C_V$, so Cor 1.2 holds for $\Gamma^{\mathcal C_V}$. If every $(d-\Delta_\eta)$-subflat through $x$ had capture $\le1-\eta$, then $c_V(x)\le\frac18$. With this sentence the bullet is Proved.
- Bullet 2: from Lemma 2.1 (second form) with $\pi\le2^{e-d}$, $g^2+\pi g\ge c$ gives $g\ge\sqrt{c+\pi^2/4}-\pi/2$. Right. At $c\ge\frac18$ and $e\le d-5$, $\mathbb E\gamma_E\ge0.3536-2^{-6}>0.33$, so $\Pr[\gamma_E\ge0.3]\ge(0.33-0.3)/0.7>0.04$: a constant fraction, as claimed. The caveat about iterating is correct and honest.

## 3. Section 3 (layer consequences)

**Cor 3.1: Correct, and in fact trivial. The attribution to Thm 1.3 is wrong (fix).** 47 Cor 4.3 is now refereed Correct (50). The bound follows **from the definition of $A$ alone**: $\Gamma_p(h')\le A(p)2^{-h'}$ with $h'\ge n-2\log_2N-2$ gives
$$\max_\sigma\mathrm{cap}\ \le\ 4\,A(p)\,N^2\,2^{-n},$$
a constant 8 times better than 48's $32$, with no case split. 48's own route has a rounding slip: $h_0\le\lceil\log_2A\rceil+3$, which gives $64$, not $32$. The stated inequality is still true, since $32\ge4$.

*Consequence for the novelty claim (important for the REPORT).* The table rows are correct:
- Conj 2.5 gives $a(t)\le C(t+1)^C$, hence $p\ge2^{(n/C)^{1/C}(1-o(1))}$. This is superpolynomial; 48 writes $n^{1/C}$, which is fine after renaming $C$.
- $\sigma<\infty$ gives $p\ge2^{(n-2k\log_2n-O(1))/\sigma}$.
- $\sigma=2$ gives $p\ge\sqrt{1-\delta^2}\,2^{n/2}/(2N)$.

But the claim that "the last three rows are new ... with Thm 1.3, Conj 2.5 alone makes near-full families superpolynomially expensive" is **not** a consequence of Thm 1.3. Near-full approximants need $\Gamma_p(h')\ge1-\delta^2$. If $\delta^2<7/8$, this already forces $h_0(p)>h'=n-O(k\log n)$, by the **definition** of $h_0$ and monotonicity. So 47 Cor 4.3 plus Conj 2.5 ($h_0(p)\le C\log^C(p+1)$) gives $p\ge2^{(n/C)^{1/C}(1-o(1))}$ with no bootstrapping at all. For general $\delta<1$, 39 Thm 2.3(1) suffices. The weak-form and $\sigma=2$ rows are likewise immediate from Cor 4.3 and the hypotheses. The same goes for the mixed class of 47 Thm 5.2(2): 47's own reading after Thm 5.2 ("Under 39 Conj 2.5: item 2 holds for all $M\le\mathrm{poly}(n)$, with codimension up to $n^{\eta'}$") already states it, and 50 refereed it Correct. **Verdict:** the table is Correct, but its rows 3-5 are *observations* (47 Thm 5.2 did not spell them out), not new theorems enabled by §1. The Hand-back item 4 wording should change accordingly. The correct reading is that 47 extracted only polynomial bounds because it stated its hypothesis at polynomial scale.

**Cor 3.2: Correct.** 04 Lemma 4.1 (as used in 39 Cor 2.4, refereed in 44) gives $\binom nk\mathrm{cap}\le\min(D(d),\gamma D(d)^2)$ with $\gamma\le\Gamma_N(d)\le2^{h_0-d}$ (Thm 1.3). $D(d)=\sum_{i\le k}\binom di\le(d+1)^k$ holds termwise ($\binom di\le d^i/i!\le\binom kid^i$). For $d=h_0+m>T$ one has $2^{-m}(h_0+m+1)^{2k}\le1$ exactly when $m\ge2k\log_2(h_0+m+1)$. For $d\le T$ the bound is $(T+1)^k$. $T=h_0+O(k\log(kh_0))$. Under 04 Conj 3.2 ($h_0=2\log_2N+O(1)$) this gives $O_k(\log^kN)$. Right. (The "$\max_d$" in the display is harmless; the cluster has one $d$.) Minor: the text writes $O(k\log(kh_0))$ in one place and $O(k\log h_0)$ in another; these agree for fixed $k$. This *is* a genuine improvement from Thm 1.3 over 39 Cor 2.4, since there the decay rate matters.

## 4. Section 4

**Cor 4.1: Correct after two small fixes.**
- The proof is right. $K$ is totally isotropic for a basis of $\mathcal T$, hence for all of $\mathcal T$, so $T_j\vert_K=0$ and $(\beta_j-\beta_1)\vert_K$ has rank $\le\rho$. 39 Lemma 3.1 with $\Phi=\beta_1\vert_K$ gives $p2^{\rho-\kappa}$. The class is restriction-closed.
- Integrality: as in Cor 2.2, take $h_0=(t+1)(\rho+\lceil\log_2p\rceil+3)$. The slope-one constant becomes $(16p)^{t+1}2^{(t+1)\rho}$ for general $p$.
- The containment claims need a free reference form. 39 Cor 3.2 has $\mathrm{rd}(\omega_j,\omega_0)\le\rho$ with $\omega_0$ **not** in the family, and relative to $\beta_1$ one only gets rank $\le2\rho$. The same holds for "$u$ rank balls". Fix: state Cor 4.1 with an arbitrary reference form $\beta_0$ in place of $\beta_1$, i.e. $\mathrm{rk}(\beta_j-\beta_0-T_j)\le\rho$. The proof is verbatim with $\Phi=\beta_0\vert_K$, and the class stays restriction-closed. Then $t=0$ is exactly 39 Cor 3.2 and $u$ balls give $t\le u-1$ (taking $\mathcal T=\mathrm{span}\{\beta_{0,i}-\beta_{0,1}\}$).
- "$t,\rho=O(\log p)$ gives $h_0=O(\log^2p)$, i.e. Conj 2.5 on the class": Correct.

**§4.2 exact sub-problem: Correct.**
- $p\ge E(h)$ gives $\Gamma_p(h)=1$. Then $\Gamma_p(h'')=1$ for all $h''\le h$ by monotonicity, so $h_0(p)>h$. Right.
- 47.1($\epsilon$) gives $h<h_0(E(h))\le\lceil E(h)^\epsilon\rceil$ once $E(h)\ge p_0$, which holds for large $h$ since $E(h)>(h-1)/3+1$. Hence $E(h)>(h-1)^{1/\epsilon}\ge(h/2)^{1/\epsilon}$. Right.
- Upper bound $E(h)\le2^{\lceil h/2\rceil}$: the gadget on $\lfloor h/2\rfloor$ pairs, times $\{1,(-1)^{y}\}$ on a leftover coordinate. Right.
- Chevalley–Warning: $\bar\omega_1\omega_j$ is a constant times $i^{Q}$ with $Q$ a $\Z_4$-quadratic. Its low bit is linear and its high bit has degree $\le2$ (the carry is $e_2$ of the odd-coefficient bits). So the joint fibre through $x$ is cut out by polynomials of degree sum $\le3(p-1)$. If this is $<h$, the fibre has even size, so it contains some $y\ne x$. Then $v=\omega_1\sum_jc_j\bar\omega_1\omega_j$ gives $\lvert v(y)\rvert=\lvert v(x)\rvert$. Right. It actually gives $E(h)\ge h/3+1$, slightly better than stated.
- "Open beyond linear": I know of no superlinear lower bound in the round's files. The statement is about the round's knowledge, and it is fair.

**Prop 4.3 (algebraic gap): Correct.**
- $\delta_x\notin V$ $\iff$ $\phi(x)\in\mathrm{span}\{\phi(y):y\ne x\}$. That span is the full row space, of dimension $m=\dim V$, so $\lvert B\rvert=m$.
- An $m\times m$ minor $\Phi_{J,B}$ is nonzero. Its determinant lies in $\Z[i]$, so its modulus is $\ge1$.
- Hadamard's inequality bounds each Cramer numerator by $m^{m/2}$, since the columns have entries of modulus 1.
- $w$ with $\bar w(x)=1$, $\bar w(y)=-b_y$ is orthogonal to every $\omega_j$. So $1-c_V(x)\ge1/(1+\sum\lvert b_y\rvert^2)\ge1/(1+m^{m+1})$.
- The gap is uniform over families, so "exact exclusion at $h$" does give $\Gamma_p(h)\le1-(1+p^{p+1})^{-1}$. With Cor 1.2 this gives the stated $O(p^2\log^2p)$ extra dimensions. The conclusion "quantitatively useless" is correct.

**§4.4 failed routes.**
- Item 1 ("signed quadrature on fibres = identity"): **Correct**, and there is a one-line proof. Every $v\in V$ factors through $\Psi$, so $P_V\delta_x$ is constant on fibres. Averaging any quadrature over the fibres keeps the moment conditions and does not increase the norm. So the fibre-restricted problem has the same optimum $c_V(x)$.
- Item 2 is a Sketch, correctly labelled. Items 3-5 are remarks and fine.
- Hand-back "candidate certificate" $c\le1-2^{-\kappa}$: **Correct.** It follows from restriction monotonicity and $\psi\perp V\vert_E$, with $\lvert\psi(x)\rvert^2/\lVert\psi\rVert^2=2^{-\kappa}$. The anti-periodicity characterisation is also right. A Clifford phase has vanishing sum iff there is a radical direction $h$ with $D_hr\equiv-1$; for radical $h$, $D_hr$ is a constant $\pm1$ because $\beta(h,h)=0$. The "$\kappa\approx1.3p/h$" is a Sketch.

## Hand-back

**Verdicts.**
| Item | Verdict |
|---|---|
| Thm 1.1 (slope-one bootstrapping) | **Correct** |
| Thm 1.3 ($\Gamma_p(h_0)\le\frac18\Rightarrow\Gamma_p(d)\le2^{h_0-d}$) | **Correct.** Every step was re-derived: margin $a_k=k+2$, induction $L'_k\ge2^k+2k+6$, total loss $<1/(2\ln2)$. It actually gives $2^{-0.27}2^{h_0-d}$, and the bound holds for all $d$ |
| Cor 1.2 (base $1-\eta$, cost $4\log_2^2(8/\eta)$) | **Correct.** Unlike 39 Thm 2.3(2), it needs no side condition |
| Cor 1.4 | **Correct after fix:** $h_0\le\lceil\log_2A\rceil+3<\log_2A+4$ ($h_0$ is an integer) |
| Prop 1.5, Fekete, $\sigma\in[2,\infty]$ | **Correct** |
| 04 Conj 3.2 $\iff\sigma=2\iff$ constant 1 at powers of 2 (4 in general) | **Correct** |
| One family with $2^dc>p^{2+\eta}$ gives $\sigma\ge2+\eta$ | **Correct**, for any $p$ (tensor powers, not only powers of 2) |
| weak form $\iff\sigma<\infty$; Conj 2.5 $\iff a(t)$ polynomial; 47.1 all $\epsilon\iff a(t)=2^{o(t)}$ | **Correct** (rounding factor 2 in §2.2.1) |
| §2.1 restriction-closed classes | **Correct**; drop the "fixed set of forms up to GL" example |
| Cor 2.2 / Cor 4.1 (form span $t$ mod rank $\rho$) | **Correct after fixes:** $h_0$ must use $\lceil\log_2p\rceil$, giving constant $(16p)^{t+1}$ for general $p$. Cor 4.1 needs an arbitrary reference form $\beta_0$ (not $\beta_1$) for the claimed containment of 39 Cor 3.2 and of $u$ rank balls |
| §2.3 concentration | **Correct**, once one adds that Cor 1.2 is applied in the restriction-closed class generated by the given $V$ at $x$; this is what makes "on some subflats" of the *given* counterexample true |
| Cor 3.1 | **Correct.** It is trivial from the definition of $A$ (constant $4$, not $32$) |
| Cor 3.1 table; "rows 3-5 new, via Thm 1.3" | **Rows Correct; novelty claim Wrong (wording).** Superpolynomial/exponential costs for near-full families follow from 47 Cor 4.3 plus the definition of $h_0$ and monotonicity (or 39 Thm 2.3). They need no Thm 1.3. The mixed-class statement under Conj 2.5 is already in 47's readings |
| Cor 3.2 (single-flat clusters, $T=h_0+O(k\log(kh_0))$) | **Correct**; a genuine gain from Thm 1.3 |
| §4.2: 47.1($\epsilon$) $\Rightarrow E(h)\ge(h/2)^{1/\epsilon}$; $E(h)>(h-1)/3+1$ | **Correct** (Chevalley–Warning in fact gives $E(h)\ge h/3+1$) |
| Prop 4.3 (gap $\ge(1+p^{p+1})^{-1}$) | **Correct** |
| §4.4 item 1 (fibre quadrature is an identity) | **Correct** ($P_V\delta_x$ factors through $\Psi$) |
| Candidate certificate $c\le1-2^{-\kappa}$ | **Correct** |

There are no Gaps and no Wrong mathematical statements. The one substantive correction is to the *novelty* claim in §3 and Hand-back item 4.

**Net for the REPORT.**
- **Thm 1.3 and Cor 1.2 are solid, and they are the real content.** A $\frac18$ base propagates with the optimal slope $2^{-d}$ and offset exactly $h_0$. A $1-\eta$ base costs $O(\log^2(1/\eta))$ dimensions.
- The whole single-flat family of conjectures is then a growth statement for $a(t)=\log_2A(2^t)$, which is superadditive. The sharp falsifiable form of 04 Conj 3.2 is "$2^hc_V(x)\le4^t$ for every family of $\le2^t$ phases".
- Where the decay rate matters (Cor 3.2 clusters; slope-one class bounds Cor 2.2/4.1), the gain is real.
- For near-full approximants (Cor 3.1) only a constant bound is needed, so the bootstrapping adds nothing there. The superpolynomial reading under Conj 2.5 was already available from 47 Cor 4.3.
- The cleanest new open target is §4.2: prove $E(h)\ge h^{1+c}$, i.e. $\delta_0$ is not in the span of $O(h)$ Clifford phases on $\F_2^h$. It is necessary for 47.1($\epsilon<1$).

**Suggested next step.** Numerics for $E(h)$ at $h\le8$ and the prediction $2^hc\le4^{\lceil\log_2p\rceil}$ (as 48 asks). On the theory side, attack $E(h)$ superlinear, for instance via a degree/Chevalley–Warning argument on $\F_2$-combinations of the forms (the fibre argument uses only single ratios $\bar\omega_1\omega_j$).
