# Round 61, line 01: formulation and small cases

Status: DONE (2026-11-23). GAIN$_\eta$, GAIN$_\infty$ and the lossy LGAIN are carded and restatement-checked, with PROVED reductions LGAIN ⇒ FSW and an honest scope. Small cases, PROVED by hand: $\mathrm{fs}(W_3)=4$ (new), so $G(1..4)=2,1,2,1$, and the ball costs exactly a point, $\beta(n)=Q(n-1)$, for $n\le5$. S4484 at $k=1$ blocks nothing in the window, and the gain lives on weights $\ge5$. No lever for $G\to\infty$, and no exponent moved. Cards S39900–S39909.

## 0 Inputs read

- `attacks/round61-gain/00-brief.md` (all).
- `attacks/round60-skeleton-uncertainty/README.md` (all, including Outcome); `06-referee-01.md` (all); `11-referee-06-cards.md` (all); `04-embedding-adversary.md` (§0 notation and Hand-back).
- Cards in full: S39600, S39601 (`cards-06/`), S39526 (`cards-04/`); ledger S0039, S4481, S4483, S4484, S4485, S4522, S4523, S4532, S38645, `ledger/TEMPLATE.md`, `ledger/README.md` (protocol part).
- INDEX rows: S0001–S0052, S4452–S4541, S38606–S38981.
- `attacks/round39-fullsupport/L04-note.md` §0–§1 (conventions (P1)–(P3), the three-bit splitting S4480).
- `ledger/FRONTIER.md`: not read (its lines exceed the reader's chunk limit); the brief's §1–§2 stands in for it.
- Not read: `writeup/dicke-proxy/`, `attacks/dicke-program/`. No Bash, Glob, Grep, web, code or numerics. All small cases below are hand calculations.

Notation. $Q(n)=\mathrm{fs}(|0^n\rangle)$ with $\mathbb Z_4$ phases $i^{a(x)}$, $a(x)=\sum_il_ix_i+2\sum_{i<j}b_{ij}x_ix_j$ ($l_i\in\mathbb Z_4$, $b_{ij}\in\{0,1\}$), times a scalar (S4522, S0039; $Q=E$). $O\subseteq\mathbb F_2^m$ the odd strings, $E$ the even strings. $B_n=\mathbf 1[|y|\le1]$ on $\mathbb F_2^n$ (the radius-1 ball), $\beta(n)=\mathrm{fs}(B_n)$, $B_0=1$. $G(m)=\mathrm{fs}(W_m)/Q(m-1)$; $\rho(n)=\beta(n)/Q(n-1)$, so line 04's $\rho_1(m)$ is $\rho(m-1)$. $f_4=\mathbf 1[|x|\equiv1\bmod4]$ (S38645). Translation rule (L04 (P2)): $\phi(x\oplus u)=\phi(x)\phi(u)(-1)^{x^TAu}$.

<!-- INPUTS-END -->

## 1 Claims

### 1.1 Formulation (definitions; three OPEN conjectures)

Definition (S39900). For $m\ge1$ and $1\le d\le m$: $G_d(m)=\mathrm{fs}(W_m)/Q(m-d)$, $G=G_1$; the ball rank $\beta(n)=\mathrm{fs}(B_n)$ and ball ratio $\rho(n)=\beta(n)/Q(n-1)$ ($n\ge1$). Since $Q$ is nondecreasing (S4483), $G_d(m)$ is nondecreasing in $d$.

Three conjectures, from strongest to weakest in the gain they ask for:
- **GAIN$_\eta$ (S39901, OPEN).** There is $\eta>0$ with $G(m)\ge m^\eta$ for all large $m$.
- **LGAIN$_{\eta,c}$ (S39903, OPEN), the lossy form.** There are $\eta>0$ and $c\in(0,1)$ with $\mathrm{fs}(W_m)\ge m^\eta\,Q(\lceil cm\rceil)$ for all large $m$. By monotonicity of $Q$ this is the weakest member of the family "$\mathrm{fs}(W_m)\ge m^\eta Q(m-d(m))$ with $d(m)\le(1-c)m$" of the brief.
- **GAIN$_\infty$ (S39902, OPEN).** $G(m)\to\infty$.

GAIN$_\eta$ implies the other two (S39904). LGAIN and GAIN$_\infty$ are incomparable as stated: LGAIN allows $G(m)$ bounded if $Q(m-1)\ge m^\eta Q(cm)$, and GAIN$_\infty$ allows $G$ to grow like $\log\log m$.

<!-- C11-END -->

### 1.2 Reductions to FSW, and the honest scope (PROVED)

Fact used: by S2303(3) (derivation of referee 11, §1.1(e)), $Q(\ell)\ge\ell^2/(288\log_2\ell+144)$ for $\ell\ge2$.

**(a) GAIN$_\eta$ ⇒ LGAIN$_{\eta,c}$ for every $c\in(0,1)$, and GAIN$_\eta$ ⇒ GAIN$_\infty$ (S39904).** For $m>1/(1-c)$, $\lceil cm\rceil\le m-1$, so $Q(m-1)\ge Q(\lceil cm\rceil)$.

**(b) LGAIN$_{\eta,c}$ ⇒ FSW$_\epsilon$ for every $\epsilon<\eta$ (S39905).** With $\ell=\lceil cm\rceil\in[cm,m]$: $\mathrm{fs}(W_m)\ge m^\eta\ell^2/(288\log_2\ell+144)\ge c^2m^{2+\eta}/(288\log_2m+144)$, which exceeds $m^{2+\epsilon}$ for large $m$.

**(c) Bounded gaps suffice (S39905).** $\mathrm{fs}(W_m)$ is nondecreasing in $m$: restricting to $x_m=0$ gives $W_{m-1}$, and phases restrict to phases. So if the LGAIN inequality holds only along $m_1<m_2<\dots$ with $m_{k+1}\le Cm_k$, then for $m_k\le m<m_{k+1}$: $\mathrm{fs}(W_m)\ge\mathrm{fs}(W_{m_k})\ge C^{-2-\eta}c^2m^{2+\eta}/(288\log_2m+144)$, and FSW$_\epsilon$ follows for $\epsilon<\eta$. An infinitely-often form with unbounded gaps does not give FSW as stated ("all large $m$").

**(d) What GAIN$_\infty$ gives.** $\mathrm{fs}(W_m)\ge G(m)(m-1)^2/(288\log_2m+144)$. So GAIN$_\infty$ gives $\mathrm{fs}(W_m)=\omega(m^2/\log m)$, and $G(m)\ge K\log_2m$ eventually gives $\mathrm{fs}(W_m)\ge(K/288-o(1))m^2$. Neither is FSW, and no reduction in rounds 60–61 uses a sub-polynomial gain.

**(e) Dichotomy (arithmetic).** $\mathrm{fs}(W_m)=G(m)Q(m-1)$ for every $m$. Hence:
- AND$_{2+\epsilon}$ ($Q(n)\ge n^{2+\epsilon}$ for large $n$) gives FSW$_{\epsilon-o(1)}$ whatever $G$ does (S39601(d)).
- If $G(m)\le m^{o(1)}$, then FSW$_\epsilon$ is equivalent to $Q(m-1)\ge m^{2+\epsilon-o(1)}$: FSW is the AND bound on $m-1$ bits.
- If $Q(n)\le n^{2+o(1)}$, then FSW$_\epsilon$ is equivalent to $G(m)\ge m^{\epsilon-o(1)}$: FSW is GAIN.
So the gain matters exactly in the world where AND fails, and there it is the whole content of FSW. In that world $\mathrm{fs}(W_m)\le(\lfloor m/2\rfloor+2)Q(m-1)\le m^{3+o(1)}$ (S39601(a)), so there FSW$_\epsilon$ is possible only for $\epsilon\le1$.

**(f) Scope.**
- FSW is a statement about one block. It bounds no stabilizer rank ($\chi(W_m)=\lceil m/2\rceil$, S0030) and does not give S0023 alone.
- With the single-block compression S39751$_a$, $a<\epsilon'$, FSW$_{\epsilon'}$ gives TG$'$ (S39752), hence S0023 (S38191). So LGAIN$_{\eta,c}$ ∧ S39751$_a$ with $a<\eta$ gives TG$'$. Given FSW, S39751 is equivalent to TG$'$ (round 60 referee 11), so the gain line supplies only the uncertainty half.
- On every decomposition of $W_m\otimes\Psi$ the shape certificate exceeds the AND certificate by at most $m+1$ (S39753). One power of $m$ is more than the goal needs, so GAIN is not void, but it can never be worth more than one power.
- What GAIN$_\eta$ would be on its own: the first superquadratic full-support lower bound for a Dicke state (round 39's question at $k=1$, first carded as S39600). I did not check whether some other explicit function already has a superquadratic $\mathrm{fs}$ bound.

<!-- C12-END -->

### 1.3 Ball form, splitting and regularity (PROVED; S39906)

**(a) Ball form.** In the coordinates $y=(x_1,\dots,x_{m-1})$ of $O$ ($x_m=1+\sum y_i$), $W_m|_O=B_{m-1}$: $e_i\mapsto e_i$ for $i<m$, $e_m\mapsto0$, an odd $x$ with $x_m=0$ has $|y|=|x|$, and one with $x_m=1$, $x\ne e_m$, has $|y|=|x|-1\ge2$. Phases on $O$ are the $\mathbb Z_4$ phases in $y$ (S39401). So $F_1(m)=\beta(m-1)$, and S39601(b) reads $\beta(m-1)\le\mathrm{fs}(W_m)\le2\beta(m-1)$. With $Q(m-2)\le Q(m-1)\le2Q(m-2)$: $\frac12\rho(m-1)\le G(m)\le2\rho(m-1)$ (referee 11's $\frac12\rho_1\le G\le2\rho_1$). Hence GAIN$_\eta$ ⇒ $\rho(n)\ge n^\eta/2$ for large $n$, and $\rho(n)\ge n^\eta$ for large $n$ ⇒ GAIN$_{\eta'}$ for every $\eta'<\eta$. The linear hyperplane $\{\sum_iy_i=0\}$ meets $B_n$ only in $0$, so $\beta(n)\ge Q(n-1)$, i.e. $\rho\ge1$.

**(b) Splitting.** S4480's Theorem 1(2) (L04 note §1): with $x=(a,b,c,z)$, $y=a\oplus b\oplus c$, $q=ab\oplus ac\oplus bc$, $\pi(x)=(y,z)$, one has $|x|=|\pi(x)|+2q$ and
$$\mathbf 1^n_w=\tfrac12\Omega_+(\mathbf 1^{n-2}_w+\mathbf 1^{n-2}_{w-2})+\tfrac12\Omega_-(\mathbf 1^{n-2}_w-\mathbf 1^{n-2}_{w-2}),\qquad\Omega_\pm g=(\pm1)^q\,g\circ\pi .$$
At $w=0$ and $w=1$ the second layer is $0$, so $\delta_0^{(n)}=\Omega\delta_0^{(n-2)}$, $W_n=\Omega W_{n-2}$ and $B_n=\Omega B_{n-2}$ with $\Omega=\frac12(\Omega_++\Omega_-)$. $\Omega_\pm$ map phases to phases (L04 (P3)). Hence, for $n\ge3$,
$$\mathrm{fs}(W_n)\le2\,\mathrm{fs}(W_{n-2}),\qquad\beta(n)\le2\beta(n-2),\qquad\beta(n)\le2^{\lfloor n/2\rfloor}.$$
(Direct check for the ball: $|x|\le1$ iff $q=0$ and $|\pi(x)|\le1$.) The last bound uses $\beta(1)=1$, $\beta(2)=2$. Note $2^{\lfloor n/2\rfloor}$ is the tower bound for $Q(n-1)$: the ball on $n$ bits never costs more than the tower costs for the point on $n-1$ bits.

**(c) Regularity of $G$ and $\rho$.** $\mathrm{fs}(W_m)$ and $\beta(n)$ are nondecreasing (restrict to $x_m=0$, resp. $y_n=0$), and $Q(k)\le Q(1)Q(k-1)=2Q(k-1)$. Hence
$$G(m)\ge G(m-1)\frac{Q(m-2)}{Q(m-1)}\ge\tfrac12G(m-1),\qquad G(m)\le2G(m-2)\frac{Q(m-3)}{Q(m-1)}\le2G(m-2),$$
and the same two inequalities for $\rho$. READING (not a claim): the splitting $\Omega$ lifts point, $W$ and ball decompositions together at the same factor 2, so it is ratio-neutral against the tower ($Q(n)\le2Q(n-2)$). Any change of $G$ along $\Omega$-lifts comes from $Q$ growing slower than the tower, as after $n=6$ (S4532).

<!-- C13-END -->

### 1.4 Small cases (PROVED by hand; S39907)

**Theorem.** $\mathrm{fs}(W_3)=4$. Hence $G(3)=\mathrm{fs}(W_3)/Q(2)=2$.

Upper bound: $W_3=f_4$ on 3 bits, $\mathrm{fs}(f_4)\le4$ (S38645(a)); or S4481(3).

**Lemma A (phases on $\mathbb F_2^3$).** $a:\mathbb F_2^3\to\mathbb Z_4$ with $a(0)=0$ is of the form $\sum_il_ix_i+2\sum_{i<j}b_{ij}x_ix_j$ iff
- (C1) $a(e_i+e_j)\equiv a(e_i)+a(e_j)\pmod2$ for all $i<j$, and
- (C2) $a(111)\equiv\sum_{i<j}a(e_i+e_j)-\sum_ia(e_i)\pmod4$.

*Proof.* For such $a$: $a(e_i)=l_i$, $a(e_i+e_j)=l_i+l_j+2b_{ij}$, and $a(111)=\sum l+2\sum b=\sum l+\sum_{i<j}(a(e_i+e_j)-l_i-l_j)$, which is (C2) since $\sum_{i<j}(l_i+l_j)=2\sum l$. Conversely, (C1) makes $b_{ij}:=\frac12(a(e_i+e_j)-l_i-l_j)\in\mathbb Z_2$ well defined, and (C2) gives agreement at $111$. $\square$ ((C2) is the vanishing third difference used in S4522.)

**Normalization.** For $\alpha\in\mu_4^3$ let $T_\alpha=\sum_i\alpha_i\delta_{e_i}$. Multiplication by the phase $i^{k\cdot x}$ permutes phases and maps $T_\alpha$ to $T_{(i^{k_i}\alpha_i)}$, so all $T_\alpha$ have the same $\mathrm{fs}$. Suppose $W_3=\sum_{j\le3}c_j\varphi_j$ with $\varphi_j$ pairwise non-proportional and all $c_j\ne0$ (otherwise there are at most two terms). Dividing by $\varphi_1$ (a phase) gives $c_1+c_2\psi_2+c_3\psi_3=T_\alpha$, where $\psi_j=i^{a_j}$, $a_j(0)=0$ (scalars moved into $c_j$), $\psi_2,\psi_3\ne1$, $\psi_2\ne\psi_3$, and $\alpha$ is a scalar times an element of $\mu_4^3$. Write $Z=\{0,e_1+e_2,e_1+e_3,e_2+e_3,111\}$, the zero set of $T_\alpha$, and $l_i=a_2(e_i)$, $l'_i=a_3(e_i)$, $\rho_j=\psi_j(e_i)$ at a unit (in this proof only; not the ball ratio $\rho(n)$).

**Two circles.** For $x\in Z$: $c_2\psi_2(x)+c_3\psi_3(x)=-c_1\ne0$. The unit circle and the circle $|c_2u+c_1|=|c_3|$ are distinct (they coincide only if $c_1=0$), so $u=\psi_2(x)$ takes at most two values on $Z$, and each determines $\psi_3(x)$. As $(\psi_2,\psi_3)(0)=(1,1)$, there are $S\ni0$ and $(u,v)\ne(1,1)$ with $(\psi_2,\psi_3)=(1,1)$ on $S$ and $=(u,v)$ on $Z\setminus S$.

**Case A: $S=Z$.** Lemma A with $a\equiv0$ on $Z$: (C1) makes the $l_i$ of one parity and (C2) gives $\sum l_i\equiv0$ (mod 4). Odd $l_i$ have odd sum; so $l_i\in\{0,2\}$ with an even number of 2's. The phases equal to 1 on $Z$ are $1$ and $\varrho_k=(-1)^{(x_i+x_j)(1+x_k)}$, $\{i,j,k\}=\{1,2,3\}$ ($-1$ at $e_i,e_j$, $+1$ at $e_k$). Up to relabelling $(\psi_2,\psi_3)=(\varrho_1,\varrho_2)$, and with $c_1+c_2+c_3=0$ the unit values are $(\alpha_1,\alpha_2,\alpha_3)=(-2c_3,-2c_2,2c_1)$. Their ratios lie in $\mu_4$, so $c_3/c_2,c_1/c_2\in\mu_4$ and $1+\zeta+\zeta'=0$ with $\zeta,\zeta'\in\mu_4$. That is impossible: $|1+\zeta|\in\{0,\sqrt2,2\}$.

**Fewer terms.** With two terms, $c_1+c_2\psi_2=T_\alpha$ forces $\psi_2\equiv1$ on $Z$, so $\psi_2\in\{1,\varrho_1,\varrho_2,\varrho_3\}$, $c_1=-c_2$, and $\alpha_i=c_2(\psi_2(e_i)-1)$ vanishes at some unit. One term has no zeros.

<!-- C14a-END -->

**Case B: $S\ne Z$.** From $x=0$ and a point of $Z\setminus S$: $c_1+c_2+c_3=0=c_1+c_2u+c_3v$. If $u=1$ then $c_3=0$; if $v=1$ then $c_2=0$; if $u=v$ then $c_1=0$. So $u\ne v$ in $\{i,-1,-i\}$. Swapping labels 2, 3 and complex conjugation (which keeps phases, and maps $T_\alpha$ to $T_{\bar\alpha}$) reduce to $(u,v)=(i,-1)$ and $(u,v)=(i,-i)$. Put $P=|(Z\setminus S)\cap\{e_i+e_j\}|$, $\epsilon=[111\notin S]$, $k=\#\{i:l_i\text{ odd}\}$. Since $a_2=1$ on $Z\setminus S$ and $0$ on $S$, (C1) for $a_2$ says $l_i+l_j$ is odd exactly for the pairs in $Z\setminus S$, so $P=k(3-k)$ (even). (C2) for $a_2$: $\sum_il_i\equiv P-\epsilon\pmod4$. All unit values $c_1+c_2\rho_2+c_3\rho_3$ must be nonzero with ratios in $\mu_4$, in particular of equal modulus.

*$(u,v)=(i,-1)$.* Then $c_1:c_2:c_3=-\frac{1+i}2:1:\frac{i-1}2$, and the unit value is $c_2(\rho_2+\kappa(\rho_3))$ with $\kappa(1)=-1$, $\kappa(-1)=-i$, $\kappa(i)=-(1+i)$, $\kappa(-i)=0$. The values by modulus:
- modulus 1: $\rho_3=-i$ (any $\rho_2$), or $\rho_3=i$, $\rho_2\in\{1,i\}$; modulus $\sqrt5$: $\rho_3=i$, $\rho_2\in\{-1,-i\}$;
- modulus $\sqrt2$: $(\rho_2,\rho_3)\in\{(\pm i,1),(\pm1,-1)\}$; modulus 2: $(\rho_2,\rho_3)\in\{(-1,1),(-i,-1)\}$; all others are 0.

In the first two classes every $l'_i$ is odd. But $a_3\in\{0,2\}$ on $Z$, so (C2) for $a_3$ makes $\sum l'_i$ even. Contradiction. In the last two classes $l'_i\in\{0,2\}$, and (C2) for $a_3$ gives $\#\{i:\rho_3(e_i)=-1\}\equiv P-\epsilon\equiv\epsilon\pmod2$, while (C2) for $a_2$ mod 2 gives $k\equiv\epsilon$.
- $\sqrt2$ class: $l_i$ is odd iff $\rho_3(e_i)=1$, so $\#\{\rho_3=-1\}=3-k$, and $3-k\equiv k$ is impossible.
- 2 class: $l_i=3$ if $\rho_3(e_i)=-1$, else $l_i=2$. So $\sum l=6+k$, and (C2) needs $6+k\equiv k(3-k)-\epsilon\pmod4$ with $\epsilon\equiv k$. For $k=0,1,2,3$: $2\not\equiv0$, $3\not\equiv1$, $0\not\equiv2$, $1\not\equiv3$.

*$(u,v)=(i,-i)$.* Then $c_1:c_2:c_3=-(1+i):1:i$, and the unit value is $c_2(i^{l}+i^{l'+1}-(1+i))$. (C2) for $a_3$ ($a_3\in\{0,3\}$ on $Z$): $\sum l'\equiv3(P-\epsilon)$. Adding (C2) for $a_2$: $\sum_i(l_i+l'_i)\equiv0\pmod4$. The 16 pairs $(l,l')$ by modulus of the value:
- $\sqrt2$: $(0,1),(0,3),(1,0),(1,2),(2,3),(3,0)$; all have $l+l'$ odd, so the sum over three units is odd.
- 2: $(0,2),(1,1),(2,0),(3,3)$; all have $l+l'\equiv2$, so the sum is $\equiv2$.
- $\sqrt{10}$: $(2,1)$ with value $-3-i$ and $(3,2)$ with value $-1-3i$; their ratio is not in $\mu_4$, so all units share one type and the sum is $9$ or $15$, i.e. odd.
- $2\sqrt2$: $(2,2),(3,1)$, value $-2-2i$. Then $l_i=3$ iff $l_i$ is odd, so $\sum l=6+k$. As before, (C2) for $a_2$ needs $6+k\equiv k(3-k)-\epsilon$, which fails for every $k$ and every $\epsilon\in\{0,1\}$ ($k=0$: $2$ vs $\{0,3\}$; $k=1$: $3$ vs $\{2,1\}$; $k=2$: $0$ vs $\{2,1\}$; $k=3$: $1$ vs $\{0,3\}$).
- 0: $(0,0),(1,3)$, excluded.

So no three phases span $W_3$, and $\mathrm{fs}(W_3)=4$. $\square$

<!-- C14b-END -->

**Ball values.** $\beta(n)=Q(n-1)$ for $1\le n\le5$, with values $1,2,2,4,4$. Lower bounds from §1.3(a). Upper bounds: $B_1=1$; $B_2=\frac12(1+(-1)^{y_1y_2})$; $B_3=\frac12(1+(-1)^{e_2(y)})$, since $\binom{|y|}2$ is even iff $|y|\le1$ when $|y|\le3$; then $\beta(4)\le2\beta(2)=4$ and $\beta(5)\le2\beta(3)=4$ by §1.3(b). Explicitly $B_4=\frac14(1+(-1)^q)(1+(-1)^{(a+b+c)z})$ with $q=ab+ac+bc$ (checked at all weight classes). So $\rho(n)=1$ for $n\le5$, i.e. line 04's $\rho_1(m)=1$ for $2\le m\le6$ (extending referee 07's $\rho_1(3)=\rho_1(4)=1$).

**Table** (sources: $Q$ from S4485, S4522, S4523, S4532; $\mathrm{fs}(W_4)=4$ from S4485; the rest from this section and §1.3).

| $m$ | $Q(m-1)$ | $\mathrm{fs}(W_m)$ | $G(m)$ | $\beta(m-1)$ | $\rho(m-1)$ |
|---|---|---|---|---|---|
| 1 | 1 | 2 | 2 | 1 | – |
| 2 | 2 | 2 | 1 | 1 | 1 |
| 3 | 2 | **4** | **2** | 2 | 1 |
| 4 | 4 | 4 | 1 | 2 | 1 |
| 5 | 4 | $[4,8]$ | $[1,2]$ | **4** | **1** |
| 6 | $[5,7]$ | $[5,8]$ | $[1,\frac85]$ | **4** | **1** |
| 7 | $[5,7]$ | $[5,16]$ | $[1,\frac{16}5]$ | $[5,8]$ | $[1,\frac85]$ |

Bold entries are new here. The bounds: $\mathrm{fs}(W_5)\le2\beta(4)=8$, $\mathrm{fs}(W_6)\le2\beta(5)=8$, $\mathrm{fs}(W_7)\le2\,\mathrm{fs}(W_5)\le16$, $\beta(6)\le2\beta(4)=8$; lower bounds by pinning ($Q(4)=4$, $Q(5)\ge5$, $Q(6)\ge Q(5)$) and monotonicity. ($m=1$ is outside S39601's range; $W_1=\delta_1$, $Q(0)=1$.)

**Pattern (PROVED for the listed $m$).** $\mathrm{fs}(W_m)=2\beta(m-1)=2Q(m-2)$ for $m=2,3,4$, so in this range $G(m)=2Q(m-2)/Q(m-1)$, which alternates $1,2,1$ with the steps of the tower $Q=1,2,2,4,4$. The only value $G>1$ at $m\ge2$, namely $G(3)=2$, is the parity factor of S39601(b) ($\mathrm{fs}(W_3)=2\beta(2)$) on top of a ball that costs exactly a point ($\rho=1$). The ball normalization shows **no gain at all for $n\le5$**.

<!-- C14-END -->

### 1.5 Calibration: S4484 and the mod-4 wall (PROVED; S39908)

**(a) Exactly what S4484 blocks at $k=1$.** Put $g=\mathrm{fs}(W_m)/Q(m)$, so $\frac12G(m)\le g\le G(m)$ ($Q(m-1)\le Q(m)\le2Q(m-1)$).
- Clause 1 gives $g\le\chi(W_m)=\lceil m/2\rceil$, i.e. $G(m)\le2\lceil m/2\rceil$. For $m\ge4$ this is no stronger than S39601(a), $G(m)\le\lfloor m/2\rfloor+2$.
- Clause 2 gives $G(m)\le\frac32\,2^{\lceil m/2\rceil}/Q(m-1)$. This is S4481(3) divided by $Q(m-1)$. With S4532 ($Q(m-1)\le7^{\lceil(m-1)/6\rceil}$) the right side is at least $2^{(\frac12-\frac{\log_27}6)m-O(1)}\ge2^{0.03m-O(1)}$, which exceeds $\lfloor m/2\rfloor+2$ for large $m$.
- Clause 3 ($m$ even) is additive and follows from S4481(3).

So at $k=1$, S4484 excludes only gains that S39601(a) already excludes, and puts no constraint on $G(m)\in[1,\lfloor m/2\rfloor+2]$. As a method barrier it says: a direct-sum proof of $\mathrm{fs}(W_m)\ge gQ(m)$ reproves $\chi(W_m)\ge g$. Since $\chi(W_m)=\lceil m/2\rceil$ is known, that costs nothing. Consequences for the line:
- GAIN$_\eta$ is false for $\eta>1$, so the range is $\eta\in(0,1]$.
- An argument that charges the $m$ isolated point problems (one per unit, S39601(a)) to **disjoint** sets of phases would give $G\ge m$. That is false for $m\ge5$. Pair terms serve two units each, so any direct-sum count must allow at least pairwise sharing.

**(b) The mod-4 wall.**
- For $m\le4$, $W_m=f_4$, so $\mathrm{fs}(W_m)\le4$. This is the whole reason for $G(4)=1$.
- Symmetric phases are exactly $i^{\ell|x|}(-1)^{b\binom{|x|}2}$ (L04 §0), functions of $|x|\bmod4$. For $m\ge5$, $W_m$ is not such a function (weights 1 and 5), so **no decomposition of $W_m$, $m\ge5$, uses only symmetric phases**. This is the full-support case, PROVED here, of S38645's SKETCH.
- A lower bound on $\mathrm{fs}(g)$ valid for every $g$ that agrees with $W_m$ on weights $\le4$ is at most $\mathrm{fs}(f_4)\le4<Q(m-1)$ for $m\ge6$. So such arguments do not even reach the pinning bound. The pinning hyperplane $H=\{x_2+\dots+x_m=0\}$ does contain weight-5 points for $m\ge5$.
- **Heavy-part form.** Let $h_m=f_4-W_m=\mathbf 1[|x|\equiv1\ (4),\ |x|\ge5]$. Subadditivity gives $|\mathrm{fs}(W_m)-\mathrm{fs}(h_m)|\le4$. So GAIN$_\eta$ holds iff $\mathrm{fs}(h_m)\ge m^{\eta-o(1)}Q(m-1)$: the whole gain lives on the weights $5,9,13,\dots$
- **Ball analogue.** $B_n$ agrees with $\frac12(1+(-1)^{e_2})$ (two phases) on weights $\le3$, and they differ exactly on $\{|y|\ge4,\ |y|\equiv0,1\ (4)\}$. So a lower bound on $\beta(n)$ beyond 2 must read weight $\ge4$. The identities $B_2,B_3=\frac12(1+(-1)^{e_2})$ are this coincidence, and $\beta(4),\beta(5)$ are their $\Omega$-lifts (§1.3(b)).

**(c) Every claim of this report against (a) and (b).**
- §1.1: GAIN$_\eta$, LGAIN and GAIN$_\infty$ are asymptotic. They are consistent with S4484 for $\eta\le1$, and the small values are no evidence for or against them.
- §1.2: arithmetic, no calibration issue.
- §1.3: the splitting identities hold for every target layer, including $f_4$-type functions. They are upper bounds only.
- §1.4: $\mathrm{fs}(W_3)=4$ uses the value at $111$ (weight 3) through (C2). On 3 bits $W_3=f_4$, so the bound is about $f_4$ too, consistently ($\mathrm{fs}(f_4)\le4$ is attained there). $G(3)=2\le\min\{2\lceil3/2\rceil,\frac32\cdot2^2/Q(2)\}=3$; $G(4)=1$.

<!-- C15-END -->

### 1.6 Labels

- PROVED: §1.2(a)–(e) (S39904, S39905); §1.3(a)–(c) (S39906); §1.4 $\mathrm{fs}(W_3)=4$, $\beta(n)=Q(n-1)$ for $n\le5$, the table and the pattern for $m\le4$ (S39907); §1.5(a), (b) (S39908).
- OPEN: GAIN$_\eta$ (S39901), GAIN$_\infty$ (S39902), LGAIN$_{\eta,c}$ (S39903), Question BALL (S39909, §2).
- READING / SKETCH: the ratio-neutrality reading in §1.3(c); "small values are no evidence either way" (§1.4, §2). No claim is NORM-BASED.
- Novelty: $\mathrm{fs}(W_3)=4$ and $\beta(4)=\beta(5)=4$ are not on any card whose INDEX title I read (S4452–S4541, round 60 cards). S4481(4) gives $S_{\mathrm{fs}}(3)=4$ for the whole symmetric span, which does not decide $\mathrm{fs}(W_3)$. I did not read the round 39 notes beyond L04 §0–§1.

<!-- C16-END -->

## 2 Obstruction

**Smallest open statement: GAIN$_\infty$ in ball form, $\rho(n)\to\infty$ (S39902).** Equivalently $G(m)\to\infty$, since $\frac12\rho(m-1)\le G(m)\le2\rho(m-1)$ (§1.3(a)). Restatement check:
- Not implied by any card read. Known: $1\le\rho(n)\le\min\{2(\lfloor\frac{n+1}2\rfloor+2),\,2^{\lfloor n/2\rfloor}/Q(n-1)\}$; $\rho(n)=1$ for $n\le5$.
- Not refuted. Nothing gives $\rho=O(1)$ for $n\ge6$. S4484 puts no constraint on it (§1.5(a)).
- Not a restatement of AND, FSW or the goal. It is a ratio, and no known argument ties it to the growth of $Q$. It is the "no" side of S39526 at $J=1$ in its weakest form.
- Calibration: a proof must read the ball's complement at weights $\ge4$ ($\equiv0,1$ mod 4), resp. $W_m$ at weights $\ge5$ (§1.5(b)), and must allow pairwise sharing between units (§1.5(a)).
- Alone it gives only $\mathrm{fs}(W_m)=\omega(m^2/\log m)$, not FSW (§1.2(d)).

**Smallest open statement that finishes the uncertainty half: LGAIN$_{\eta,c}$ (S39903).** Restatement check:
- GAIN$_\eta$ ⇒ LGAIN ⇒ FSW (S39904, S39905).
- LGAIN also follows from fast growth of $Q$ alone: if $Q(n)\ge n^\eta Q(\lceil c'n\rceil)$ for large $n$ and some $c'\in(c,1)$, then $\mathrm{fs}(W_m)\ge Q(m-1)$ gives LGAIN$_{\eta',c}$ for every $\eta'<\eta$ (PROVED: $\lceil c'(m-1)\rceil\ge\lceil cm\rceil$ for large $m$). So LGAIN is "GAIN or $Q$ grows faster than every power along dilations".
- If $Q(n)=n^{A+o(1)}$, then $Q(\lceil cm\rceil)=m^{A+o(1)}$, and LGAIN, GAIN$_\eta$ and FSW above exponent $A$ coincide (up to $o(1)$ in the exponent). So in the only world where FSW is in doubt, the lossy form buys no slack beyond constants. It is not a restatement of FSW, and not of TG$'$ or S0023 (single block, no tower).

**First undecided small cases: Question BALL (S39909).** Is $\rho(n)=1$ for all $n$, i.e. $\beta(n)=Q(n-1)$? A yes gives $G\le2$ for every $m$, refutes GAIN$_\infty$, and makes FSW the AND bound on $m-1$ bits up to a factor 2. A no at one $n$ says nothing asymptotic. The first open cases are $n=6$ ($\beta(6)\in[Q(5),8]$, $Q(5)\in[5,7]$) and $n=7$ ($\beta(7)\le2\beta(5)=8$, $Q(6)\le7$). They sit exactly where $Q$ first beats the tower (S4532). A yes there would need a ball analogue of the seven-phase gadget. Also open: $\mathrm{fs}(W_5)\in[4,8]$; whether $\mathrm{fs}(W_m)=2\beta(m-1)$ (true for $m\le4$) persists.

**What I could not do.**
- No lever for $G\to\infty$: no lower bound $\mathrm{fs}(W_m)>Q(m-1)$ for any $m\ge5$, not even $\mathrm{fs}(W_5)\ge5$. The obstacle is that $W_5$ restricted to every proper flat I tried has $\mathrm{fs}\le4$, so a proof needs a genuinely 5-dimensional case analysis, which is beyond hand reasoning here.
- No construction below the pair pricing for $m\ge5$. The splitting (§1.3(b)) is ratio-neutral against the tower, so it can never certify a small $G$ once $Q$ beats the tower.
- The small data ($\rho=1$ for $n\le5$) are consistent with both GAIN and its refutation. They lie entirely in the range $n\le5$ where $Q$ equals the tower and the mod-4 coincidences hold.

<!-- OBSTRUCTION-END -->

## Hand-back

Line 01 (formulation and small cases), round 61. Ids S39900–S39909 used, S39910–S39939 free. Cards in `attacks/round61-gain/cards-01/`. No ledger edits. No exponent moved; GAIN, FSW, TG$'$ and S0023 not proved.

Formulation (S4484 and mod-4 checked for each):
- `S39900-gain-G-m-lossy-gain-G-d-m-ball-rank-beta-n-and-ball-ratio-rho-n.md` (definition).
- OPEN, restatement-checked:
  - `S39901-Conj-GAIN-eta-full-support-rank-of-W-m-is-at-least-m-to-the-eta-times-Q-m-minus-1.md` (= S39526's no at $J=1$; $\eta\le1$ forced);
  - `S39902-Conj-GAIN-infinity-the-gain-G-m-tends-to-infinity.md`;
  - `S39903-Conj-LGAIN-lossy-gain-fs-W-m-at-least-m-to-the-eta-times-Q-of-cm.md`.
- PROVED reductions:
  - `S39904-GAIN-eta-implies-LGAIN-and-GAIN-infinity.md`;
  - `S39905-LGAIN-implies-FSW-also-along-sequences-with-bounded-gaps.md`: $\mathrm{fs}(W_m)\ge c^2m^{2+\eta}/(288\log_2m+144)$. Bounded gaps suffice. Dichotomy: the gain matters only where AND fails, and there it is all of FSW. Scope: FSW alone gives no $\chi$ bound and not S0023; with S39751 it gives TG$'$ (S39752); its worth is at most one power of $m$ (S39753).

Small cases (PROVED, by hand):
- `S39907-fs-W3-equals-4-beta-n-equals-Q-n-minus-1-for-n-le-5-and-small-values-of-the-gain.md`: **$\mathrm{fs}(W_3)=4$** (new, case analysis via Lemma A), so $G(1..4)=2,1,2,1$. **$\beta(n)=Q(n-1)$ for $n\le5$**, so the ball ratio is 1 for $n\le5$ (line 04's $\rho_1(m)=1$ for $m\le6$). $G(5)\in[1,2]$, $G(6)\in[1,\frac85]$, $G(7)\in[1,\frac{16}5]$. The only $G>1$ is the parity factor 2; small cases are no evidence either way.
- `S39906-ball-form-of-the-gain-splitting-fs-W-n-le-2-fs-W-n-minus-2-beta-n-le-2-beta-n-minus-2-and-regularity-of-G.md`: ball form, splitting $\beta(n)\le2\beta(n-2)\le2^{\lfloor n/2\rfloor}$, regularity $G(m)\ge G(m-1)/2$, $G(m)\le2G(m-2)$.

Calibration (PROVED): `S39908-calibration-of-the-gain-S4484-at-k-1-blocks-nothing-below-m-over-2-symmetric-phases-miss-W-m-for-m-ge-5-heavy-part-carries-the-gain.md`.
- S4484 at $k=1$ excludes only what S39601(a) already excludes. Disjoint charging of the $m$ units is false.
- Symmetric phases never span $W_m$ for $m\ge5$, and the heavy part $h_m$ (weights $5,9,\dots$) carries the whole gain.

Obstruction: GAIN$_\infty$ in ball form ($\rho(n)\to\infty$). First undecided cases: `S39909-Q-BALL-does-the-radius-1-ball-on-n-bits-always-cost-exactly-Q-n-minus-1-phases.md` (OPEN) at $n=6,7$, where $Q$ first beats the tower. A yes refutes GAIN and gives FSW ⇔ AND. Not done: $\mathrm{fs}(W_5)\ge5$; any lever for $G\to\infty$.

<!-- HANDBACK-END -->
