# Referee line 60 (round 52): review of line 52, cancellation rigidity

Status: DONE. All seven card statements of line 52 are Correct. Route-file fixes are needed in Propositions 1.3 (sharpness for odd $D_F$), 1.8(b) (a wrong citation) and 1.9 (the flat clause is false as worded). Description and title fixes are needed for S34250, S34254, S34255 and S34256. One fix card: S34490.

Object: `52-cancellation-rigidity.md` (Propositions 1.2, 1.3, Lemma 1.4, Theorem 1.5, Theorem 1.6, Corollary 1.7, Propositions 1.8, 1.9, Corollary 1.10, Proposition 1.11) and cards `cards-52/` S34250–S34256. Fix cards (if any) in `cards-60/`, ids S34490–S34519.

## 0 Inputs read

- `00-brief.md`; the object `52-cancellation-rigidity.md` in full; its cards S34250–S34256.
- Background: `46-skip-states-and-TD.md` Sections 1.2–1.5 (strong diversity, Lemma 6 = [[S34106]], Corollary 7); cards S34106, S34104 (by its use in 46), [[S33800]] (`cards-39/`), [[S34220]] (`cards-51/`), [[S33890]] and Lemma 1.1 of `42-junk-charge-third-layer.md`; card [[S34132]] (title and statement, `cards-47/`).
- Ledger: [[S0122]], [[S2385]] (with its History: referee N79 checked all $L^*$ clauses), [[S0312]].
- Everything below was re-derived by hand. No code, no numerics beyond small hand counts.

Conventions as in the object. $\beta$ is the bilinear form of Lemma 1.1 there: for $\phi=\kappa i^{L}(-1)^q$ on a flat, $\phi(y+u)\overline{\phi(y)}|\kappa|^{-2}=\chi(u)(-1)^{\beta(u,y-y_0)}$, and $\beta=\lambda\otimes\lambda+B_q$ with $\lambda$ the linear part of $L$ and $B_q$ the polar form of $q$. (Check: lifting bits to $\{0,1\}$, $L(y+u)=L(y)+\lambda(u)-2L(y)\lambda(u)$, so $i^{L(y+u)-L(y)}=i^{\lambda(u)}(-1)^{\lambda(u)L(y)}$.)

## 1 S34250: common stabilizers versus ratio invariance

**Verdict: Correct.** (Statement as written is right under the multiplicative reading of "polar form of $\psi$"; a precision sentence for the Description is recommended below.)

Lemma 1.1 (derivatives). Re-derived. The normal form $\kappa i^{a\cdot y+2\sum b_{tt'}y_ty_{t'}}$ ($a\in\mathbb Z_4^D$) covers every $\kappa i^L(-1)^q$: the identity $b_1\oplus\cdots\oplus b_m\equiv\sum b_i-2\sum_{i<j}b_ib_j\pmod4$ turns $i^L$ into linear $\mathbb Z_4$ terms plus a real quadratic. The derivative computation is right. For $u,u'\in\mathrm{rad}$ the derivative is constant, so $\chi$ is a homomorphism on $\mathrm{rad}$, and $\chi(u)^2=\chi(2u)=1$. $u\in\mathrm{Inv}$ iff $\chi(u)(-1)^{\beta(u,y-y_0)}\equiv1$; evaluating at $y=y_0$ gives $\chi(u)=1$, then $\beta(u,\cdot)=0$. So $\mathrm{Inv}=\ker\chi|_{\mathrm{rad}}$. The Gauss sum: $|\mathbb E\phi|^2=|\kappa|^2\mathbb E_u\chi(u)\mathbb E_y(-1)^{\beta(u,y-y_0)}=|\kappa|^2\,2^{-\operatorname{codim}\mathrm{rad}}\,\mathbb E_{u\in\mathrm{rad}}\chi(u)$, and a character averages to $1$ or $0$. Correct.

Proposition 1.2(a). Hermitian signed Paulis satisfy $\omega=\bar\omega(-1)^{v\cdot w}$. So $hs=s$, i.e. $s(y+v)/s(y)=\bar\omega(-1)^{w\cdot(y+v)}$ on $A_s$, can be rewritten as $\omega(-1)^{w\cdot y}$. This is the form used in S34106, so invariance of $\psi$ under $v$ is exactly the identity $\omega(-1)^{w\cdot y}=\omega'(-1)^{w'\cdot y}$ on $F$. From there:
- $w+w'\in V_F^\perp=V_s^\perp+V_{s'}^\perp$;
- the corrections $(-1)^{u\cdot y_0}\omega X^vZ^{w+u}$ and $(-1)^{u'\cdot y_0}\omega'X^vZ^{w'+u'}$ coincide (checked: $\omega/\omega'=(-1)^{(u+u')\cdot y_0}$);
- the common element is Hermitian, since an anti-Hermitian $h$ has $h^2=-I$, which cannot fix $s$.

The converse and the containment $X$-parts $\subseteq V_s\cap V_{s'}=V_F$ are immediate. The $X$-parts of $\mathrm{Stab}(s)$ are all of $V_s$ by counting: the diagonal kernel has $2^{n-d_s}$ elements.

(b). A common diagonal element is $\epsilon Z^u$ with $u\in V_s^\perp\cap V_{s'}^\perp=(V_s+V_{s'})^\perp$, which has dimension $n-d_s-d_{s'}+D_F$. The sign $\epsilon=(-1)^{u\cdot x}$ is the same for both states at any $x\in F$, and phases $\pm i$ are impossible. Over each $v\in\mathrm{Inv}\,\psi$ the common elements form one coset of this group. Counts correct.

(c). Write $s=2^{-d_s/2}u$, $s'=2^{-d_{s'}/2}u'$ with $|u|=|u'|=1$ on the supports. Then $|\langle s,s'\rangle|=2^{D_F-(d_s+d_{s'})/2}|\mathbb E_F(u'/u)|$, and Lemma 1.1 applies with $|\kappa|=1$. (The object writes $|\mathbb E_F\psi|$; it means the unimodular ratio, which has the same $\mathrm{Inv}$ and $\mathrm{rad}$.)

Independent cross-check: (b) and (c) together give $|\mathrm{Stab}(s)\cap\mathrm{Stab}(s')|/2^n=2^{2D_F-d_s-d_{s'}-\rho}=|\langle s,s'\rangle|^2$ whenever the overlap is nonzero. This is the standard identity. Small cases: $(|0\rangle^n,|+^k0^{n-k}\rangle)$ gives $2^{-k/2}$; $s=s'$ gives $1$.

Tile ([[S0312]]). $F=A$ is the odd vectors of $\mathbb F_2^7$, $V_F=E_7$, and $\psi=-(-1)^{e_2}$. The polar form of $e_2$ is $B(u,x)=|u||x|+u\cdot x$, which equals $u\cdot x$ for even $u$. The radical in $E_7$ is $E_7\cap\langle\mathbf 1\rangle=0$, since $|\mathbf 1|=7$. So $\rho=6=D_F$. Cross-check: $\mathbb E_A(-1)^{e_2}=(28-36)/64=-2^{-3}=-2^{-\rho/2}$, and the cancellation density is $28/64=\frac7{16}$. Correct.

Precision point for the Description (not a statement change). "The radical of the polar form of $\psi$" must mean the radical of the multiplicative polar form $(u,w)\mapsto\psi(y_0+u+w)\psi(y_0)/(\psi(y_0+u)\psi(y_0+w))=(-1)^{\beta(u,w)}$. Equivalently, the polar form of $\psi=\kappa i^{Q}$ with $Q$ a $\mathbb Z_4$-valued quadratic. It must not be read as the polar form $B_q$ of the real part $q$ alone. Under that second reading (c) is false. Example: $s=|+\rangle$, $s'=|{+i}\rangle$, so $F=\mathbb F_2$ and $\psi=i^{y}$. Then $B_q=0$ has radical $V_F$, while $\mathrm{Inv}\,\psi=0$, so the misreading predicts $\langle s,s'\rangle=0$. In fact $|\langle s,s'\rangle|=2^{-1/2}$, and $\beta(u,y)=uy$ gives $\mathrm{rad}=0=\mathrm{Inv}$, $\rho=1$. Recommended Description sentence: "polar form = the form $\beta=\lambda\otimes\lambda+B_q$ of Lemma 1.1, which includes the contribution of $i^{L}$."

## 2 S34251: two-term spectrum

**Verdict: Correct.** The card statement is right as written. The route file needs two small fixes: the sharpness proof for odd $D_F$ is missing, and one side remark about [[S34132]] is false for $n\equiv2\pmod4$.

Proposition 1.3, re-derived.
- The zero set is $\{\psi=-c/c'\}$. If $L$ is nonconstant, $\psi/\kappa$ is $\pm1$-valued on $\{L=0\}$ and $\pm i$-valued on $\{L=1\}$. So a level set lies in one half and $z\le\frac12$.
- If $L$ is constant, the zero set is empty or $\{q=b\}$, with $z=\frac12(1+\mathbb E(-1)^{q+b})$. For a real $q$ we have $\beta=B_q$, which is alternating ($B_q(u,u)=2q(0)-2q(u)\equiv0$). So $\operatorname{codim}\mathrm{rad}$ is even.
- When $\mathbb E\ne0$, Lemma 1.1 gives $\mathrm{Inv}=\mathrm{rad}$ and $\rho=2h$, so $z=\frac12\pm2^{-h-1}$.
- $h=0$ is (i). $h\ge1$ with the plus sign is (iii). All other cases give $z\le\frac12$; this includes $\rho$ odd, which forces $\mathbb E=0$.
- "Exactly one": (i) has $z=1$, and (iii) has $z\le\frac34<1$.
- One reading point: (i) says $z=1\Rightarrow\rho=0$. The converse fails trivially, since $\rho=0$ with $-c/c'\ne\psi$ gives $z=0$, which is case (ii). The card says "$z=1$ and $s\propto s'$", which is right.
- The codimension in (iii) is $2h=2\log_2\frac1{2z-1}$, by [[S34250]](a).

Threshold. A non-diagonal common stabilizer exists iff $2h<D_F$. For even $D_F$ this means $z>\frac12+2^{-D_F/2-1}$. For odd $D_F$, every $z>\frac12$ forces one. Both correct.

Sharpness, even $D_F$. With $q=\sum_{t\le h}y_ty_{h+t}$, the zero set has $2^{2h-1}+2^{h-1}$ points. $B_q$ is nondegenerate and there is no $i^L$ part, so $\mathrm{Inv}=0$. Correct.

Fix (route file only; the card claims only the even case). The sentence "Both thresholds are sharp" has no proof for odd $D_F$. A witness: on $\mathbb F_2^{2h+1}$ take $s'=(-1)^{q+y_{2h+1}}$ with $q$ hyperbolic on the first $2h$ coordinates. Then $\mathrm{rad}=\langle e_{2h+1}\rangle$ and $\chi(e_{2h+1})=-1$, so $\mathrm{Inv}=0$ and $\rho=D_F$. Also $\mathbb E=0$, so $z=\frac12$. Thus $z=\frac12$ is attained with nothing shared.

Readings. (1) and (2) are right. In (2), "partly aligned" includes $2h=D_F$, where the shared group is trivial; that is a matter of wording only. (3) the tile at $\frac7{16}$ is verified in Section 1.

Fix to a side remark in (3) and Section 1.6 (no card statement affected). The claim that the mod-4 pair of [[S34132]] has "a full-rank real ratio" holds for $n$ odd, but not for every $n$.
- On the odd vectors $O_n$ the ratio is $(-1)^{e_2}$, and its radical in $E_n$ is $E_n\cap\langle\mathbf 1\rangle$.
- For $n$ even this is $\langle\mathbf 1\rangle$. One computes $e_2(x+\mathbf 1)-e_2(x)\equiv\binom n2+|x|(n-1)\equiv\binom n2+1$ for $|x|$ odd.
- So $\chi(\mathbf 1)=+1$ iff $n\equiv2\pmod4$. In that case $\mathrm{Inv}=\langle\mathbf 1\rangle$, $\rho=D_F-1$, and $X^{\otimes n}$ stabilizes both terms. Check at $n=6$: $\binom{6-w}2\equiv\binom w2$ for $w=1,3,5$.
- For $n\equiv0\pmod4$ we get $\rho=D_F$ but $\mathrm{Inv}\ne\mathrm{rad}$. Then the terms are orthogonal and $z=\frac12$.

Lemma 1.4 (unit terms pair up). Correct. [[S33890]] Lemma 1.1(a) gives $c_ss(x)=s(x)/s(x_s)\in\mu_4$ for unit terms. A vanishing sum $(N_1-N_{-1})+i(N_i-N_{-i})=0$ forces $N_1=N_{-1}$ and $N_i=N_{-i}$. A junk point is covered, so at least one pair exists.

## 3 S34252: three terms

**Verdict: Correct.** One slip of wording in the proof is noted below; it does not affect the argument.

Step 0. Fix $\zeta_2$; then $\zeta_3$ is determined. Also $\zeta_2$ must lie on the circle $|\zeta+c_1/c_2|=|c_3/c_2|$. Its centre is nonzero, so it meets the unit circle in at most two points, and $|Z|\le2$.

Suppose $|Z|=2$. Both coordinates differ between the two points, by symmetry. If $\zeta_2'=-\zeta_2$, subtracting and adding the two equations gives $2c_1=-c_3(\zeta_3+\zeta_3')$. Since $c_1\ne0$, this gives $\zeta_3'\ne-\zeta_3$, so $\zeta_3'=\pm i\zeta_3$. After a swap, (*) $\zeta_2'=\pm i\zeta_2$ holds in all cases. Checked.

(a) The cases are exhaustive.
- If at most one fibre is attained, the zero set lies in $\{\psi_2=\zeta_2\}$ with $\psi_2$ nonconstant, so its density is $\le\frac34$.
- Otherwise $L_2$ is nonconstant and $\frac12(\mu_a+\mu_b)>\frac34$. So $\mu_a,\mu_b>\frac12$ and one of them, say $\mu_a$, is $>\frac34$.
- Proposition 1.3 is used here for phase functions on the flat $H_a$, which need not be an intersection of supports. This is legitimate: its density part uses only that $\psi$ is a phase function on a flat.
- A quadric constant on $\{\lambda=0\}$ equals $b+\lambda m$ with $m$ affine. Proof: take $\lambda=y_1$ and write $q-b=y_1m+r(y_2,\dots)$, where $r=(q-b)|_{y_1=0}\equiv0$. So $q_2$ is affine on $H_b$. Since $\mu_b>\frac12$, $q_2$ is constant there.
- Slip: "$L_3$ constant" should read "$L_3$ constant on $H_b$". An affine function constant on $H_a$ is $c+\epsilon\lambda$, which may differ between the halves. Only constancy on each half is used, so the argument stands.
- Then $f/\phi_1$ is constant on each half, and on each half it vanishes at the points of a nonempty fibre. Hence $f\equiv0$, a contradiction.

The hypothesis "pairwise non-proportional" is not needed for (a): with proportional pairs, $f$ reduces to at most two terms.

Attainment, recomputed.
- $Z\ni(1,1)$: $-\frac{1+i}2-\frac{1-i}2+1=0$.
- $Z\ni(-1,i)$: $-\frac{1+i}2+\frac{1-i}2+i=0$.
- On $y_1=0$: zeros where $y_2y_3=0$. On $y_1=1$: $\psi_2=-(-1)^{y_2y_3}=-1$ iff $y_2y_3=0$, and $\psi_3=i$.
- So the zero set is $\{y_2y_3=0\}$, of density $\frac34$, and $f(0,1,1)\ne0$.
- All three functions are full-support stabilizer states, pairwise non-proportional.
- Side consequence, not claimed by the object: $\delta_0$ on $\mathbb F_2^3$ (zero density $\frac78$) needs four full-support terms. With the tensor upper bound, $\operatorname{fs}(|0^3\rangle)=4$.

(b) If $f\equiv0$ and $\psi_2$ is nonconstant, both fibres are attained, and every point lies in one of them. Take $g=L_2$, or $L_3$ after a swap. Each half lies entirely in one fibre, so both ratios are constant on each half.
- The values $\beta_j/\alpha_j$ lie in $\mu_4$ and are pairwise distinct, since the ratios are nonconstant.
- Each $\alpha_j\mathbf 1_{g=0}+\beta_j\mathbf 1_{g=1}$ is $\alpha_ji^{eg}$, a phase function.
- Pauli-pair step: $X^v$ maps $\phi_1\mathbf 1_{g=0}$ to $\phi_1(\cdot+v)\mathbf 1_{g=1}$. By Lemma 1.1, $\phi_1(y+v)/\phi_1(y)$ is a constant times a character of $y$, which extends to some $Z^w$ on $\mathbb F_2^n$.
- So $t_0=\phi_1\mathbf 1_{g=0}$ and $t_1\propto Pt_0$ have disjoint supports. Their span has the six rays $t_0$, $t_1$, $t_0+\zeta t_1$ ($\zeta\in\mu_4$), which is the $k=0$ (Pauli pair) case of [[S0122]]. The $\phi_j$ are three of the four full-support rays. Correct.

(c) Each ratio is constant on the halves and nonconstant. So $\mathrm{Inv}$ is the kernel of the linear part of $g$, and $\rho_B=1$. With $B=A_{s_j}\cap A_{s_{j'}}$, Proposition 1.2(a) applies, and the hyperplane is nonzero iff $\dim B\ge2$. Correct. The card's "$\frac{20}{21}$ from [[S2385]] at $k=3$" is $1-3/63$; correct.

## 4 S34253, Proposition 1.8, S34255

**S34253: Correct**, with a novelty note.

(a) Warning. $f/\phi_1$ is a function of $(L_j,q_j)_{j\ge2}$, so $\{f\ne0\}$ is a union of nonempty fibres. Each fibre is cut out by $k-1$ affine and $k-1$ quadratic equations, of total degree $3(k-1)$. Warning's second theorem says a nonempty common zero set has at least $q^{D-\sum d_i}$ points; this is trivial when $\sum d_i\ge D$. Correct.

(b) NORM-BASED density form. Re-derived. Write $\langle\phi_{j_0},f\rangle_B=c_{j_0}|B|+\sum_{j\ne j_0}c_j\langle\phi_{j_0},\phi_j\rangle_B$. The left side has modulus at most $\theta|B|\cdot k|c_{j_0}|$. So $1-k\theta\le\sum_{j\ne j_0}\mathrm{ov}_B(j_0,j)$, some overlap is at least $\frac{1-k\theta}{k-1}$, and Lemma 1.1 turns this into $\rho\le2\log_2\frac{k-1}{1-k\theta}$, with $\mathrm{Inv}=\mathrm{rad}$ for that pair. Correct.

At $k=2$ this reproduces Proposition 1.3 exactly. Put $z=1-\theta$; then $2\log_2\frac1{1-2\theta}=2\log_2\frac1{2z-1}$, so the bound is sharp there.

(c) Flat form. Apply (b) on $B'$ with $\theta=0$. The proportional-class preamble is not needed, but it is harmless. Integrality gives $\rho\le\lfloor2\log_2(k-1)\rfloor$.

(d) Lift. Re-derived. Use the origin $y_0\in B'$ and Lemma 1.1 for $\psi$ on $F$. Then $R=\mathrm{Inv}(\psi|_{B'})=\{u\in V_{B'}:\chi(u)=1,\ \beta(u,\cdot)|_{V_{B'}}=0\}$. The linear map $u\mapsto\beta(u,\cdot)|_{V_F}$ sends $R$ into $\mathrm{ann}(V_{B'})\subseteq V_F^*$, which has dimension $c'$. Its kernel lies in $\mathrm{rad}\,\psi\cap\ker\chi=\mathrm{Inv}\,\psi$. So $\dim\mathrm{Inv}\,\psi\ge\dim B'-r-c'$. Correct.

Corollary 1.7. (c) gives a pair, and (d) applies with $c'=\dim(A_{s_j}\cap A_{s_{j'}})-\dim B'\le\Delta$. The density version follows from (b) and then (d). Sharpness at $k=2$: the hyperbolic quadric contains the flat $\{y_{h+1}=\dots=y_{2h}=0\}$ of dimension $h=\Delta$, and the bound gives $0$. Correct.

Novelty note on S34253. Both clauses (a) and (b) are already in [[S2385]], so the new content of the card is the $\rho$ reading of the overlaps and the lift (d), which produces global common stabilizers. The card's Description should say this.
- (a) is dominated by S2385: $\frac3{4^k-1}\ge2^{-3(k-1)}$ for all $k\ge1$, with equality only at $k=1$. The object says so.
- The density form (b) is the contrapositive of S2385's dispersed clause, $\Pr[f\ne0]\ge(1-\Sigma_{\mathrm{pair}})/s$, with $\Sigma_{\mathrm{pair}}$ the maximal row sum of overlaps. Theorem 1.6(b) uses the specific row $j_0$ of the largest coefficient, so it is a mild refinement. The object does not mention this overlap.

Comparison with S2385's $\frac3{4^k-1}$. It is consistent with every value proved here:
- $\frac14\ge\frac15$ at $k=2$;
- $\frac14\ge\frac1{21}$ at $k=3$;
- $\frac1{16}\ge\frac1{85}$ at $k=4$;
- $4^{-t}\ge3/(4^{2^t}-1)$ in general.

Route-file fix: the closing paragraph gives $\theta^*_4\in[\frac{15}{16},1-2^{-9}]$. With S2385 (all $L^*$ clauses checked by referee N79) the upper end is $\frac{84}{85}$.

**Proposition 1.8.**
(a) **Correct.** The identity $(-1)^{y_1y_2}+(-1)^{y_1+y_2}=2\delta_{00}$ checks at all four points. Its $t$-fold tensor power gives $2^t$ terms. Two distinct terms have a ratio that is a product, over blocks in disjoint variables, of $1$ or $(-1)^{y_1y_2+y_1+y_2}$, with at least one nonconstant factor. So the terms are pairwise non-proportional, and the zero density is $1-4^{-t}$.

(b) **Correct with fix.** The proof cites Lemma 1.4, but that lemma needs values in $\mu_4$. Here the $c_j\phi_j(y)$ are only unimodular, because the $c_j$ are arbitrary unit complex numbers. The conclusion is still true, by the rhombus argument. Suppose $a+b+c+d=0$ with all moduli $1$ and $\sigma=a+b\ne0$. Then $\{a,b\}$ and $\{-c,-d\}$ are both the intersection of the unit circle with the unit circle centred at $\sigma$, so $\{c,d\}=\{-a,-b\}$. If $\sigma=0$, the pairing is $\{1,2\},\{3,4\}$. Replace "(Lemma 1.4)" by this argument.

The example on $\mathbb F_2^2$ was rechecked at all four points. $E_{12}=E_{34}=\{y\ne00\}$, $E_{13}=E_{24}=\{y_1=0\}$, and $E_{14}=E_{23}=\{y_2(1+y_1)=0\}$, all as stated. Pairs $\{1,2\}$ and $\{1,4\}$ have $\rho=2=D$, so in (iii) "partly aligned" here means that nothing is shared.

(c) **Correct.** $2^{-3/2}>\frac13>2^{-2}$.

**S34255 (question): Correct as stated.** The facts in its Description were checked above.
- $C\ge2$ is needed: $1-\theta^*_{2^t}\le4^{-t}=k^{-2}$.
- "A yes implies $\operatorname{fs}(|0^n\rangle)\ge2^{n/C}$" holds. Full-support stabilizer states are exactly the $\kappa i^L(-1)^q$ on $\mathbb F_2^n$, and $\delta_0$ has nonzero density $2^{-n}$.
- The Description's "(2) ... cancels identically and, by [[S34253]], aligns two terms" overstates the conclusion. The conclusion is a shared group of dimension at least $\dim B_S-\Delta_S-2\log_2(k-1)$, not $\rho=0$; see Section 5.

## 5 S34254, S34256, Proposition 1.9

**S34254: Correct (statement).** The title and the Description overstate what is proved.

Proof, re-derived by double counting:
- $\mathrm{Stab}(s)$ has $2^n-2^{n-d_s}$ non-diagonal elements. Each is a signed Hermitian Pauli $\lambda Q$ with nonzero $X$-part, so it fixes at most $K-1$ elements of $T$ other than $s$.
- For $\langle s,s'\rangle\ne0$, [[S34250]](b),(c) give $N(s,s')=2^n|\langle s,s'\rangle|^2-2^{n-d_s-d_{s'}+D_F}$, and $D_F\le d_{s'}$.
- Summing gives the bound with $(|T|-1)2^{-d_s}$, slightly better than the stated $|T|2^{-d_s}$.
- The case of proportional elements of $T$ is consistent: they share everything and have overlap $1$.

Fix (title and Description, no statement change). The title "strong diversity *is* a row bound" and the phrases "is (up to the diagonal correction) pairwise-overlap data" (card) and "Strong diversity is, by Proposition 1.11, a row bound" (route file, 1.7 item 1) are false as equivalences. Only "implies" is proved.

Strong diversity is a statement about one Pauli shared by many terms. Pairwise overlaps record only the sizes $|\mathrm{Stab}(s)\cap\mathrm{Stab}(s')|=2^n|\langle s,s'\rangle|^2$, not which Paulis are shared, so they cannot detect a single Pauli common to many terms. Retitle: "strong diversity implies a row bound on squared overlaps".

Route file, Section 1.7 item 1. It is labelled PROVED, but "no combination of Proposition 1.9 with diversity alone can give W$_\epsilon$" is not a theorem. It is a heuristic resting on the round-21 remark in the brief, and it should be labelled SKETCH. Item 1's first sentence, that all rigidity conclusions here are pairwise, is a correct description of what the file proves.

**Proposition 1.9 (cell rigidity): Correct with fix.**

The main clause, re-derived:
- On $\mathcal C_S$ the only nonzero terms are those of $S$, so $f=\sum_{s\in S}c_ss$ equals $\psi$ there.
- The restriction of $f$ to $B_S$ is a $k$-term combination of phase functions with zero density at least $z_S$. So $z_S>\theta^*_k$ gives $f\equiv0$ on $B_S$, and $\psi=0$ on $\mathcal C_S$.
- Corollary 1.7 with $B'=B_S$ gives the stabilizer clause.
- The thresholds $\frac34$ ($k\le3$) and $1-2^{-3(k-1)}$ are right.
- At $k=2$ with $z_S>\frac12$: the zero density of $f$ on $B_S=A_s\cap A_{s'}$ is at least $z_S$, so Proposition 1.3 (i) or (iii) applies. Right.

The flat clause, "The same conclusion holds (Corollary 1.7) if the junk of $\mathcal C_S$ contains a flat $B'$", is false if "same conclusion" includes $f\equiv0$ on $B_S$ and no target point in the cell. Only the stabilizer clause follows.

Counterexample: $\mathbf 1_{\{x_1=1\}}=\frac12\mathbf 1-\frac12(-1)^{x_1}$ on $\mathbb F_2^n$, a $0/1$ target with $T=\{\mathbf 1,Z_1\mathbf 1\}$.
- The single cell has $B_S=\mathbb F_2^n$, and its junk is the flat $\{x_1=0\}$ of dimension $n-1$.
- But $f=\psi\not\equiv0$, and the cell holds all the target points.
- The stabilizer clause holds: $\Delta=1$ gives dimension at least $n-2$, and the true value is $n-1$ (the $X_j$, $j\ge2$).

**S34256: Correct (statement).** The Description overstates the general form.

Statement, re-derived:
- The junk points of $F$ are exactly the points of $F$ of weight $\ne3$. By hypothesis they lie in $\mathcal C_{\{s,s'\}}$, so $c_ss+c_{s'}s'$ vanishes there.
- Information-set count: projecting to an information set $I$ of $V_F$ is a bijection $F\to\mathbb F_2^I$. Weight-3 points go to patterns of weight $\le3$, so there are at most $\sum_{j\le3}\binom{D_F}j$ of them.
- At $D_F=10$ this is $176<256$. The ratio to $2^{D_F}$ decreases, since $S(D+1)=S(D)+\sum_{j\le2}\binom Dj<2S(D)$. At $D_F=9$ the count is $130>128$, so $10$ is the right cut-off for this argument.
- So $z>\frac34$, Proposition 1.3(i) applies, $\rho=0$, and Proposition 1.2(a),(b) give the counts.
- "Simple junk" clause: junk of multiplicity $1$ is impossible, so multiplicity exactly $2$ means $T_x=\{s,s'\}$. Right.

Fix (Description, two points).
1. "a cell of $k$ terms whose junk ... contains a large flat, cancels identically" is false by the counterexample above. Replace with: "...or whose junk contains a flat $B'$ with $\dim B'>\Delta+2\log_2(k-1)$, gives two terms a common non-diagonal stabilizer (identical cancellation on $B_S$ is not claimed)".
2. "aligns a pair" is wrong at $k=3$. An identically cancelling three-term cell has $\rho_{B_S}=1$ for every pair (Theorem 1.5(c)), not $\rho=0$. Replace with "gives a pair a common stabilizer group with $X$-parts of dimension $\ge\dim B_S-\Delta_S-2\log_2(k-1)$".

The same correction applies to the route-file heading "Dense or flat-rich cells cancel aligned" and to S34255, Description item (2). The corrected cell-rigidity statement is carded as S34490 in `cards-60/`.

## 6 Minor points (no verdict change)

- Theorem 1.5(b) says the three restrictions are "three of the four full-support rays" of a Pauli-pair span. This matches [[S0122]]: there $k=0$ gives 6 rays, namely $t_0$, $t_1$ and the four rays $t_0+\zeta t_1$.
- Section 1.4, Remark (2): "cancellation on a flat says nothing about global stabilizers" is too strong. Its own example $s,Z_1s$ shares a codimension-1 group. The point being made is the loss $c'$ in the lift.
- Section 1.6, the bullet "a flat of more than half the dimension of the pairwise intersections (plus $2\log_2(k-1)$)" is ambiguous. Corollary 1.7 needs $\dim B'>\frac12\big(\max\dim(A_s\cap A_{s'})+2\log_2(k-1)\big)$.

## Hand-back

Referee 60 on line 52 (cancellation rigidity). Everything was re-derived by hand. All seven card statements are correct. One route-file clause is wrong; that is Proposition 1.9's flat clause, which the S34256 Description repeats.
- S34250 Correct. I re-derived Lemma 1.1 (radical, the character, the Gauss sum) and Proposition 1.2. The two counts agree with $|\langle s,s'\rangle|^2=|\mathrm{Stab}\cap\mathrm{Stab}'|/2^n$. The tile has $\rho=6$. Description fix: the "polar form of $\psi$" in (c) must be $\beta=\lambda\otimes\lambda+B_q$, including the $i^L$ part. Read as $B_q$ alone, (c) fails for $|+\rangle,|{+i}\rangle$.
- S34251 Correct, with the spectrum $1$, $\le\frac12$, $\frac12+2^{-h-1}$ and the sharp threshold. Route-file fixes: the odd-$D_F$ sharpness needs a witness, $(-1)^{q+y_{2h+1}}$. "Full-rank ratio" for S34132 fails at $n\equiv2\pmod4$, where $X^{\otimes n}$ is shared. Lemma 1.4 Correct.
- S34252 Correct: the threshold $\frac34$, the attaining example (recomputed), the Pauli-pair type (matches S0122's 6 rays) and $\rho=1$ for every pair. A slip: "$L_3$ constant" should read "constant on $H_b$". Side remark: $\operatorname{fs}(|0^3\rangle)=4$.
- S34253 Correct: the Warning bound, the NORM-BASED $\rho\le2\log_2\frac{k-1}{1-k\theta}$ (sharp at $k=2$) and the lift (d). Novelty: (a) is dominated by S2385's $\frac3{4^k-1}$. (b) is the contrapositive of S2385's dispersed clause $\Pr\ge(1-\Sigma_{\mathrm{pair}})/s$, so what is new is the $\rho$ reading and the lift. With S2385, $\theta^*_4\le\frac{84}{85}$, not $1-2^{-9}$.
- Proposition 1.8: (a) Correct ($\theta^*_{2^t}\ge1-4^{-t}$). (b) Correct with fix: Lemma 1.4 needs $\mu_4$ values, but here the $c_j\phi_j(y)$ are only unimodular; use the rhombus argument instead. (c) Correct ($\rho\le3$).
- S34255 Correct as a question; its facts and the implication to $\operatorname{fs}(|0^n\rangle)\ge2^{n/C}$ check out. "Aligns two terms" in item (2) overstates.
- S34254 Correct as stated. Title and Description fix: diversity *implies* a row bound; it is not pairwise-overlap data. Section 1.7 item 1 ("no combination ... can give W$_\epsilon$") should be labelled SKETCH, not PROVED.
- Proposition 1.9: Correct with fix. The dense-junk clause is right. The flat clause gives only the stabilizer conclusion: $\frac12\mathbf 1-\frac12(-1)^{x_1}=\mathbf 1_{x_1=1}$ has a junk hyperplane and no identical cancellation.
- S34256 Correct as stated ($D_F\ge10$ cut-off checked; $D_F=9$ fails the count). Description fix: drop "contains a large flat, cancels identically". Also "aligns a pair" is wrong at $k=3$, where $\rho=1$.
- Fix card: S34490 (cards-60), the corrected cell-rigidity statement. S34491–S34519 unused.
