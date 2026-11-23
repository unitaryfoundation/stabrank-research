# 45: referee of line 40 (coefficient bound for $W_m$)

Status: DONE. Referee line 45, round 52, wave 4. Object: `40-coefficient-bound-W.md`, cards S33830–S33835. Fix cards S33980–S34009 in `cards-45/` (only S33980 used).

Verdicts:
- S33830, S33831, S33833, S33834: Correct.
- Three Description fixes: S33830, S33832, S33834.
- S33832: well posed. Its clause (i) is equivalent to (L2$_0$) at even $m$ (new card S33980, PROVED), so only clause (ii) at odd $a$ is new.
- Section 1.1: R1 Correct; R2 Correct with a wording fix; R3 proved part Correct but conditional on the recorded Kalra–Sinha bound, and its "counterexample must be global" is heuristic.

## 0 Inputs read

- Briefs `00-brief.md`, `00-brief-wave4.md`.
- Object: `40-coefficient-bound-W.md` (all of it) and `cards-40/` S33830–S33835.
- Background: `30-adaptive-w-stability.md` Sections 1.1–1.8; `35-referee-30.md` Section 1.5; `cards-30/` S33530, S33531, S33532, S33537; `cards-35/` S33680, S33681; `09-w-stability-proof.md` Section 1.1–1.2 (Definition, (G4), (G5), Theorem B and its proof); `cards-09/` S33000, S33001, S33004; `cards-29/` S33500; `cards-11/S33065`; `cards-23/S33230` (statement).
- Kalra–Sinha: not carded. The ledger mentions it only in S2301 and S2305. The determinant bound $\det G\ge(2k)^{-2k}$, uniform in $n$, is recorded in the project's literature note (round 50, line 23), together with $\lambda_{\min}\ge\det G/e$. I take it as recorded and do not re-derive it (no web).

Method: every proof step re-derived by hand. Tests: the 5-gadget (G5), the $W_4$-block (G4), $\mathbf 1_{O_3}$ as a $(3,1,2)$-gadget, the pairing, the $5$-gadget decomposition of $W_6$, and the level-2 terms of the $W_{25}$ family.

## 1 Verdicts

### 1.1 S33831 and S33832

**S33831 (Corollary 2): Correct.** The steps:
- Optimal decompositions are linearly independent: if one element were a combination of the others, a proper subset would span $W_m$, against $\chi(W_m)=\lceil m/2\rceil$ (S0030). So the representation is unique, and S33537 at $K=0$ bounds it.
- The families $S_H$ of S33830 are optimal decompositions of $W_{a^H}$, and $a^H\to\infty$. By S33830, $R(S_H)=\frac{e_G}{a-b}(1-(b/a)^H)+(b/a)^H$ when $\rho=1$. If $e_G/(a-b)>C$, then $R(S_H)>C$ for large $H$. So $e_G\le C(a-b)$.
- Dimension. For $D\ge2$ use S33830(c). For $D\le1$ the bound is trivial: every valid $C$ is $\ge2$, so $D_C\ge5$. Write $f(D)=2^{D+1}/(D+1)^2$. Its values are $2,1,\frac89,1,\frac{32}{25},\frac{16}9,\frac{128}{49},4$ for $D=0,\dots,7$, and $f$ increases from $D=2$ on. So $D_C$ is well defined for $C\ge2$, $D_2=5$, and $C<4$ gives $D\le6$, as claimed.
- Amplifiers. If $b\rho^2\ge a$, S33830(b) gives $R(S_H)\to\infty$, against $C$.
- Every valid $C$ is $\ge2$. For (G5), $R(S_H)=2-5^{-H}$, which tends to $2$ from below (checked in 1.2).

Wiring: `assumes: [S33537]`, `concludes: [S33832]`, and only $K=0$ is used. Fine.

**S33832: well posed. Clause (i) is not a weaker "gadget-side shadow". It is equivalent to (L2$_0$) on even $m$.** (PROVED here, card S33980.) S33001 allows $b=0$ and $D=0$. An $(a,0,0)$-gadget is exactly an optimal decomposition $T$ of $W_a$ with $a$ even (09, Definition: "the same thing as an optimal decomposition of $W_a$"). For it, $e_T=\sum_t|c_t|^2|A_t|=a\|\hat c\|_2^2$. So clause (i) with constant $C$ says that every optimal decomposition of every $W_m$ with $m$ even has $\|\hat c\|_2^2\le C$, with no threshold $m_0$.

The converse direction also holds with the same $C$:
- For even $a$, use the families $S_H$ of $W_{a^H}$.
- For odd $a$, use the families of $W_{a^H+1}$ from S33001's odd variant. There $\rho_H+\delta_{e_{m+1}}$ is paired by $\frac{b^H+1}2$ unit-weight pairs, so the energy is $e_G\frac{a^H-b^H}{a-b}+b^H+1$, and $R=\frac{E}{a^H+1}\to\frac{e_G}{a-b}$.
- So if every optimal decomposition at even $m$ has $\|\hat c\|^2\le C$, then $e_G\le C(a-b)$ for every gadget.

Restricting (i) to $b\ge1$ does not help. Pad an even-$m$ optimal $T$ with a disjoint copy of (G5), $G=T\otimes|0^5\rangle\cup|0^m\rangle\otimes\{u,v\}$. This is an $(m+5,1)$-gadget with $e_G/(a-b)=\frac{mR(T)+8}{m+4}$, which is unbounded if $R(T)$ is.

Consequences:
- (a) Q2 of the route file is (L2$_0$) itself on even $m$. "A yes to Q2 is necessary for (L2$_0$)" is true, but Q2 is also sufficient on even $m$, so it adds nothing to the wall.
- (b) Clause (i) implies clause (ii) for every weighted gadget with $a$ even: an even-$a$ amplifier gives even $m=a^H$ with $R\to\infty$. Among the first cases, (8,2) is therefore already inside (i).
- (c) The content of S33832 beyond (L2$_0$)-even is clause (ii) at odd $a$, for example (7,1) and (9,3). Those families live at odd $m=a^H$. The odd variant cannot be used there, because it would pair a weight-$\rho^H$ point with the weight-$1$ point $e_{m+1}$, which is not a stabilizer state when $\rho\ne1$.

Clause (ii) is well posed and finite for each $(a,b)$:
- $\rho$ is unique for given $(G,P,\varepsilon)$. Two values would put $\sum_P\varepsilon_p\delta_p$, hence $\mathbf 1_{E_a}$, in the span of $s<\lceil a/2\rceil$ states.
- There are finitely many $G$ on $a$ qubits.

Description fixes for S33832 (record in History, the Statement stays):
- Replace "the gadget-side shadow" by "equivalent at even $m$ to the excess-$0$ case of S33537 (S33980); the new content is clause (ii) at odd $a$".
- "Leave S33230 and WM untouched": the part about S33230 is right for every amplifier with $b\ge1$, because the final pairs are low terms. The part about WM needs "provided $G$ has a term of dimension $\le w$". An amplifier with all terms of dimension $>w$ would have only $\lceil b^H/2\rceil=o(m)$ low terms, so it would also break the mass form WM at that $w$.
- Small: in the route file, "$\rho^2>a/b$" should be "$\rho^2\ge a/b$".

### 1.2 S33830

**Verdict: Correct**, with one Description fix.

**Formula.**
- Level $h$ has $b^{h-1}a^{H-h+1}$ independent points of weight $\rho^{h-1}\cdot\{\pm1,\pm i\}$, cut into $b^{h-1}a^{H-h}$ groups.
- The Clifford $U_\Gamma$ of 09 (F1) needs unit phases. It is applied to the gadget identity, and the whole copy is then scaled by $\rho^{h-1}$. This is legitimate because the phases stay in $\{\pm1,\pm i\}$.
- $U_\Gamma$ permutes basis states up to phases, so $U_\Gamma(t\otimes|0\rangle)$ is unimodular on a support of size $|A_t|$. Each copy therefore has energy exactly $\rho^{2(h-1)}e_G$.
- The final $b^H$ points of weight $\rho^H$ give pairs (or one single point) $\rho^H(\omega\delta_q+\omega'\delta_{q'})$. These are stabilizer states, with energy $\rho^{2H}$ per point.
- The count is $\frac{a^H-b^H}2+\lceil b^H/2\rceil=\lceil a^H/2\rceil$, so $S_H$ is optimal and the summed representation is the unique one. The display follows.
- (a) For $\rho=1$, $R=\frac{e_G}{a-b}(1-(b/a)^H)+(b/a)^H$.
- (b) Write $x=b\rho^2/a$. Then $R=\frac{e_G}a\sum_{h<H}x^h+x^H$, which tends to $\infty$ for $x\ge1$ since $e_G>0$.
- The well-definedness of $e_G$ (independence of $G$) is shown in the route file. I rechecked it: $s+\lceil b/2\rceil=\lceil a/2\rceil$ because $a\equiv b$ mod 2.

**Tests on the 5-gadget family (G5)** ($a=5$, $b=1$, $e_G=2\cdot\frac14\cdot16=8$):
- The formula gives $R(S_H)=5^{-H}(2(5^H-1)+1)=2-5^{-H}$.
- Direct count at $H=1$: $W_5=\frac12u+\frac12v-\delta_{\mathbf 1}$ has energy $9$, and $\frac95=2-\frac15$.
- Direct count at $H=2$: five level-1 copies give $40$, one level-2 copy gives $8$, the last point gives $1$. Then $\frac{49}{25}=2-\frac1{25}$.
- The $W_{5^H+1}$ variant gives $\frac{2\cdot5^H}{5^H+1}$, which equals line 30's $2\frac{5^H-1}{5^H+1}+\frac2{5^H+1}$.
- (c) reads $\frac{e_G}{a-b}=2\ge f(4)=\frac{32}{25}$.

**Other tests:**
- (G4), the $W_4$-block: $e_G=4$, $a-b=4$, ratio $1$. (c) at $D=3$ reads $1\ge f(3)=1$, an equality, so (c) is sharp there.
- $\mathbf 1_{O_3}$ as a $(3,1,2)$-gadget: $R(S_1)=\frac53$ and $R(S_2)=\frac{17}9$, tending to $2\ge f(2)=\frac89$.
- The pairing, as a $(2,0,1)$-gadget: ratio $1$.

**(c).**
- Gadget-copy terms have dimension $\ge D$ and contribute at most $(D+1)^22^{-D}$ each, by monotonicity for $d\ge2$.
- The final pairs contribute at most $\frac94$ each, since $\max_d(d+1)^22^{-d}=\frac94$ at $d=2$. They actually contribute $0$, because exported points lie off $E_m$.
- Divide S33531(i) by $a^H$ and use (a). Correct.

**(d) (Lemma 3).**
- (a): constant modulus on the support. Correct.
- (b), first step: the no-zero case forces $A=E_a\cup P$ and $2^{a-1}\le a+b<2a$. This is impossible for $a\ge4$, and $s=2$, $b\ge1$ give $a\ge5$.
- (b), then: a zero forces $\kappa\in\{\pm1,\pm i\}$. $r'$ mod 2 is affine on $A$ (P2), so $\{r'\text{ odd}\}$ is empty, a hyperplane coset, or all of $A$. The last case has no zero, so it is excluded.
- (b), finally: the bound on flats inside $E_a\cup P$ ($2^{d_A-1}\le2d_A$, so $d_A\le4$) and both sub-cases are correct. A 2-flat is affinely dependent and its four points sum to $0$, so it fits neither in $E_a$ nor in $P$.
- (c): $A_u\setminus A_v$ contains a hyperplane coset of $A_u$ (or all of $A_u$), on which $g=c_1u$. Here $c_1\ne0$ by independence. Correct.
- Small addition: for $s=2$, $b\ge1$ no term is a point. If $u=\delta_x$, then $A_v\supseteq E_a\setminus\{x\}$, so $2^{a-2}\le|A_v|\le a+b+1=2a-3$, which fails for $a\ge5$. So the route file's "a line or a 2-flat" is right, though only "$\le2$" is proved there. The card says "$\le2$", which is correct.

**Description fix (History).** "(b) is the only tree mechanism that makes coefficients unbounded while all terms stay low-dimensional" should read "the only mechanism with one fixed gadget". A sequence of unit gadgets of bounded dimension with $e_G/(a-b)\to\infty$ (clause (i) of S33832 failing) is another one. (c) bounds energy below by dimension, not above.

### 1.3 S33833

**Verdict: Correct.**

**Overlaps.** For partners, $A_t\cap A_{t'}\ne\emptyset$, so its direction space is $V_t\cap V_{t'}$ and $\beta=\dim(V_t\cap V_{t'})$. Then S33530(b) gives normalized overlap $2^{(\beta-d_t-d_{t'})/2}=2^{-\dim(V_t+V_{t'})/2}$. This is exact, and it needs $|S|=\lceil m/2\rceil$, which the card assumes.

**(i).**
- $|O|$ is symmetric and nonnegative, and (S) says $|O|w\le\alpha w$ with $w>0$. By Collatz–Wielandt its Perron root is $\le\alpha$, so $|v^*Ov|\le|v|^T|O||v|\le\alpha\|v\|^2$.
- Then $1=\hat c^*G\hat c\ge(1-\alpha)\|\hat c\|^2$. The mass bound is S33531(i).

**(ii).**
- $(G\hat c)_t=\langle\hat t,\hat W\rangle=b_t$, so $|\hat c_t|\le|b_t|+\sum_{P(t)}o_{tt'}|\hat c_{t'}|$.
- At the maximizer $t_0$ of $|\hat c_t|/w_t$: $\lambda w_{t_0}(1-\alpha)\le|b_{t_0}|$. Correct.
- With $w\equiv1$, $|c_t|^2|A_t|=m|\hat c_t|^2\le(1-\alpha)^{-2}\max_s|A_s\cap E_m|^22^{-d_s}$ by (F1). The maximum of $\min(d+1,2^d)^22^{-d}$ is $\frac94$ (at $d=2$), so the bound $\frac94(1-\alpha)^{-2}$ holds.

**Weights $w_t=2^{d_t/2}$.** $2^{-k/2}2^{d_{t'}/2}=2^{(\beta-d_t)/2}$, so (S) is $\sum_{P(t)}|A_t\cap A_{t'}|^{1/2}\le\alpha|A_t|$. Correct.

**Corollary 5.**
- If every partner pair had $k\ge2\log_2(m-1)$, every overlap would be $\le\frac1{m-1}$. There are at most $\lceil m/2\rceil-1\le\frac{m-1}2$ partners, so $\alpha=\frac12$ with $w\equiv1$. This includes the case with no partners at all.
- Theorem 4(i) then gives $\frac m2\le|S|(D+1)^22^{-D}\le\frac{|S|}2\le\frac{m+1}4$, which is false for $m\ge2$.
- For $D\ge\lceil2\log_2(m-1)\rceil$ no pair can have $k<2\log_2(m-1)$, because $k\ge\max(d_t,d_{t'})$. This recovers S33532's Corollary 4.
- The flat-dimension consequence is $\beta=d_t+d_{t'}-k>2D-2\log_2(m-1)$. Correct.

**Test on the 5-gadget decomposition of $W_6$** (terms $u,v$ on $O_5\times0$ and $\pi=\delta_{e_6}-\delta_{111110}$):
- Overlaps: $o_{uv}=\frac14$ and $o_{u\pi}=o_{v\pi}=2^{-5/2}$.
- With $w\equiv1$ the worst row is $\frac14+2^{-5/2}\approx0.427$, so (i) gives $\|\hat c\|^2\le1.75$. The true value is $\frac{8+2}6\approx1.67$.
- (ii) gives energies $\le6.9$; the true energies are $4,4,2$.

The Description's final sentence (counterexamples violate (S) for every $w$ at $\alpha=1-1/C$) is right, because the conclusion of (i) would contradict $\|\hat c\|^2>C$.

### 1.4 S33834

**Verdict: Correct**, with one Description fix.

**(a).**
- For $v\in V_t$, $Z_t(v)=\{b:(v,b)\in L_t\}$ is a coset of $V_t^\perp$ (the $Z$-part of $L_t$), of size $2^{m-d_t}$.
- For each $b\in Z_t(v)$, the state $t$ is a $\pm1$ eigenvector of the Hermitian Pauli labelled $(v,b)$.
- S33065(i) holds for any $S$ with $m\ge3$, at most $K+1$ terms per signed Pauli with nonzero $X$-part. So each $b$ is covered by at most $2(K+1)$ terms.
- Double counting gives $\sum_{t:v\in V_t}2^{m-d_t}\le2(K+1)2^m$. Correct.

**(b).**
- At $K=0$ a partner $t'$ shares no $(v,b)$ with $t$ (S33530(b)), so the cosets $Z_{t'}(v)$ avoid $Z_t(v)$.
- Each $b$ is covered at most twice (once per sign), which gives $\sum2^{-d_{t'}}\le2(1-2^{-d_t})$.
- Summing over $v\in V_t\setminus0$ counts $|V_t\cap V_{t'}|-1=2^{\beta}-1$ for each partner, since partners intersect.
- The squared-row identity $o^2=2^{-d_t}\bigl((2^\beta-1)2^{-d_{t'}}+2^{-d_{t'}}\bigr)$ and the final display are correct.

**Partner count.**
- The point-partner term is $\le2^{-d_t}|P(t)|2^{-d_{\min}}\le\frac m22^{-d_t-d_{\min}}$, which is $\le\frac12$ when $d_t+d_{\min}\ge\log_2m$. The squared row is then $<\frac52$.
- Let $N$ be the number of partners with $o\ge2^{-\kappa/2}$. Then $N2^{-\kappa}\le\frac52$, so $N\le3\cdot2^\kappa$, uniformly in $m$. Correct (even $\frac52\cdot2^\kappa$).

**Tests.**
- $W_6$ (above): the row of $u$ has squared sum $\frac1{16}+\frac1{32}$, against a bound of about $1.79$.
- In the $W_{25}$ family, a level-2 term $w_1$ on $\alpha(O_5)$ has these partners: $w_2$ ($\beta=4$), the ten level-1 terms (each meets it in one point $f_g$, $o=\frac1{16}$), and the last point $\delta_{\mathbf 1}$ ($o=\frac14$). Then (b) gives $\frac{15}{16}\le2\cdot15\cdot\frac{15}{16}$, and (a) at $v=f_1+f_2$ gives $\frac2{16}\le2$.

**Description fix (History).** "(a) contains S33065(ii)" is not right as an implication from the displayed inequality. $N$ terms with a common Lagrangian $\mathcal L\ne L_Z$ have one $V$ of dimension $d\ge1$, and (a) gives only $N\le2^{d+1}(K+1)$. The pointwise bound in the proof (each $b$ is covered at most $2(K+1)$ times) does give S33065(ii), but that pointwise bound is S33065(i) itself. Replace the sentence with "the pointwise count in the proof of (a) is S33065(i), which contains S33065(ii)".

### 1.5 Section 1.1 elementary facts

**(R1) Block sums and "(L2$_0$) iff $\sup_mR^*(m)<\infty$": Correct.**
- Splitting: restrict a representation to $U_1=\bigcup_{S_1}A_t$. The $S_2$ terms vanish there, and $E_m\cap U_1=E_1$ because $E_i\subseteq U_i$ and $U_1\cap U_2=\emptyset$. So the energies add.
- The "iff" is immediate from finiteness ($R^*(m)<\infty$ for each $m$) and does not use the padding remark. The padding remark is true separately: pairings dilute.

**(R2) Replacement: Correct with a wording fix.**
- The proved part: if $|S'|\le|S|$, $\min d(S')\ge\min d(S)$ and $C<\frac m{|S|}\frac{2^{w+1}}{(w+2)^2}$, then the replacement form implies $\mathrm{ex}_w(m)>K$. An all-high $S$ would give an all-high $S'$, and S33531(iii) with $D=w+1\ge2$ contradicts the bound.
- It is not "literally" equivalent to $\mathrm{ex}_w(m)>K$. On a decomposition with $\min d(S)=d_0\le w$, the replacement form still asks for an $S'$ with all dimensions $\ge d_0$, $|S'|\le|S|$ and bounded mass. $\mathrm{ex}_w(m)>K$ does not provide one, for example when $d_0=4$ or when $m$ is odd and $d_0=1$.
- Fix: replace "is literally the statement $\mathrm{ex}_w(m)>K$" by "implies $\mathrm{ex}_w(m)>K$, and on the decompositions the proof of S33681 uses (all $d_t>w$) it says exactly that none exist, so as a route to S33230 it is circular".
- Fix: "strictly stronger than what S33681 extracts" is unproved, since no model of S33230 in which S33537 fails is known. Write "at least as strong as".

**(R3) Local moves: proved part Correct, conditional on the recorded Kalra–Sinha bound; last sentence not proved.**
- Proved: let $t$ be replaced by $q$ independent stabilizer states spanning it, with normalized Gram matrix $\Gamma$. Then $t/\|t\|=\sum a_j\hat u_j$ with $1=a^*\Gamma a\ge\lambda_{\min}(\Gamma)\|a\|^2$, so the energy of $c_tt$ is multiplied by at most $\lambda_{\min}^{-1}$.
- A uniform-in-$n$ positive lower bound $\lambda_q$ is exactly what the recorded bound gives: $\det G\ge(2q)^{-2q}$ and $\det G\le e\lambda_{\min}$, per the literature note. I could not check it here (external, not carded, no web). It is not elementary, since Gram entries $2^{-j/2}$ accumulate at $0$ as $n$ grows.
- $K$ moves on terms of bounded energy then change the least mass by $O_K(1/m)$, and S33537's $C$ does not depend on $K$, so this is the right scale.
- Not proved: "A counterexample to (L2$_K$) at fixed $K$ must therefore carry cancellation on $\Theta(m)$ terms." A decomposition with excess $K$ need not come from an optimal one by $K$ local moves of this type. For example, an all-high decomposition at excess $1$, if one exists, does not. The same holds for the Hand-back's "so a counterexample must be global" and for Section 1.5's last sentence.
- Fix: label them SKETCH/heuristic. The proved statement is: "counterexamples to (L2$_K$) cannot be obtained from bounded-energy optimal decompositions by $K$ such moves".

**Remark (SKETCH, not carded) for whoever takes up Q1.** The disjointness of S33500(i) uses an extra point $e_{a+1}$ paired with an exported point. That pair is not a stabilizer state when $\rho\ne1$, so for weighted gadgets with odd $b$ the count gives only "each coordinate lies in at most two exported points". With even $b$ the count still gives "at most one". Line 40 does not use S33500 for weighted gadgets, so nothing is affected. But the bound $b\le s$ should not be assumed for odd-$b$ amplifiers when the finite cases are enumerated: the count gives $3b\le2a$, i.e. $b\le4s$.

### 1.6 Other items (not in the priority list, checked briefly)

- **S33835 (Q3): well posed.**
  - Q3 implies (L2$_0$) with $C=\frac{C_1}2(1+\frac1m)$, since $\|\hat c\|^2=\frac1m\sum_t|c_t|^2|A_t|\le\lceil m/2\rceil C_1/m$. Correct.
  - Known values: pairings $2$, $W_4$-block terms $\frac14\cdot8=2$, $\mathbf 1_{O_3}$ in $W_3$ $4$, 5-gadget terms $\frac14\cdot16=4$, single points $1$. All correct.
  - With $C_1=4$, every gadget has $e_G\le4s=2(a-b)$, hence $D\le5$. Correct.
- **Route Section 1.5 (anatomy).** Items 1–4 are correct consequences of the proved parts. The closing sentence about (L2$_K$) relies on R3's heuristic (1.5 above).
- **Route Section 2.** Q1 is well posed and finite for each $(a,b)$. Q2 equals (L2$_0$) at even $m$ (S33980), so "a yes to Q2 is necessary" understates it: it is also sufficient there.
- **Advice.** The route file says "the L2 route adds Q1–Q2 to the wall and removes nothing". After S33980 the accurate form is: it adds only Q1 at odd $a$. Even-$a$ amplifiers and Q2 are already the excess-$0$, even-$m$ case of S33537.

## 2 Fix cards

- **S33980** (`cards-45/`, PROVED, NORM-BASED). Clause (i) of S33832 with constant $C$ is equivalent to "$\sum|\hat c_t|^2\le C$ for every optimal decomposition of $W_m$, $m$ even". It implies clause (ii) for even $a$.
- No other card. The remaining fixes are History/Description notes for the coordinator:
  - S33830: "only tree mechanism" should read "with one fixed gadget".
  - S33832: "gadget-side shadow" should read "equivalent at even $m$ (S33980)", and WM is untouched only when $G$ has a term of dimension $\le w$.
  - S33834: "(a) contains S33065(ii)" should read "the pointwise count in its proof (S33065(i)) does".
  - Route Section 1.1: R2 wording; R3's last sentence relabelled SKETCH.

## Hand-back

Referee 45 of line 40 is in `attacks/round52-first-rungs/45-referee-40.md`, with fix card `cards-45/S33980` (S33981–S34009 unused).

**S33831 (reduction S33537 ⇒ S33832): Correct.** $K=0$ is applied to the optimal families $S_H$. The limit gives $e_G\le C(a-b)$, then $D\le D_C$ ($D_2=5$, $C<4$ gives $D\le6$), and $b\rho^2<a$. Every valid $C$ is $\ge2$. The wiring is fine.

**S33832: well posed, but clause (i) is not a weaker "shadow".** $(a,0,0)$-gadgets are exactly the optimal decompositions of $W_a$ with $a$ even. So clause (i) is equivalent, with the same $C$, to the $\ell^2$ bound at excess $0$ for even $m$ (card S33980, PROVED). It implies (ii) for even $a$, so the case (8,2) is already inside it. The new content is (ii) at odd $a$, for example (7,1) and (9,3). Description fixes:
- "gadget-side shadow" should read "equivalent at even $m$".
- WM is untouched only if $G$ has a term of dimension $\le w$.

**S33830: Correct.** I re-derived the formula and checked it on (G5): $R(S_H)=2-5^{-H}$, directly $\frac95$ and $\frac{49}{25}$. (c) holds with equality on the $W_4$-block ($D=3$), and $\mathbf 1_{O_3}$ gives limit $2$. Lemma 3 (a)–(c) all check, and for $s=2$ a point term is also impossible. Description fix: "only tree mechanism" should read "with one fixed gadget".

**S33833: Correct.** Collatz–Wielandt, the per-coefficient bound, $(1-\alpha)^{-1}$, $\frac94(1-\alpha)^{-2}$ and Corollary 5 all check. On the $5$-gadget $W_6$ the bound is $1.75$ against the true $1.67$.

**S33834: Correct.** $\sum2^{-d_t}\le2(K+1)$ holds, and so does the partner count $3\cdot2^\kappa$ (even $\frac52\cdot2^\kappa$). Description fix: (a) alone does not give S33065(ii); the pointwise count in its proof, which is S33065(i), does.

**Route Section 1.1:**
- R1 (L2$_0$ iff bounded energy ratio): Correct, trivially from finiteness.
- R2: Correct with a fix. Replace "literally ex$_w(m)>K$" by "implies it, and on all-high $S$ says exactly that", and replace "strictly stronger" by "at least as strong".
- R3: the proved part, local moves change mass by $O_K(1/m)$, is Correct but conditional on the Kalra–Sinha bound as recorded (external, Unchecked here). "A counterexample must be global" is not proved; relabel it SKETCH.

S33835: well posed, and Q3 ⇒ (L2$_0$) checks. One remark for Q1 enumerations: S33500's disjointness gives only $b\le4s$ for weighted odd-$b$ gadgets.
