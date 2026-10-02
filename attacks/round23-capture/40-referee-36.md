# Referee 40: route 36 (PCC$'$, proportionality re-basing)

**Status (2026-09-27): DONE; see Hand-back.** Thm 2.1, Cor 2.2, Cor 2.3, Prop 2.4, the $\tfrac34$ lemma, Prop 3.1, Prop 3.2, Lemma 1.1, Prop 4.2, Prop 4.3 and Lemma 1.2 are **Correct** (small fixes below). Two framing claims are overstated, and one "Proved" example is **Wrong**: the rank-2 radical ladder does NOT shatter the layer, and Theorem 2.1 closes it. Prop 2.5 (route 25's family) has a gap. So the "complementarity" is not established by either example. New (Proved here): a density form of Cor 2.2 that needs no part count, and Warning's second theorem answers 36's next step 3 (joint level sets).

Notation as in 30, 35, 36. Refereed inputs used freely: 30 Thm 2.1 and Lemma 1.2 (Correct per 35), 03 Lemma 2.1, 04 Lemma 2.1 (rigidity).

## Verdict table

| Item | Verdict |
|---|---|
| Thm 2.1 (1)–(3) | **Correct** |
| Framing "conditioning half of PCC$'$ proved for every family" | Correct but **vacuous as a statement**: any orthonormal basis of the peeled space gives $\lambda^\perp=1$ (§1.2). The content is the superspace with computable charges |
| Cor 2.2 (anatomy) | **Correct**; strengthened here to a density criterion (§2.1) |
| Cor 2.3 ($K=1$) | **Correct** as a capture bound; "PCC$'$ holds" is a misnomer, since $b_\alpha$ are not stabilizer states (§2.2) |
| Prop 2.4 (1)(2) | Correct; (2) superseded by the density form (no $(4M)^K$ count needed) |
| Prop 2.4 (3) "only if" | Remark (as 36 says) |
| $\tfrac34$ lemma | **Correct** (and sharp: $(-1)^{x_1x_2}$) |
| $K=2$ paragraph, "$M^2D(T')$ count" | Sketch; the per-part count $D(T')$ is not justified (§3) |
| §2.3 gadgets, Haar, $\Z_4$ ladder | Correct |
| §2.3 nested ladders with changing phases | **Correct after fix**: it needs a joint level-set bound, which Warning's theorem supplies (§3.2) |
| §2.3 Clifford images | Correct only if the images avoid $U$ (e.g. $U=\emptyset$) |
| §2.3 Kerdock clusters | Correct; now also closed by Thm 2.1 when $\mu\le(d-\log_2s_0)/3+1$ (Warning) |
| Prop 3.1 (resistor) | **Correct**, all three values re-derived |
| Prop 3.2 (Toeplitz symbols) | **Correct** |
| Lemma 1.1 (Friedrichs) | Correct (degenerate case $E_1=E_2$ gives $\lambda_0=2$) |
| Prop 4.2 (sheet model) | **Correct**; for $\pm1$ phases the constant is $\lambda_0\ge\tfrac12$, not $1-2^{-1/2}$ |
| Prop 4.3 | Correct |
| Lemma 1.2 (hole closure) | **Correct** |
| §5 rank-2 radical ladder "Theorem 2.1 fails" | **Wrong** (§6.1): layer points sit in parts of size $\ge3^{(m-k)/2}$ |
| Prop 2.5 (route 25 family shatters) | Sketch with a **Gap**: "distinct cover sets on $\Lambda$" does not give small parts (§6.2) |
| Hand-back item 8 "Proved, complementarity examples" | Downgrade to **Sketch / open** |
| §5 towers (product $S$) | Correct; general $S$ Conjecture |
| §6 strength warning | Sketch, plausible |

## 1. Theorem 2.1

### 1.1 The three parts. Verdict: Correct

**(1) Superspace.** Fix $U\supseteq\bigcup_{H_{\rm lo}}A_j$ (35: any set). On $U^c$ every $x$ with $J(x)\ne\emptyset$ lies in exactly one part, and $j_0$ is constant on a part because $J(x)$ is part of the signature. On a part $\alpha$ with ratio vector $r$, $\tau_j(x)=r_j\tau_{j_0}(x)$ for $j\in J$ and $\tau_j(x)=0$ for $j\notin J$. Hence
$$\mathbf 1_{U^c}\tau_j=\sum_\alpha r_j^{(\alpha)}\lVert\mathbf 1_\alpha\tau_{j_0(\alpha)}\rVert\,b_\alpha ,$$
and $\tau_j=\mathbf 1_U\tau_j+\mathbf 1_{U^c}\tau_j\in L^2(U)\oplus\mathrm{span}\{b_\alpha\}$. Points of $U^c$ covered by no heavy high piece carry no $H_{\rm hi}$ mass, and $H_{\rm lo}\subseteq L^2(U)$. The $b_\alpha$ have pairwise disjoint supports inside $U^c$, so they are orthonormal and orthogonal to $L^2(U)$. Correct.

**Does it plug into 30 Thm 2.1?** Yes, with $H_{\rm t}=\emptyset$:
- 30's $B'$ is "any family of unit vectors with $\mathrm{span}(H_{\rm b})\subseteq Z_0+\mathrm{span}B'$". Stabilizer structure of $B'$ is used in 30 only to bound $\varphi$ (21 Lemma 1.2). 36 never uses $\varphi$; it computes the charges directly. So **$b_\alpha$ need not be stabilizer states.**
- $Z_0=L^2(U)$ ($C_0=0$), and $b_\alpha\perp Z_0$, so $P_{Z_0^\perp}b_\alpha=b_\alpha$, $G^\perp=I$, $\lambda^\perp=1$, and $\mathrm{cap}(Z_0;u'')=0$ because $u''$ vanishes on $U$.
- Step 4 then reads: $y\in L^2(U)\oplus\mathrm{span}\{b_\alpha\}$, $\langle y,u''\rangle=\langle\mathbf 1_{U^c}y,u''\rangle$ and $\mathbf 1_{U^c}y\in\mathrm{span}\{b_\alpha\}$ with norm $\le\lVert y\rVert$. By orthonormal expansion $\lvert\langle y,u''\rangle\rvert^2\le\lVert y\rVert^2\sum_\alpha\lvert\langle b_\alpha,u''\rangle\rvert^2$. This is Lemma 1.2's identity with no loss. Correct.
- Steps 1–2 (private part, target split) do not involve $B'$ and are unchanged.
- **Superspace is legitimate.** The capture of $y$ is bounded through the projection onto a space containing $y$; enlarging the space only increases the bound. Nothing requires $\mathrm{span}\{b_\alpha\}$ to equal the peeled span.

**The tame part does not combine for free.** With $H_{\rm t}\ne\emptyset$ one has $Z_0=L^2(U)+E_{\rm t}$, and the $b_\alpha$ are in general not orthogonal to $\mathbf 1_{U^c}E_{\rm t}$. Then $\lambda^\perp$ is the Gram of the $b_\alpha$ modulo the tame span, which is not $1$. 36 says this correctly (§2.2 "Combined residual", next step 1). So Thm 2.1 is a theorem about the **pure bad regime** $H_{\rm t}=\emptyset$, and the U split combines with it; the tame split does not.

**(2) The exact form of $\Psi$.** Since $\lvert\tau_{j_0}\rvert=2^{-m_{j_0}/2}$ on $A_{j_0}\supseteq\alpha$, $b_\alpha=\lvert\alpha\rvert^{-1/2}\theta_\alpha\mathbf 1_\alpha$ with $\theta_\alpha=\omega_{j_0}/\lvert\omega_{j_0}\rvert$ unimodular. So the **exact** peeled capture of the superspace is
$$\sum_\alpha\lvert\langle b_\alpha,u''\rangle\rvert^2=\frac1N\sum_\alpha\frac{\big\lvert\sum_{x\in\alpha\cap\Lambda}\theta_\alpha(x)\big\rvert^2}{\lvert\alpha\rvert}\ \le\ \Psi=\sum_\alpha\frac{\lvert\alpha\cap\Lambda\rvert^2}{\lvert\alpha\rvert N}.$$
($\alpha\subseteq U^c$, so $\alpha\cap\Lambda=\alpha\cap\Lambda\setminus U$.) The displayed bound (2) of Thm 2.1 follows. Note that $\Psi$ is phase-blind: the left side can be much smaller when $\theta_\alpha$ oscillates on $\alpha\cap\Lambda$. That is a free sharpening nobody has used yet.

**(3) Part count.** A ratio of two Clifford phases is a Clifford phase ($i^{-\ell}=i^{3\ell}$), so $\omega_j/\omega_{j_0}\in c\{1,i,-1,-i\}$ pointwise and the ratio vector for a cover set $J$ takes $\le4^{\lvert J\rvert-1}$ values. Correct.

### 1.2 What "$\lambda^\perp=1$ for every family" means (framing)

In 30's Thm 2.1 $B'$ may be any unit vectors. So for **every** family one may take $B'$ = an orthonormal basis of $W=P_{Z_0^\perp}\mathrm{span}(H_{\rm b})$; then $\lambda^\perp=1$ and $\sum_b\lvert\langle b,u''\rangle\rvert^2=\mathrm{cap}(W;u'')$ exactly. So "the conditioning half of PCC$'$ is proved for every family" (36 §0.1, Hand-back 1, REPORT line 87) is a tautology once $B'$ is unrestricted. PCC$'$ (35 Conj 7.3) is about **admissible** $B'$ (stabilizer states of dimension $>T$, $\lvert B'\rvert\le M$), whose charges are automatically $\le D(T)^22^{-T}/N$; there the conditioning is the whole difficulty (35 Lemma 7.2).

The real content of Thm 2.1 is different and genuine: a **specific, explicitly described** superspace basis whose charges are controlled by part sizes. That is what makes Cor 2.2 a structural statement. I recommend rewording: "PCC$'$'s conditioning hypothesis is replaced by a charge hypothesis on the proportionality parts", not "proved".

## 2. Corollaries 2.2, 2.3 and Prop 2.4

### 2.1 Cor 2.2. Verdict: Correct; a strictly stronger density form

Re-derivation.
- The signature of $x$ depends only on $x$ and $H_{\rm hi}$, not on $U$. So for $U'=U\cup Y_{<s_0}$ (still $\supseteq$ the low supports) the parts of $\mathcal P(U')$ are exactly the parts of $\mathcal P(U)$ of size $\ge s_0$. Correct.
- $\lvert\alpha\cap\Lambda\rvert\le D(\dim A_{j_0})\le D(n)$ (04 Lemma 2.1); since $D(n)\ge N$ the "trivially $\le N$" alternative is the same bound. Then $\Psi\le\max_\alpha(\lvert\alpha\cap\Lambda\rvert/\lvert\alpha\rvert)\sum_\alpha\lvert\alpha\cap\Lambda\rvert/N\le D(n)/s_0=F/(6M)$ (parts are disjoint, so the sum is $\le1$).
- $(1+\sqrt{2M_L})^2\le(1+\sqrt{2M})^2\le6M$ for $M\ge1$ (at $M=1$: $5.83$). Third term $\le\sqrt F$; second $\sqrt{2M_LF}\le\sqrt{2MF}$; $(a+b+c)^2\le3(a^2+b^2+c^2)$. The conclusion is the contrapositive. Correct.

**Corollary 2.2$^\ast$ (density anatomy). Proved.** For every family and every $U\supseteq\bigcup_{H_{\rm lo}}A_j$, let $Y_{\rm dens}$ be the union of the parts $\alpha\in\mathcal P(U)$ with **layer density** $\lvert\alpha\cap\Lambda\rvert/\lvert\alpha\rvert>F/(6M)$. Then
$$\mathrm{cap}\ \le\ 3\Big(\frac{\lvert\Lambda\cap(U\cup Y_{\rm dens})\rvert}N+2MF+F\Big).$$
*Proof.* Absorb $Y_{\rm dens}$ into $U$ (whole parts, so the other parts are unchanged). For the remaining parts, $\Psi=\sum_\alpha\frac{\lvert\alpha\cap\Lambda\rvert}{\lvert\alpha\rvert}\cdot\frac{\lvert\alpha\cap\Lambda\rvert}N\le\frac F{6M}$. Finish as in Cor 2.2. $\square$

This contains Cor 2.2 (a part of size $\ge s_0$ has density $\le D(n)/s_0=F/(6M)$), and it contains Prop 2.4(2) in the regime where it matters, with **no part count and no local finiteness**: parts with no layer points, and large parts with few layer points, are free whatever their number. The anatomy then reads: a $\delta$-approximant must place $\ge((1-\delta^2)/3-2MF-F)N$ layer points in $U$ or in parts whose layer density exceeds $\rho_k/(6MN)$. (Prop 2.4(2)'s charge criterion $\lvert\alpha\cap\Lambda\rvert^2/\lvert\alpha\rvert>\rho_k/(6M\lvert\mathcal P\rvert)$ is not implied by the density one in every case, so both may be kept; the density one is the one that is uniform in the family.)

### 2.2 Cor 2.3 ($K=1$). Verdict: Correct as a capture bound; rename

Re-derivation.
- $K=1$ on $U_0^c$: every $x\in U_0^c$ in a heavy high support has $J(x)=\{j\}$, ratio trivially $1$. So the parts are $A_j\setminus U_0$.
- An $A_j$ with $\lvert A_j\setminus U_0\rvert<s_0$ has $\lvert A_j\rvert<\lvert A_j\cap U_0\rvert+s_0\le M2^T+s_0$, so $\dim A_j\le\max(T+\log_2M,\log_2s_0)+1\le T'$. Absorbing all of $A_j$ into $U$ is allowed.
- For a non-absorbed $l$: $A_l\cap A_j\subseteq U_0$ for every other heavy high $j$ (that is $K=1$), so $A_l\setminus U=A_l\setminus U_0$, size $\ge s_0$. Correct.
- $\lvert\Lambda\cap U\rvert\le MD(T)+MD(T')$; then $\mathrm{cap}\le3(M(D(T)+D(T'))/N+2MF+F)$ and $M\ge((1-\delta^2)N/3-\rho_k)/(D(T)+D(T')+2\rho_k)$. With $\log_2s_0\le\log_2M+2k\log_2n+O(1)$ and WLOG $M\le N$, $T'=T+O(k\log n)$. Correct.
- The hypothesis $T\ge C_k\log^2n$ is used only to make $D(T')=(1+o(1))D(T+\log_2M)$, i.e. to match PCC$'$'s budget. The $\Omega_k$ bound holds without it.

*Naming.* PCC$'$ (35 Conj 7.3) asks for an admissible $B'$ (stabilizer states of dimension $>T$). Here $b_\alpha=\lvert\alpha\rvert^{-1/2}\theta\mathbf 1_{A_j\setminus U_0}$ is a stabilizer state restricted to a flat minus a union of flats, not a stabilizer state. So what is proved is **the conclusion of PCC$'$** (the capture bound) for $K=1$, not PCC$'$ itself. Please say "the PCC$'$ bound holds for $K=1$".

### 2.3 Prop 2.4. Verdict: (1)(2) Correct; (3) Remark

- (1) $\sum_{i\le K}\binom Mi4^{i-1}\le\tfrac14\sum_{i\le K}(4M)^i/i!\le(4M)^K$ for $M\ge1$. Correct.
- (2) Non-dense parts contribute $\le\lvert\mathcal P\rvert\cdot\rho_k/(6M\lvert\mathcal P\rvert N)$. Absorbing dense parts does not change the others. Correct (with $\lvert\mathcal P\rvert$ that of $\mathcal P(U)$).
- (3) "If" is (2). "Only if" is correctly labelled Remark: 35 Lemma 7.2 is about stabilizer $B'$ and about vectors in the true peeled space, and $b_\alpha$ need not lie there.

## 3. Level sets: the $\tfrac34$ lemma, and Warning answers next step 3

### 3.1 The $\tfrac34$ lemma. Verdict: Correct

For a Clifford phase $\psi$ on a flat $W$ and $h\in\vec W$, $\psi(x+h)\bar\psi(x)=c_h(-1)^{\lambda_h(x)}$ with $\lambda_h$ linear. (For the $\Z_4$ part: $i^{a(x\oplus h)}=i^{ax}i^{ah}(-1)^{axh}$ for bits, since $x\oplus h=x+h-2xh$.) If $\psi$ is nonconstant some $h$ has $c_h(-1)^{\lambda_h}\not\equiv1$, so $\{x:\psi(x+h)=\psi(x)\}$ has density $\le\tfrac12$. For a level set $S$: $S\cap(S+h)\subseteq\{\psi(x+h)=\psi(x)\}$ and $S\setminus(S+h)\subseteq W\setminus(S+h)$, which has $\lvert W\rvert-\lvert S\rvert$ points. So $2\lvert S\rvert\le\tfrac32\lvert W\rvert$. (36 writes $\lvert W\setminus S\rvert$ for $\lvert W\setminus(S+h)\rvert$; same number.) Sharp: $(-1)^{x_1x_2}$.

### 3.2 Joint level sets (Proved here)

**Lemma 3.1 (Warning density for Clifford level sets).** Let $W$ be a $d$-flat and $\psi_1,\dots,\psi_r$ Clifford phases on $W$. Every **nonempty** joint level set $\{x\in W:\psi_s(x)=c_s\ \forall s\}$ has at least $2^{d-3r}$ points, and at least $2^{d-2r}$ if every $\psi_s$ is $\pm1$-valued up to a constant. Moreover, adding exclusion conditions $x\notin B_1,\dots,x\notin B_e$ for flats $B_t$ of codimension $c_t$ in $W$ keeps the bound, with $3r$ replaced by $3r+\sum_tc_t$.

*Proof.* Parametrise $W\cong\F_2^d$ affinely. Up to a constant, $\psi_s=i^{g_s}$ with $g_s:\F_2^d\to\Z_4$ whose low bit is affine and whose high bit is a polynomial of degree $\le2$ over $\F_2$ (the integer lift of $b_1\oplus\dots\oplus b_t$ is $\sum b_u-2e_2(b)$ mod $4$, and $e_2$ is quadratic). So $\psi_s=c_s$ is a system of two $\F_2$-polynomial equations of degrees $1$ and $2$ (one equation of degree $2$ in the $\pm1$ case). The exclusion $x\notin B_t$ is $\prod_{u\le c_t}(1+L_u(x))=0$ for the $c_t$ affine equations $L_u=0$ of $B_t$, which has degree $c_t$. Warning's second theorem: a nonempty zero set of polynomials over $\F_2$ in $d$ variables with degree sum $D$ has $\ge2^{d-D}$ points. $\square$

Sharp at $r=1$: $\tfrac14$ for $(-1)^{x_1x_2}$, $\tfrac18$ for $i^{x_1+x_2+x_3}$ (value $1$ only at $0$).

**Consequences for 36.**
- **Next step 3 is answered: yes**, with constant $3$ ($2$ for $\pm1$ phases). The round has used Warning before (04 Lemma 3.1, 33 Lemma 5.1), so this is in the house style.
- **§2.3 nested ladders with changing phases: Correct after this fix.** On a shell $S_i$ the cover set is constant ($\{j\ge i\}$), so parts are pure joint level sets of the relative phases, of size $\ge2^{\dim S_i-2r}$ ($\pm1$) or $2^{\dim S_i-3r}$ ($\Z_4$). 36's condition "$r\le(\dim S_i-\log_2s_0)/2$" is then proved for $\pm1$ phases; for $\Z_4$ phases use $/3$. The "(all Proved)" header of §2.3 was premature for this bullet only.
- **Kerdock clusters:** all $\mu$ pieces cover the same $d$-flat, so parts are joint level sets of $\mu-1$ ratios: Thm 2.1 closes them when $\mu-1\le(d-\log_2s_0)/3$. 36's Gershgorin route covers the rest ($\mu\ll2^{d/2}$).
- **Where tiny parts can still come from:** only from exclusions of large codimension: holes cut by $U$ (low flats have codimension $\ge\dim W-T$) and private atoms $A_j\setminus\bigcup_{l\ne j}A_l$ against transverse flats. Near-duplicate exclusions (codimension $O(1)$) cost only $2^{-O(1)}$ each. This sharpens 36's $K=2$ dichotomy and the (C2$'$) residual: **tininess is caused by exclusions, never by phases alone** (up to $2^{-3r}$).

### 3.3 The $K=2$ paragraph. Sketch stands; one step unjustified

- "Either $A_j\cap A_l\setminus U$ is tiny (then $\dim(A_j\cap A_l)\le T+\log_2M+O(1)$)": by volume one gets $\dim\le\max(T+\log_2M,\log_2s_0)+1$, i.e. $T+O(k\log n)$, not $+O(1)$. Harmless.
- "A crude $M^2D(T')$ count gives $n^{k/2-o(1)}$": the arithmetic is right *if* every dense pair part carries $\le D(T')$ layer points. But a tiny part $\alpha$ ($\lvert\alpha\rvert<s_0$) inside a high-dimensional pair region is bounded only by $\lvert\alpha\cap\Lambda\rvert\le\min(\lvert\alpha\rvert,D(\dim(A_j\cap A_l)))$, which can be $\gg D(T')$ (e.g. $s_0\approx n^{2k}M$). So the count needs an extra argument. Keep as Sketch.

## 4. §2.3 examples and §3 nested ladders

### 4.1 §2.3. Verdict: Correct, with two fixes
- **Point gadget, pair gadget:** re-derived. In the pair gadget $p\in\{\ell=0\}$ (it is the uncovered point of $A\cap\{\ell=0\}$), so $g_+/g_-=1$ at $p$ and $-1$ on $A\cap\{\ell=1\}$. Correct.
- **Haar chain:** for $x\in S_i$ ($x_i=1$, $x_{>i}=0$), $\tau_j(x)=2^{-j/2}$ for $j>i$ and $-2^{-i/2}$ for $j=i$. Parts are shells, $(i-1)$-flats. $\Psi\le\sum_{i>T}D(i-1)^22^{-(i-1)}/N$. Correct.
- **$\Z_4$ ladder:** on $S_i$, $j>i$: $\omega_j=i^{x_1+\dots+x_{i-1}}\cdot i$ (as $x_i=1$); $j=i$: $i^{x_1+\dots+x_{i-1}}$. Ratio $i\,2^{(i-j)/2}$. Correct.
- **Nested ladders with changing phases:** Correct after Lemma 3.1 (§3.2).
- **Clifford images: fix.** A non-diagonal Clifford $C$ does not map $L^2(U)$ to $L^2(U')$ for any $U'$. So "$\{Cb_\alpha\}$ is an admissible $B'$ with $\lambda^\perp=1$" holds when $U=\emptyset$ (or when the images happen to be supported off the new $U$). With low pieces present, $\lambda^\perp$ of the images modulo $L^2(U)$ must be computed. The plane-chain case in the text has $U=\emptyset$ after thickening, so the stated example is fine; the general sentence is not.
- **Kerdock:** Correct; see §3.2 for the Thm 2.1 route.

### 4.2 Prop 3.1 (resistor computation). Verdict: Correct

Re-derived line by line.
- *Instances.* Haar: on $S_i$, $j>i$: $x_j=0$, so $\epsilon=1$; $j=i$: $x_i=1$, $\eta=-1$; on $A_T$: $+1$. $\Z_4$: $\epsilon=i$, $\eta=1$ (§4.1). Coherent $\epsilon=\eta=1$. With $u_T=2^{-T/2}\omega\mathbf 1_{A_T}$ and $u_i=2^{-(i-1)/2}\phi_i\mathbf 1_{S_i}$ unit and disjointly supported, the displayed expansion of $\tau_j$ has coefficients $2^{(T-j)/2}$, $\epsilon2^{(i-1-j)/2}$, $\eta2^{-1/2}$. Correct. $\kappa=1-\epsilon/\eta\in\{0,2,1-i\}$ with $\lvert\kappa\rvert^2/2\in\{0,2,1\}$.
- *$\lambda_0=\mathrm{dist}(u_T,E)^2$.* $\mathbf 1_{U^c}$ is injective on $E$ (triangular in $u_L,u_{L-1},\dots$ with diagonal $\eta2^{-1/2}\ne0$), so $\nu(e)=\lVert e\rVert^2$ for one class, and $\mathbf 1_UE=\mathbb Cu_T$ gives $\lambda_0=1-\sup_{e}\lvert\langle e,u_T\rangle\rvert^2/\lVert e\rVert^2=1-\lVert P_Eu_T\rVert^2$. Correct.
- *Coefficients.* $u_T$: $\sum_ja_j2^{(T-j)/2}=2^{T/2}S_{T+1}$. $u_i$: $\eta a_i2^{-1/2}+\epsilon\sum_{j>i}a_j2^{(i-1-j)/2}=2^{(i-1)/2}(\eta b_i+\epsilon S_{i+1})=2^{(i-1)/2}\eta(S_i-\kappa S_{i+1})$. Correct.
- *$\kappa=0$:* the $i=T+1$ term is $2^T\lvert S_{T+1}\rvert^2=\lvert t\rvert^2$, the others can be zeroed; $\min\lvert1-t\rvert^2+\lvert t\rvert^2=\tfrac12$.
- *$\kappa\ne0$:* with $S_i=\kappa^{T+1-i}2^{-T/2}\rho_i$ the weight is $2^{i-1-T}\lvert\kappa\rvert^{-2(i-T-1)}=(2/\lvert\kappa\rvert^2)^{i-T-1}$. Series resistors with conductances $w_i$: minimal energy $\lvert t\rvert^2/R$, $R=\sum_i w_i^{-1}$. Then $\min_t\lvert1-t\rvert^2+\lvert t\rvert^2/R=\frac{1/R}{1+1/R}=\frac1{1+R}$. Correct.
- Values: $\kappa=0$ ($R=1$ with $0^0=1$): $\tfrac12$; $\Z_4$: $R=L-T$, $\lambda_0=1/(L-T+1)$; Haar: $R=2^{L-T}-1$, $\lambda_0=2^{-(L-T)}$, agreeing with 35 §5.2. Correct.
- The "only three regimes" statement is correct **within this shape** (constant $\epsilon,\eta$ along the ladder).

### 4.3 Prop 3.2 (presented Grams). Verdict: Correct
- $\langle\tau_i,\tau_j\rangle=2^{-(i+j)/2}\big(2^T+\sum_{l=T+1}^{i-1}2^{l-1}+\bar\eta\epsilon2^{i-1}\big)=2^{(i-j)/2}(1+\bar\eta\epsilon)/2$, and $\lVert\tau_i\rVert=1$. Correct.
- The Möbius image of $\lvert w\rvert=2^{-1/2}$ under $w\mapsto w/(1-w)$ passes through $\sqrt2+1$ and $-(\sqrt2-1)$ and is symmetric about $\R$: centre $1$, radius $\sqrt2$. So $\min f=1+\mathrm{Re}\,c-\sqrt2\lvert c\rvert$: $3-2\sqrt2$ ($c=2$), $1$ ($c=0$), $0$ ($c=1+i$). At $\vartheta=\pi/4$: $w/(1-w)=(1+i)/(1-i)=i$, $(1+i)i=-1+i$. Correct.
- $f\ge0$ is smooth with an interior zero, so the zero has even order $\ge2$; $\lambda_{\min}(T_L(f))\asymp L^{-2}$ for an exact double zero is the standard Kac–Murdock–Szegő/Parter asymptotic. Fine as cited.
- Reading ("the presented Gram and the $U$-leak move in opposite directions"): correct on these three instances.

## 5. §4: (C2$'$) star pairs, and Lemma 1.2

### 5.1 Lemma 1.1 (Friedrichs). Verdict: Correct
- All decompositions of $e$ differ by $(v,-v)$, $v\in I=E_1\cap E_2$. The minimiser has $P_Ie_1=P_Ie_2=y$, so $e_i=x_i+y$, $x_i\in E_i\ominus I$, $\nu(e)=\lVert x_1\rVert^2+\lVert x_2\rVert^2+2\lVert y\rVert^2$ and $\lVert e\rVert^2=\lVert x_1+x_2\rVert^2+4\lVert y\rVert^2$. With $2\lvert\langle x_1,x_2\rangle\rvert\le c_F(\lVert x_1\rVert^2+\lVert x_2\rVert^2)$ the ratio is $\ge\min(1-c_F,2)$, approached at near-extremal $(x_1,-x_2)$. Correct.
- Degenerate case: if $E_1=E_2$ the ratio is identically $2$; if exactly one of $E_i\ominus I$ is $0$ it is $1=1-c_F$. Cosmetic.
- This is the classical Friedrichs-angle identity; it is the right statement of "exact intersections are free".

### 5.2 Prop 4.2 (sheet model). Verdict: Correct; constant improves to $\tfrac12$
- *Stabilizer check.* $\tau'_i$ on $A_i\cong\F_2^m\times\F_2$ has phase $q_0(y)+t_i\ell_i(y)$, quadratic. Fine.
- *Item 2.* $i\ne i'$: overlap $A_0$, value $2^{-(m+1)}\sum_y(-1)^{q_0}=\tfrac12$ at $q_0=0$. $i=i'$: $2^{-(m+1)}(2^m+\sum_y(-1)^{\ell_i(y)})=\tfrac12$. So the block is $\tfrac12J$, norm $p/2$. Correct.
- *Item 1.* The frame difference $\sum t_iy_i+\sum_{i<i'}s_{ii'}t_it_{i'}$ has alternating form $\begin{pmatrix}0&I\\I&S\end{pmatrix}$, nonsingular over $\F_2$ for every $S$. Correct. (Pedantic: the member dimension is $m+1$, so the hull excess over members is $p-1$; 36 measures it over the hub.)
- *Item 3.* $\tau_i=2^{-1/2}(h_0+h_i)$, $\tau'_i=2^{-1/2}(h'_0+h'_i)$, so $E_K=\bigoplus_s\mathbb Ch_s$, $E_{K'}=\bigoplus_s\mathbb Ch'_s$, sheet by sheet. $I$ is spanned by the $h_s$ with $\gamma_s=1$, and for unit $x_1=\sum a_sh_s$, $x_2=\sum b_sh'_s$ over sheets with $\gamma_s<1$, $\lvert\langle x_1,x_2\rangle\rvert\le\max\gamma_s$. Correct.
- *Constant.* For a $\pm1$ phase $(-1)^{g}$ on $\F_2^m$ ($g$ quadratic; over $\F_2$ diagonal terms are linear), the normalised Gauss sum has modulus $1$, $0$ or $2^{-r}$ with $2r\ge2$ the rank. So $\gamma_s<1$ implies $\gamma_s\le\tfrac12$ and **$\lambda_0\ge\tfrac12$**. The bound $1-2^{-1/2}$ is what one gets for $\Z_4$ phases ($\lvert1+i\rvert/2$). 36's statement is true, just weak.
- *Theorem 2.1 on the model.* Hub sheet: ratios $\tau_i/\tau_0=2^{-1/2}$, $\tau'_i/\tau_0=2^{-1/2}(-1)^{q_0}$, so $\le2$ parts; sheet $e_i$: ratio $(-1)^{q_0+\ell_i}$, $\le2$ parts. Each nonempty level of a $\pm1$ phase has density $\ge\tfrac14$ (complement of the $\tfrac34$ bound, or Lemma 3.1). $\Psi\le(2p+2)\cdot4D(m)^22^{-m}/N$. Correct (all pieces have private fraction $0$, so all are heavy; $U=\emptyset$ needs $m>T$).
- *Scope.* The model has one member of each star per extension sheet. 36 flags this (residual paragraph, and the question to 29/34). With Lemma 3.1 the residual becomes: exclusions of large codimension inside sheets, not phase level sets.

### 5.3 Prop 4.3. Verdict: Correct
- (a) $\lvert\langle v,w\rangle\rvert=\lvert\langle\mathbf 1_{P^c}v,w\rangle\rvert\le\sqrt{1-\eta}$, and the full cosine bounds $c_F$. $1-\sqrt{1-\eta}\ge\eta/2$. Correct. ($\eta$ here is not the private-fraction $\eta=\tfrac12$; rename.)
- (b) is Thm 2.1 with the stars demoted to $H_{\rm hi}$ ($H_{\rm t}=\emptyset$), i.e. the tame structure is thrown away. Correct as stated.

### 5.4 Lemma 1.2 (iterated hole closure). Verdict: Correct
- $\lvert Z_t\rvert=\lvert Z_t\cap U_{t-1}\rvert+\lvert Y_t\rvert<\lvert U_{t-1}\rvert+\varepsilon\lvert Z_t\rvert$ and $\lvert U_{t-1}\rvert\le M2^T+\varepsilon\sum_{s<t}\lvert Z_s\rvert\le M2^T+\varepsilon MD_{t-1}$ (at most $M$ absorptions).
- Induction hypothesis $D_{t-1}<4M2^T$ and $\varepsilon M\le\tfrac14$ give $(1-\varepsilon)\lvert Z_t\rvert<2M2^T$; with $\varepsilon\le\tfrac14$, $\lvert Z_t\rvert<\tfrac83M2^T<4M2^T$. So $\dim Z_t<T+\log_2M+2$. Layer cost $\le MD(T)+MD(T+\log_2M+2)\le2MD(T+\log_2M+2)$. Correct.
- The hypothesis "at most $M$ flats absorbed" is automatic when $\mathcal A$ is the list of heavy high supports. Order of absorption is irrelevant to the bound.
- Lemma 1.2 is not used by Thm 2.1 or Cors 2.2–2.3; it is an independent tidy-up of 35's gadget-budget Sketch (single flats, chained absorptions). Its limitation (combinations of flats, Haar) is correctly stated.

## 6. The complementarity examples (§2.2, §5)

### 6.1 Rank-2 radical ladder: "Theorem 2.1 fails". Verdict: WRONG

The family (30 §3.3): $A=\F_2^m\times0$ (a coordinate flat), $m$ even, $\tau_j=2^{-m/2}(-1)^{q_j}\mathbf 1_A$, $q_j=\sum_{i>j}p_i$ with $p_i=x_{2i-1}x_{2i}$, $0\le j\le m/2$. All pieces share $A$, so all are heavy, $U=\emptyset$ and $j_0=0$.

**Proposition 6.1 (Proved).** Theorem 2.1 closes this family: $\Psi\le\binom m{\le k}\,3^{-(m-k)/2}$, which is $\le F/(6M)$ once $m\ge C_k\log n$.

*Proof.* $\tau_j/\tau_0=(-1)^{p_1+\dots+p_j}$, so the signature determines $(p_1,\dots,p_{m/2})$ and the parts are the joint level sets of the $p_i$. The part with $p_i=1$ exactly for $i\in P$, $\lvert P\rvert=a$, has $3^{m/2-a}$ points (each pair: one configuration with $p=1$, three with $p=0$). This matches 36's $2^m(\tfrac14)^a(\tfrac34)^{J-a}$ at $J=m/2$. A layer point has weight $k$, so at most $\lfloor k/2\rfloor$ of its pairs are fully occupied: $a\le k/2$. Hence **every part meeting $\Lambda$ has size $\ge3^{(m-k)/2}=2^{0.79(m-k)}$**, and layer density $\le\binom m{\le k}3^{-(m-k)/2}$. Apply Cor 2.2$^\ast$ (§2.1): $\Psi\le\max$ density. $\square$

36's estimate "below $s_0$ once $J\gtrsim(m-\log_2s_0)/2$" is about the *smallest* parts ($a\approx J$), which contain no layer points. The largest part has $3^{m/2}$ points. The example conflates shattering of the flat with shattering of the layer. (For a non-coordinate placement of $A$, layer points could sit in small parts; but any one-flat family is closed by coverage anyway, so it cannot serve as the complementarity example in either case.)

### 6.2 Prop 2.5 (route 25's family is shattered). Verdict: Sketch with a Gap

36's argument: "distinct triples have distinct cover sets, so the parts on $\Lambda$ are essentially singletons". This is a **non sequitur**. Parts are subsets of the cube, not of $\Lambda$; the charge is $\lvert\alpha\cap\Lambda\rvert^2/\lvert\alpha\rvert$, and a part containing one layer point can still be huge (off-layer points with the same signature). Distinctness of cover sets among layer points says nothing about $\lvert\alpha\rvert$.

**Counter-sketch (Sketch).** In $\mathcal F(n,\epsilon)$ (25 §5) the pieces are $2^{-(m+1)/2}\omega_{p,i}(y)\mathbf 1[\mathrm{supp}\,y\subseteq W_{p,i}]\mathbf 1[z\in\{0,f\}]$, and covered layer points have $z=0$. Take a layer point $x=(y,0)$ covered in exactly one ordering $p$, whose support has positions $lo<mid<hi$ in $\pi_p$, span $s=hi-lo+1<m$.
- On the $(s-2)$-flat $\Phi_x=\{(y',0):\mathrm{supp}\,y'\subseteq\pi_p[lo,hi],\ y'_{\pi_p(lo)}=y'_{\pi_p(hi)}=1\}$, the ordering-$p$ windows containing $y'$ are exactly those containing $x$ ($m-s+1$ clusters, all $f\in L$).
- The relative phases are $m-s$ $\pm1$ quadratics. By Lemma 3.1 the joint level set through $x$ has $\ge2^{(s-2)-2(m-s)}$ points of $\Phi_x$.
- Points of $\Phi_x$ covered by a window $W'$ of another ordering have support in $W'\cap W_{p,i}$, of size $\le m/4$ (25 Prop 5.1(e)); there are $\le2n^2\cdot2^{m/4}$ of them.
- So the part of $x$ has $\ge2^{3s-2m-2}-2n^22^{m/4}$ points, which is $\ge s_0$ once $s\ge\tfrac34m+O(k\log n)$; its layer density is $\le s\,2^{-(3s-2m-3)}$, tiny.
- Position triples with span $s<m$ are distributed $\propto(s-2)(n'-s+1)\approx\propto s$, so roughly $1-(3/4)^2\approx44\%$ of the singly covered triples fall in large, sparse parts.

So route 25's family is **partially** shattered: a constant fraction of its covered layer points is in large parts (Thm 2.1 prices them), and the rest (span $\lesssim\tfrac23m$, with $\gtrsim m/3$ ratio constraints) may be in small parts. The conclusion "Theorem 2.1 alone does not close it" is plausibly still right (the small-part remainder can carry $\Omega(N)$ layer points), but the stated reason is wrong and the claim "parts are essentially singletons" is unproved and, for a constant fraction, false.

### 6.3 Net for "complementarity"

Hand-back item 8 ("Proved, complementarity examples ... shattering is necessary, not sufficient") is **not established**. The radical ladder is not shattered on the layer (§6.1); route 25's family is partially shattered by a Sketch argument (§6.2). A proved example of a family that (i) puts $\Omega(N)$ layer points in dense parts and (ii) has small capture would still be needed. A candidate: route 25's family restricted to short-span triples; its capture is small by 25 Thm 5.2, and one would need a lower bound on the density of the parts of short-span triples. I have not done this.

## 7. Remaining items

- **§5 towers.** For product $S=\prod_bS_b$: $G_0^{\otimes r}\vert_S=\bigotimes_bG_0\vert_{S_b}$, singleton factors are $1$, at most $\log_2\lvert S\rvert$ factors have $\lvert S_b\rvert\ge2$, and interlacing gives $\lambda_{\min}(G_0\vert_{S_b})\ge\lambda_{\min}(G_0)$. So $\lambda_{\min}\ge\lambda_{\min}(G_0)^{\log_2M}$. Correct. The general-$S$ statement is a Conjecture; the natural test is $S$ = a Hamming ball or a random subset of $\{0,1,\dots\}^r$ of size $M$ (not product). The lower example $w^{\otimes l}\otimes(\text{fixed})$, $l=\log_{\lvert V_0\rvert}M$, shows the exponent $C(G_0)\ge\log_{\lvert V_0\rvert}(1/\lambda_{\min}(G_0))$ is needed.
- **§6 fattening.** Parts of $V\otimes\ket+^{\otimes D}$ are (parts of $V$)$\times\F_2^D$ when $U$ is fattened too. Correct.
- **§6 strength warning.** The arithmetic is right given a $k$-uniform PCC$'$ with $T=\log^3n$ and the paper's transfer ($T$-count $\tilde O(kn)$). Two unchecked inputs: $\rho_k$ uniform enough in $k$ (it enters $F$), and $T\ge T_0(k)$ for $k\approx\log n/\log\log n$. Sketch, as labelled. The recommendation (state PCC$'$ for fixed $k\in\{3,5\}$) is sound.
- **Remark 4.1 (gauge).** Correct and trivial, as labelled.
- **§2.3 staircase.** Fine ($0\notin\Lambda$ for $k\ge1$).
- **§0 item 1 "Large parts are always harmless".** True in the aggregate sense of Cor 2.2 (total charge of parts of size $\ge s_0$ is $\le F/(6M)$), not per part in any stronger sense. Fine.

## Hand-back

**Verdicts.**
1. **Correct:** Thm 2.1 (1)–(3) (superspace, orthonormality, charge bound, part count); Cor 2.2; Prop 2.4 (1)(2); the $\tfrac34$ lemma; §2.3 gadgets, Haar and $\Z_4$ ladder parts; Prop 3.1 (resistor; $\tfrac12$, $1/(L-T+1)$, $2^{-(L-T)}$ all re-derived); Prop 3.2 (symbols; minima $3-2\sqrt2$, $1$, $0$ at $\pi/4$); Lemma 1.1; Prop 4.3; Lemma 1.2 (dimension $<T+\log_2M+2$, layer cost $\le2MD(T+\log_2M+2)$); product-$S$ towers.
   - Plugging into 30 Thm 2.1 is legitimate: $B'$ may be any unit vectors, the $b_\alpha$ are supported in $U^c$ (so orthogonal to $L^2(U)$ and $\mathrm{cap}(Z_0;u'')=0$), and the capture of a superspace bounds the capture from above. The $b_\alpha$ need not be stabilizer states, because $\varphi$ is never used. **The tame part does not combine:** Thm 2.1 is for $H_{\rm t}=\emptyset$ only.
   - Exact peeled charge: $\frac1N\sum_\alpha\lvert\sum_{x\in\alpha\cap\Lambda}\theta_\alpha(x)\rvert^2/\lvert\alpha\rvert\le\Psi$ ($\theta_\alpha$ the phase of $\tau_{j_0}$); $\Psi$ is phase-blind.
2. **Correct after fixes:**
   - Cor 2.3: the capture bound $M=\Omega_k((1-\delta^2)n^k/(T+k\log n)^k)$ is proved. It is **not** PCC$'$ itself ($b_\alpha$ are not stabilizer states); rename "the PCC$'$ bound holds for $K=1$". $T\ge C_k\log^2n$ is needed only for the $D(T+\log_2M)$ form.
   - Prop 4.2: correct; for $\pm1$ phases $\lambda_0\ge\tfrac12$ (Gauss sums are $1$, $0$ or $\le\tfrac12$); $1-2^{-1/2}$ is the $\Z_4$ constant.
   - §2.3 nested ladders with changing phases: needs a joint level-set bound, now supplied (Lemma 3.1 below).
   - §2.3 Clifford images: $\lambda^\perp=1$ only when $U=\emptyset$ or the images avoid $U$.
3. **Framing overstated:** "the conditioning half of PCC$'$ is proved for every family" is a tautology once $B'$ is unrestricted (any orthonormal basis of the peeled space gives $\lambda^\perp=1$ and charges summing to the exact capture). The genuine content is the explicit superspace with part-size charges, hence Cor 2.2. REPORT line 87 should say "conditioning replaced by part charges", not "proved".
4. **Wrong:** §5 / Hand-back 8, "the rank-2 radical ladder shatters the layer and Thm 2.1 fails on it". Every part meeting $\Lambda$ has $\ge3^{(m-k)/2}$ points (Prop 6.1), so Thm 2.1 closes it.
5. **Gap:** Prop 2.5's "distinct cover sets, so parts are singletons" is a non sequitur. By a Sketch (§6.2), about $44\%$ of route 25's singly covered triples lie in parts of size $2^{\Omega(\sqrt n)}$. **Complementarity (item 8) is not established**; downgrade to Sketch/open.
6. **Sketch stands:** $K=2$ paragraph; its "$M^2D(T')$ count" needs a per-part layer bound that is not justified (a tiny part can hold up to $\min(s_0,N)$ layer points).

**New, Proved here.**
- **Cor 2.2$^\ast$ (density anatomy):** for every family and every $U\supseteq$ low supports, $\mathrm{cap}\le3(\lvert\Lambda\cap(U\cup Y_{\rm dens})\rvert/N+2MF+F)$, where $Y_{\rm dens}$ is the union of the parts with layer density $>F/(6M)$. It contains Cor 2.2 and needs no part count or local finiteness.
- **Lemma 3.1 (Warning density):** a nonempty joint level set of $r$ Clifford phases on a $d$-flat has $\ge2^{d-3r}$ points ($2^{d-2r}$ for $\pm1$ phases). Exclusions $x\notin B_t$ cost their codimension. This **answers 36's next step 3 (yes)**, closes Kerdock clusters with $\mu-1\le(d-\log_2s_0)/3$ via Thm 2.1, and proves the ladder bullet. Consequence: **small parts come only from high-codimension exclusions** (holes cut by $U$, private atoms against transverse flats), never from phases alone.
- **Prop 6.1:** the coordinate radical ladder has $\Psi\le\binom m{\le k}3^{-(m-k)/2}$.

**Best exponent.** Unchanged. The proved classes of 36 stand: the $K=1$ capture bound, and coarse families. By Cor 2.2$^\ast$ "coarse" can be weakened to "layer-sparse parts".

**Next steps.**
1. Restate the residual with Lemma 3.1: a counterexample must put $\Omega(N)$ layer points into parts that are small **because of exclusions of codimension $\gg\log n$**, i.e. holes cut by the low part $U$ or by transverse high supports. This is a covering/incidence question about flats, with no phases. It may be attackable by Kraft/coverage counting (what fraction of a flat's layer points can lie in pockets carved out by $\le M$ transverse flats?).
2. Settle route 25's family properly: bound the layer density of the parts of short-span triples. That either gives the first genuine complementarity example or shows Thm 2.1 closes it too.
3. Use the phase-aware charge $\lvert\sum_{\alpha\cap\Lambda}\theta_\alpha\rvert^2$ instead of $\lvert\alpha\cap\Lambda\rvert^2$ where parts are small but layer points carry oscillating phases.
4. The hybrid (tame classes plus parts) stays the core, as 36 says.

**Needs from other routes.** Route 41 (hybrid) should use Cor 2.2$^\ast$ and Lemma 3.1. Route 37 ($\ell^1$ peel): small parts are $\ell^1$-localised, and by Lemma 3.1 they are exclusion pockets, which is the shape the $\ell^1$ charge should target.

