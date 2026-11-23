# Line 30 (round 52, wave 3): W-stability by an adaptive argument

Status: DONE. S33230, WM (S33122) and WS (S33037) are not proved. PROVED, by an adaptive projector (one per pair of terms, from their common stabilizer) plus a Gauss sum: in an optimal decomposition of $W_m$ any two terms are orthogonal or overlap in exactly $|A_t\cap A_{t'}|^{1/2}$ (Lemma 1). NORM-BASED consequences, PROVED: every optimal decomposition has a term of dimension $<\max(7,\lceil2\log_2(m-1)\rceil)$, so $\mathrm{ex}_w(m)\ge1$ for $w\approx2\log_2m$, and a constant threshold when each term has boundedly many non-orthogonal partners (Theorem 3, Corollary 4); gadgets of dimension $D\ge7$ need $a>2^{D/2}$, same-support gadgets have $D\le4$ (Corollary 5); at any excess, flats with small overlap cost $d+1$ terms (Theorem 9, via Sinha–Lovitz). PROVED reduction: an $\ell^2$ bound on the normalized coefficients of near-optimal decompositions implies S33230, and its linear-excess form implies WM, R1, R2 (Proposition 10). Cards S33530–S33538 in `cards-30/`.

## 0 Inputs read

- Briefs `00-brief-wave3.md`, `00-brief.md`, `README.md`.
- Targets: `cards-23/S33230`, `cards-13/S33122`, `S33123`, `cards-10/S33037`.
- Barriers: `cards-09/S33002`, `cards-16/S33315`, `cards-18/S33373`.
- Tools: `13-magic-qubit-W.md` (S33120, S33129), `20-referee-13.md` (S33170, S33171), `09-w-stability-proof.md` (gadgets, Theorem B = S33001, Lemma F, Lemma C, Remark 1.5), cards `cards-11/S33060`, `S33062`, `S33064`, `S33065`, `cards-16/S33313`, `S33314`, `S33316`.
- Ledger: S0030, S0031, S0373, S4522 ($Q(4)=4$), S4487, S2303 and S4103 (Sinha–Lovitz uncertainty principle on a flat), S4518.
- `writeup/wstate/main.tex`: preliminaries (P1)–(P3), (eq:weyl), Lemmas `lem:reduce`, `lem:sep`, `lem:xsparse`, Propositions `prop:cert`, `prop:weighted`.

## 1 Claims

### 1.1 Setting

$E_m=\{e_1,\dots,e_m\}$, $W_m\propto\mathbf 1_{E_m}$, $\hat W=m^{-1/2}\mathbf 1_{E_m}$. A decomposition is a finite set $S$ of stabilizer states with $\mathbf 1_{E_m}\in\operatorname{span}S$; its excess is $|S|-\lceil m/2\rceil$. Every stabilizer state is $t=\omega_t\mathbf 1_{A_t}i^{q_t}$ with $|\omega_t|=1$, $A_t$ an affine flat of dimension $d_t$ with direction space $V_t$, $q_t$ a $\mathbb Z_4$-quadratic on $A_t$ (main.tex, Preliminaries); so $|t|=1$ on $A_t$, and $\hat t=2^{-d_t/2}t$ is the normalized state. $L_t$ is the Lagrangian, $X(\cdot)$ the projection of a subset of $\mathbb F_2^{2m}$ to its $X$-parts, so $X(L_t)=V_t$. A representation is $\hat W=\sum_{t\in S}\hat c_t\hat t$. Two facts used throughout:

- (F1) $|\langle\hat W,\hat t\rangle|\le|A_t\cap E_m|\,2^{-d_t/2}m^{-1/2}\le(d_t+1)2^{-d_t/2}m^{-1/2}$, since $E_m$ is affinely independent and a $d$-flat holds at most $d+1$ affinely independent points.
- (F2) For $q=(a,b)$ with $a\ne0$ and either sign, $\chi(\Pi_{\pm\sigma_q}W_m)\ge\lceil m/2\rceil-1$ ($m\ge2$). Proof: permute so that $a_m=1$; as in `lem:xsparse`, $(\Pi\mathbf 1_{E_m})|_{x_m=0}=\frac12(\mathbf 1_{E_{m-1}}+\epsilon\theta\delta_{\bar a})$; if $\bar a=0$ this is a weighted $W_{m-1}$ with an origin term, of rank $\ge\lceil(m-1)/2\rceil$ (S33171); otherwise one more coordinate restriction leaves $\frac12\mathbf 1_{E_{m-2}}$. Restrictions do not raise $\chi$ (P2). (This is the step behind S33065(i).)

The adaptive ingredient is the choice, for each pair of terms, of a Pauli from their common stabilizer; the dimension-sensitive ingredient is a Gauss sum. Together they give a Gram floor for optimal decompositions (Lemma 1), which norm arguments then turn into dimension bounds.

### 1.2 Lemma 1 (PROVED): optimal decompositions of $W_m$ are near-orthogonal on overlaps

**Lemma 1.** Let $S$ be a decomposition of $W_m$, $m\ge2$, with $|S|=\lceil m/2\rceil$, and $t\ne t'$ in $S$, $M=L_t\cap L_{t'}$, $B=A_t\cap A_{t'}$.
(a) No Hermitian Pauli $\sigma_q$ with nonzero $X$-part has $\sigma_qt=\epsilon t$ and $\sigma_qt'=\epsilon t'$ with the same sign $\epsilon$.
(b) Either $\langle t,t'\rangle=0$, or $X(M)=0$ and $|\langle t,t'\rangle|=|B|^{1/2}$. In normalized form, $|\langle\hat t,\hat t'\rangle|\in\{0\}\cup\{2^{(\dim B-d_t-d_{t'})/2}\}$, and in all cases $|\langle\hat t,\hat t'\rangle|\le2^{-\max(d_t,d_{t'})/2}$.

Proof. (a) $\Pi_{-\epsilon\sigma_q}$ kills $t$ and $t'$ (P1) and maps the other terms to stabilizer states or $0$, so $\Pi_{-\epsilon\sigma_q}W_m$ is spanned by at most $\lceil m/2\rceil-2$ stabilizer states, against (F2).

(b) If $B=\emptyset$ the inner product is $0$. Otherwise take affine coordinates $y\in\mathbb F_2^\beta$ on $B$ ($\beta=\dim B$); then $\bar t t'|_B=\kappa\,i^{r(y)}$ with $|\kappa|=1$ and $r$ a $\mathbb Z_4$-quadratic (restriction to a subflat, P2). For every $u$, $r(y\oplus u)-r(y)=c_u+2\ell_u(y)$ with $\ell_u$ linear (expand $(y\oplus u)_j=y_j+u_j-2y_ju_j$; the cross terms of the quadratic part only contribute even multiples). Hence
$$\Bigl|\sum_yi^{r(y)}\Bigr|^2=\sum_u\sum_yi^{r(y\oplus u)-r(y)}=2^\beta\sum_{u\in R}i^{c_u},\qquad R=\{u:\ell_u=0\},$$
and $u\mapsto i^{c_u}$ is a character of the subspace $R$ (the $\ell_u$ vanish there), so $|\langle t,t'\rangle|^2$ is $2^\beta|R|$ or $0$.

Identify $R$ with a subspace of $V_B=V_t\cap V_{t'}$. For $v\in V_t$, $t(x+v)\overline{t(x)}=\kappa_v(-1)^{\lambda^t_v(x)}$ on $A_t$ with $\lambda^t_v$ affine (the same expansion), and by (eq:weyl) $(v,b)\in L_t$ iff $b\cdot x+\lambda^t_v(x)$ is constant on $A_t$, i.e. iff $b|_{V_t}$ equals the linear part of $\lambda^t_v$. So for $v\in V_B$ a common $b$ exists iff the linear parts of $\lambda^t_v$ and $\lambda^{t'}_v$ agree on $V_t\cap V_{t'}=V_B$, which is exactly $v\in R$. Hence $R=X(M)$.

If $\langle t,t'\rangle\ne0$, the signs of $t,t'$ agree on every $q\in M$: if $\sigma_qt=\epsilon t$ and $\sigma_qt'=-\epsilon t'$ then $\langle t,t'\rangle=\epsilon\langle\sigma_qt,t'\rangle=\epsilon\langle t,\sigma_qt'\rangle=-\langle t,t'\rangle$. By (a), $M$ then contains no element with nonzero $X$-part, so $R=X(M)=0$ and $|\langle t,t'\rangle|=2^{\beta/2}=|B|^{1/2}$. Normalizing and using $\beta\le\min(d_t,d_{t'})$ gives the last bound. $\square$

Remarks. (i) (b) is the standard overlap formula $|\langle\hat t,\hat t'\rangle|\in\{0,2^{-(m-\dim M)/2}\}$ combined with (a); the content is that at excess $0$ the common Lagrangian of two non-orthogonal terms is purely $Z$-type. (ii) Checks: the two terms of the $W_4$-block (common flat $O_4$) are orthogonal ($\sum_{O_4}(-1)^{e_2}=4-4$); the two dimension-$4$ terms of the $5$-gadget (common flat $O_5$) have $|\sum_{O_5}(-1)^{e_2}|=|5-10+1|=4=|O_5|^{1/2}$, equality in (b). (iii) (a) is S33065(i) at $K=0$ and gives S33065(iii); (b) is new.

### 1.3 Proposition 2 (PROVED, NORM-BASED): the $\ell^2$ identity

**Proposition 2.** Let $S$ be any decomposition of $W_m$ with a representation $\hat W=\sum_t\hat c_t\hat t$, and $\Delta=\max_t\sum_{t'\ne t}|\langle\hat t,\hat t'\rangle|$.
(i) $m\le\|\hat c\|_2^2\,\sum_{t\in S}|A_t\cap E_m|^2\,2^{-d_t}$.
(ii) If $\Delta<1$ then $\|\hat c\|_2^2\le(1-\Delta)^{-1}$, hence $\sum_t|A_t\cap E_m|^22^{-d_t}\ge(1-\Delta)m$.
(iii) If every $d_t\ge D\ge2$, every representation has $\|\hat c\|_2^2\ge\frac m{|S|}\cdot\frac{2^D}{(D+1)^2}$; under (ii) also $|S|\ge(1-\Delta)\,m\,2^D/(D+1)^2$.
(iv) If $|S|\le m$ and some representation has $\|\hat c\|_2^2\le C$, then for every $w\ge1$: $\sum_{t:\,d_t\le w}2^{-d_t}\ge\frac m{(w+1)^2}\bigl(\frac1C-(w+2)^22^{-w-1}\bigr)$.

Proof. (i) $1=\langle\hat W,\hat W\rangle=\sum_t\hat c_t\langle\hat W,\hat t\rangle$; Cauchy–Schwarz and $|\langle\hat W,\hat t\rangle|^2\le|A_t\cap E_m|^22^{-d_t}/m$ (F1). (ii) $1=\|\sum_t\hat c_t\hat t\|^2\ge\|\hat c\|_2^2-\sum_{t\ne t'}|\hat c_t||\hat c_{t'}||\langle\hat t,\hat t'\rangle|\ge(1-\Delta)\|\hat c\|_2^2$, using $|\hat c_t||\hat c_{t'}|\le\frac12(|\hat c_t|^2+|\hat c_{t'}|^2)$. (iii) $|A\cap E|^22^{-d}\le(d+1)^22^{-d}$, nonincreasing for $d\ge2$. (iv) In (i) the terms with $d_t>w$ contribute at most $|S|(w+2)^22^{-w-1}$ and the others at most $(w+1)^22^{-d_t}$ each. $\square$

So a decomposition all of whose terms have dimension $\ge D$ needs normalized coefficients of $\ell^2$-mass about $2^{D+1}/D^2$, i.e. heavy cancellation, and a Gram matrix with $\Delta$ near $1$ or above. (iv) turns any $\ell^2$ bound into the mass form WM. Calibration: pairings and $W_4$-blocks have $\|\hat c\|_2^2=1$; the $5$-gadget families of S33000 have $\|\hat c\|_2^2=2\frac{5^H-1}{5^H+1}+\frac2{5^H+1}\to2$ (each dimension-$4$ term has normalized coefficient of modulus $2/\sqrt m$).

### 1.4 Theorem 3 (PROVED, NORM-BASED): excess $0$ and bounded degree

**Theorem 3.** Let $S$ be a decomposition of $W_m$ with $|S|=\lceil m/2\rceil$, $m\ge2$, and $D\ge7$. Call $t$ high if $d_t\ge D$, low otherwise. Assume (H1) distinct low terms are orthogonal and (H2) every term is non-orthogonal to at most $2^{D/2-1}$ other terms. Then
$$\sum_{t\text{ high}}(d_t+1)^22^{-d_t}+\sum_{t\text{ low}}|A_t\cap E_m|^22^{-d_t}\ \ge\ \frac m2,\qquad\text{so}\qquad\sum_{t\text{ low}}|A_t\cap E_m|^22^{-d_t}\ge\frac{m-1}4 .$$
In particular $S$ has a low term.

Proof. By Lemma 1(b) a non-orthogonal pair with at least one high member has $|\langle\hat t,\hat t'\rangle|\le2^{-D/2}$; by (H1) low pairs contribute $0$. So $\Delta\le2^{D/2-1}2^{-D/2}=\frac12$ and Proposition 2(ii) gives the display. The high terms contribute at most $|S|(D+1)^22^{-D}\le\frac{m+1}2\cdot\frac12$ ($(D+1)^22^{-D}\le\frac12$ for $D\ge7$). $\square$

**Corollary 4 (PROVED).** Every optimal decomposition of $W_m$ ($m\ge2$) has a term of support dimension $<D_m:=\max(7,\lceil2\log_2(m-1)\rceil)$. Equivalently $\mathrm{ex}_w(m)\ge1$ whenever $w+1\ge D_m$.

Proof. If all terms had dimension $\ge D=\max(7,\lceil2\log_2(m-1)\rceil)$, (H1) is vacuous and each term has at most $\lceil m/2\rceil-1\le\frac{m-1}2\le2^{D/2-1}$ others; Theorem 3 gives a low term. $\square$

Before this, $\mathrm{ex}_w(m)\ge1$ was known only at $m=6$ (S4522 via line 09, Remark 1.5) and for $w\ge m-2$ (all terms on $O_m$ or full support: Sinha–Lovitz, Theorem 9(c)); S33064 gives only upper bounds. The threshold grows like $2\log_2m$ because the Gram bound is a union bound over all partners; under (H2) it is an absolute constant.

### 1.5 Corollary 5 (PROVED): gadgets

**Corollary 5.** (a) Every $(a,b,D)$-gadget (line 09, S33001) with $D\ge7$ has $a>2^{D/2}$. (b) A gadget whose terms all have the same support has $D\le4$, and $D=4$ forces $(a,b)=(5,1)$ with two terms (the parameters of (G5), where equality holds).

Proof. The case $H=1$ of Theorem B: for even $a$ the gadget terms and $\frac b2$ two-point states pairing the weighted exported points decompose $W_a$; for odd $a$ the gadget terms $\otimes|0\rangle$ and $\frac{b+1}2$ two-point states pairing $P\times0\cup\{e_{a+1}\}$ decompose $W_{a+1}$. Both have $\frac{a-b}2+\lceil\frac b2\rceil=\lceil m/2\rceil$ elements ($m=a$, resp. $a+1$), so they are optimal, and Lemma 1 applies to every pair. Inner products are unchanged by $\otimes|0\rangle$.
(a) The two-point states are low and pairwise disjoint (H1). A gadget term is non-orthogonal to at most $(s-1)+\frac{b+1}2=\frac{a-1}2$ others ($s=\frac{a-b}2$; there are at most $\frac{b+1}2$ two-point states), a two-point state to at most $s\le\frac a2$; so (H2) holds if $a\le2^{D/2}$. The low terms meet $E_m$ in at most one point ($P\cap E_a=\emptyset$), so Theorem 3 gives $\frac{m-1}4\le\frac12$, while $m\ge a\ge D\ge7$. Hence $a>2^{D/2}$.
(b) Let all $s$ terms $\tau_j$ lie on one flat $A$ of dimension $D'\ge D$; $A$ contains the target support $E_a\cup P$, so $a\le D'+1$. By Lemma 1(b), $|\langle\tau_j,\tau_k\rangle|\le2^{D'/2}$ ($j\ne k$, unimodular normalization). Write the target as $g=\sum_jc_j\tau_j$: $\|g\|^2=a+b$, $|\langle g,\tau_j\rangle|\le a+b$, so $a+b=\sum_jc_j\langle g,\tau_j\rangle\le\sqrt s\|c\|_2(a+b)$ and $\|c\|_2^2\ge\frac1s$; and $\|g\|^2\ge(2^{D'}-(s-1)2^{D'/2})\|c\|_2^2$. Hence
$$s(a+b)+(s-1)2^{D'/2}\ \ge\ 2^{D'} .$$
With $s(a+b)=\frac{a^2-b^2}2\le\frac{(D'+1)^2}2$ and $s-1\le\frac{D'-1}2$: $D'=5$ gives $29.4<32$, $D'=6$ gives $44.5<64$, and for $D'\ge7$ we have $\frac{(D'+1)^2}2\le\frac{2^{D'}}4$ and $\frac{D'-1}2\,2^{D'/2}\le\frac{2^{D'}}2$, so the left side is at most $\frac34 2^{D'}$. So $D'\le4$; at $D'=4$ ($a\le5$) only $(a,b,s)=(5,1,2)$ satisfies the inequality, with equality $12+4=16$. $\square$

(b) extends Lemma C of line 09 (two-term gadgets, $D\le4$) to any number of terms on a common support and disposes of the case $(6,0,5)$ without S4522. (a) says a gadget of dimension $D\ge7$ lives on more than $2^{D/2}$ qubits; it does not exclude $D=5,6$ (line 29's first cases).

### 1.6 Bounded excess: what survives of Lemma 1

**Lemma 6 (PROVED).** Let $S$ decompose $W_m$, $m\ge2$, with excess $K$. For $t\ne t'$ call $t'$ a bad partner of $t$ if $\langle t,t'\rangle\ne0$ and $X(L_t\cap L_{t'})\ne0$. Then for every $t\in S$
$$\sum_{t'\text{ bad partner of }t}|\langle\hat t,\hat t'\rangle|^2\ \le\ 2K(1-2^{-d_t}),$$
and a non-orthogonal pair that is not bad has $|\langle\hat t,\hat t'\rangle|=2^{(\dim(A_t\cap A_{t'})-d_t-d_{t'})/2}\le2^{-\max(d_t,d_{t'})/2}$.

Proof. For $q$ with $X(q)\ne0$ and a sign $\epsilon$, at most $K+1$ terms satisfy $\sigma_qs=\epsilon s$: $\Pi_{-\epsilon\sigma_q}$ kills them, and (F2) (this is S33065(i)). Fix $t$; the set $Q_t=\{q\in L_t:X(q)\ne0\}$ has $2^m-2^{m-d_t}$ elements, and each $(q,\text{sign of }t)$ is shared by at most $K$ other terms. A non-orthogonal $t'$ has the same signs as $t$ on all of $M=L_t\cap L_{t'}$ (proof of Lemma 1(b)), so it shares the $|M|(1-2^{-\rho})$ elements of $M$ with nonzero $X$-part, $\rho=\dim X(M)$. By the Gauss-sum computation of Lemma 1, $|\langle\hat t,\hat t'\rangle|^2=2^{\beta+\rho-d_t-d_{t'}}=|M|/2^m$, because $M\cap L_Z=\{(0,b):b\perp V_t+V_{t'}\}$ has $2^{m-d_t-d_{t'}+\beta}$ elements. Double counting pairs $(t',q)$: $\sum_{t'}|\langle\hat t,\hat t'\rangle|^2(1-2^{-\rho_{tt'}})\le K(1-2^{-d_t})$, and $1-2^{-\rho}\ge\frac12$ for bad partners. $\square$

At $K=0$ there are no bad partners and Lemma 6 is Lemma 1. The bound is the right order:

**Example 7 (PROVED).** Optimal decompositions may contain terms $t=|0\rangle_i\otimes u$ (S33313(ii) excludes only $|\pm\rangle,|\pm i\rangle$ and, for even $m$, $|1\rangle$; e.g. the dimension-$4$ terms $\frac12\mathbf 1_{O_5}\otimes|0\rangle_6$ and $\frac12(-1)^{e_2}\mathbf 1_{O_5}\otimes|0\rangle_6$ of the $5$-gadget decomposition of $W_6$). Replacing $t$ by $|0\rangle+|1\rangle$ and $|1\rangle$ on qubit $i$ (times $u$) gives a decomposition with excess $1$ containing a bad pair of dimensions $d_u+1,d_u$ with $|\langle\hat t_1,\hat t_2\rangle|^2=\frac12$. (For $m>6$ add pairings on the other qubits.) So at excess $\ge1$ the Gram row sums of Theorem 3 can exceed $\frac12$ for terms of dimension $\ge4$ (and of dimension $d$ whenever an optimal decomposition has a dimension-$d$ term with a $|0\rangle$ factor), while the $\ell^2$ norm of the natural representation stays bounded (the pair carries coefficients $c_t$ and $-c_t$ up to normalization). This is why the open statement of Section 2 is phrased with $\|\hat c\|_2$ and not with the Gram matrix.

### 1.7 Any excess: light flats (PROVED, NORM-BASED, via Sinha–Lovitz)

Let $S$ be a minimal decomposition (no proper subset spans $W_m$; every decomposition contains one, with no more terms and the same dimensions), so every coefficient is nonzero. Group terms by support: $\mathcal A=\{A_t\}$, $S_A=\{t:A_t=A\}$, $s_A=|S_A|$, $g_A=\sum_{t\in S_A}c_tt$, and $\mathrm{ov}(A)=|A\cap\bigcup_{A'\in\mathcal A\setminus\{A\}}A'|$. $\mathcal B(s)=2^{12\sqrt{s\log_2(2s)}}$.

**Lemma 8.** For every $A\in\mathcal A$: $2^{d_A}/\mathcal B(s_A)\le|\operatorname{supp}g_A|\le d_A+1+\mathrm{ov}(A)$.

Proof. $g_A\ne0$, else $S\setminus S_A$ spans $W_m$. At $x\in A$ outside $E_m$ and outside all other flats only the terms of $S_A$ are nonzero, so $g_A(x)=0$; and $|A\cap E_m|\le d_A+1$. The lower bound is S4103(3a) (S2303(2) pulled back to $A$): $g_A$ is a combination of $s_A$ Clifford phases on the $d_A$-flat $A$. $\square$ (This is S4103(3b) at $k=1$, with the overlap term kept.)

**Theorem 9.** Fix $\theta\in(0,1]$ and let $D_\theta$ be the least integer with $\theta d-\log_2(d+2)>12\sqrt{d\log_2(2d)}$ for all $d\ge D_\theta$ ($D_\theta=O(\theta^{-2}\log(2/\theta))$, $D_{1/2}\le10^4$). Call $A$ light if $d_A\ge D_\theta$ and $\mathrm{ov}(A)\le2^{(1-\theta)d_A}$, and let $\mathcal R$ be the other flats, $U_{\mathcal R}=\bigcup\mathcal R$.
(a) Every light flat carries $s_A\ge d_A+1$ terms.
(b) $|S|\ \ge\ m-|E_m\cap U_{\mathcal R}|+|\mathcal R|$.
(c) If every flat is light, $|S|\ge m$ (excess $\ge\lfloor m/2\rfloor$). If all terms share one support, $|S|=\Omega(m^2/\log m)$.

Proof. (a) Lemma 8 and $d+1+2^{(1-\theta)d}\le2^{(1-\theta)d}(d+2)$ give $12\sqrt{s_A\log_2(2s_A)}\ge\theta d_A-\log_2(d_A+2)$; if $s_A\le d_A$ the left side is at most $12\sqrt{d_A\log_2(2d_A)}$, contradicting the choice of $D_\theta$. (b) $|S|=\sum_As_A\ge\sum_{\text{light}}(d_A+1)+|\mathcal R|\ge\sum_{\text{light}}|A\cap E_m|+|\mathcal R|$, and every point of $E_m\setminus U_{\mathcal R}$ lies in a light flat. (c) The first from (b); the second is Lemma 8 with $\mathrm{ov}=0$ and $d_A\ge m-1$ (the analogue of S4103(1) for one common flat). $\square$

So near-optimal decompositions ($|S|\le\lceil m/2\rceil+K$) must cover at least $\lfloor m/2\rfloor-K+|\mathcal R|$ points of $E_m$ by flats that are low-dimensional or heavily overlapped by other supports. Check $D_{1/2}$: at $d=10^4$, $5000>12\sqrt{10^4\cdot14.3}+13.3\approx4551$, and the difference increases.

### 1.8 Proposition 10 (PROVED): an $\ell^2$ bound gives S33230 and WM

Consider the two statements (OPEN):
- (L2$_K$) There is $C$ such that for every $K$, for $m\ge m_K$, every decomposition of $W_m$ with at most $\lceil m/2\rceil+K$ terms has a representation with $\|\hat c\|_2^2\le C$.
- (L2$_\epsilon$) There are $C,\epsilon>0$ such that for $m\ge m_0$ every decomposition of $W_m$ with at most $(\frac12+\epsilon)m$ terms has a representation with $\|\hat c\|_2^2\le C$.

**Proposition 10.** (a) (L2$_K$) implies S33230: with $w$ the least integer such that $(w+2)^22^{-w-1}<1/C$, $\mathrm{ex}_w(m)>K$ for $m\ge\max(m_K,2K+2)$. (b) (L2$_\epsilon$) implies WM (S33122) with $\epsilon'=\min(\epsilon,\frac12)$ and $\eta=\frac1{2C(w_C+1)^2}$, $w_C$ the least $w$ with $(w+2)^22^{-w-1}\le\frac1{2C}$; hence R1 and R2 (S33127).

Proof. (a) If all $d_t\ge D=w+1$ and $|S|\le\lceil m/2\rceil+K\le m$, Proposition 2(i) gives $m\le C|S|(D+1)^22^{-D}<m$. (b) Proposition 2(iv) with $|S|\le m$. $\square$

Status of (L2). It holds on every known family (pairings and $W_4$-blocks: $1$; the $5$-gadget families: $\to2$; Section 1.3). At excess $0$ it holds with $C=2$ under (H1), (H2) of Theorem 3 (its proof bounds $\|\hat c\|_2^2\le(1-\Delta)^{-1}$). Example 7 shows that at bounded excess the Gram matrix may be badly conditioned while (L2) still holds, so (L2) is the right form. By Proposition 2(iii), a counterexample to S33230 must violate (L2): all-high-dimensional decompositions need $\|\hat c\|_2^2\gtrsim2^{D+1}/D^2$.

### 1.9 Which barrier each step escapes

- Fixed map families (kill probability about $2^{-d}$; folds S33002). No step counts kills over a family. The only maps are the projectors $\Pi_{-\epsilon\sigma_q}$ with $q$ taken from the common Lagrangian of a chosen pair (an adaptive choice, one per pair), used only to rule out a double kill (Lemma 1(a), Lemma 6). Dimension enters through the Gauss sum: non-orthogonal terms overlap in $|A_t\cap A_{t'}|^{1/2}$ against norms $2^{(d_t+d_{t'})/2}$, so high dimension makes terms more orthogonal, and Proposition 2 turns near-orthogonality into a lower bound on the low-dimensional part. Dimension works for the argument, not against it.
- Local maps (S33315). The projectors have $X$-parts of any weight; Proposition 2 and Lemma 8 are global inner-product and norm statements. Locally generic (Reed–Muller) terms are covered by Corollary 4 and Theorem 9 like any others.
- $L$-bra counting (S33373). Not used.
- Not escaped. (1) The Gram bound is a union bound over non-orthogonal partners: without (H2) it needs $D\approx2\log_2m$ (Corollary 4). (2) At excess $K\ge1$ pairs may share signed Paulis (Example 7); Lemma 6 bounds only their squared overlaps. (3) The uncertainty route needs light flats and has $D_\theta\approx10^4$. (4) All results here are stability statements, so by S33288 they do not move exponents.

## 2 Obstruction

What is proved: at excess $0$ every pair of terms is orthogonal or overlaps exactly in $|A_t\cap A_{t'}|^{1/2}$ (Lemma 1); this forces a low-dimensional term in every optimal decomposition once the terms have boundedly many non-orthogonal partners (Theorem 3), and always below dimension $2\log_2m$ (Corollary 4); gadgets of dimension $D\ge7$ need more than $2^{D/2}$ qubits, and same-support gadgets have $D\le4$ (Corollary 5). At any excess, light flats cost $d+1$ terms each (Theorem 9). A counterexample to S33230 or WM therefore has: $\ell^2$ coefficient mass $\gtrsim2^{D}/D^2$ (Proposition 2(iii)); at excess $0$, hubs (terms non-orthogonal to more than $2^{D/2-1}$ others); at any excess, heavily overlapped flats covering at least $\lfloor m/2\rfloor-K$ points of $E_m$ (Theorem 9(b)).

Smallest precise open statements (each implies the next target by Proposition 10):
1. **(L2$_0$), excess $0$.** There is $C$ with $\|\hat c\|_2^2\le C$ for every optimal decomposition of $W_m$ (the representation is unique, since optimal decompositions are linearly independent). It gives $\mathrm{ex}_w(m)\ge1$ for a constant $w$ (all large $m$), improving Corollary 4 from $2\log_2m$ to a constant. Open case: optimal decompositions with hubs.
2. **(L2$_K$)**, which implies S33230; **(L2$_\epsilon$)**, which implies WM, R1 and R2.
A disproof of (L2$_0$) needs optimal decompositions with $\|\hat c\|_2\to\infty$. PROVED: if $\|\hat c\|_2^2>2$ then $\Delta>\frac12$ (Proposition 2(ii)); if moreover every non-orthogonal pair contains a term of dimension $\ge D$, some term has more than $2^{D/2-1}$ non-orthogonal partners (Lemma 1). So the cancellation has to come from many pairwise nearly orthogonal terms around one hub, not from a few nearly parallel ones.

## Hand-back

File `attacks/round52-first-rungs/30-adaptive-w-stability.md`; cards `cards-30/` S33530–S33538 (S33539–S33559 unused). S33230, WM, WS stay open.
- PROVED (S33530, Lemma 1). Adaptive step: for two terms of an optimal decomposition of $W_m$, a Pauli from their common stabilizer with nonzero $X$-part would kill both, against $\chi(\Pi W_m)\ge\lceil m/2\rceil-1$. With a Gauss sum: the two terms are orthogonal or $|\langle t,t'\rangle|=|A_t\cap A_{t'}|^{1/2}$, i.e. normalized overlap $\le2^{-\max(d_t,d_{t'})/2}$. Equality on the $5$-gadget pair.
- PROVED (S33531, Proposition 2, NORM-BASED). For any representation $\hat W=\sum\hat c_t\hat t$: $m\le\|\hat c\|_2^2\sum_t|A_t\cap E_m|^22^{-d_t}$. So all-high-dimensional decompositions need $\|\hat c\|_2^2\gtrsim2^{D+1}/D^2$, and an $\ell^2$ bound gives the mass form WM.
- PROVED (S33532, Theorem 3, Corollary 4). Every optimal decomposition has a term of dimension $<\max(7,\lceil2\log_2(m-1)\rceil)$: $\mathrm{ex}_w(m)\ge1$ at $w\approx2\log_2m$ (before: only $m=6$ and $w\ge m-2$). The threshold is the constant $7$ if every term has at most $2^{D/2-1}$ non-orthogonal partners and low terms are pairwise orthogonal.
- PROVED (S33533, Corollary 5). An $(a,b,D)$-gadget with $D\ge7$ has $a>2^{D/2}$. A same-support gadget has $D\le4$, with equality only at $(5,1)$ with two terms, as in (G5). This extends Lemma C (S33003) and settles $(6,0,5)$ without S4522. For line 29.
- PROVED (S33534, Lemma 6, Example 7). At excess $K$, each term's non-orthogonal partners that share a signed Pauli have squared overlaps summing to $\le2K$. At excess $1$, splitting $|0\rangle=(|0\rangle+|1\rangle)-|1\rangle$ in a $5$-gadget term creates such a pair (dimensions $5,4$, squared overlap $\frac12$), so Gram conditioning is an excess-$0$ phenomenon.
- PROVED (S33535, Lemma 8, Theorem 9, NORM-BASED via S2303/S4103). At any excess, a support flat of dimension $d\ge D_\theta$ met by the other supports in at most $2^{(1-\theta)d}$ points carries $\ge d+1$ terms. So $|S|\ge m-|E_m\cap U_{\mathcal R}|+|\mathcal R|$ ($\mathcal R$ = low or heavily overlapped flats), and near-optimal decompositions cover half of $E_m$ by such flats.
- PROVED reduction (S33536, Proposition 10). (L2$_K$) (S33537: near-optimal decompositions have $\|\hat c\|_2^2\le C$) implies S33230. (L2$_\epsilon$) (S33538) implies WM, hence R1 and R2.
- Barriers. No kill counting over a family. The pair-adapted projector only excludes double kills, and dimension then helps, since high-dimensional terms are more orthogonal. Not local, no $L$-bras. What is left: hubs at excess $0$, shared Paulis at excess $\ge1$.
- OPEN, smallest statement: (L2$_0$), a bound on $\|\hat c\|_2$ for optimal decompositions. It would give $\mathrm{ex}_w(m)\ge1$ at constant $w$. It holds with $C=2$ without hubs, and the known families have $C\le2$.
