# Route 36: the Peeled-Conditioning Conjecture (PCC) of route 30

**Status (2026-09-27): DONE; see Hand-back.** PCC$'$ is not proved in general. Its conditioning half is proved for **every** family ($\lambda^\perp=1$ by proportionality re-basing, Thm 2.1). What remains is a charge / part-size question: PCC$'$ holds for $K=1$ and for all coarse families. (C2$'$) star pairs are closed in the sheet model ($\lambda_0=1$).

**Context.** Referee 35 refuted PCC as stated (point gadget) and proposed PCC$'$ (35 Conj 7.3: $U$ optimised, layer cost $\le CMD(T+\log_2M)$, tolerance $2^{-T+O(\log)}$ on $\lambda^\perp$). This file targets PCC$'$, as the coordinator asked. I found the same staircase/point obstruction independently before reading 35. I do not repeat 35's proofs.

Labels: **Proved** (full proof here, or a one-line reduction to a refereed / coordinator-verified lemma), **Sketch**, **Conjecture**, **Refuted**, **Remark**. Notation as in `30-window.md` and `35-referee-30.md`: $N=\binom nk$, $\Lambda=\Lambda_k$, $D(d)=\binom d{\le k}$, $F=\rho_k/N$, pieces $\tau_j=2^{-m_j/2}\omega_j\mathbf 1_{A_j}$, $u''=\Pi_{U^c}u$. "Heavy" means private fraction $<\eta=\tfrac12$ (03 §0).

## 0. Verdict

1. **Conditioning is never the obstruction; charges are (Theorem 2.1, Proved).** Every family, locally finite or not, has an **orthonormal** re-basing of its heavy high part on $U^c$: split $U^c$ into *proportionality parts* $\alpha$ (points with the same set of covering pieces and the same pairwise phase ratios). On each part every piece is a multiple of one function $b_\alpha$. So one can take $B'=\{b_\alpha\}$ with $\lambda^\perp=1$. The whole content of PCC$'$ moves into the charges $\lvert\langle b_\alpha,u''\rangle\rvert^2\le\lvert\alpha\cap\Lambda\rvert^2/(\lvert\alpha\rvert N)$.
   - Small parts are exactly 35's $\ell^1$-localised directions (Lemma 7.2).
   - Large parts are always harmless.
2. **Anatomy (Cor 2.2, Proved).** For every $\delta$-approximant with $M$ terms,
$$\lvert\Lambda\cap(U\cup Y_{<s_0})\rvert\ \ge\ \Big(\tfrac{1-\delta^2}3-2MF-F\Big)N,\qquad s_0=6M\,D(n)\,N/\rho_k=n^{O(k)},$$
   where $Y_{<s_0}$ is the union of the proportionality parts of the heavy high pieces with fewer than $s_0$ points. **Capture needs the heavy high pieces to shatter the layer into polynomial-size signature classes.**
3. **Locally finite families (task 1).**
   - $K=1$ (disjoint heavy high supports on $U^c$): **PCC$'$ holds** (Cor 2.3, Proved), with $\lambda^\perp=1$ and layer cost $M\,D(T+O(\log n))$.
   - General $K$: at most $(4M)^K$ parts, all with $\lambda^\perp=1$. PCC$'$ for $K$-locally finite families **follows from a dense-part budget** (Prop 2.4, Proved; the converse is only a Remark). The budget itself is open for $K\ge2$. No phase input and no bounded-size SCNC is needed: route 11 Lemma 1.4 is superseded here.
4. **Every gadget and chain tested is harmless (§2.3, §3, §5, Proved):** point gadget, pair gadget, staircase, Haar chain, rank-1 $\Z_4$ nested ladder, plane chains and their Clifford images. Their parts are large (shells, sheets, level sets) except isolated points, which cost one layer point each. Kerdock clusters and the rank-2 radical ladder shatter into small parts but are closed by Gershgorin / KMS instead (§2.3, §5).
5. **Nested ladders exactly (§3, Proved).** The $U$-leak of a nested ladder is governed by a *transfer ratio* $\kappa$: Haar ($\lvert\kappa\rvert=2$) gives $2^{-(L-T)}$ (35), the rank-1 $\Z_4$ ladder ($\lvert\kappa\rvert=\sqrt2$) is **exactly critical**, with $\lambda_0=1/(L-T+1)$ as one tame class, and phase-coherent chains give $\lambda_0\ge\tfrac12$. The presented Gram of the $\Z_4$ ladder is Toeplitz with a symbol that **vanishes** at $\vartheta=\pi/4$.
6. **(C2$'$) star pairs (coordinator's request, §4).** Two tame classes enter only through $\lambda_0=1-c_F$, the Friedrichs cosine (Lemma 1.1, Proved). In the natural sheet model of two stars with hull excess $p\gg\log M$ and frames of full rank on the hull, the cross Gram block is $\tfrac12J$ (Cor 4.3 rows $p/2$), yet $\lambda_0=1$ exactly, or $\ge1-2^{-1/2}$ when the hubs carry different phases (Prop 4.2, Proved). Theorem 2.1 closes (C2$'$) whenever the stars' parts are large.
7. **Limitation (Prop 2.5, Sketch).** Crowded covering families (routes 25/29) shatter the layer into singleton parts, so Theorem 2.1 is vacuous there; those are closed by tame-class Fourier costs instead. The **combined residual** is: families that shatter most of $\Lambda$ into small parts *and* admit no tame grouping with $\lambda_0\ge2^{-X}$.
8. **Hardness (§6).** No BG transfer (agree with 30, 35). But PCC$'$ with constants uniform in $k\le c\log n/\log\log n$ would give $\chi(T^{\otimes m})\ge m^{\Omega(\log m/\log\log m)}$ (Sketch). So a $k$-uniform PCC$'$ is far stronger than the round needs.

**Best exponent.** Unconditionally unchanged. New proved class: $K=1$ families with any low part (Cor 2.3), and any family whose heavy high part has all proportionality parts of size $\ge s_0$ off an absorbable set of $O(MD(T+\log M))$ layer points: $\Omega_k(n^k/(T+\log n)^k)$.

## 1. Two small lemmas

**Lemma 1.1 (two tame classes: $\lambda_0$ is one minus the Friedrichs cosine). Proved.** Let $U=\emptyset$ and two classes with spans $E_1,E_2$, $I=E_1\cap E_2$. Then
$$\lambda_0=\inf_{e\ne0}\frac{\lVert e\rVert^2}{\nu(e)}=1-c_F,\qquad c_F=\sup\{\lvert\langle x_1,x_2\rangle\rvert:\ x_i\in E_i\ominus I,\ \lVert x_i\rVert=1\}.$$
*Proof.* Among decompositions $e=e_1+e_2$ the norm $\lVert e_1\rVert^2+\lVert e_2\rVert^2$ is minimised by shifting along $(v,-v)$, $v\in I$. At the minimum $P_Ie_1=P_Ie_2=:y$, so $e_i=x_i+y$ with $x_i\in E_i\ominus I$ and $\nu(e)=\lVert x_1\rVert^2+\lVert x_2\rVert^2+2\lVert y\rVert^2$. Since $x_1+x_2\perp y$, $\lVert e\rVert^2=\lVert x_1+x_2\rVert^2+4\lVert y\rVert^2$. Also $\lVert x_1+x_2\rVert^2\ge\lVert x_1\rVert^2+\lVert x_2\rVert^2-2c_F\lVert x_1\rVert\lVert x_2\rVert\ge(1-c_F)(\lVert x_1\rVert^2+\lVert x_2\rVert^2)$. So the ratio is $\ge\min(1-c_F,2)=1-c_F$, with equality at a near-extremal pair $x_1,-x_2$ and $y=0$. $\square$

*Use.* Exact intersections of class spans cost nothing; only near-intersections modulo $I$ do. With $U\ne\emptyset$, replace norms by $U^c$-restricted norms in the numerator (30's definition).

**Lemma 1.2 (iterated hole closure). Proved.** Let $U_0$ be a union of at most $M$ flats of dimension $\le T$, let $\mathcal A$ be any finite list of flats, and $0<\varepsilon\le1/(4M)$. Repeat: if some $A\in\mathcal A$ not yet absorbed has $\lvert A\setminus U\rvert<\varepsilon\lvert A\rvert$, set $U:=U\cup A$. If at most $M$ flats are absorbed, every absorbed flat has dimension $\le T+\log_2M+2$, so the final $U$ has $\lvert\Lambda\cap U\rvert\le2M\,D(T+\log_2M+2)$.
*Proof.* Let $Z_1,Z_2,\dots$ be the absorbed flats and $Y_t=Z_t\setminus U_{t-1}$, so $\lvert Y_t\rvert<\varepsilon\lvert Z_t\rvert$ and $U_t=U_0\cup Y_1\cup\dots\cup Y_t$. Let $D_t=\max_{s\le t}\lvert Z_s\rvert$. Then $\lvert Z_t\rvert<\lvert U_{t-1}\rvert+\varepsilon\lvert Z_t\rvert\le M2^T+\varepsilon MD_{t-1}+\varepsilon\lvert Z_t\rvert$. Induction on $D_{t-1}\le4M2^T$: with $\varepsilon M\le\tfrac14$ this gives $\tfrac34\lvert Z_t\rvert<2M2^T$, so $\lvert Z_t\rvert<4M2^T$. $\square$

This makes 35's "gadget budget" Sketch rigorous for single flats, including nested and chained absorptions (a chain of absorptions never climbs more than $\log_2M+2$ dimensions above $T$). It does not handle *combinations* of flats concentrating on $U$ (Haar). §2 handles those differently.

## 2. Proportionality re-basing: $\lambda^\perp=1$ for every family

**Definition.** Fix the partition of Thm 2.1 with $H_{\rm t}=\emptyset$: $L$ (private fraction $\ge\eta$), $H_{\rm lo}$, and $H_{\rm hi}$ = the remaining heavy pieces. Fix any $U\supseteq\bigcup_{H_{\rm lo}}A_j$. For $x\in U^c$ let $J(x)=\{j\in H_{\rm hi}:x\in A_j\}$. If $J(x)\ne\emptyset$ let $j_0(x)=\min J(x)$ and define the **signature**
$$\sigma(x)=\Big(J(x),\ \big(\tau_j(x)/\tau_{j_0(x)}(x)\big)_{j\in J(x)}\Big).$$
The **proportionality parts** $\alpha\in\mathcal P(U)$ are the nonempty level sets of $\sigma$. Put $b_\alpha=\mathbf 1_\alpha\tau_{j_0(\alpha)}/\lVert\mathbf 1_\alpha\tau_{j_0(\alpha)}\rVert$ ($j_0$ is constant on a part).

**Theorem 2.1 (proportionality re-basing). Proved.** For every family and every $U\supseteq\bigcup_{H_{\rm lo}}A_j$:
1. $\mathrm{span}(H_{\rm lo}\cup H_{\rm hi})\subseteq L^2(U)\oplus\mathrm{span}\{b_\alpha\}_{\alpha\in\mathcal P(U)}$, and the $b_\alpha$ are orthonormal and orthogonal to $L^2(U)$. So $B'=\{b_\alpha\}$ is an admissible re-basing in the sense of 30 Thm 2.1 (which allows **any** unit vectors in $B'$), with $\lambda^\perp=1$.
2. With $\Psi:=\sum_\alpha\lvert\alpha\cap\Lambda\rvert^2/(\lvert\alpha\rvert N)$,
$$\sqrt{\mathrm{cap}}\ \le\ \sqrt{\frac{\lvert\Lambda\cap U\rvert}N}+\sqrt{\frac{M_LF}\eta}+\Big(1+\sqrt{\frac{M_L}\eta}\Big)\sqrt\Psi .$$
3. If each $\omega_j$ is a stabilizer phase, the ratios in $\sigma$ take at most $4$ values per $j$, so $\lvert\mathcal P(U)\rvert\le\sum_{i\ge1}N_i4^{i-1}$, where $N_i$ is the number of $i$-sets $J$ that occur as some $J(x)$.

*Proof.*
- On a part $\alpha$ with signature $(J,r)$, every $\tau_j$ with $j\in J$ equals $r_j\tau_{j_0}$ pointwise, and every $\tau_j$ with $j\notin J$ vanishes. So $\mathbf 1_\alpha\tau_j=r_j\lVert\mathbf 1_\alpha\tau_{j_0}\rVert\,b_\alpha$ (with $r_j=0$ for $j\notin J$), and $\mathbf 1_{U^c}\tau_j=\sum_\alpha\mathbf 1_\alpha\tau_j$. Low pieces live in $L^2(U)$. The $b_\alpha$ have disjoint supports inside $U^c$. This proves 1; $\lambda^\perp$ is the least eigenvalue of the identity Gram.
- For 2, follow 30 Thm 2.1 (Correct per 35) with $Z_0=L^2(U)$ and this $B'$. In step 4, $y\in L^2(U)\oplus\mathrm{span}\{b_\alpha\}$ and $u''\perp L^2(U)$, so $\lvert\langle y,u''\rangle\rvert^2\le\lVert y\rVert^2\sum_\alpha\lvert\langle b_\alpha,u''\rangle\rvert^2$ (orthonormal expansion, no Lemma 1.2 loss). Finally $\lvert\tau_{j_0}\rvert$ is constant on $A_{j_0}\supseteq\alpha$, so $\lvert b_\alpha\rvert=\lvert\alpha\rvert^{-1/2}\mathbf 1_\alpha$ and $\lvert\langle b_\alpha,u''\rangle\rvert\le\lvert\alpha\cap\Lambda\rvert/\sqrt{\lvert\alpha\rvert N}$.
- For 3, $\omega_j/\omega_{j_0}=c\,i^{e(x)}$ with $e$ integer-valued mod $4$. $\square$

**Reading.** This is route 29's excision lemma (Lemma 2.2, Correct per 34) pushed to the finest partition on which the span is locally one-dimensional. It has two consequences for the PCC programme.
- **The conditioning numbers of PCC$'$ can always be made $1$.** Any failure of Thm 2.1 is a failure of the *charges*: a part with $\lvert\alpha\cap\Lambda\rvert^2/\lvert\alpha\rvert$ large, i.e. a small, layer-dense part. These are exactly the $\ell^1$-localised directions of 35 Lemma 7.2 (a small part has $\lVert b_\alpha\rVert_1^2=\lvert\alpha\rvert$).
- **The price is dimension.** $\mathrm{span}\{b_\alpha\}$ can be far larger than $\mathrm{span}(H_{\rm hi})$ (up to $\lvert\mathcal P\rvert$ against $M$), and Thm 2.1 charges every part. It is lossless when parts are few or large, and vacuous when the layer is shattered (Prop 2.5).

**Corollary 2.2 (anatomy: the layer must be shattered). Proved.** Let $s_0=6M\,D(n)\,N/\rho_k$, and let $Y_{<s_0}$ be the union of the parts in $\mathcal P(U)$ with $\lvert\alpha\rvert<s_0$. If $\mathrm{cap}\ge1-\delta^2$ for an $M$-term family with $\eta=\tfrac12$, then
$$\lvert\Lambda\cap(U\cup Y_{<s_0})\rvert\ \ge\ \Big(\tfrac{1-\delta^2}3-2MF-F\Big)N .$$
*Proof.* Replace $U$ by $U'=U\cup Y_{<s_0}$. The parts of $\mathcal P(U')$ are the parts of $\mathcal P(U)$ of size $\ge s_0$ (the signature of a point does not depend on $U$). For them $\lvert\alpha\cap\Lambda\rvert\le D(n)$ (04 Lemma 2.1 on $A_{j_0}$, or trivially $\le N$), so
$$\Psi\le\max_\alpha\frac{\lvert\alpha\cap\Lambda\rvert}{\lvert\alpha\rvert}\cdot\sum_\alpha\frac{\lvert\alpha\cap\Lambda\rvert}N\le\frac{D(n)}{s_0}=\frac{\rho_k}{6MN}=\frac F{6M}.$$
With $(1+\sqrt{2M})^2\le6M$ the third term of Thm 2.1(2) is $\le\sqrt F$. Square with $(a+b+c)^2\le3(a^2+b^2+c^2)$. $\square$

*Reading.* $s_0=n^{O(k)}$ is polynomial. So an approximant can capture only on layer points $x$ whose signature (which heavy high pieces contain $x$, and their relative phases at $x$) is shared by at most $n^{O(k)}$ points of the whole cube. Each such part sits inside a flat of dimension $>T\gg\log n$, so it is a tiny, exceptional subset of that flat. This is a structural, target-light version of 35's "the obstruction is exactly the harmless part".

### 2.1 Locally finite families (task item 1)

**Corollary 2.3 ($K=1$: PCC$'$ holds). Proved.** Let $U_0=\bigcup_{H_{\rm lo}}A_j$ and suppose every point of $U_0^c$ lies in at most one heavy high support. Then for $T\ge C_k\log^2n$ every $\delta$-approximant satisfies
$$M\ \ge\ \Omega_k\Big(\frac{(1-\delta^2)\,n^k}{(T+k\log_2n)^k}\Big).$$
*Proof.* The parts of $\mathcal P(U_0)$ are the sets $A_j\setminus U_0$, one per heavy high piece, with trivial ratios. Let $Y$ be the union of those $A_j$ with $\lvert A_j\setminus U_0\rvert<s_0$. Such an $A_j$ has $\lvert A_j\rvert<M2^T+s_0$, hence dimension $\le T':=\max(T+\log_2M,\log_2s_0)+2=T+O(k\log n)$. Put $U=U_0\cup Y$. The other parts are untouched (supports are disjoint on $U_0^c$), and have size $\ge s_0$. As in Cor 2.2, $\mathrm{cap}\le3\big(M(D(T)+D(T'))/N+2MF+F\big)$. Take the contrapositive at $\mathrm{cap}\ge1-\delta^2$. $\square$

*Scope.* Low pieces are arbitrary, private pieces are arbitrary, and heavy high pieces may overlap arbitrarily **inside** $U_0$ and have any phases. This extends 03 Thm 3.1 (bounded pairwise intersections) to "intersections hidden in the low part", and it contains the point gadget and every "hole" configuration.

**Proposition 2.4 ($K$-locally finite families: reduction to a small-part budget). Proved.** Suppose every point of $U^c$ lies in at most $K$ heavy high supports. Then:
1. $\lvert\mathcal P(U)\rvert\le\sum_{i=1}^K\binom Mi4^{i-1}\le(4M)^K$, and $\lambda^\perp=1$ for $B'=\{b_\alpha\}$.
2. Call a part **dense** if $\lvert\alpha\cap\Lambda\rvert^2/\lvert\alpha\rvert>\rho_k/(6M\lvert\mathcal P(U)\rvert)$, and let $Y_{\rm d}$ be the union of dense parts. Then
$$\mathrm{cap}\ \le\ 3\Big(\frac{\lvert\Lambda\cap(U\cup Y_{\rm d})\rvert}N+2MF+F\Big).$$
3. Hence PCC$'$ (in the form "$U$ optimised, $\lambda^\perp\ge2^{-X}$, layer cost $\le CMD(T+\log_2M)$") holds for $K$-locally finite families **if** (and, heuristically, only if) one can choose $U$ so that the dense parts carry $\le CMD(T+\log_2M)$ layer points, up to replacing "dense" by "charge above the budget". The conditioning half is automatic.

*Proof.* 1 is Thm 2.1(3): the occurring cover sets have size $\le K$. For 2, the non-dense parts contribute $\Psi\le\lvert\mathcal P\rvert\cdot\rho_k/(6M\lvert\mathcal P\rvert N)=F/(6M)$; finish as in Cor 2.2 with $U'=U\cup Y_{\rm d}$ (whole parts are absorbed, so the remaining parts are unchanged and their number does not grow). 3: "if" is 2 with $\lambda^\perp=1$. "Only if": by 35 Lemma 7.2, any admissible re-basing has $\lambda^\perp\le q2^{-(T+1)}\lVert f\rVert_1^2$ for every unit $f$ in the peeled space; a dense part $\alpha$ not absorbed into $U$ contributes such $f=b_\alpha$ whenever $b_\alpha$ lies in the peeled space, with $\lVert b_\alpha\rVert_1^2=\lvert\alpha\rvert$ small. (This direction is only a heuristic converse: $b_\alpha$ need not lie in the true span. I label the "only if" a **Remark**.) $\square$

*What is and is not proved for $K\ge2$.* Route 11 Lemma 1.4 (bounded-size SCNC) is **not needed**: the proportionality parts make the local blocks one-dimensional, so there is no local conditioning to control. The open part is purely combinatorial–geometric: can $M\le n^{2+\epsilon}$ heavy high pieces with local multiplicity $K$ produce dense parts covering $\gg MD(T)$ layer points? For $K=2$ a dense part is either
- a private atom $A_j\setminus(U\cup\bigcup_{l\ne j}A_l)$ that is tiny and layer-rich, or
- a ratio level set $(A_j\cap A_l\setminus U)\cap\{\bar\omega_j\omega_l=c\}$ that is tiny.

*Level sets are never tiny by themselves (Proved).* A nonconstant Clifford phase $\psi$ on a flat $W$ takes each value on at most $\tfrac34$ of $W$. Indeed, pick $h$ with $\psi(x+h)\bar\psi(x)\not\equiv1$; this function is a constant times a character, so $\{x:\psi(x+h)=\psi(x)\}$ has density $\le\tfrac12$; a level set $S$ has $\lvert S\cap(S+h)\rvert\le\tfrac12\lvert W\rvert$, and $\lvert S\rvert\le\lvert S\cap(S+h)\rvert+\lvert W\setminus S\rvert$ gives $\lvert S\rvert\le\tfrac34\lvert W\rvert$. So a tiny pair part forces the pair region $A_j\cap A_l$ to be mostly covered by $U$ or by the complementary levels: either $A_j\cap A_l\setminus U$ is itself tiny (then $\dim(A_j\cap A_l)\le T+\log_2M+O(1)$ by volume, a gadget), or the part is a minority level of a pair whose relative phase is *nearly constant off $U$*. The second case is 35's pair gadget in general form. I do not have a bound on the number of such pairs better than $M^2$ (which would give $M\ge n^{k/2}/\mathrm{polylog}$, superquadratic only for $k\ge5$, and only if the private-atom case is also controlled). **Sketch.**

### 2.2 Limitation: shattering families (Prop 2.5, Sketch)

Route 25's covering family $\mathcal F(n,\epsilon)$ (windows of width $m=\lceil\sqrt n\rceil$ in $P\approx n^2/m^2$ random orderings, thickened clusters) has capture $\le10n^2m^32^{-m}$ (28 Cor 3.3, refereed). But a layer point $x$ has cover set $J(x)$ = the clusters whose windows contain the positions of $\mathrm{supp}(x)$ in every ordering, and for random orderings distinct triples have distinct cover sets. So the parts on $\Lambda$ are essentially singletons, Cor 2.2's conclusion is satisfied, and Thm 2.1 proves nothing for this family. Its smallness comes from Fourier costs of tame classes (10 Thm 1.4), which are blind to part sizes.

So Theorem 2.1 and the tame-class machinery are **complementary**:
- Theorem 2.1 is sharp when the heavy high part is *coarse* (few, large proportionality parts): nested ladders, chains, sheets, gadgets.
- Tame classes are sharp when the part is *coherent* (one frame, any shattering).

**Combined residual (the honest form of PCC$'$).** A counterexample must (i) shatter most of $\Lambda$ into proportionality parts of size $<s_0$ (Cor 2.2), and (ii) admit no grouping into tame classes with $\lambda_0\ge2^{-X}$ on the shattered region. A hybrid theorem (tame classes plus proportionality re-basing of the rest) would need $\lambda^\perp$ of $\{b_\alpha\}$ *modulo the tame span*, which is no longer $1$. I have not proved anything about that hybrid.

### 2.3 The gadgets and chains under Theorem 2.1 (all Proved)

In each case I list the parts on $U^c$; "absorbed" means added to $U$ at the stated layer cost. Take $T\ge C_k\log^2n$, so $2^T\gg s_0$.
- **Point gadget (35 §7.1).** $H_{\rm hi}=\{g\}$, $U=A\setminus\{p\}$. One part, $\{p\}$. Absorbed at cost $\le1$. Then $H_{\rm hi}$ is empty on $U^c$.
- **Pair gadget (35 §7.1).** $U^c\cap A=\{p\}\cup(A\cap\{\ell=1\})$. Both $g_\pm$ cover it, with ratio $(-1)^\ell$. Parts: $\{p\}$ (ratio $1$), absorbed at cost $\le1$; and $A\cap\{\ell=1\}$ (ratio $-1$), a $T$-flat of size $2^T\ge s_0$. So $\lambda^\perp=1$ with one re-based vector.
- **Staircase** ($1_{A_m}$ plus the staircase cells $C_i$ of $A_m\setminus\{0\}$, low for $i\le T+1$). Parts: $C_i$ for $i\ge T+2$ (ratio of $1_{A_m}$ to $1_{C_i}$ constant), and $\{0\}$. The latter is absorbed at cost $0$ ($0\notin\Lambda$).
- **Haar chain (35 §5.2)**, $U=A_T$. A point with top coordinate $i\in(T,L]$ lies in exactly the $\tau_j$ with $j\ge i$, with $\tau_j(x)=2^{-j/2}$ for $j>i$ and $-2^{-i/2}$ for $j=i$. So the parts are the **shells** $S_i=A_i\setminus A_{i-1}$ (flats of dimension $i-1\ge T$). $\lambda^\perp=1$, and $\Psi\le\sum_{i>T}D(i-1)^22^{-(i-1)}/N$. This is 35's repair (re-base by the uniform chain), orthogonalised.
- **Rank-1 $\Z_4$ nested ladder** (§3): the same shells, ratio $i\,2^{(i-j)/2}$ on $S_i$. $\lambda^\perp=1$.
- **Every nested ladder** $A_1\subset\dots\subset A_L$ whose phases satisfy "$\omega_j$ restricted to $S_i$ is a constant multiple of one fixed phase $\phi_i$, for all $j\ge i$": parts are shells. This contains all chains of 30 §3.4, 32's KMS($2^{-1/2}$) chain, Haar and the $\Z_4$ ladder. Nested ladders whose steps change the phase *on lower shells* (e.g. $\omega_j$ adds a quadratic term supported on old coordinates) split each shell into $\le4^{L}$ level sets; they are large as long as the number of distinct relative phases per shell is $\le(\dim S_i-\log_2s_0)/2$.
- **Plane chains (route 40) and their Clifford images.** Plane chains are coordinate subspaces (23 Thm 1.3). Parts are planes, of dimension $2\le T$; they are low, so the chain lies in $H_{\rm lo}$ unless thickened; thickened by $D>T$ directions, the parts are the thickened planes. Under a global Clifford $C$ the signature partition is **not** covariant (supports change), but $C$ maps the orthonormal part basis (here: plane states, which are stabilizer states) to an orthonormal family of stabilizer states, which is again an admissible $B'$ with $\lambda^\perp=1$. So Clifford images of coarse families are fine too (charges must be recomputed).
- **Kerdock-type clusters** ($\mu$ phases on one $d$-flat, pairwise full relative rank). Parts are the level sets of the ratio vector, at most $4^{\mu-1}$ of them. Theorem 2.1 applies when they all have size $\ge s_0$; I have not proved a density lower bound for joint level sets of $\mu-1\ge2$ phases (for one phase, Prop 2.4's $\tfrac34$ argument gives only an upper bound). Independently, Gershgorin applies since entries are $2^{-d/2}$ and $\mu\le M\ll2^{d/2}$ once $d\ge T$. So Kerdock clusters are closed, but not by Theorem 2.1 alone.

## 3. Nested ladders: the transfer-ratio dichotomy (task item 2)

This answers 30's next step 2 and 35's next step 3 (rank-1 $\Z_4$ ladders: presented Gram **and** best re-basing) in closed form.

**Setting.** $A_j=\mathrm{span}(e_1,\dots,e_j)$, shells $S_i=A_i\setminus A_{i-1}=e_i+A_{i-1}$, low part $U=A_T$, pieces $\tau_j$ ($T<j\le L$) with $\lvert\tau_j\rvert=2^{-j/2}\mathbf 1_{A_j}$. Suppose there are unit vectors $u_T$ (supported on $A_T$) and $u_i$ (on $S_i$, $i>T$), and constants $\epsilon,\eta\in\{\pm1,\pm i\}$, with
$$\tau_j=2^{(T-j)/2}u_T+\epsilon\sum_{T<i<j}2^{(i-1-j)/2}u_i+\eta\,2^{-1/2}u_j .$$
Three stabilizer instances (Proved by evaluating the phases on the shells):
- **coherent chain**, $\omega_j=1$: $\epsilon=\eta=1$;
- **Haar chain** (35), $\omega_j=(-1)^{x_j}$: $\epsilon=1$, $\eta=-1$;
- **rank-1 $\Z_4$ ladder**, $\omega_j=i^{x_1+\dots+x_{j-1}}$: $\epsilon=i$, $\eta=1$ (with $u_T\propto i^{x_1+\dots+x_T}\mathbf 1_{A_T}$ and $u_i\propto i^{x_1+\dots+x_{i-1}}\mathbf 1_{S_i}$; on $S_i$ with $i<j$ one has $x_i=1$, which produces the factor $i$).

Put $\kappa=1-\epsilon/\eta\in\{0,\,2,\,1\pm i\}$.

**Proposition 3.1 (exact $U$-leak of one tame class). Proved.** Put all $\tau_j$ ($T<j\le L$) in one class ($Q=1$, $Q=1$, $Q=i^{x_1+\dots+x_n}$ respectively; blocks $\vec A_j$ or $\vec A_{j-1}$). Then
$$\lambda_0=\frac1{1+R},\qquad R=\sum_{r=0}^{L-T-1}\Big(\frac{\lvert\kappa\rvert^2}2\Big)^r .$$
- coherent ($\kappa=0$): $\lambda_0=\tfrac12$;
- rank-1 $\Z_4$ ($\lvert\kappa\rvert^2=2$, **critical**): $\lambda_0=1/(L-T+1)$;
- Haar ($\lvert\kappa\rvert^2=4$): $\lambda_0=2^{-(L-T)}$, which is 35's value.

*Proof.*
- $\mathbf 1_UE=\mathbb Cu_T$ and the restriction to $U^c$ is injective on $E=\mathrm{span}\{\tau_j\}$ ($u_L$ occurs only in $\tau_L$, then induct downwards). So $\nu(e)=\lVert e\rVert^2$ and $\lambda_0=1-\lVert P_Eu_T\rVert^2=\mathrm{dist}(u_T,E)^2$.
- Write $v=\sum_ja_j\tau_j$, $b_j=2^{-j/2}a_j$, and tail sums $S_i=\sum_{j\ge i}b_j$ ($S_{L+1}=0$). The $u_T$-coefficient of $v$ is $t=2^{T/2}S_{T+1}$. The $u_i$-coefficient is $2^{(i-1)/2}(\eta b_i+\epsilon S_{i+1})=2^{(i-1)/2}\eta(S_i-\kappa S_{i+1})$.
- So $\mathrm{dist}^2=\min_S\ \lvert1-2^{T/2}S_{T+1}\rvert^2+\sum_{i=T+1}^L2^{i-1}\lvert S_i-\kappa S_{i+1}\rvert^2$, over free $S_{T+1},\dots,S_L$.
- If $\kappa=0$ the sum is $\ge2^T\lvert S_{T+1}\rvert^2$, so the minimum is $\min_t\lvert1-t\rvert^2+\lvert t\rvert^2=\tfrac12$.
- If $\kappa\ne0$, substitute $S_i=\kappa^{T+1-i}2^{-T/2}\rho_i$. Then $t=\rho_{T+1}$, $\rho_{L+1}=0$, and the sum is $\sum_iw_i\lvert\rho_i-\rho_{i+1}\rvert^2$ with $w_i=(2/\lvert\kappa\rvert^2)^{i-T-1}$. This is a series of resistors: its minimum given $\rho_{T+1}=t$ is $\lvert t\rvert^2/R$ with $R=\sum_i1/w_i$. Finally $\min_t\lvert1-t\rvert^2+\lvert t\rvert^2/R=1/(R+1)$. $\square$

**Proposition 3.2 (the presented Grams). Proved.** For $T<i<j$, $\langle\tau_i,\tau_j\rangle=2^{(i-j)/2}\,(1+\bar\eta\epsilon)/2$. So the presented Gram is Toeplitz with symbol
$$f(\vartheta)=1+\mathrm{Re}\Big[(1+\bar\eta\epsilon)\frac w{1-w}\Big],\qquad w=2^{-1/2}e^{i\vartheta}.$$
- coherent: $\min f=3-2\sqrt2=0.1716$ (32's KMS($2^{-1/2}$) value);
- Haar: $f\equiv1$ (orthonormal);
- rank-1 $\Z_4$: $\min f=0$, attained at $\vartheta=\pi/4$ (a double zero), so $\lambda_{\min}\to0$ polynomially in $L$ (Toeplitz sections with a double zero decay like $L^{-2}$; standard, not re-derived here).

*Proof.* Expand with the $u$'s: $2^{-(i+j)/2}\big(2^T+\sum_{l=T+1}^{i-1}2^{l-1}+\bar\eta\epsilon2^{i-1}\big)=2^{(i-j)/2}(1+\bar\eta\epsilon)/2$. As $\vartheta$ varies, $w/(1-w)$ runs over the circle with centre $1$ and radius $\sqrt2$. Multiplying by $c=1+\bar\eta\epsilon$ and taking real parts gives $\min f=1+\mathrm{Re}\,c-\sqrt2\lvert c\rvert$: $3-2\sqrt2$ for $c=2$, $1$ for $c=0$, and $0$ for $c=1+i$. At $\vartheta=\pi/4$, $w=(1+i)/2$ and $w/(1-w)=i$, so $(1+i)i=-1+i$ has real part $-1$. $\square$

**Reading.**
- The three stabilizer ladders realise all three regimes of $\lvert\kappa\rvert^2/2\in\{0,1,2\}$: the $U$-leak is constant, exactly polynomial, or exponential. No stabilizer ladder of this shape is "more than exponential" or strictly between.
- The presented Gram and the $U$-leak move in opposite directions: Haar is orthonormal but exponentially $U$-leaky; the coherent chain is $0.17$-conditioned and not leaky; the $\Z_4$ ladder is critical for both. So neither quantity alone predicts PCC behaviour.
- All three are closed by Theorem 2.1 with $\lambda^\perp=1$ (parts are shells, §2.3). The $\Z_4$ ladder needs no re-basing even in 30's tame-class form ($\lambda_0=1/(L-T+1)$ is polynomial).
- **A PCC$'$ violation cannot come from a nested ladder of this shape.** It needs ladders whose phases on old shells keep changing (so that shells split into many small ratio levels). Heuristically (joint level sets of $r$ relative phases have typical size $4^{-r}\lvert S_i\rvert$; not proved) that takes $\gtrsim(\dim S_i-\log_2s_0)/2$ distinct relative phases per shell, i.e. a ladder of length $\gtrsim T/2$ whose steps all act on the same old shells.

## 4. (C2$'$): star pairs with large hull excess (coordinator's request)

Referee 34 found that route 29's star–star entry $\sqrt{pp'}\,2^{(z-m)+g-\mathrm{rk}_Z/2}$ is useless when the hull excess $z-m$ is large, e.g. $z=2m-2g$ with frames differing by full rank on $Z$. In route 30's framework the stars are tame classes (29 Prop 3.2), so only $\lambda_0$ matters, and by Lemma 1.1 (with $U=\emptyset$) $\lambda_0=1-c_F$: **no Gershgorin row enters.**

**Remark 4.1 (gauge freedom; trivial but relevant).** A class's tameness depends on its frame only on the union of its supports: $R_Q(\tau)$ is computed on $A$. So any unimodular $Q''$ with $Q''=cQ$ on $U_{K}$ (one constant $c$) gives the same blocks and costs. In particular terms of the frame difference that vanish on every member support (for example products $t_it_{i'}$ of two extension coordinates when every member uses one extension direction) can be deleted, and $\mathrm{rk}_Z$ in 29 Cor 4.3 may be replaced by the minimum over such gauges. This does not by itself close (C2$'$) (see the model below, where the minimal rank is still $2m$).

**Proposition 4.2 (the sheet model of (C2$'$)). Proved.**
- *Coordinates.* $x=(y,t)\in\F_2^m\times\F_2^p$. Hub $A_0=\{t=0\}$, members $A_i=\{t\in\{0,e_i\}\}$ ($\dim m+1$), $i=1,\dots,p$.
- *Star $K$* (frame $Q=1$): $\tau_0=2^{-m/2}\mathbf 1_{A_0}$, $\tau_i=2^{-(m+1)/2}\mathbf 1_{A_i}$.
- *Star $K'$*: $\tau'_0=2^{-m/2}(-1)^{q_0(y)}\mathbf 1_{A_0}$ and $\tau'_i=2^{-(m+1)/2}(-1)^{q_0(y)+t_i\ell_i(y)}\mathbf 1_{A_i}$, with $\ell_i\ne0$ linear and $q_0$ quadratic of rank $\rho_0<g_M-2$. Frame $Q'=(-1)^{q_0(y)+\sum_it_i\ell_i(y)+\sum_{i<i'}s_{ii'}t_it_{i'}}$, any symmetric $s$.

Then:
1. Every member of $K'$ is compatible with its $K$-partner (relative rank $\le\rho_0+2<g_M$), all overlaps have codimension $\le1$, $U_K\cap U_{K'}=\bigcup_iA_i$ has hull $Z=\F_2^{m+p}$, so $z-m=p$. With $q_0=0$, $p=m$ and $\ell_i=y_i$, the frame difference has full rank $2m=z$ on $Z$ for **every** gauge $s$ ($\det\begin{pmatrix}0&I\\I&S\end{pmatrix}\ne0$ over $\F_2$). This is 34's extreme case ($r_Z=0$, $z=2(m+1)-2$).
2. With $q_0=0$ the cross Gram block is $\langle\tau_i,\tau'_{i'}\rangle=\tfrac12$ for all $i,i'\ge1$ (the hub overlap), i.e. $\tfrac12J$, of norm $p/2$. Cor 4.3 and every Gershgorin form fail by a factor $p$.
3. **Yet $\lambda_0=1$ when $q_0$ is constant, and $\lambda_0\ge1-2^{-1/2}$ in general.**

*Proof of 3.* Put $h_0=2^{-m/2}\mathbf 1_{A_0}$, $h_i=2^{-m/2}\mathbf 1_{\{t=e_i\}}$, $h'_0=(-1)^{q_0}h_0$, $h'_i=(-1)^{q_0+\ell_i}h_i$. Then $\tau_i=2^{-1/2}(h_0+h_i)$ and $\tau'_i=2^{-1/2}(h'_0+h'_i)$, so $E_K=\mathrm{span}\{h_s\}_{s=0}^p$ and $E_{K'}=\mathrm{span}\{h'_s\}_{s=0}^p$, where $h_s,h'_s$ live on the sheet $\{t=s\}$ ($e_0:=0$). Sheets are disjoint, so both spans are orthogonal sums of lines, one per sheet, and the pair $(E_K,E_{K'})$ splits into orthogonal $2$-dimensional problems with cosines $\gamma_s=\lvert\langle h_s,h'_s\rangle\rvert$, the normalised Gauss sums of $(-1)^{q_0}$ and $(-1)^{q_0+\ell_i}$ on $\F_2^m$. A Gauss sum of a $\pm1$ Clifford phase is $1$ (constant phase: the lines coincide, part of $I$), $0$, or $\le2^{-1/2}$. By Lemma 1.1, $c_F=\max\{\gamma_s:\gamma_s<1\}\le2^{-1/2}$. If $q_0$ is constant, $\gamma_0=1$ and $\gamma_i=0$ (as $\ell_i\ne0$), so $c_F=0$. $\square$

*Theorem 2.1 on the same model.* The parts are the level sets of $q_0$ on the hub sheet and of $q_0+\ell_i$ on sheet $e_i$: at most $2p+2$ parts, each of size $\ge2^m/4$ (Prop 2.4's $\tfrac34$ bound applied to each nonconstant phase on its sheet). So $\lambda^\perp=1$ and $\Psi\le(2p+2)\cdot4D(m)^22^{-m}/N$: the pair is harmless in both frameworks.

**What the model shows.** Large hull excess and full-rank frame difference on the hull are compatible with perfect conditioning. The large Cor 4.3 entry comes from the **shared hub**, which is an exact intersection of the two class spans (free in $\nu$) or a single Gauss-suppressed pair, not from any near-dependence. The extension sheets are *private per member pair*, and on each sheet the two stars meet in a single $2\times2$ problem.

**Proposition 4.3 (general (C2$'$) criterion). Proved.** For any two stars (indeed any two families) $K,K'$, each a tame class:
- (a) if every $v\in E_K$ has $\lVert\mathbf 1_Pv\rVert^2\ge\eta\lVert v\rVert^2$ for a set $P$ disjoint from $U_{K'}$, then $c_F\le\sqrt{1-\eta}$ and $\lambda_0\ge1-\sqrt{1-\eta}\ge\eta/2$;
- (b) if the heavy pieces of $K\cup K'$ have all proportionality parts of size $\ge s_0$ (after absorbing $O(M)$ gadget parts), Theorem 2.1 closes them with $\lambda^\perp=1$, whatever $z-m$ and the frames.

*Proof.* (a) For unit $v\in E_K$, $w\in E_{K'}$: $\lvert\langle v,w\rangle\rvert=\lvert\langle\mathbf 1_{P^c}v,w\rangle\rvert\le\sqrt{1-\eta}$. Apply Lemma 1.1 (the bound on the full cosine bounds $c_F$). (b) is Theorem 2.1 and Cor 2.2. $\square$

**Residual inside (C2$'$) (Sketch).** A star pair defeats both (a) and (b) only if (i) each star's span concentrates on the other's support (no class-private mass), and (ii) the members of the two stars cut the shared region into small proportionality parts: many members of **both** stars per extension sheet, with relative phases differing sheet by sheet. That is a *shattering* configuration (§2.2), i.e. the combined residual again, not a new phenomenon. When each extension sheet carries $\le K$ members in total, the parts per sheet number $\le4^K$, and (b) applies unless a sheet part is tiny. A tiny part arises either because $U$ covers most of a level set (then, by the $\tfrac34$ bound for $K=2$ and by volume, the sheet is within $\log_2M+O(1)$ dimensions of $T$: a gadget), or because a joint level set of $\ge2$ relative phases is tiny (needs the open density lemma, Hand-back next step 3).

## 5. Other candidate violations (task item 2)

- **Tensor towers of rigid spaces (Proved for product index sets; Conjecture in general).** A tower $V_0^{\otimes r}$ on $3r$ qubits has $4^r$ product pieces of dimension $\le3r$. With $M\le n^{2+\epsilon}$ pieces, the full tower has $r\le\log_4M$, so all pieces are low ($3r<T$) and sit in $U$ (35 §7.4: towers alone pay only $\lvert\Lambda\cap U\rvert$). A *partial* tower (a subfamily $S$ of $M$ products with $r\ge T/3$) has Gram $G_0^{\otimes r}\vert_S$. If $S=\prod_bS_b$ is a product index set, this is $\bigotimes_bG_0\vert_{S_b}$, and at most $\log_2M$ factors have $\lvert S_b\rvert\ge2$, so $\lambda_{\min}\ge\lambda_{\min}(G_0)^{\log_2M}=M^{-O(1)}$: polynomial, harmless. For general $S$ I conjecture the same bound $\lambda_{\min}(G_0^{\otimes r}\vert_S)\ge\lvert S\rvert^{-C(G_0)}$. Also, the part structure of a product family is the product of the factors' part structures, so Theorem 2.1 applies whenever the high factors' parts are large.
- **Kerdock clusters, plane chains, Clifford images:** §2.3.
- **Nested ladders with rank-1 $\Z_4$ steps:** §3.
- **The rank-2 radical ladder of 30 §3.3 (one flat, $q_j=\sum_{i>j}x_{2i-1}x_{2i}$): a shattering but well-conditioned family (Proved).** Its parts are the joint level sets of the pair products $x_{2i-1}x_{2i}$, of sizes $2^m(\tfrac14)^a(\tfrac34)^{J-a}$, which are below $s_0$ once $J\gtrsim(m-\log_2s_0)/2$. So Theorem 2.1 fails on long radical ladders, while the KMS($\tfrac12$) bound $\lambda\ge\tfrac13$ (30 §3.3, Correct per 35) closes them in the presented basis. This is the cleanest example of the complementarity in §2.2, and it shows that "shattering" alone is not an obstruction.
- **Haar-type chains with non-compatible phases (35's next step 2).** Take the ladder of §3 but let the phase on old shells change at every step (e.g. $\omega_j=(-1)^{q_j}$ with $q_j$ adding a new product $x_ax_b$ of old coordinates). Then each shell $S_i$ splits into the joint level sets of $L-i$ quadratic relative phases. This is the only ladder mechanism that can shatter shells. Whether it can be simultaneously exponentially $U$-leaky in every tame grouping and shattering is exactly the combined residual of §2.2. I found no instance.

**What a PCC$'$ violation must look like (summary, Proved modulo the cited results).** It must, simultaneously:
1. put a constant fraction of $\Lambda$ into proportionality parts of the heavy high pieces of size $<s_0=n^{O(k)}$ (Cor 2.2), i.e. shatter the layer through signatures;
2. not be a $K=1$ configuration (Cor 2.3), and not be coarse (Prop 2.4 with a small dense part);
3. contain no nested ladder of transfer type (§3), no single-sheet star pair (Prop 4.2), no Kerdock-type cluster with $\mu\ll2^{d/2}$;
4. admit no tame grouping with $\lambda_0\ge2^{-X}$ on the shattered region (else 30 Thm 2.1 with tame classes applies).

Item 4 is where Gershgorin-free tame bounds are missing; items 1–3 are proved constraints.

## 6. Hardness (task item 3)

- **The conditioning half of PCC$'$ carries no hardness.** Theorem 2.1 sets $\lambda^\perp=1$ for every family. All difficulty is in the charges $\lvert\alpha\cap\Lambda\rvert^2/\lvert\alpha\rvert$, which depend on the layer. So no target-free statement is being assumed, and route 26's UFS reduction (which needs a target-free conditioning statement) has nothing to act on. I agree with 30 and 35 that no transfer is known.
- **Fattening** (35 §7.4): correct as 35 states; under Theorem 2.1 a fattened family $V\otimes\ket+^{\otimes D}$ has parts (parts of $V$)$\times\F_2^D$, which are large for $D\ge\log_2s_0$. So fattening is harmless in this framework even when $D\in(T,s)$.
- **Strength warning (Sketch).** Suppose PCC$'$ held with constants $C,c$ uniform in $k\le c_0\log n/\log\log n$ (and $T=\log^3n\ge T_0(k)$). Cor 2.2 would give $\chi_\delta(D^n_k)\ge\binom nk/(C\,\binom{T'}{\le k})\ge(n/\log^4n)^{k}$ with $T'=T+\log_2M$, i.e. $n^{\Omega(\log n/\log\log n)}$. With the paper's transfer ($D^n_k$ has $T$-count $\tilde O(kn)$), $\chi(\ket T^{\otimes m})\ge m^{\Omega(\log m/\log\log m)}$: a quasi-polynomial lower bound, far beyond the $\tilde\Omega(m^2)$ record. This is not a barrier (no complexity consequence is known to me), but it says a $k$-uniform PCC$'$ is much stronger than the round needs. **Recommendation:** state and attack PCC$'$ for fixed $k\in\{3,5\}$ only, and track the $k$-dependence of every constant.

## Hand-back

**Main results.**
1. **Proved, Theorem 2.1 (proportionality re-basing).** For every family and every $U\supseteq$ low supports, the heavy high part restricted to $U^c$ lies in the orthonormal span of the part vectors $b_\alpha$ (parts = level sets of the signature "covering set + pairwise phase ratios"). So PCC$'$'s $\lambda^\perp$ can **always** be taken $=1$, and
$$\sqrt{\mathrm{cap}}\le\sqrt{\lvert\Lambda\cap U\rvert/N}+\sqrt{2M_LF}+(1+\sqrt{2M_L})\Big(\sum_\alpha\frac{\lvert\alpha\cap\Lambda\rvert^2}{\lvert\alpha\rvert N}\Big)^{1/2}.$$
   The conditioning question of PCC is thereby replaced by a **part-size (charge) question**. Small parts are 35's $\ell^1$-localised directions.
2. **Proved, Cor 2.2 (anatomy).** A $\delta$-approximant must have $\lvert\Lambda\cap(U\cup Y_{<s_0})\rvert\ge((1-\delta^2)/3-2MF-F)N$ with $s_0=6MD(n)N/\rho_k=n^{O(k)}$: the heavy high pieces must shatter a constant fraction of the layer into signature classes of polynomial size.
3. **Proved, Cor 2.3.** $K=1$ (heavy high supports disjoint off the low supports): PCC$'$ holds and $M=\Omega_k(n^k/(T+k\log n)^k)$.
4. **Proved, Prop 2.4.** $K$-locally finite: $\le(4M)^K$ parts, $\lambda^\perp=1$; PCC$'$ reduces to a dense-part budget. Route 11 Lemma 1.4 is not needed. Also Proved: a nonconstant Clifford phase takes each value on $\le\tfrac34$ of a flat. **Open** for $K\ge2$: tiny private atoms and minority ratio levels of nearly-agreeing pairs (35's pair gadget, generalised). A crude $M^2D(T')$ count would give $n^{k/2-o(1)}$, superquadratic only at $k\ge5$, and only if private atoms are also controlled (Sketch).
5. **Proved, §3 (nested ladders, exact).** With transfer ratio $\kappa=1-\epsilon/\eta$: one-class $U$-leak $\lambda_0=1/(1+\sum_{r<L-T}(\lvert\kappa\rvert^2/2)^r)$. Coherent: $\tfrac12$; rank-1 $\Z_4$: exactly $1/(L-T+1)$ (critical); Haar: $2^{-(L-T)}$ (35). Presented Toeplitz symbols: minima $3-2\sqrt2$, $0$ (at $\vartheta=\pi/4$), $1$. All closed by Theorem 2.1 (parts = shells).
6. **Proved, §4 ((C2$'$)).** Lemma 1.1: $\lambda_0=1-c_F$ (Friedrichs) for two tame classes. Sheet model: hull excess $p\gg\log M$, frame difference of full rank on the hull in every gauge, cross Gram block $\tfrac12J$ (Cor 4.3 off by a factor $p$), yet $\lambda_0=1$ (or $\ge1-2^{-1/2}$ with different hub phases), and Theorem 2.1 also gives $\lambda^\perp=1$ with $\le2p+2$ large parts. Prop 4.3: class-private mass or large parts close any star pair. **(C2$'$) is not a new obstruction**: what remains of it is the shattering residual.
7. **Proved, Lemma 1.2 (iterated hole closure).** Absorbing flats that are $(1-\varepsilon)$-covered by $U$, $\varepsilon\le1/(4M)$, never climbs above dimension $T+\log_2M+2$ (makes 35's gadget-budget Sketch rigorous for flats).
8. **Proved, complementarity examples.** Route 25's covering family and the rank-2 radical ladder shatter the layer (Theorem 2.1 vacuous) yet are closed by Fourier costs / KMS. So shattering is necessary for a counterexample but not sufficient.
9. **Sketch.** A $k$-uniform PCC$'$ would give $\chi(\ket T^{\otimes m})\ge m^{\Omega(\log m/\log\log m)}$; state it for fixed $k$.
10. **Conjecture.** Principal submatrices of Kronecker powers: $\lambda_{\min}(G_0^{\otimes r}\vert_S)\ge\lvert S\rvert^{-C(G_0)}$ (Proved for product $S$).

**Best exponent.** Unconditionally unchanged. New proved classes with $a=1+o(1)$ / $\Omega_k(n^k/(T+\log n)^k)$: $K=1$ families (any low part, any overlaps inside it), and any family whose heavy high part is coarse (all proportionality parts of size $\ge s_0$ off $O(MD(T+\log M))$ absorbed layer points). This includes every nested ladder of transfer type and every (C2$'$) sheet configuration.

**Answer to the three task items.**
1. *PCC for locally finite families:* the conditioning part is **proved in general** (it is $1$), for any $K$. The full PCC$'$ is proved for $K=1$ and reduced for $K\ge2$ to a dense-part budget (open).
2. *Shape of a violation:* §5 summary: it must shatter a constant fraction of $\Lambda$ into polynomial-size signature classes, avoid every coarse structure, and resist every tame grouping on the shattered region. None of the proposed candidates (nested ladders with $\Z_4$ or rank-2 steps, towers, Kerdock clusters, plane chains, star pairs) does this.
3. *Hardness:* the conditioning half is trivial, so no UFS-type transfer can act on it; no transfer is known for the charge half. PCC$'$ uniform in $k$ is at least as strong as a quasi-polynomial $\chi(T^m)$ bound (Sketch).

**Next steps.**
1. **Hybrid theorem** (the real core now): tame classes on the shattered region plus proportionality re-basing elsewhere. Needed: $\lambda^\perp$ of $\{b_\alpha\}$ modulo the tame span, or a proof that coarse and coherent regions can be separated by a set $U$ of small layer cost.
2. **$K=2$ dense-part budget:** count nearly-agreeing pairs with a minority level off $U$, and tiny layer-rich private atoms. A bound $O(M\,\mathrm{polylog})$ on their layer mass closes $K=2$.
3. **Joint level-set density lemma:** for $r$ Clifford phases on a $d$-flat, is every nonempty joint level set of size $\ge2^{d-O(r)}$? Yes would make Kerdock-type and ladder statements Theorem-2.1-closed for $r\le d/C$. (For $r=1$: each level $\le\tfrac34$, proved; the lower bound for $\pm1$ phases is $\ge\tfrac14$.)
4. Numerics (cheap): the dense-part layer mass of the best approximants found by route 01 at $k=3$, $n\le28$. If it is $\ge cN$ at $M\approx0.65/F$, shattering is the mechanism real approximants use.

**Needs from other routes.**
- **Route 37 ($\ell^1$ peel):** Theorem 2.1 is an exact $\ell^1$ peel with $\lambda=1$: after it, the "spread" space is spanned by large parts and is orthonormal. So PCC$''$ holds automatically on coarse families; 37 should concentrate on shattered regions and on the hybrid with tame classes.
- **Referee:** Theorem 2.1 and Cor 2.2 (short), Cor 2.3, Prop 3.1 (the resistor computation), Prop 4.2 (sheet model), Lemma 1.2.
- **Route 29/34:** Prop 4.2 answers 34's (C2$'$) concern in its extreme case; please check whether any genuine (C2$'$) instance has more than one member per extension sheet from each star.




