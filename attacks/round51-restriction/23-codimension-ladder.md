# Line 12: the codimension ladder $\chi^{[c]}$

Round 51, wave 3. Ids S9040–S9059. Excluded: 2-adic depth, coefficient control.

## 0. Prior-work check

Read: `00-brief.md`, `20-fullsupport-brief.md`, round 39 README, round 40 README, `06-referee-02-04-05.md`, `03-adversary.md`,
round 39 `L05-report.md`, `L06-report.md`, `L06-note.md` Sections 0–3 (the proofs of S4500–S4503). Ledger cards were read only
through these notes (no Grep; INDEX not scanned). Wave-2 notes containing S8966/S8967 were not found at a guessable path, so
for those I rely on the description in `20-fullsupport-brief.md` (padding caps that rewrite members into larger supports).

**What exists (statements as given in `L06-note.md`).**
- **Expansion fact** (L06 §0, the engine of S4483): a stabilizer state on a flat of codimension $t$ is a combination of exactly
  $2^t$ phases. Hence $\mathrm{fs}(C\psi)\le\sum_l2^{t_0(Cs_l)}$ for any decomposition and any Clifford $C$.
- **S4483**: $\mathrm{fs}(f)\le\sum_iQ(\mathrm{codim}A_i)\le\chi(f)Q(n)$. This is F1 at $c=0$, $c'=n$.
- **S4260(1)** and **S4500**: with $D_B=i^{x^TBx}$, $H_u$ the unnormalised Hadamard, and $\mathcal F$ any universal family
  (e.g. all of $\mathrm{Sym}_n$, or the $2^n$ Hankel matrices $\mathrm{Tr}(\lambda\theta_j\theta_l)$),
  $$\tfrac12\big(\min_{B\in\mathcal F}\mathrm{fs}(H_uD_B\psi)+1\big)\le\chi(\psi)\le\min_{B\in\mathcal F}\mathrm{fs}(H_uD_B\psi).$$
  Proof: $\mathbb E_B2^{t(H^{\otimes n}D_Bs)}=2-2^{t_0(s)-n}<2$.
- **S4501**: the same with alternating (Kerdock) families at factor 3.
- **S4502**: a lower bound on fs for a density-$\delta$ set of $B$ gives $\chi>\frac\delta2\min$; the median of fs over $B$ is in $[\chi,4\chi-1]$.
- **S4503**: for every $S_n$-invariant $\psi$ there is one $B_0$ (with $\Delta(B_0)\le T_n2^{-n}$, $T_n=\binom{n+3}3-n-1$) such that
  $\chi(\psi)\le\mathrm{fs}(H_uD_{B_0}\psi)\le(1+T_n)\chi(\psi)$. Proof: average over conjugates $B_\pi$ and use $P_\pi\psi=\psi$.
- **S4484** (direct-sum barrier, via round 39 README): $\mathrm{fs}(D^n_k)\ge gQ(n)$ forces $\chi(D^n_k)\ge g$ and is as hard as the goal.
- **S8822** (doubling) and **S8860/S8861** (kill-free extensions): the one-step extension, each member replaced by $2^e$ members on a larger flat.
- **$Q$ bounds.** $Q(n)\le2^{\lceil n/2\rceil}$ (S4492 at even $n$, plus one factor 2), $Q(6t)\le7^t$ (S4532), $Q(a+b)\le Q(a)Q(b)$.
  Lower: $Q(n)\ge\lceil n/2\rceil+1$ (S4518); S4498(2) with spectral rank $\ell=0$ gives $n\le4\sqrt{K\log_2(2K)}$, i.e. $Q(n)=\Omega(n^2/\log n)$,
  which is the bound quoted in `20-fullsupport-brief.md`.

**Verdict on F1 and F2.**
- F1 at $c=0$ is S4483 (and its one-step case S8822). The general ladder $c\le c'$ is not carded but is the same proof; Section 2 writes it out.
- **F2 is already carded in a much stronger form.** S4260/S4500 give $\min_C\mathrm{fs}(C\psi)\le2\chi(\psi)-1$ with $C$ in an explicit
  family of $2^n$ Cliffords $H^{\otimes n}D_B$. The coordinator's loss $2^{O(\sqrt{\log\chi})}$ comes from a union bound over
  members; averaging $2^{t}$ instead of bounding $\Pr[t\ge j]$ gives the constant 2. Section 3 proves the Lagrangian count and the
  union bound anyway (they give a *loss-free* statement at level $c\approx\sqrt{2\log_2\chi}$, which is new), and records that the
  generic-frame transfer is S4500.
- Nothing found on $\chi^{[c]}$ for $0<c<n$ as a named quantity, on local-Clifford frames, or on why the computational frame is special for $T^{\otimes n}$.

## 1. Setup and conventions

A stabilizer state $s$ on $n$ qubits has phase-free group $\Lambda_s\le\mathbb F_2^{2n}$ (a Lagrangian), support an affine flat $A_s$,
and $t(s):=\mathrm{codim}A_s=\dim(\Lambda_s\cap\Lambda_Z)$, $\Lambda_Z=\{[0,b]\}$. Up to a scalar,
$s(x)=\mathbf 1_{A}(x)\,i^{\ell(y)}(-1)^{q(y)}$ where $y=\alpha^{-1}(x)$ for an affine bijection $\alpha:\mathbb F_2^{d}\to A$, $\ell$ linear, $q$ quadratic,
and conversely every such function is a stabilizer state (Dehaene–De Moor). Write $\mathcal S^{[c]}$ for the stabilizer states with $t(s)\le c$
and $\chi^{[c]}(\psi)$ for the least $K$ with $\psi\in\mathrm{span}$ of $K$ members of $\mathcal S^{[c]}$. A *phase* on a flat $A$ is a function
$i^{\ell}(-1)^q\circ\alpha^{-1}$ on $A$ as above.

**Lemma 1.1 (phase calculus; PROVED, standard).** (a) The product of two phases on $A$ is a phase on $A$.
(b) If $\beta:B\to A$ is an affine map between flats and $\phi$ is a phase on $A$, then $\phi\circ\beta$ is a phase on $B$.
(c) The restriction of a phase on $A$ to a subflat $A_1\subseteq A$ is a phase on $A_1$.

*Proof.* Coordinates: $A=\mathbb F_2^d$; standard form $i^{l\cdot y}(-1)^{q(y)}$ with $l\in\{0,1\}^d$ and $l\cdot y$ the *integer* sum.
Key identity: for bits $u_1,\dots,u_r$, with $w=\sum u_k$, $\mathrm{lift}(\bigoplus_ku_k)\equiv w-2\binom w2\pmod 4$ (check $w\bmod4$), so
$i^{\mathrm{lift}(\oplus u_k)}=i^{\sum_ku_k}(-1)^{e_2(u)}$ with $e_2$ the second elementary symmetric polynomial.
(a) Exponents add: $i^{l\cdot y+l'\cdot y}=i^{(l\oplus l')\cdot y}\,i^{2\sum_jl_jl'_jy_j}$ and the last factor is $(-1)^{\text{linear}}$.
(b) Each coordinate $\beta_j(z)=\epsilon_j\oplus\bigoplus_{k\in J_j}z_k$; by the identity, $i^{\mathrm{lift}\,\beta_j(z)}=i^{\epsilon_j}i^{\sum_{k\in J_j}z_k}(-1)^{\text{quadratic}}$,
so $i^{l\cdot\beta(z)}$ is a constant times $i^{(\text{integer linear form})}(-1)^{\text{quadratic}}$, and an integer linear form is reduced to
$\{0,1\}$ coefficients by (a). $q\circ\beta$ is quadratic. (c) is (b) with $\beta$ the inclusion. $\square$

**Lemma 1.2 (slices do not raise codimension; PROVED).** Let $R\subseteq[n]$, $y\in\mathbb F_2^R$, and $s\in\mathcal S^{[c]}$. Then
$\langle y_R|s$ (a function on $\mathbb F_2^{R^c}$) is $0$ or in $\mathcal S^{[c]}$ on $n-|R|$ qubits. Hence
$\chi^{[c]}(\langle y_R|\psi)\le\chi^{[c]}(\psi)$, and the same for $c=n$ (R1).

*Proof.* $A_s=\{x:\lambda_j(x)=\beta_j,\ j\le t\}$ with $t\le c$. Its slice is $\{z\in\mathbb F_2^{R^c}:\lambda_j(z,y)=\beta_j\}$, cut out by $t$ affine
equations in $z$, so it is empty or of codimension $\le t$. The phase restricts to a phase (Lemma 1.1(c)). $\square$

Note that a Clifford $C$ changes $t$: $t(Cs)=\dim(\Lambda_s\cap\bar C^{-1}\Lambda_Z)$, with $\bar C\in\mathrm{Sp}(2n,2)$ its symplectic image.
So $\chi^{[c]}$ is a frame-dependent quantity, and "frame" means the Lagrangian $\bar C^{-1}\Lambda_Z$.

## 2. F1: the ladder

**Proposition 2.1 (S9040; PROVED).** Let $s$ be a stabilizer state with $t=t(s)$ and let $0\le c<t$, $m=t-c$. Then $s$ is a linear
combination of $Q(m)$ stabilizer states, all supported on one flat $A'\supseteq A_s$ of codimension exactly $c$. Consequently:
1. for any decomposition $\psi=\sum_lc_ls_l$, $\ \chi^{[c]}(\psi)\le\sum_lQ\big((t(s_l)-c)_+\big)$, with $Q(0)=1$;
2. for $c\le c'$: $\ \chi^{[c']}(\psi)\le\chi^{[c]}(\psi)\le Q(c'-c)\,\chi^{[c']}(\psi)$;
3. $Q$ is nondecreasing and submultiplicative, so the ladder constants compose: $Q(c''-c)\le Q(c''-c')Q(c'-c)$.

*Proof.* Write $A_s=\{x:\lambda_j(x)=\beta_j,\ j\le t\}$ with $\lambda_1,\dots,\lambda_t$ independent, and $A'=\{x:\lambda_j(x)=\beta_j,\ j\le c\}$.
The forms $\lambda_{c+1},\dots,\lambda_t$ are independent on $\mathrm{dir}A'$ (a relation on $\mathrm{dir}A'$ would put a nonzero combination of them
in $\mathrm{span}(\lambda_1,\dots,\lambda_c)$). So there is an affine bijection $\gamma:\mathbb F_2^{n-t}\times\mathbb F_2^m\to A'$ with
$\lambda_{c+i}(\gamma(u,v))=\beta_{c+i}+v_i$; then $A_s=\gamma(\{v=0\})$. By Lemma 1.1(b), $\phi(u):=s(\gamma(u,0))$ is (a scalar times) a phase on
$\mathbb F_2^{n-t}$ and $\tilde\phi(u,v):=\phi(u)$ is a phase on $\mathbb F_2^{n-c}$. Take $\delta_0=\sum_{j\le Q(m)}a_j\theta_j$ on $\mathbb F_2^m$ with phases
$\theta_j$. Then
$$s(\gamma(u,v))=\tilde\phi(u)\,\delta_0(v)=\sum_{j\le Q(m)}a_j\,\tilde\phi(u)\theta_j(v),$$
and each $\tilde\phi\cdot\theta_j$ is a phase on $\mathbb F_2^{n-c}$ (Lemma 1.1(a),(b)). Transported to $A'$ by $\gamma^{-1}$ and extended by $0$, it is a
stabilizer state with support $A'$. Item 1: apply this to every member with $t(s_l)>c$. Item 2: the left inequality is
$\mathcal S^{[c]}\subseteq\mathcal S^{[c']}$; the right is item 1 on a $\chi^{[c']}$-optimal decomposition, with $Q$ nondecreasing.
Item 3: $\delta_0$ on $m$ bits is the slice $x_{m+1}=0$ of $\delta_0$ on $m+1$ bits, and slices of phases are phases (Lemma 1.2, $c=0$); and
$\delta_0^{(a+b)}(v,w)=\delta_0^{(a)}(v)\delta_0^{(b)}(w)$ with products of phases in disjoint variables being phases. $\square$

The $\mathbb Z_4$ detail the brief asked about is entirely in Lemma 1.1: extending $i^{\ell}$ along the retraction $(u,v)\mapsto(u,0)$ and multiplying
by $\theta_j(v)$ produce integer exponents with cross terms, and every cross term is absorbed into $(-1)^{\text{quadratic}}$.
The character expansion (S8822, S8860, the expansion fact of L06) is the special case $Q(m)\le2^m$; the brief's F1 is item 2.

**Proposition 2.2 (S9041; PROVED, sharpness at the bottom rung).** For $0\le d\le n$ let $\psi_d=|0^d\rangle\otimes|+^{n-d}\rangle$. Then
$\chi^{[c']}(\psi_d)=1$ for $c'\ge d$, $\chi^{[0]}(\psi_d)=Q(d)$, and for $0\le c<d$,
$$Q(d)/Q(c)\le\chi^{[c]}(\psi_d)\le Q(d-c).$$
In particular the constant $Q(c'-0)$ of Proposition 2.1(2) is attained at $c=0$ for every $c'$.

*Proof.* $t(\psi_d)=d$ gives the first claim, and Proposition 2.1 gives both upper bounds. Lower bounds: slicing by $\langle0_{R}|$ on the last
$n-d$ qubits maps $\psi_d$ to a nonzero multiple of $|0^d\rangle$ and does not increase $\chi^{[c]}$ (Lemma 1.2); so $\chi^{[0]}(\psi_d)\ge Q(d)$, and
$Q(d)=\chi^{[0]}(|0^d\rangle)\le Q(c)\chi^{[c]}(|0^d\rangle)$ by Proposition 2.1(2). $\square$

**OPEN (S9042).** Is $\chi^{[c]}(|0^d\rangle)=Q(d-c)$ for $1\le c<d$? Equality holds for $d\le c+2$, where $Q(d-c)=2$ and
$|0^d\rangle\notin\mathcal S^{[c]}$. The first open case is $c=1$, $d=4$: is $|0000\rangle$ in the span of three stabilizer states supported on
hyperplanes (or everywhere)? The slicing and ladder arguments cannot separate $Q(d)/Q(c)$ from $Q(d-c)$, since a slice keeps the codimension.

## 3. F2: generic frames

$N_n:=\#\{\text{Lagrangians in }\mathbb F_2^{2n}\}=\prod_{i=1}^n(2^i+1)$. $\binom nj_2$ is the Gaussian binomial. $\kappa:=\prod_{m\ge1}(1-2^{-m})=0.2887\ldots$, $1/\kappa<3.47$.

**Lemma 3.1 (S9043; PROVED).** Fix a Lagrangian $L_0$ and let $L$ be uniform among Lagrangians. Then
1. $\#\{L:\dim(L\cap L_0)=j\}=\binom nj_2\,2^{(n-j)(n-j+1)/2}$;
2. $\mathbb E\,|L\cap L_0|=1+\frac{2^n-1}{2^n+1}<2$;
3. $\Pr[\dim(L\cap L_0)\ge j]\le\binom nj_2\big/\prod_{i=n-j+1}^n(2^i+1)<\kappa^{-1}2^{-j(j+1)/2}<3.47\cdot2^{-j(j+1)/2}$.

*Proof.* Lagrangians containing a fixed isotropic $j$-space $I$ correspond to Lagrangians of $I^\perp/I\cong\mathbb F_2^{2(n-j)}$, so there are $N_{n-j}$.
(1) Choose $I=L\cap L_0$ ($\binom nj_2$ ways). Since $I\subseteq L,L_0$, both lie in $I^\perp$, and $L\cap L_0=I$ iff $(L/I)\cap(L_0/I)=0$ in $I^\perp/I$.
Lagrangians of $\mathbb F_2^{2r}$ transverse to a fixed one $L_1$ are the graphs $\{v+\beta(v)\}$ over a complement, i.e. symmetric forms: $2^{r(r+1)/2}$.
(Check: $\sum_j\binom nj_22^{(n-j)(n-j+1)/2}=\prod_{i=1}^n(1+2^i)$ is the $q$-binomial theorem at $q=2$.)
(2) $|L\cap L_0|=\sum_{v\in L_0}\mathbf 1[v\in L]$, and for $v\ne0$, $\Pr[v\in L]=N_{n-1}/N_n=1/(2^n+1)$.
(3) Union bound over the $j$-subspaces $I\le L_0$: $\Pr\le\binom nj_2N_{n-j}/N_n$. Then
$\binom nj_2/\prod_{i=n-j+1}^n(2^i+1)=\prod_{i=0}^{j-1}\frac{2^{n-i}-1}{2^{n-i}+1}\prod_{m=1}^j\frac1{2^m-1}<\prod_{m=1}^j\frac1{2^m-1}=2^{-j(j+1)/2}\prod_{m\le j}(1-2^{-m})^{-1}$. $\square$

For a Clifford $C$, $t(Cs)=\dim(\Lambda_s\cap\bar C^{-1}\Lambda_Z)$, and for $C$ uniform in the Clifford group $\bar C^{-1}\Lambda_Z$ is a uniform Lagrangian
($\mathrm{Sp}(2n,2)$ is transitive on Lagrangians and the Clifford group surjects onto it).

**Theorem 3.2 (S9044; PROVED).** For every $\psi\ne0$ with $M=\chi(\psi)$:
1. $\chi(\psi)\le\min_C\mathrm{fs}(C\psi)\le2M-1$ (this is S4260(1)/S4500; recovered here from Lemma 3.1(2));
2. for every $c\ge0$: $\min_C\chi^{[c]}(C\psi)\le\big\lfloor(1+5.7\cdot2^{-(c+1)(c+2)/2})M\big\rfloor$;
3. **loss-free level:** if $(c+1)(c+2)/2>\log_2(3.47M)$, in particular if $c\ge\sqrt{2\log_2(3.47M)}$, then some Clifford $C$ maps an optimal
   decomposition of $\psi$ into $\mathcal S^{[c]}$, so $\chi^{[c]}(C\psi)=\chi(\psi)$. A uniform $C$ does so with probability $\ge1-3.47M2^{-(c+1)(c+2)/2}$.

*Proof.* Fix $\psi=\sum_{l\le M}a_ls_l$ and $C$ uniform; write $t_l=t(Cs_l)$. (1) $\mathrm{fs}(C\psi)\le\sum_l2^{t_l}$ by Proposition 2.1 with $Q(m)\le2^m$
(the expansion fact), and $\mathbb E\sum_l2^{t_l}<2M$; an integer-valued variable with mean $<2M$ takes a value $\le2M-1$.
(2) $\chi^{[c]}(C\psi)\le\sum_lQ((t_l-c)_+)\le\sum_l2^{(t_l-c)_+}$, and $2^{(t-c)_+}-1=\sum_{j=c+1}^t2^{j-c-1}$, so by Lemma 3.1(3)
$$\mathbb E\big[2^{(t-c)_+}-1\big]<3.47\sum_{i\ge0}2^{\,i-(c+1+i)(c+2+i)/2}\le3.47\cdot2^{-(c+1)(c+2)/2}\sum_{i\ge0}2^{-i(i+1)/2}<5.7\cdot2^{-(c+1)(c+2)/2},$$
using $i-\frac{(c+1+i)(c+2+i)}2=-\frac{(c+1)(c+2)}2-\frac{i(2c+1)}2-\frac{i^2}2\le-\frac{(c+1)(c+2)}2-\frac{i(i+1)}2$ and $\sum_i2^{-i(i+1)/2}<1.642$.
(3) Union bound with Lemma 3.1(3) at $j=c+1$ over the $M$ members. $\square$

So the brief's F2 is right in spirit and weak in form: the generic frame costs a factor $<2$ at level $0$ (S4500), and **nothing** at
level $c\approx\sqrt{2\log_2\chi}$. For $\chi(\psi)\le n^{A}$ the loss-free level is $c=O(\sqrt{A\log n})$, not constant. At constant $c$ the
loss is a factor $1+O(2^{-c^2/2})$, never exactly $1$ by this argument once $M\gg2^{c^2/2}$.
Corollary (PROVED, from item 2 and Proposition 2.1(2)): for each fixed $c$, $\chi\le\min_C\chi^{[c]}(C\psi)\le\min_C\mathrm{fs}(C\psi)\le2\chi-1$,
so in the generic frame every rung of the ladder is S0023 up to a factor 2.

## 4. Restricted Clifford groups (local Cliffords)

Local Cliffords $C=C_1\otimes\dots\otimes C_n$ act on $\mathbb F_2^{2n}$ through $\mathrm{Sp}(2,2)^n\cong S_3^n$, so $\bar C^{-1}\Lambda_Z$ ranges over the
$3^n$ **product Lagrangians** $P_\sigma=\bigoplus_j\langle\sigma_j\rangle$, $\sigma\in\{X,Y,Z\}^n$, uniformly when $C$ is uniform.
For a Lagrangian (or isotropic) $\Lambda$ put $W_\Lambda(x)=\sum_{g\in\Lambda}x^{|g|}$, $|g|$ the Pauli weight.

**Lemma 4.1 (S9045; PROVED).** (1) For $C$ uniform among local Cliffords, $\mathbb E\,2^{t(Cs)}=W_{\Lambda_s}(1/3)$.
(2) $W_\Lambda(1/3)\le(4/3)^n$ for every isotropic $\Lambda$, with equality for every product Lagrangian.
(3) Hence $\min_{C\text{ local}}\mathrm{fs}(C\psi)\le\sum_lW_{\Lambda_{s_l}}(1/3)\le(4/3)^n\chi(\psi)$, and this union/average bound cannot give better than $(4/3)^n$
for a decomposition made of product states.

*Proof.* (1) $2^{t}=|\Lambda_s\cap P_\sigma|=\sum_{g\in\Lambda_s}\mathbf 1[g\in P_\sigma]$, and $g\in P_\sigma$ iff $\sigma_j$ equals the letter of $g$ on each $j\in\mathrm{supp}\,g$:
probability $3^{-|g|}$. (2) Let $f(n)$ be the maximum of $\mathbb E_\sigma|\Lambda\cap P_\sigma|$ over isotropic $\Lambda$ on $n$ qubits; $f(0)=1$. For a letter
$p$ let $\Lambda_p=\{g\in\Lambda:g_1\in\{I,p\}\}$; then $\Lambda\cap P_\sigma=\Lambda_{\sigma_1}\cap P_\sigma$. Deleting qubit 1 maps $\Lambda_p$ onto an
isotropic $\Lambda'_p$ (the first letters of two elements commute, so the remainders do), with kernel $\Lambda\cap\{I,p\otimes I\}$, and maps
$\Lambda_p\cap P_\sigma$ into $\Lambda'_p\cap P_{\sigma'}$. Two different $p\otimes I,p'\otimes I$ anticommute, so at most one $p$ has a kernel of size 2. Hence
$f(n)\le\frac13(2+1+1)f(n-1)$. A product Lagrangian has $W=(1+\frac13)^n$. (3) Proposition 2.1 with $Q(m)\le2^m$, averaged. $\square$

**Proposition 4.2 (S9046; PROVED, local frames lose a factor $Q(n/3)$ at $\chi\le3$).** Let $\psi=|0^n\rangle+|+^n\rangle+|{+i}^n\rangle$, so $\chi(\psi)\le3$.
1. For every Clifford: $\min_C\mathrm{fs}(C\psi)\le5$ (Theorem 3.2(1)).
2. For every local Clifford $C$ and every $c\ge0$: $\ \chi^{[c]}(C\psi)\ge Q(\lceil n/3\rceil)/Q(c)-2$; in particular $\mathrm{fs}(C\psi)\ge Q(\lceil n/3\rceil)-2$.
3. Some local Clifford has $\mathrm{fs}(C\psi)\le3Q(\lceil n/3\rceil)$.

*Proof.* A single-qubit Clifford permutes the three Pauli axes, so it sends $|0\rangle,|+\rangle,|{+i}\rangle$ to eigenstates of three *different*
axes. Hence at each qubit exactly one of the three product states $a=C|0^n\rangle$, $b=C|+^n\rangle$, $e=C|{+i}^n\rangle$ has a computational
factor, so $t(a)+t(b)+t(e)=n$ and one of them, say $a$, has $t(a)\ge\lceil n/3\rceil$, computational exactly on a set $S$. Write $a=|x_S\rangle\otimes a'$; on
$S$ the factors of $b$ and $e$ are $X$- or $Y$-eigenstates, so $b=b_S\otimes b'$, $e=e_S\otimes e'$ with $b_S,e_S$ phases on $\mathbb F_2^S$, and $a'$ has full support.
Fix $y\in\mathbb F_2^{S^c}$. Then $\langle y_{S^c}|C\psi=a'(y)|x_S\rangle+b'(y)b_S+e'(y)e_S$ with $a'(y)\ne0$. If $C\psi$ lies in the span of $K$ members of
$\mathcal S^{[c]}$, slicing (Lemma 1.2) puts $|x_S\rangle$ in the span of $K+2$ members of $\mathcal S^{[c]}$ on $|S|$ qubits, so
$K+2\ge\chi^{[c]}(|0^{|S|}\rangle)\ge Q(|S|)/Q(c)$ (Proposition 2.2; translation by $x_S$ preserves the class). $Q$ is nondecreasing. (3): choose the
$C_j$ so that each of $a,b,e$ is computational on at most $\lceil n/3\rceil$ qubits; a product state computational on $t$ qubits and full-support
elsewhere has $\mathrm{fs}\le Q(t)$ (phases tensored with a phase are phases). $\square$

With $Q(m)\ge\lceil m/2\rceil+1$ (S4518) and $Q(m)=\Omega(m^2/\log m)$ (S4498(2), $\ell=0$), the local-Clifford loss at $\chi\le3$ is
$\Omega(n^2/\log n)$, and it is $\Theta(Q(n/3))$ exactly. **So no transfer $\min_{C\text{ local}}\chi^{[c]}(C\psi)\le F(\chi(\psi))$ with $F$
independent of $n$ exists**, and a local-frame transfer is at least as lossy as $Q(n/3)$ in general; the generic-frame factor 2 needs entangling Cliffords.

**Proposition 4.3 (S9047; PROVED, the local frames of $T^{\otimes n}$).** Let $G_Z$ be the group of Cliffords $C$ with $\bar C\Lambda_Z=\Lambda_Z$
(generated by diagonal Cliffords, Pauli $X$'s, and $GL_n(\mathbb F_2)$ acting by $|x\rangle\mapsto|Ax\rangle$). Then $t(Cs)=t(s)$ for $C\in G_Z$, so
$\chi^{[c]}(C\psi)=\chi^{[c]}(\psi)$. Put $|\tau\rangle=|0\rangle+\omega|1\rangle$ and $|\eta\rangle=\cos\frac\pi8|0\rangle+\sin\frac\pi8|1\rangle$. For every local Clifford $C$ there are
$r\in\{0,\dots,n\}$, a permutation $\pi$ and $C'\in G_Z$ with $CT^{\otimes n}\propto C'\pi(\tau^{\otimes(n-r)}\otimes\eta^{\otimes r})$. Hence
$$\min_{C\text{ local}}\chi^{[c]}(CT^{\otimes n})=\min_{0\le r\le n}\chi^{[c]}(\tau^{\otimes(n-r)}\otimes\eta^{\otimes r}),$$
a minimum over $n+1$ explicit product frames. Also every Clifford symmetry $C_j$ of F3 and every permutation lies in $G_Z$.

*Proof.* $t(Cs)=\dim(\bar C\Lambda_s\cap\Lambda_Z)=\dim(\Lambda_s\cap\bar C^{-1}\Lambda_Z)=t(s)$. The single-qubit Clifford orbit of $|\tau\rangle$ is the 12 states with Bloch
vectors $2^{-1/2}(\pm1,\pm1,0)$ and permutations. Single-qubit elements of $G_Z$ are those fixing the $z$-axis as a line: rotations by $\frac\pi2$ about $z$
($S$) and the flip $X$. They act transitively on the four vectors with $z=0$ and on the eight with $z=\pm2^{-1/2}$ (rotate about $z$, flip with $X$).
Representatives: $\tau$ (Bloch $2^{-1/2}(1,1,0)$) and $\eta$ (Bloch $2^{-1/2}(1,0,1)$). Permute coordinates to put the $\eta$-type factors last.
Symmetries: $C_j$ is $X_j$ followed by a diagonal Clifford. $\square$

So restricting the frame to local Cliffords leaves exactly $n+1$ candidate frames for $T^{\otimes n}$, all of the form "product of full-support
one-qubit magic states", and the computational frame is $r=0$. Nothing in Sections 2–3 compares them. For $C^{\otimes n}$ (same Clifford on every
qubit, which is what keeps $D^n_k$ symmetric) there are only three frames up to $G_Z$: $Z$, $X$, $Y$.

**Remark 4.4 (from S4503; PROVED there).** For $S_n$-invariant targets (including $T^{\otimes n}$ and $D^n_k$) the correct restricted family is not
local: one fixed entangling Clifford $H^{\otimes n}D_{B_0}$ gives $\chi(\psi)\le\mathrm{fs}(H_uD_{B_0}\psi)\le(1+T_n)\chi(\psi)$, $T_n<n^3/6+n^2$.
The proof averages $B_0$ over its $S_n$-conjugates; it needs a frame $\mathcal L_{B_0}$ whose $S_n$-orbit is spread out. The computational frame is
$S_n$-fixed (and fixed by all of $G_Z$), so this averaging does nothing there.

**Lemma 4.5 (S9048; PROVED).** $\Lambda_Z$ is the only Lagrangian fixed by the symplectic images $\bar C_1,\dots,\bar C_n$ of the one-qubit symmetries
$C_j$ of $T^{\otimes n}$ (F3). *Proof.* $\bar C_j$ swaps the letters $X,Y$ at qubit $j$ and fixes $Z$. If $L$ is fixed and $g\in L$ has letter $X$ or $Y$ at $j$, then
$g+\bar C_jg\in L$ is $Z$ at $j$ and $I$ elsewhere ($X+Y=Z$ in $\mathbb F_2^2$), and it anticommutes with $g$: contradiction. So $L\subseteq\Lambda_Z$, hence $L=\Lambda_Z$. $\square$

So for $T^{\otimes n}$ the computational frame is canonical: it is the one frame that the symmetry group of the target singles out, and any
averaging over symmetries (the mechanism of S4500–S4503) keeps it fixed. A lower bound proved in this frame cannot be transported to a
generic frame by symmetry; it must be transported by a bound on $\chi^{[c]}/\chi$, which Section 6 shows is not available.

## 5. Consequences

### 5a. Targets and frames where $\chi^{[c]}\approx\chi$

**Proposition 5.1 (S9050; PROVED).** Fix $c\ge0$.
1. *Generic frames.* For every $\psi$: $\chi\le\chi^{[c]}(C\psi)\le2\chi-1$ for some $C$; $\chi^{[c]}(C\psi)=\chi(\psi)$ for a uniform $C$ with probability
   $\ge1-3.47\chi2^{-(c+1)(c+2)/2}$ (Theorem 3.2).
2. *Any frame, a sufficient condition.* If $\psi$ has a decomposition of size $K$ all of whose members have $t\le c+m$, then $\chi^{[c]}(\psi)\le Q(m)K\le2^{\lceil m/2\rceil}K$.
   So $\chi^{[c]}(\psi)\le n^{o(1)}\chi(\psi)$ whenever some decomposition of size $n^{o(1)}\chi$ has all codimensions $\le c+o(\log n)$.
3. *Slices.* $\chi^{[c]}(\langle y_R|\psi)\le\chi^{[c]}(\psi)$ (Lemma 1.2), and for $\psi=\phi\otimes\phi'$, $\chi^{[c]}(\phi)\le\chi^{[c]}(\psi)$ when $\phi'$ has a nonzero amplitude.
4. *Large gaps.* $|0^n\rangle$: $\chi=1$, $Q(n)/Q(c)\le\chi^{[c]}\le Q(n-c)$. $|0^m\rangle\otimes T^{\otimes(n-m)}$: $\chi=\chi(T^{\otimes(n-m)})$ (a $|0\rangle$ factor is free under $\chi$,
   by slicing and tensoring), while $\chi^{[c]}\ge Q(m)/Q(c)$ by item 3.
5. *Dicke layers, computational frame.* $Q(n-k)/Q(c)\le\chi^{[c]}(D^n_k)\le\min\big(Q(n-c)\chi(D^n_k),\,2^{\lceil n/2\rceil}\big)$. For fixed $k$ and $c$,
   $\chi^{[c]}(D^n_k)\le n^{O(1)}$ for all $n$ iff $Q(n)\le n^{O(1)}$ (the level-$c$ form of S8866).

*Proof.* (1) Theorem 3.2 and $\chi^{[c]}\le\mathrm{fs}$. (2) Proposition 2.1(1). (3) Lemma 1.2 with $\langle y|$ on the $\phi'$ register, $\phi'(y)\ne0$.
(4) Proposition 2.2 and item 3; for $\chi$: $\chi(\phi\otimes|0\rangle)\le\chi(\phi)$ by tensoring and $\ge$ by R1 with $\langle0|$. (5) Pinning: for $|T|=k$,
$\langle1_T|D^n_k=|0^{n-k}\rangle$, so item 3 and Proposition 2.2 give the lower bound. Upper: Proposition 2.1(2) with $c'=n$, and S4481 with
$\chi^{[c]}\le\mathrm{fs}$. Equivalence: if $Q(n)\le n^A$ then $\chi^{[c]}(D^n_k)\le\binom nkn^A$; if $\chi^{[c]}(D^n_k)\le n^A$ for all $n$ then $Q(h)\le Q(c)(h+k)^A$. $\square$

Reading. In the computational frame $\chi^{[c]}$ at constant $c$ is within $n^{o(1)}$ of $\chi$ exactly for targets that have near-optimal
decompositions of codimension $c+o(\log n)$; for targets with a computational-basis factor of size $m$ it is at least $Q(m)/Q(c)$ whatever $\chi$ is.
For $T^{\otimes n}$ neither alternative is proved; the decompositions in the ledger (QPG cat states, the $\chi(T^{\otimes n+4})\le3\chi(T^{\otimes n})$ recursion,
$T^{\otimes2}=(|00\rangle+i|11\rangle)+\omega(|01\rangle+|10\rangle)$) have members of codimension linear in $n$ (cat states have $t=n-1$ per block, and $t$ adds under $\otimes$).

### 5b. What transfers to S0023

**Proposition 5.2 (S9051; PROVED, transfer statements).** Let $\psi=T^{\otimes n}$ (or any target), $M=\chi(\psi)$, $X\ge1$, $c\ge0$.
1. *Generic frame, lossless.* If $\chi^{[c]}(C\psi)\ge X$ for a set of Cliffords of density $\delta>3.47X\,2^{-(c+1)(c+2)/2}$, then $\chi(\psi)\ge X$.
2. *Generic frame, any $c$.* If $\chi^{[c]}(C\psi)\ge X$ on density $\delta$, then $\chi(\psi)>\delta X/2$ (the level-$c$ form of S4502).
3. *One fixed frame for $S_n$-invariant targets.* $\chi^{[c]}(H_uD_{B_0}\psi)\ge X$ implies $\chi(\psi)\ge X/(1+T_n)$, $T_n<n^3/6+n^2$ (S4503 and $\chi^{[c]}\le\mathrm{fs}$).
4. *Computational frame.* $\chi^{[c]}(\psi)\ge X$ implies: every decomposition of $\psi$ of size $<X/Q(m)$ (in particular of size $<X2^{-\lceil m/2\rceil}$) has a member
   with support codimension $>c+m$. Nothing else is proved; $\chi(\psi)\ge X/R_c(\psi)$ with $R_c(\psi):=\chi^{[c]}(\psi)/\chi(\psi)\le Q(n-c)$.
5. *Local frames.* By Proposition 4.2 the ratio $\chi^{[c]}(C\psi)/\chi(\psi)$ over the best local $C$ can be $\ge Q(\lceil n/3\rceil)/Q(c)-2$ at $\chi\le3$.

*Proof.* (1) If $M<X$, Theorem 3.2(3) gives $\chi^{[c]}(C\psi)=M<X$ off a set of density $<3.47M2^{-(c+1)(c+2)/2}<\delta$. Contradiction.
(2) $\chi^{[c]}(C\psi)\le\mathrm{fs}(C\psi)\le\sum_l2^{t_l}$ and $\mathbb E\sum_l2^{t_l}<2M$, so $\delta\le\Pr[\sum_l2^{t_l}\ge X]<2M/X$.
(3) $\chi^{[c]}\le\mathrm{fs}$ and S4503. (4) Proposition 2.1(1): if all members had $t\le c+m$ the size would be $\ge X/Q(m)$. (5) Proposition 4.2. $\square$

Scale of item 4. To reach S0023 from a bound $\chi^{[c]}(T^{\otimes n})\ge n^{2+\epsilon}$ in the computational frame one needs, in addition, a decomposition-level
statement: "decompositions of $T^{\otimes n}$ of size $\le n^{2+\epsilon/2}$ can be replaced, at polynomial cost $n^{\epsilon/2}$, by ones with all codimensions
$\le c+\epsilon\log_2n$." That is a statement about the computational frame and $T^{\otimes n}$; nothing in the ledger or in this note gives it.

### 5c. Barriers at level $c$

**Proposition 5.3 (S9052; PROVED, barriers that persist).** Fix $c\ge0$.
1. *Padding for computational bras (S8860, S8861, S8822, hence S8863).* The extension step replaces a member with support $A$ by $2^e$ members with
   support $A'\supseteq A$, so $t$ does not increase and members of $\mathcal S^{[c]}$ stay in $\mathcal S^{[c]}$. Hence: every $\psi$ has independent decompositions
   into $\mathcal S^{[c]}$ of size $\le2\chi^{[c]}(\psi)$ that no $\langle0_S|$ kills, of size $\le2\chi^{[c]}$ that no one-qubit computational bra kills, and of size
   $\le2^{r(n,m)}\chi^{[c]}\le(2n+2)^{\lceil m/2\rceil}\chi^{[c]}$ that no computational bra on $\le m$ qubits kills. So the barrier S8863 holds verbatim for $\chi^{[c]}$:
   a kill lemma for decompositions into $\mathcal S^{[c]}$ that uses only the size $X$ proves $\chi^{[c]}>X/F$, with the same $F$.
2. *At $c=0$ this barrier is vacuous and is replaced by F4.* Phases are never killed by computational bras; the descent is the span form of F4.
3. *Peak barrier (S4504).* A valid uncertainty function for spans of $s$ members of $\mathcal S^{[c]}$ is valid for phases
   ($\mathcal S^{[0]}\subseteq\mathcal S^{[c]}$), so it exceeds $s^2/4$ (L06 Lemma 4.2); and $\chi^{[c]}\le\mathrm{fs}<4M$ on the density-$\frac14$ set of S4504. So the cap of S4504 ($O_k(n^{(k-1)/2})$ from the peak of $F_{B,k}$ at the $B$ the transfer supplies)
   holds for every level $c$.
4. *Direct-sum and pinning (S4484, S8866).* Item 5 of Proposition 5.1 is the level-$c$ form: for fixed $k$, a superpolynomial $\chi^{[c]}(D^n_k)$
   in the computational frame is implied by superpolynomial $Q$, and so says nothing about $\chi(D^n_k)$ beyond what $Q$ says.

*Proof.* (1) The extension step of `03-adversary.md` §3: pull the phase of $s$ back along an affine retraction $A'\to A$ (Lemma 1.1(b)) and multiply by the
$2^e$ characters cutting $A$ out of $A'$; each product is a phase on $A'$ (Lemma 1.1(a)). $\mathrm{codim}A'\le\mathrm{codim}A$. Pruning to an independent subfamily
keeps a subset. The sets $A'$ are those of S8860(a),(b),(c) and S8861; the kill criteria are about $A'$ only. The size bounds and the
barrier then follow exactly as in S8860–S8863. (2) A phase has support $\mathbb F_2^n$, which meets every slice. (3) Immediate from the two inclusions.
(4) Proposition 5.1(5). $\square$

**OPEN (S9053): uniformization at level $c$.** S8906/S8862 (kill-free against *all* bras on $\le m$ qubits at factor $<2N_m$) replace a member by states
$\Pi_\sigma s$ with Lagrangian $L+(\Lambda_s\cap L^\omega)$ for a random isotropic $L$ of dimension $\lceil\log_2N_m\rceil$. Their support codimension
$\dim\big((L+\Lambda_s\cap L^\omega)\cap\Lambda_Z\big)$ is not controlled, so the barrier is not proved at level $c$. SKETCH of why it should persist at a
constant extra factor: if $L$ is also chosen with $L\cap\Lambda_Z=0$ and the resulting Lagrangians behave like uniform ones, Lemma 3.1(2) gives
$\mathbb E2^{t}<2$ and Proposition 2.1 brings them back to level $c$ at factor $<2$ on average. The missing step is the distribution of
$L+(\Lambda_s\cap L^\omega)$ for fixed $s$, which is not uniform.

**Not checked.** S8966/S8967 (wave 2): I could not locate their note. If they are padding caps of the extension type (members rewritten
into larger supports), item 1 covers them, since enlarging the support never raises the codimension. If they use a Clifford twirl, OPEN S9053 applies.

## 6. The main proposition: computational frame, constant $c$, and $T^{\otimes n}$

**Theorem 6.1 (S9054; PROVED, a cap on transfer).** Fix $c\ge0$ and work in the computational frame.
1. *No target-free transfer.* There is no function $F$ with $\chi^{[c]}(\psi)\le F(\chi(\psi))$ for all $n$ and all $\psi$ on $n$ qubits: $|0^n\rangle$ has $\chi=1$ and
   $\chi^{[c]}\ge Q(n)/Q(c)\ge(\lceil n/2\rceil+1)/Q(c)$, unbounded; with S4498(2) it is $\Omega(n^2/\log n)$. The same holds inside the class of targets
   $|0^m\rangle\otimes T^{\otimes(n-m)}$, whose $\chi$ is $\chi(T^{\otimes(n-m)})$ and whose $\chi^{[c]}$ is $\ge Q(m)/Q(c)$.
2. *For $T^{\otimes n}$ the only proved transfer is vacuous.* $\chi^{[c]}(T^{\otimes n})\ge X$ implies $\chi(T^{\otimes n})\ge X/R_c(n)$ with $R_c(n)=\chi^{[c]}(T^{\otimes n})/\chi(T^{\otimes n})$,
   and the only proved bound is $R_c(n)\le Q(n-c)\le2^{\lceil(n-c)/2\rceil}$ (Proposition 2.1). For $X=n^{O(1)}$ this gives nothing.
3. *Symmetry averaging is inert in this frame.* Every Clifford symmetry of $T^{\otimes n}$ generated by $S_n$ and the $C_j$ lies in $G_Z$, so it preserves the
   codimension of every member of every decomposition (Proposition 4.3); averaging over such symmetries (the mechanism of S4500–S4503) returns the
   cost $\sum_lQ((t_l-c)_+)$ unchanged. And $\Lambda_Z$ is the only frame fixed by the $C_j$ (Lemma 4.5).
4. *What it does imply.* $\chi^{[c]}(T^{\otimes n})\ge n^{2+\epsilon}$ implies: for every even $m\ge0$, every decomposition of $T^{\otimes n}$ with fewer than
   $n^{2+\epsilon}2^{-m/2}$ members has a member with support codimension $>c+m$ (Proposition 5.2(4), $Q(m)\le2^{m/2}$ for even $m$).
5. *Direction of implication.* $\chi\le\chi^{[c]}$ in every frame, so S0023 implies $\chi^{[c]}(T^{\otimes n})\ge n^{2+\epsilon}$ for every $c$ and frame. A superquadratic
   bound on $\chi^{[c]}(T^{\otimes n})$ in the computational frame is therefore a **necessary** consequence of S0023 and is not known to be sufficient; it is
   equivalent to S0023 (up to $n^{o(1)}$) exactly under OPEN S9055 below.

*Proof.* (1) Propositions 2.2 and 5.1(4); $Q(n)\ge\lceil n/2\rceil+1$ is S4518. (2) Proposition 2.1(2) with $c'=n$, and $Q(m)\le2^{\lceil m/2\rceil}$.
(3) Proposition 4.3: $t(gs)=t(s)$ for $g\in G_Z$, so for each $g$ the decomposition $\{gs_l\}$ of $gT^{\otimes n}\propto T^{\otimes n}$ has the same codimension profile;
Lemma 4.5. (4) Proposition 5.2(4). (5) $\mathcal S^{[c]}\subseteq\mathcal S^{[n]}$. $\square$

Contrast (PROVED, Proposition 5.2(1)–(3)): in a uniformly random frame, or in the one fixed frame $H^{\otimes n}D_{B_0}$ of S4503, a superquadratic bound
on $\chi^{[c]}$ of the transformed $T^{\otimes n}$ (at any $c$, lossless for density $>3.47X2^{-(c+1)(c+2)/2}$ of frames; loss $\le n^3/6+n^2$ for $B_0$) **is** S0023.
So "only a special frame can be easier" is correct, and the computational frame is exactly the special frame of $T^{\otimes n}$ (Lemma 4.5).

**OPEN (S9055).** Is $\mathrm{fs}(T^{\otimes n})\le n^{O(1)}\chi(T^{\otimes n})$, or does $\mathrm{fs}(T^{\otimes n})/\chi(T^{\otimes n})$ grow superpolynomially (for example
$\ge Q(\Omega(n))/\mathrm{poly}$)? Either answer settles whether the computational frame is a polynomial-loss proxy for S0023. A first concrete test is
whether some optimal decomposition of $T^{\otimes n}$ for $n\le7$ has all codimensions $\le1$; the known ones do not (cat members, $t$ additive under $\otimes$).
No tool in this note bounds $R_0(n)$ from below: the slicing lower bounds of Proposition 2.2 need a computational-basis factor, and $T^{\otimes n}$ has none
in any local frame (Proposition 4.3: all factors have full support).

## 7. Proposed cards

In `cards-12/`. Ids used S9040–S9055; S9056–S9059 unused.

| id | content | status |
|---|---|---|
| S9040 | ladder $\chi^{[c']}\le\chi^{[c]}\le Q(c'-c)\chi^{[c']}$, termwise cost $Q((t-c)_+)$ | PROVED |
| S9041 | sharpness at $c=0$; $Q(d)/Q(c)\le\chi^{[c]}(|0^d\rangle)\le Q(d-c)$ | PROVED |
| S9042 | is $\chi^{[c]}(|0^d\rangle)=Q(d-c)$? | OPEN |
| S9043 | Lagrangian intersection counts, $\mathbb E|L\cap L_0|<2$, tail $3.47\cdot2^{-j(j+1)/2}$ | PROVED |
| S9044 | generic frame: factor $2$ at $c=0$, loss-free at $c\ge\sqrt{2\log_2(3.47\chi)}$ | PROVED |
| S9045 | local frames: $\mathbb E2^t=W_\Lambda(1/3)\le(4/3)^n$ | PROVED |
| S9046 | local frames lose $Q(n/3)$ at $\chi\le3$ | PROVED |
| S9047 | local frames of $T^{\otimes n}$ are the $n+1$ products $\tau^{n-r}\eta^r$; $G_Z$ preserves codimension | PROVED |
| S9048 | $\Lambda_Z$ is the only frame fixed by the symmetries of $T^{\otimes n}$ | PROVED |
| S9049 | phase calculus; slices do not raise codimension | PROVED |
| S9050 | where $\chi^{[c]}\approx\chi$; Dicke layers at level $c$ | PROVED |
| S9051 | transfer statements (generic lossless, S4502/S4503 at level $c$, computational) | PROVED |
| S9052 | padding barriers S8860/S8861/S8863 and the peak cap persist at level $c$ | PROVED |
| S9053 | uniformization S8906 at level $c$ | OPEN |
| S9054 | cap: superquadratic $\chi^{[c]}(T^{\otimes n})$ in the computational frame implies nothing proved for $\chi$ | PROVED |
| S9055 | is $\mathrm{fs}(T^{\otimes n})\le n^{O(1)}\chi(T^{\otimes n})$? | OPEN |

Duplicates to note for the coordinator: S9044(1) is S4260(1)/S4500; S9040 at $c=0$ is S4483; S9052 restates S8860/S8861/S8863 at level $c$.

## Hand-back

Line 12, note `attacks/round51-restriction/23-codimension-ladder.md`, cards S9040–S9055 in `cards-12/`.
- Prior work: F2 is already carded and stronger. S4260(1)/S4500 give $\chi\le\min_C\mathrm{fs}(C\psi)\le2\chi-1$, a factor 2 rather than $2^{O(\sqrt{\log\chi})}$. F1 at $c=0$ is S4483.
- PROVED F1 (S9040): $\chi^{[c']}\le\chi^{[c]}\le Q(c'-c)\chi^{[c']}$, with the $\mathbb Z_4$ phase calculus written out (S9049). The constant is attained at $c=0$ (S9041). For $c\ge1$ only $Q(d)/Q(c)\le\chi^{[c]}(|0^d\rangle)\le Q(d-c)$ is known (S9042, OPEN).
- PROVED F2 with constants (S9043, S9044): $\Pr[\dim(L\cap L_0)\ge j]<3.47\cdot2^{-j(j+1)/2}$ and $\mathbb E|L\cap L_0|<2$. At $c\ge\sqrt{2\log_2(3.47\chi)}$ a random Clifford loses nothing: $\chi^{[c]}(C\psi)=\chi$.
- PROVED local Cliffords (S9045–S9047): the average gives only $(4/3)^n$. $|0^n\rangle+|+^n\rangle+|{+i}^n\rangle$ ($\chi\le3$) needs $\ge Q(n/3)-2$ phases in every local frame. $T^{\otimes n}$ has exactly $n+1$ local frames up to codimension-preserving Cliffords.
- PROVED (S9048): $\Lambda_Z$ is the only frame fixed by the symmetries of $T^{\otimes n}$. So symmetry averaging (S4500–S4503) cannot move the computational frame.
- PROVED cap (S9054): a superquadratic bound on $\chi^{[c]}(T^{\otimes n})$ in the computational frame, constant $c$, implies no bound on $\chi(T^{\otimes n})$ by any proved inequality. The only bound is $\chi^{[c]}/\chi\le Q(n-c)$, and no target-free transfer exists ($|0^n\rangle$). What it does give: every decomposition with fewer than $n^{2+\epsilon}2^{-m/2}$ members has a member of codimension $>c+m$. In a generic frame, or the S4503 frame, the same bound is S0023 (S9051).
- PROVED barriers (S9052): S8860/S8861/S8863 padding and the S4504 peak cap hold at every level $c$. OPEN (S9053): uniformization S8906 at level $c$. S8966/S8967 were not located.
- OPEN, and the most useful next step (S9055): decide whether $\mathrm{fs}(T^{\otimes n})\le n^{O(1)}\chi(T^{\otimes n})$. One concrete route: test whether near-optimal decompositions of $T^{\otimes n}$ can be pushed to codimension $O(\log n)$ at polynomial cost. Equivalently: is the computational frame a polynomial-loss proxy for S0023?
