# Line 65: is tau_3(4) equal to 7 or 8?

Status: DONE. **$\tau_3(4)=8$ PROVED** by hand (Theorem 65.5), so $\tau_3(\ell)=2\ell$ for $\ell\le4$. Consequently the first open instance of Q$_5$, $\tau_3(6)\ge11$, holds, and $\tau_3(\ell)\ge\lfloor3\ell/2\rfloor+2$ for $\ell\ge3$ (Corollary 65.6). Also PROVED: $\chi_{\rm sub}((|0\rangle+2|1\rangle)\otimes\mathbb C^4)=7$ with an explicit family, $\chi_{\rm sub}(W_3\otimes\mathbb C^4)\ge7$, and, for every $\ell$, a counting rule for hyperplane sets and a conditional classification of the terms at a $+1$ step. OPEN: $\tau_3(5)\in\{9,10\}$, which needs DP$_5$ and a collinearity step (Section 2). All unrefereed.

Ids: S34640–S34669 (used S34640–S34647). Proposed cards: `cards-65/`.

Card map: S34640 = Lemma 65.2; S34641 = Lemma 65.3; S34642 = Theorem 65.5; S34643 = (G1) with (R2), (R3); S34644 = Corollary 65.6; S34645 = DP$_\ell$ (question); S34646 = (G3); S34647 = Q $\tau_3(5)=10$.

## 0 Inputs read

- `00-brief.md`, `README.md`.
- `58-tau-growth.md` (all), `cards-58/S34435`; `64-referee-58.md` (all), `cards-64/S34610`.
- `43-pencil-tau.md` (all); `48-referee-43.md` Sections 1.5–1.7 (Theorem 48.1 and Lemmas A–D); `54-referee-S34072.md` (all).
- Ledger S0120, S0123 (statements), S0372 (title). Searched `round52-first-rungs/` and `ledger/INDEX.md` for subspace ranks of $\phi\otimes\mathbb C^{2^k}$ and for multiplicativity of $\chi_{\rm sub}$; nothing on $\chi_{\rm sub}(W_3\otimes\mathbb C^4)$ was found.

Notation (as in files 43, 48, 54, 58). Reduced form: $L'$ two qubits, $h=\mathbf 1_N=|01\rangle+|10\rangle+|11\rangle=2|{+}{+}\rangle-|00\rangle$, $N=\mathbb F_2^2\setminus0$. A vector on $L'\otimes P'$ is a matrix $M(x,y)$ (row $x\in\mathbb F_2^2$). $\Pi^\varepsilon_Q=\frac12(1+\varepsilon Q)$. $\mathrm{ex}(W)=\chi_{\rm sub}(W)-\dim W$ ([[S34430]]). Bilinear and Hermitian perps are written $\perp$; all vectors below are real unless said otherwise, so the two agree.

## 1 Claims

### 65.1 The reduced form at $\ell=4$ (PROVED, elementary)

Odd strings of $P$ (four qubits) are identified with $\mathbb F_2^3$ by $y\mapsto(y_1,y_2,y_3)$ ($y_4$ is the parity complement): a CNOT circuit followed by removal of a constant qubit. Then $e_1,e_2,e_3,e_4\mapsto100,010,001,000$, and
$$\tau_3(4)=\chi_{\rm sub}(U),\qquad U=h\otimes\mathbb C[E]\subset\mathbb C^4_{L'}\otimes\mathbb C^8_{P'},\qquad E=\{000,100,010,001\},$$
exactly as in 43.5 and 54 §1 (both registers, [[S33920]]). Write $\bar y=y+111$. $E$ is an affine basis of $\mathbb F_2^3$ (its sum is $111\ne0$), and $E^c=\{\bar d:d\in E\}$. The $14$ affine planes are of three kinds:
- $H_d=(E\setminus d)\cup\{\bar d\}$ (four; $|H_d\cap E|=3$); their complements $A_d=\{d\}\cup\{\bar d':d'\ne d\}$ (four; $|A_d\cap E|=1$);
- $G_{dd'}=\{d,d',\bar d,\bar d'\}$ (six; $|G\cap E|=2$; exactly the planes containing the direction $111$). $G_{dd'}^c=G_{d''d'''}$, where $\{d'',d'''\}=E\setminus\{d,d'\}$.

The restriction $\rho_A$ to an affine plane $A$ is a stabilizer map with $\rho_AU=h\otimes\mathbb C[A\cap E]$, which is Clifford-equivalent to $U_{|A\cap E|}$. So $\rho_{H_d}$ is a drop-1 map (it is $x_k=0$ in the original coordinates), $\rho_G$ is a drop-2 map ($\mathrm{ex}=\epsilon(2)=2$), and $\rho_{A_d}$ has image $\mathbb C\,h\otimes\delta_d$, $\mathrm{ex}=1$. The bra $\langle y|_{P'}$ maps $U$ onto $\mathbb Ch$ ($y\in E$, $\mathrm{ex}=1$) or $0$ ($y\in E^c$).

Throughout 65.2–65.6 assume $\tau_3(4)=7$ (a $+1$ step, as $\tau_3(3)=6$), and let $F=\{s_1,\dots,s_7\}$ be a minimal family, $V=\mathrm{span}F$, $\pi:V\to V/U\cong\mathbb C^3$, $e=3$. [[S34435]] applies: (b) no term is killed by a map with $\mathrm{ex}(\Phi U)\ge3$; (c) the $\pi(s_j)$ are pairwise independent; (d) a map with $\mathrm{ex}(\Phi U)=2$ kills at most one term; [[S34430]]: the terms killed by $\Phi$ span at most $3-\mathrm{ex}(\Phi U)$ dimensions in $V/U$. Write $\pi_j=\pi(s_j)$, $M_j$ for the $4\times8$ matrix of $s_j$, $m_{j,y}$ for its column $y$ (a multiple of a stabilizer state on $L'$, or $0$), and $S_j\subseteq\mathbb F_2^3$ for its column support (an affine subspace).

### 65.2 A drop-0 map: $\tau_3(4)\ge\Sigma_2\ge7$ (PROVED)

Let $\Sigma_2=\chi_{\rm sub}(h\otimes\mathbb C^4)$, $\mathbb C^4$ the whole space of two qubits; by the rationality argument of [[S33623]](a), $\Sigma_2=\chi(W_3\otimes\phi_a\otimes\phi_b)$ for generic qubits.

**Lemma 65.2.** (a) For $Q=X^{111}Z^w$ on $P'$ and either sign, $\Pi^\pm_Q$ maps $U$ isomorphically onto $h\otimes E_\pm(Q)$, and $E_\pm(Q)$ is a $4$-dimensional stabilizer code; so $\tau_3(4)\ge\Sigma_2$. (b) For $\phi=|0\rangle+2|1\rangle$: $\chi_{\rm sub}(\phi\otimes\mathbb C^2)=4$ and $\chi_{\rm sub}(\phi\otimes\mathbb C^4)=7$. (c) $\Sigma_2\ge7$.

*Proof.* (a) $Q$ moves $y$ to $\bar y$, and $E$ meets each coset $\{y,\bar y\}$ once, so $\Pi_Q\delta_y=\frac12(\delta_y\pm\theta_y\delta_{\bar y})$ ($y\in E$) are four independent vectors of the $4$-dimensional $E_\pm(Q)$. A Clifford sends $E_\pm(Q)$ to $\mathbb C^4\otimes|0\rangle$, and stabilizer maps do not raise $\chi_{\rm sub}$.
(b) *Lower bounds.* A $3$-dimensional $V'\supseteq\phi\otimes\mathbb C^2$ is $(\psi\otimes w)^\perp$ with $\psi=2|0\rangle-|1\rangle\perp\phi$, $w\in\mathbb C^2$. A stabilizer state with matrix $S$ ($2\times2$) lies in it iff $S\bar w\in\mathbb C\phi$. Products $ab^T$ give $a(b^T\bar w)$, so they need $b^T\bar w=0$: none if $w$ is not a stabilizer state, and only $\mathbb C^2\otimes b$ ($2$ dimensions) otherwise. Full-rank $S$ are scaled one-qubit Cliffords; $S\bar w$ is a stabilizer ray if $w$ is one, and otherwise $S\bar w\in\mathbb C\phi$ holds for at most one $S$ up to scalars, because the Clifford stabilizer of the ray $\phi$ is trivial (its Bloch vector $(\frac45,0,-\frac35)$ has three distinct coordinate moduli, so no nontrivial signed permutation of determinant $1$ fixes it). Either way the span has dimension $\le2$, so $\chi_{\rm sub}(\phi\otimes\mathbb C^2)=4$ (it is $\ge3$ since $\phi$ is no stabilizer state). For $\phi\otimes\mathbb C^4$ (qubit $0$ and $P'$): a Pauli projection $\Pi^\pm_Q$ on $P'$ maps it onto $\phi\otimes E_\pm(Q)\cong\phi\otimes\mathbb C^2$ ($\mathrm{ex}=2$). Every stabilizer state on $1+2$ qubits has Schmidt rank $\le2$ across $0|P'$, so a nontrivial $\pm\mathbb 1\otimes Q$ stabilizes it and some $\Pi^\mp_Q$ kills it. [[S34430]](b) gives $\mathrm{ex}\ge3$, i.e. $\chi_{\rm sub}\ge7$.
*Upper bound (explicit).* With $z_0=|00\rangle$, $z_1=|01\rangle-|10\rangle$, $z_2=|01\rangle-|11\rangle$ (a stabilizer basis of $h^\perp$) and $s_\star=|0\rangle(|00\rangle+|11\rangle)+|1\rangle(|01\rangle+|10\rangle)$ (uniform on the even-weight code of three qubits), the seven stabilizer states $|i\rangle\otimes z_k$ ($i\in\{0,1\}$, $k\le2$) and $s_\star$ are independent and span the hyperplane $\{S:\psi^TSh=0\}$ of $\mathbb C^2\otimes\mathbb C^4$: the six products have $Sh=0$, $s_\star$ has $Sh=(1,2)^T\propto\phi$, and $\psi^T\phi=0$. This hyperplane contains $\phi\otimes g$ for every $g$.
(c) $\Pi^+_{XX}$ on $L'$ sends $h$ to $\frac12(1,2,2,1)$, which in the code basis $\frac1{\sqrt2}(|00\rangle+|11\rangle),\frac1{\sqrt2}(|01\rangle+|10\rangle)$ is $\frac1{\sqrt2}(1,2)$. So $\Pi^+_{XX}$ maps $h\otimes\mathbb C^4$ onto a Clifford image of $\phi\otimes\mathbb C^4$, and $\Sigma_2\ge7$ by (b). $\square$

So the cheapest functional route stops at $7$: the construction in (b) is the reason. (The other non-stabilizer images $\Pi_Rh$, e.g. for $R=iX^{11}Z^{01}$ the qubit $(1,-1+i)$, also give $7$, by the same construction with $w=h$, because $h^\perp$ is stabilizer-spanned and $\Pi_{\mathcal K}h$ realises every such type.)

**Corollary 65.2'.** At a $+1$ step no term is killed by $\Pi^\pm_{\mathbb 1\otimes X^{111}Z^w}$ (its image has $\mathrm{ex}=\Sigma_2-4\ge3$).

### 65.3 Only two kinds of hard terms survive (PROVED)

**Lemma 65.3.** Under the assumption $\tau_3(4)=7$, every term $s_j$ is of one of two kinds:
- ($H_d$) Schmidt rank $4$ across $L'|P'$, column support $S_j=H_d$ for some $d\in E$;
- ($L_{dd'}$) Schmidt rank $2$, column support the line $\{d,d'\}\subset E$.

*Proof.* Let $S_{P'}$ be the group of $P'$-local elements $\pm\mathbb 1\otimes Q$ of $\mathrm{Stab}(s_j)$.
(i) *$S_{P'}$ is $Z$-type.* If $Q=X^vZ^w$ with $v\notin\{0,111\}$, write $v=d_1+d_2$ ($d_1\ne d_2\in E$; the six such $v$ are the six pair sums). $\Pi^\mp_Q$ kills $s_j$, and maps $\mathbb C[E]$ onto the span of $\Pi_Q\delta_{d_1}\propto\Pi_Q\delta_{d_2}$, $\Pi_Q\delta_{d_3}$, $\Pi_Q\delta_{d_4}$, three of the four coset vectors of $E_\mp(Q)$; a Clifford encoding of $E_\mp(Q)$ sends them to three basis states of two qubits, so $\Pi^\mp_QU\cong U_3$ has $\mathrm{ex}=3$, against [[S34435]](b). (This is the drop-1 clause of [[S34431]].) $v=111$ is excluded by Corollary 65.2'.
(ii) *Supports.* The reduced state of $s_j$ on $P'$ is proportional to the projector onto the code of $S_{P'}$, which for a $Z$-type group of rank $k$ is $\mathbb C[S_j]$ with $S_j$ affine of dimension $3-k$; the Schmidt rank is $2^{3-k}\le4$, so $k\ge1$ and $S_j$ is a point, a line or a plane (Schmidt rank $1,2,4$). The drop-1 restriction $\rho_{H_d}$ kills $s_j$ iff $S_j\subseteq A_d$, which [[S34435]](b) forbids. Every point lies in some $A_d$ ($d\in A_d$, $\bar d\in A_{d'}$ for $d'\ne d$), so is every line $\{d,\bar d'\}$ ($d\ne d'$, inside $A_d$) and $\{\bar d,\bar d'\}$ (inside $A_{d''}$). Left: lines $\{d,d'\}$, lines $\{d,\bar d\}$, planes $H_d$, planes $G_{dd'}$.
(iii) *Rule N1: no term has a stabilizer element $R\otimes X^{111}Z^w$ with $R$ a Pauli on $L'$ of nonzero $X$-part.* For every such $R$ some sign $\varepsilon$ makes $\phi_R=\Pi^\varepsilon_Rh$ a non-stabilizer vector of the $2$-dimensional code $E_\varepsilon(R)$: by the $\mathrm{GL}_2(\mathbb F_2)$-symmetry of $h$ take $X$-part $11$; then $\Pi^+_{XX}h=\frac12(1,2,2,1)$, $\Pi^-_{X^{11}Z^{11}}h=\frac12(-1,2,2,1)$ (both the qubit $(1,2)$, Bloch vector $(\frac45,0,-\frac35)$), and for $R=iX^{11}Z^{01}$, $iX^{11}Z^{10}$ both signs give the qubit $(1,-1\pm i)$ (Bloch vector $(-\frac23,\pm\frac23,-\frac13)$). These Bloch vectors are fixed by no nontrivial rotation of the octahedral group (for the second, the only signed permutations fixing it are $\mathbb 1$ and $(x,y,z)\mapsto(-y,-x,z)$, of determinant $-1$), so the proof of 65.2(b) gives $\chi_{\rm sub}(\phi_R\otimes\mathbb C^4)\ge7$. Now $\Phi=\Pi^\varepsilon_R\Pi^\delta_Q$ ($Q=X^{111}Z^w$) maps $U$ onto a Clifford image of $\phi_R\otimes\mathbb C^4$, $\mathrm{ex}(\Phi U)\ge3$, so it kills no term. If $\sigma R\otimes Q\in\mathrm{Stab}(s_j)$, choose $\delta=-\sigma\varepsilon$: then $-(\varepsilon R)(\delta Q)\in\mathrm{Stab}(s_j)$ and $\Phi s_j=0$. Contradiction.
(iv) *N1 removes $\{d,\bar d\}$ and $G_{dd'}$.* The $X$-parts of $\mathrm{Stab}(s_j)$ form the direction space $\mathcal A_0$ of the support $\mathcal A\subseteq\mathbb F_2^2\times\mathbb F_2^3$ of $s_j$, and those with $P'$-component $111$ form a coset $(u_0+D)\times\{111\}$, $D=\{u:(u,000)\in\mathcal A_0\}$. If $111\in(S_j)_0$ (the cases $\{d,\bar d\}$ and $G_{dd'}$), N1 forces $u_0+D=\{0\}$, so $D=0$ and $(0,111)\in\mathcal A_0$. Then $\mathcal A_0$ maps isomorphically onto $(S_j)_0$, and its $L'$-projection kills $(0,111)$, so it has dimension at most $\dim(S_j)_0-1$; the $L'$-support of $s_j$ is a coset of it. For a line this makes the $L'$-support a point, i.e. Schmidt rank $1$, not $2$. For a plane it makes the $L'$-support at most $2$ points, while Schmidt rank $4$ needs all four. $\square$

### 65.4 Four counting rules (PROVED)

Call a set $C$ of terms *collinear* if $\dim\pi(\mathrm{span}\,C)\le2$ (the points $[\pi_j]\in\mathbb P^2$ lie on a line). Assume $\tau_3(4)=7$ throughout.

**(R1) Restrictions to the planes $G$.** For each pair $d\ne d'$ at most one term has $S_j\subseteq G_{dd'}$; in particular at most one term of kind $L_{dd'}$. *Proof.* $\rho_{G_{d''d'''}}$ kills exactly the terms with $S_j\subseteq G_{dd'}$, and $\mathrm{ex}(\rho_{G_{d''d'''}}U)=\mathrm{ex}(h\otimes\mathbb C[\{d'',d'''\}])=\sigma(3)-2=2$ ([[S33460]]; $\{d'',d'''\}$ is a line of the plane $G_{d''d'''}$). [[S34435]](d). $\square$

**(R2) Columns.** For every $y\in\mathbb F_2^3$ covered by at least one term, the set $N_y=\{j:y\notin S_j\}$ is collinear. *Proof.* $\Phi=\langle y|_{P'}$ has $\Phi V\ne0$, and $V\cap\ker\Phi\supseteq U+\mathrm{span}\{s_j:j\in N_y\}$, of dimension $4+\dim\pi(\mathrm{span}N_y)$ (for $y\in E^c$, $\Phi U=0$; for $y\in E$ the kernel on $U$ is only $3$-dimensional but then $\dim\Phi V\ge\chi(h)=2$). So $1\le7-4-\dim\pi(\mathrm{span}N_y)$, resp. $2\le7-3-\dim\pi(\mathrm{span}N_y)$. $\square$ (This is the proof of [[S34430]] with $\dim\Phi V$ in place of $\chi_{\rm sub}(\Phi U)$.)

**(R3) Collinear sets are small.** Every collinear set has at most $4$ terms. *Proof.* $X=\mathrm{span}\,C$ has dimension $|C|$ (a minimal family is independent), so $X\cap U=h\otimes F$ with $\dim F\ge|C|-2$. If $\dim F=4$, $X\supseteq U$ and $\tau_3(4)\le\dim X\le6$, against [[S34433]]. If $\dim F=3$, a coordinate restriction $\rho_{H_d}$ with $d$ outside the zero set of the normal of $F$ maps $F$ onto $\mathbb C[E\setminus d]$, so $|C|\ge\chi_{\rm sub}(h\otimes F)\ge\tau_3(3)=6$ ([[S34070]](a), [[S34073]]), and then $\dim F\ge4$. So $\dim F\le2$ and $|C|\le4$. $\square$

**(R4) Local NC3.** No three terms of kind $H_d$ (same $d$) are collinear. *Proof.* Three collinear terms satisfy $\sum_ja_j\pi_j=0$, with all $a_j\ne0$ by [[S34435]](c), so $\sum_ja_js_j=hf^T\ne0$ ($F$ is independent), with $f$ supported on $H_d\cap E$. The Clifford on $P'$ (CNOTs and $X$'s) that maps $\mathbb C[H_d]$ onto $\mathbb C^4\otimes|0\rangle$ by an affine bijection $H_d\to\mathbb F_2^2$ turns the three Schmidt-rank-$4$ terms into scaled two-qubit Clifford matrices $M_j$ ($M=cC^T$, 54 §1) with $\sum_ja_jM_j=hf'^T$, $f'\ne0$. This is excluded by Theorem 48.1 ([[S34072]]), which has no condition on $f$. $\square$

### 65.5 The theorem: $\tau_3(4)=8$ (PROVED)

**Theorem 65.5.** $\tau_3(4)=8$. Equivalently $\chi\big(W_3\otimes(t_1|1000\rangle+t_2|0100\rangle+t_3|0010\rangle+t_4|0001\rangle)\big)=8$ for $t$ linearly independent over $\mathbb Q(i)$, and $\tau_3(\ell)=2\ell$ for $\ell\le4$.

*Proof.* $7\le\tau_3(4)\le8$ ([[S34433]], subadditivity). Suppose $\tau_3(4)=7$ and take $F$ as in 65.1. By Lemma 65.3 every term is of kind $H_d$ or $L_{dd'}$; let $n_d$ be the number of terms of kind $H_d$ and $l$ the number of kind $L$, so $\sum_dn_d+l=7$.
- By (R1), $l\le6$, so some $n_d\ge1$.
- Fix $d$ with $n_d\ge1$. The point $\bar d\in E^c$ lies in $H_d$, in no $H_{d'}$ ($d'\ne d$) and in no line of $E$, so it is covered exactly by the $n_d$ terms of kind $H_d$. By (R2) the other $7-n_d$ terms are collinear, and by (R3) $7-n_d\le4$, i.e. $n_d\ge3$.
- The point $d\in E$ is not in $H_d$, so the terms of kind $H_d$ lie in $N_d$, which is collinear by (R2). Three of them are collinear, against (R4).
So $\tau_3(4)\ne7$. The $\chi$ form is [[S33623]](a) in the linear-independence form (54 §1). $\square$

The proof uses no case analysis of Cliffords beyond Theorem 48.1, and of [[S34435]] only (b), (c), (d); the disjointness (e) is used only in the special form (R1). It is pure hand reasoning, NORM-free, with no 2-adic argument.

Where the six-term relation of [[S34436]]/[[S34610]] went: its six terms are of kind $H_{000}$ (full type on $\{e_1,e_2,e_3,111\}$). In a $7$-term family, (R2) at $\bar d$ and (R3) would force at least three such terms, and (R4) forbids three on one plane. So the step from relations to columns is what (e) alone could not do: the zero columns of $U$ on $E^c$ force every term that touches $E^c$ to come with many companions on the same plane, and NC3 applies plane by plane.

### 65.6 Consequences for the growth question (PROVED)

**Corollary 65.6.** (a) $\tau_3(6)\ge11$: the first open instance of Q$_5$ ([[S34437]]) holds. (b) $\tau_3(\ell)\ge\lfloor3\ell/2\rfloor+2$ for every $\ell\ge3$ (one more than [[S34433]] for even $\ell\ge4$): $\tau_3(5)\ge9$, $\tau_3(6)\ge11$, $\tau_3(7)\ge12$, $\tau_3(8)\ge14$. (c) The increments are $\Delta_1=\dots=\Delta_4=2$. The first increment pattern $(1,2,1)$ that Q$_5$ must exclude now sits at positions $(5,6,7)$, so the first open instance of Q$_5$ is $\tau_3(7)\ge13$, i.e. $(\tau_3(4),\dots,\tau_3(7))\ne(8,9,11,12)$; the first open cell is $\tau_3(5)\in\{9,10\}$.

*Proof.* (a), (b): [[S34432]] ($\tau_3(\ell)\ge\tau_3(\ell-2)+3$) from the bases $\tau_3(3)=6$, $\tau_3(4)=8$: $\tau_3(2k+1)\ge3k+3$, $\tau_3(2k)\ge3k+2$ ($k\ge2$). (c) Q$_5$ at $\ell$ is the absence of $(\Delta_{\ell-2},\Delta_{\ell-1},\Delta_\ell)=(1,2,1)$ (58.9), and $\Delta_k=2$ for $k\le4$. $\square$

No new bound on $\gamma(3,b)$, $\lambda(3)$ or $\chi(D^n_2)$ follows: via [[S33622]] the class bound $\tau_3(\ell)\ge\lfloor3\ell/2\rfloor+2$ for $\mathrm{Sym}(3)^\ell$-invariant decompositions of $\psi_{3,3\ell}$ beats [[S0317]]'s $\lceil3\ell/2\rceil+1$ by one for even $\ell$, an additive constant inside a subclass.

### 65.7 What carries over to every $\ell$ (PROVED, conditional parts marked)

Work in the original coordinates: $P$ has $\ell$ qubits, terms live on odd strings ([[S33920]]), $e_{abc}=e_a+e_b+e_c$. Let $\Delta_\ell=1$ for some $\ell\ge4$, $e=\epsilon(\ell)$, $r=\ell+e$, $F$ minimal. Since $|L'|=2$, every term has Schmidt rank $\le4$, so (as in 65.3(ii), once $S_P$ is $Z$-type) its $P$-support is a point, a line or a plane.

**(G1) PROVED.** Every set $C$ of terms with $\dim\pi(\mathrm{span}C)\le e-1$ has $|C|\le r-3$; for every point $y$ covered by a term, the terms missing $y$ form such a set, so every covered point is covered by at least $3$ terms. *Proof.* As (R2), (R3): $\dim\Phi V\ge1$ (resp. $\ge2$ for $y$ of weight one) gives $\dim\pi\le e-1$; and $X\cap U=W_3\otimes F$ with $\dim F\ge|C|-e+1$; $\dim F=\ell$ gives $\tau_3(\ell)\le r-1$, $\dim F=\ell-1$ gives $|C|\ge\tau_3(\ell-1)=r-1$ ([[S34070]](a)) and then $\dim F\ge\ell$. So $\dim F\le\ell-2$. $\square$

**(G2) PROVED.** For each pair $a\ne b$ at most one term has support $\{e_a,e_b\}$ ([[S34435]](e), last clause).

**(DP$_\ell$, OPEN hypothesis).** For every $Q=X^vZ^w$ on $P$ with $|v|\ge4$ and every non-stabilizer qubit $\phi$ of the two types of 65.3(iii): $\mathrm{ex}\big(\phi\otimes\Pi^\pm_Q\mathbb C^\ell_{(1)}\big)\ge\epsilon(\ell-1)$. At $\ell=4$ this is $\chi_{\rm sub}(\phi\otimes\mathbb C^4)\ge7$, proved in 65.2. At $\ell=5$, $\Pi_Q\mathbb C^5_{(1)}$ is $\mathbb C[\Pi_0\cup\{p\}]$ for an affine plane $\Pi_0$ and a point $p\notin\Pi_0$ of $\mathbb F_2^3$, and DP$_5$ reads $\chi_{\rm sub}(\phi\otimes\mathbb C[\Pi_0\cup\{p\}])\ge9$ (the upper bound is $7+2=9$).

**(G3) Reduction, PROVED.** If $\Delta_\ell=1$ and DP$_\ell$ holds, every term is of kind $L_{ab}$ (Schmidt rank $2$, support $\{e_a,e_b\}$) or $H_{abc}$ (Schmidt rank $4$, support $\{e_a,e_b,e_c,e_{abc}\}$); and $n_{abc}$, the number of terms of kind $H_{abc}$, is $0$ or at least $3$. *Proof.* Steps (i), (iii), (iv) of 65.3 with DP$_\ell$ in place of 65.2 show that the direction space of each support contains only vectors of weight $2$: a line $\{y,y+e_a+e_b\}$ or a plane with directions $\{e_a+e_b,e_b+e_c,e_a+e_c\}$ (two disjoint weight-2 vectors sum to weight $4$). The drop-1 restrictions $x_k=0$ force, for every $k$, a support point with $x_k=0$; so $y$ is supported in $\{a,b\}$, resp. $\{a,b,c\}$, which gives $\{e_a,e_b\}$, resp. $\{e_a,e_b,e_c,e_{abc}\}$. The point $e_{abc}$ is covered only by the terms of kind $H_{abc}$, so (G1) gives $n_{abc}\ge3$ once $n_{abc}\ge1$. $\square$

At $\ell=4$, (G1)–(G3) and the extra collinearity of (R2) at the fourth point are the whole proof of Theorem 65.5. For $\ell\ge5$ the collinearity step fails: (G1) makes the terms missing $e_k$ only a hyperplane set ($\dim\pi\le e-1\ge3$), so three terms of kind $H_{abc}$ need not be dependent mod $U$, and Theorem 48.1 cannot be applied plane by plane.

## 2 Obstruction

**Settled.** $\tau_3(4)=8$ (Theorem 65.5), hence the first open instance $\tau_3(6)\ge11$ of Q$_5$ (Corollary 65.6). The method: Theorem 48.1 applied plane by plane, after two kinds of counting. First, maps of excess $\ge e$ (drop-1 maps and the drop-0 map $\Pi_{X^{111}}$ composed with $L'$-projections) cut the hard terms down to two kinds. Second, the zero columns of $U$ on $E^c$ force at least three terms onto any plane $H_d$ that is used at all. The six-term relation of [[S34610]] is excluded because it lives on one plane.

**Where it stops for $\ell\ge5$** (the first open cell is now $\tau_3(5)\in\{9,10\}$, and the first open instance of Q$_5$ is $\tau_3(7)\ge13$):
1. **DP$_5$ (S34645, OPEN).** $\chi_{\rm sub}(\phi\otimes\mathbb C[\Pi_0\cup\{p\}])=9$ for the qubits $\phi=(1,2)$ and $\phi=(1,-1+i)$, where $\Pi_0\subset\mathbb F_2^3$ is an affine plane and $p\notin\Pi_0$; equivalently, a $5$-dimensional subspace of $\mathbb C^2\otimes\mathbb C^8$ that is a magic qubit tensor a plane-plus-point pencil cannot be spanned by $8$ stabilizer states. The upper bound $9$ and the lower bound $8$ (next paragraph) are elementary; the gap is one term. With DP$_5$, (G3) reduces a $9$-term family at $\ell=5$ to terms of kinds $L_{ab}$ and $H_{abc}$.
2. **Collinearity on a plane (OPEN at $\ell=5$).** In a $9$-term family at $\ell=5$ consisting of terms $L_{ab}$ ($\le1$ per pair) and $H_{abc}$ ($n_{abc}\in\{0\}\cup[3,\infty)$), show that three terms of one kind $H_{abc}$ are dependent modulo $U$ (then Theorem 48.1 finishes), or exclude the configuration directly. What is known: if two planes $P_{abc}\ne P_{a'b'c'}$ both carry three terms, the bra at $e_{abc}$ gives $\mathrm{rank}\le e-\dim\pi(N_{e_{abc}})=1$, so the three terms on $P_{abc}$ have proportional columns at $e_{abc}$; in the plane coordinates of 43.5 this makes $M_1^{-1}M_j$ monomial (they fix the ray $|00\rangle$), the case (T2) of file 54, where relations are excluded by a fourth-root parity, but here no relation is yet forced.

The lower bound in item 1: restriction to $\Pi_0$ maps $\phi\otimes\mathbb C[\Pi_0\cup\{p\}]$ onto $\phi\otimes\mathbb C^4$ ($\mathrm{ex}=3$, 65.2(b)), so $\mathrm{ex}\ge3$ and $\chi_{\rm sub}\ge8$ by monotonicity; it kills every term with column support in $\Pi_0^c$, so $\chi_{\rm sub}\ge9$ as soon as one term of a minimal family lies there (PROVED; [[S34430]](b)). The open case is a minimal $8$-family all of whose terms meet $\Pi_0$.

Nothing here touches R1 or R2: the gain is one additive unit in the $\mathrm{Sym}(3)^\ell$-invariant class at even $\ell$.

## Hand-back

Line 65 ($\tau_3(4)$). **Settled: $\tau_3(4)=8$**, by hand, so $\tau_3(\ell)=2\ell$ for $\ell\le4$, and the first open instance of Q$_5$ follows.
- **S34642 (PROVED)** $\tau_3(4)=8$; equivalently $\chi(W_3\otimes\sum_it_ie_i)=8$ for $\mathbb Q(i)$-independent $t\in\mathbb C^4$. Suppose there were a 7-term family. Then every term is Schmidt rank 4 on a plane $H_d$ or Schmidt rank 2 on a line of $E$ (S34641). At most one term sits on each line. The zero column $\bar d$ of the pencil forces at least 3 terms onto any plane $H_d$ that is used, and the column $d$ makes three of them dependent mod $U$. Theorem 48.1 (S34072), applied on that plane, excludes this. Of S34435 only (b), (c), (d) are used. The six-term relation S34610 lives on one plane, so it is excluded too.
- **S34640 (PROVED)** For a qubit $\phi$ with trivial Clifford stabilizer: $\chi_{\rm sub}(\phi\otimes\mathbb C^2)=4$ and $\chi_{\rm sub}(\phi\otimes\mathbb C^4)\ge7$. For $\phi=|0\rangle+2|1\rangle$ it is exactly 7, with an explicit family: six products and the even-weight GHZ-type state. Also $\chi_{\rm sub}(W_3\otimes\mathbb C^4)\ge7$. So the drop-0 map $\Pi_{X^{111}}$ has excess $\ge3$. Projection arguments alone stop at 7.
- **S34641 (PROVED)** Classification of the terms of a hypothetical 7-term family, using drop-1 maps, $\Pi_{X^{111}}$, and rule N1 (composites $\Pi_R\Pi_{X^{111}}$ with magic $\Pi_Rh$).
- **S34643 (PROVED, all $\ell$)** Column rule at a $+1$ step: the terms that vanish at a covered column span only a hyperplane of $V/U$, and such a set has at most $\tau_3(\ell)-3$ terms. The zero columns of the pencil are the new information.
- **S34644 (PROVED)** $\tau_3(6)\ge11$, which is the first open instance of Q$_5$ (S34437). Also $\tau_3(\ell)\ge\lfloor3\ell/2\rfloor+2$ for $\ell\ge3$ (new at even $\ell$: $\tau_3(8)\ge14$). The first open instance of Q$_5$ is now $\tau_3(7)\ge13$, and the first open cell is $\tau_3(5)\in\{9,10\}$.
- **S34646 (PROVED, conditional)** At a $+1$ step at any $\ell$, DP$_\ell$ implies that all terms are $L_{ab}$ (Schmidt rank 2 on $\{e_a,e_b\}$) or $H_{abc}$ (Schmidt rank 4 on $\{e_a,e_b,e_c,e_{abc}\}$), with each used plane carrying $\ge3$ terms.
- **S34645 (OPEN)** DP$_\ell$. First instance: $\chi_{\rm sub}(\phi\otimes\mathbb C[\text{plane}+\text{point}])=9$ for the two magic qubits; $8\le\cdot\le9$ is known. **S34647 (OPEN)** $\tau_3(5)=10$? This needs DP$_5$ and a collinearity step on one plane at $\ell=5$, since (R2) gives only hyperplane sets once $e\ge4$. This is the remaining configuration: 9 terms of kinds $L_{ab}$, $H_{abc}$ in which no three terms on one plane are dependent mod $U$.
- Not new for R1/R2: the gain in the invariant-term class (S33622) is one additive unit at even $\ell$.
- Cards in `attacks/round52-first-rungs/cards-65/`: S34640–S34647. Ids S34648–S34669 unused. No ledger edits, no Bash, no code, no numerics, no 2-adic arguments. All unrefereed; S34642 needs an independent referee.
