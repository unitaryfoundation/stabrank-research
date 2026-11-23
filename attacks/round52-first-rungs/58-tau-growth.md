# Line 58: growth of the pencil rank tau_3

Status: DONE. Growth PROVED: $\tau_3(\ell)\ge\tau_3(\ell-2)+3$, hence $\tau_3(\ell)\ge\lceil3\ell/2\rceil+1$ for $\ell\ge2$ (so $\tau_3(\ell)-\ell\to\infty$; new from $\ell=5$ on). It holds for $\phi\otimes\mathbb C^\ell_{(1)}$ with any non-stabilizer $\phi$. The tools are a killing lemma that charges the *excess* and an explicit drop-2 killer for every stabilizer state. Q$\tau$ is NOT reached; the bound sits exactly at slope $\frac32$, and Q$\tau$ is shown equivalent to "density of $+1$ steps $<\frac12$". Also PROVED: the anatomy of a hypothetical $+1$ step, the failure of the naive general-$\ell$ NC3 (six co-isometries suffice), and reductions TK $\Rightarrow$ Q$_5$ $\Rightarrow$ Q$\tau$ (slope $\frac53$). All unrefereed.

Ids: S34430–S34459. Proposed cards: `cards-58/`.

## 0 Inputs read

- `00-brief.md`, `README.md`.
- `43-pencil-tau.md` (all), `cards-43/` (S33920–S33929); `48-referee-43.md` (all), `cards-48/` (S34070–S34074); `54-referee-S34072.md` (all).
- `33-span-symmetrisation.md` (all), `38-referee-33.md` (all), `cards-33/` S33622–S33625, S33629 (statements).
- Cards S32800, S32801, S32802 (`cards-01/`), S33065 (`cards-11/`), S32960 (`cards-07/`), statements; ledger S0031 (statement).
- Searched `cards-*/` and the ledger for "excess" and for kill-count lemmas before stating 58.1; the subspace form with $\dim\pi(\mathrm{span}K)$ and drop-2 pencil maps were not found.

Notation. As in file 43 and file 54. $\tau(\ell)=\tau_3(\ell)=\chi_{\rm sub}(U_\ell)$, $U_\ell=W_3\otimes\mathbb C^\ell_{(1)}$; the *excess* is $\epsilon(\ell)=\tau(\ell)-\ell$. For a subspace $W$ put $\mathrm{ex}(W)=\chi_{\rm sub}(W)-\dim W$. A *minimal family* $F=\{s_1,\dots,s_r\}$ of $U$, $V=\mathrm{span}F$, $\pi:V\to V/U$, coefficient functionals $c_j$ and zero hyperplanes $H_j=\ker c_j$ as in [[S33921]]. A *stabilizer map* is a linear map that sends every stabilizer state to a multiple of a stabilizer state or to $0$ (Pauli projections, coordinate restrictions, stabilizer bras on a subsystem, Cliffords, and composites).

## 1 Claims

### 58.1 The killing lemma with excess (PROVED)

**Lemma 58.1.** Let $U\ne0$ be a subspace containing no stabilizer state, $F=\{s_1,\dots,s_r\}$ a minimal family of $U$ ($r=\chi_{\rm sub}(U)$), $V=\mathrm{span}F$, $\pi:V\to V/U$, $e=\mathrm{ex}(U)=r-\dim U$. Let $\Phi$ be a stabilizer map and $K=\{j:\Phi s_j=0\}$. Then
$$\dim\pi\big(\mathrm{span}\{s_j:j\in K\}\big)\ \le\ \mathrm{ex}(U)-\mathrm{ex}(\Phi U).$$
In particular (a) $\mathrm{ex}(\Phi U)\le\mathrm{ex}(U)$ for every stabilizer map (*monotonicity*), and (b) if $\Phi$ kills at least one term, then $\mathrm{ex}(U)\ge\mathrm{ex}(\Phi U)+1$.

*Proof.* $\Phi V$ is spanned by the nonzero $\Phi s_j$, which are multiples of stabilizer states; a basis of $\Phi V$ chosen among them spans a space containing $\Phi U$, so $\chi_{\rm sub}(\Phi U)\le\dim\Phi V=r-\dim(V\cap\ker\Phi)$. Put $X=U\cap\ker\Phi$ and $Y=\mathrm{span}\{s_j:j\in K\}$. Both lie in $V\cap\ker\Phi$, and $X\cap Y\subseteq Y\cap U$, so $\dim(V\cap\ker\Phi)\ge\dim X+\dim Y-\dim(Y\cap U)=\dim U-\dim\Phi U+\dim\pi(Y)$. Combine: $\chi_{\rm sub}(\Phi U)\le r-\dim U+\dim\Phi U-\dim\pi(Y)$, which is the claim. (b): $F$ is independent ([[S33921]](a)) and no $s_j$ lies in $U$, so $\pi(s_j)\ne0$ and $\dim\pi(Y)\ge1$ when $K\ne\emptyset$. $\square$

For $U=\phi\otimes H$ with $\phi$ not a stabilizer state, $U$ contains no stabilizer state: a stabilizer state that is a product across a cut has stabilizer factors. For $\dim U=1$, (b) is the one-killed-term step of [[S0031]]; for the restriction $x_\ell=0$ on $U_\ell$ it is the $+1$ step of [[S33623]](b); for $\dim\Phi U=\dim U-1$ it is the step used in [[S33921]] and in 38-referee-33 Section 1.8. The new point is that the excess, not the rank, is what a killed term raises, so maps that lower the pencil dimension by $2$ (or more) are still useful.

Throughout, $\phi$ is a state on a register $L$ and $U^\phi_\ell=\phi\otimes\mathbb C^\ell_{(1)}$ on $L\cup P$, $|P|=\ell$; $\mathrm{ex}_\phi(\ell)=\mathrm{ex}(U^\phi_\ell)$, with $\mathrm{ex}_\phi(0)=0$. For $\phi=W_3$ this is $\epsilon(\ell)=\tau_3(\ell)-\ell$. Removing qubits that are fixed to a stabilizer state, and Cliffords, do not change $\chi_{\rm sub}$ or $\dim$ (contract with the ancilla bra, or tensor it back), so a map $\Phi$ with $\Phi U^\phi_\ell=C(U^\phi_{\ell'}\otimes|{\rm anc}\rangle)$ has $\mathrm{ex}(\Phi U^\phi_\ell)=\mathrm{ex}_\phi(\ell')$. Call such a $\Phi$ a *drop-$(\ell-\ell')$ map*.

### 58.2 Every term has a killer of drop at most 2 (PROVED)

**Lemma 58.2.** Let $\phi$ be any vector on $L$, $\ell\ge1$, and $s$ a stabilizer state on $L\cup P$ with $Z^{\mathbf 1}_Ps=-s$, $Z^{\mathbf 1}_P=\prod_{i\in P}Z_i$.
(i) If $s=\alpha\otimes|y\rangle$ with $|y\rangle$ a computational basis state, the restriction $x_k=0$, for any $k$ with $y_k=1$, is a drop-1 map for $U^\phi_\ell$ that kills $s$.
(ii) Otherwise $\mathrm{Stab}(s)$ contains a Hermitian Pauli $g=Q_L\otimes Q_P$ whose $P$-part $Q_P=\theta X^vZ^w$ has $v\ne0$; every such $v$ has even weight. For every such $g$ there is a drop-2 map $\Phi_g$ with $\Phi_gs=0$. If moreover $|v|=2$ and $Q_L\phi\in\mathbb C\phi$, there is a drop-1 map killing $s$.

*Proof.* (i) $y$ is odd, so some $y_k=1$; the restriction kills $s$ and maps $U^\phi_\ell$ onto $U^\phi_{\ell-1}$ on $P\setminus k$ ([[S0373]](1)).
(ii) *Existence.* Suppose every element of $\mathrm{Stab}(s)$ has $Z$-type $P$-part. Then the $L$-parts of any two elements commute, so the $L$-projection of the Lagrangian $\mathcal L(s)$ (dimension $|L|+\ell$) is isotropic, of dimension $\le|L|$. Its kernel $S_P$ (the $P$-local elements) has dimension $\ge\ell$, is isotropic on $P$, hence Lagrangian on $P$ and $Z$-type. So $s$ lies in $\mathcal H_L\otimes|y\rangle$ for the basis state $|y\rangle$ fixed by $S_P$: case (i). *Parity.* $-Z^{\mathbf 1}_P\in\mathrm{Stab}(s)$ commutes with $g$, so $|v|$ is even.
*The map.* Fix $a\ne c$ in $\mathrm{supp}\,v$. (1) A diagonal Clifford $D$ on $P$ (CZ's and phase gates) conjugates $X^vZ^w$ to a phase times $X^vZ^{w+Bv}$, where $B$ is the symmetric $\mathbb F_2$-matrix of the CZ's (off the diagonal) and phase gates (on it). Take $B=e_aw^T+we_a^T+(w\cdot v)e_ae_a^T$; then $Bv=w$ because $v_a=1$. Hermiticity is preserved, so $DgD^\dagger=\pm Q_L\otimes X^v$. (2) $C_1=\prod_{b\in\mathrm{supp}\,v\setminus a}\mathrm{CNOT}_{a\to b}$ sends $X^v$ to $X_a$. (3) $C_2$, the controlled-$Q_L$ with control $a$ (a Clifford, $Q_L$ being a Hermitian Pauli), sends $X_a\otimes Q_L$ to $X_a$. So $C=C_2C_1D$ has $CgC^\dagger=\eta X_a$, $\eta=\pm1$, hence $Cs=|\eta\rangle_a\otimes s'$ with $|\eta\rangle\in\{|+\rangle,|-\rangle\}$. Let $|\bar\eta\rangle$ be the other one.
On the pencil: $D$ multiplies each $\phi\otimes e_j$ by a phase; $C_1$ fixes $e_j$ ($j\ne a$) and sends $e_a$ to the string $v$; $C_2$ acts only where $x_a=1$. So $CU^\phi_\ell=\mathrm{span}\{\phi\otimes e_j\ (j\ne a),\ Q_L\phi\otimes|v\rangle\}$. The bra $\langle\bar\eta|_a$ sends $|y\rangle$ with $y_a=0$ to $\frac1{\sqrt2}|y_{\hat a}\rangle$ and $|v\rangle$ to $\pm\frac1{\sqrt2}|z\rangle$, $z=v_{\hat a}$ (odd weight $|v|-1$, $z_c=1$). Hence
$$\langle\bar\eta|_aCU^\phi_\ell=W':=\mathrm{span}\{\phi\otimes e_j\ (j\in P\setminus a),\ Q_L\phi\otimes|z\rangle\}\quad\text{on }L\cup(P\setminus a).$$
Let $\rho_c$ be the restriction $x_c=0$. It kills $\phi\otimes e_c$ and $Q_L\phi\otimes|z\rangle$ and fixes the other $\phi\otimes e_j$, so $\Phi_g:=\rho_c\circ\langle\bar\eta|_a\circ C$ maps $U^\phi_\ell$ onto $U^\phi_{\ell-2}$ on $P\setminus\{a,c\}$, and $\Phi_gs=\rho_c\langle\bar\eta|_a(|\eta\rangle_a\otimes s')=0$. If $|v|=2$ and $Q_L\phi=\lambda\phi$, then $z=e_c$ and $W'=U^\phi_{\ell-1}$, so $\langle\bar\eta|_aC$ is already a drop-1 killer. Every factor (Clifford, one-qubit stabilizer bra, coordinate restriction) is a stabilizer map. $\square$

Remark. $\Phi_g$ kills a stabilizer state $t$ iff $\Pi_Gt=0$ for the stabilizer projection $\Pi_G$ of $G=\langle Z_aZ_c,\,-g\rangle$ ($g$ commutes with $Z_aZ_c$), i.e. iff $-Z_aZ_c$, $g$ or $gZ_aZ_c$ lies in $\mathrm{Stab}(t)$: the restriction $\rho_c$ pulls back through the CNOT $a\to c$ to the restriction $x_a=x_c$. So the drop-2 killers are the projections onto $\{x_a=x_c\}\cap E_{-1}(g)$.

This is what line 33 (Section 2) and Corollary 43.4 missed: Pauli projections whose $X$-part on $P$ has weight $\ge4$, or whose $L$-part is not a symmetry of $\phi$, do not map the pencil onto a smaller pencil, but after one bra and one restriction they map it onto the pencil of size $\ell-2$. Every term that is not a basis state on $P$ has such a projection among its stabilizers, high $P$-dimension and Schmidt rank $4$ included.

### 58.3 The two-step theorem (PROVED)

**Theorem 58.3.** Let $\phi$ be a vector on $L$ that is not a multiple of a stabilizer state. Then $\mathrm{ex}_\phi(\ell)\ge\mathrm{ex}_\phi(\ell-1)$ for $\ell\ge1$ and
$$\mathrm{ex}_\phi(\ell)\ \ge\ \mathrm{ex}_\phi(\ell-2)+1\qquad(\ell\ge2),\qquad\text{i.e.}\qquad\chi_{\rm sub}(\phi\otimes\mathbb C^\ell_{(1)})\ \ge\ \chi_{\rm sub}(\phi\otimes\mathbb C^{\ell-2}_{(1)})+3 .$$

*Proof.* The first inequality is Lemma 58.1(a) for the restriction $x_\ell=0$ (the $+1$ step of [[S33623]](b) in general form). Let $F$ be a minimal family of $U^\phi_\ell$. The pencil lies in the $(-1)$-eigenspace of $Z^{\mathbf 1}_P$, so every term satisfies $Z^{\mathbf 1}_Ps=-s$ ([[S33920]]). $U^\phi_\ell$ contains no stabilizer state. Take any term $s$. Lemma 58.2 gives a drop-$k$ map killing $s$ with $k\in\{1,2\}$, and Lemma 58.1(b) gives $\mathrm{ex}_\phi(\ell)\ge\mathrm{ex}_\phi(\ell-k)+1\ge\mathrm{ex}_\phi(\ell-2)+1$. $\square$

One term suffices, and nothing about the family beyond minimality is used: no rationality, no zero hyperplanes, no case analysis of Schmidt ranks.

**Corollary 58.4 (the row $a=3$).** (a) $\tau_3(\ell)\ge\tau_3(\ell-2)+3$ for $\ell\ge2$. With $\tau_3(2)=4$ ([[S33623]]) and $\tau_3(3)=6$ ([[S34073]]):
$$\tau_3(\ell)\ \ge\ \Big\lceil\frac{3\ell}2\Big\rceil+1\qquad(\ell\ge2),$$
so $\tau_3(\ell)\ge\ell+f(\ell)$ with $f(\ell)=\lceil\ell/2\rceil+1\to\infty$. New values: $\tau_3(5)\ge9$, $\tau_3(6)\ge10$, $\tau_3(7)\ge12$, $\tau_3(8)\ge13$ (previously $\ell+3$). For $\ell\le3$ the bound is exact.
(b) The increments $\Delta_\ell=\tau_3(\ell)-\tau_3(\ell-1)$ lie in $\{1,2\}$ (subadditivity and the $+1$ step, [[S33623]](b)), and no two consecutive increments equal $1$.
(c) $\tau_3$ is subadditive, so $\lambda_\tau:=\lim_\ell\tau_3(\ell)/\ell=\inf_\ell\tau_3(\ell)/\ell$ exists (Fekete), and $\frac32\le\lambda_\tau\le2$. Writing $d_1$ for the density of $\{\ell:\Delta_\ell=1\}$ (it exists, since $\tau_3(\ell)=2\ell-\#\{k\le\ell:\Delta_k=1\}$), $\lambda_\tau=2-d_1$ and $d_1\le\frac12$. **Q$\tau$ ([[S33624]]) is equivalent to $d_1<\frac12$**, i.e. to $\lambda_\tau>\frac32$; the conjecture $\tau_3(\ell)=2\ell$ is $d_1=0$.
(d) Generic weights. For $t\in\mathbb C^\ell$ linearly independent over $\mathbb Q(i)$, $\chi\big(W_3\otimes\sum_it_i|e_i\rangle\big)=\tau_3(\ell)\ge\lceil3\ell/2\rceil+1$ ([[S33623]](a) in the linear-independence form checked by line 38).

*Proof.* (a) Induct in steps of two from $\ell=2,3$: $\tau_3(2k)\ge4+3(k-1)=3k+1$ and $\tau_3(2k+1)\ge6+3(k-1)=3k+3$. (b) $\Delta_{\ell-1}+\Delta_\ell=\tau_3(\ell)-\tau_3(\ell-2)\ge3$. (c) A density of $1$'s above $\frac12$ would force two consecutive $1$'s; the rest is bookkeeping. (d) as cited. $\square$

**Corollary 58.5 (all rows, any magic base).** (a) For $a\ge3$, $\Gamma(a,\ell)=\chi_{\rm sub}(W_a\otimes\mathbb C^\ell_{(1)})$ ([[S34070]]) satisfies $\Gamma(a,\ell)\ge\Gamma(a,\ell-2)+3$, hence $\Gamma(a,\ell)\ge\ell+\lfloor\frac{\ell-1}2\rfloor+\lceil\frac a2\rceil-1$ for $\ell\ge1$. (b) For every non-stabilizer $\phi$ and even $\ell$, $\chi_{\rm sub}(\phi\otimes\mathbb C^\ell_{(1)})\ge\frac32\ell$; for instance $\chi_{\rm sub}(|T\rangle\otimes\mathbb C^\ell_{(1)})\ge\frac32\ell$. The same lower bound holds for $\chi(\phi\otimes\sum_it_i|e_i\rangle)$ whenever $t$ is linearly independent over the field $K_\phi$ generated by $\mathbb Q(i)$ and the entries of $\phi$.

*Proof.* (a) Theorem 58.3 with $\mathrm{ex}(0)=0$, $\mathrm{ex}(1)=\chi(W_a)-1=\lceil a/2\rceil-1\ge1$ ([[S0030]]) and $\mathrm{ex}(2)\ge\mathrm{ex}(1)$: $\mathrm{ex}(2k+1)\ge\lceil a/2\rceil-1+k$, $\mathrm{ex}(2k)\ge\lceil a/2\rceil-2+k$. (b) $\mathrm{ex}_\phi(2k)\ge k$ from $\mathrm{ex}_\phi(0)=0$. A span $V$ of stabilizer states is the kernel of a matrix over $\mathbb Q(i)$, so $\{\theta:\phi\otimes\sum_i\theta_ie_i\in V\}$ is cut out by linear forms over $K_\phi$; a form vanishing at $t$ vanishes identically, so $V$ contains the whole pencil. $\square$

### 58.6 What the theorem does and does not give (PROVED, elementary)

- *Class bound.* By [[S33622]], a decomposition of $\psi_{3,3\ell}$ by $\mathrm{Sym}(3)^\ell$-invariant terms has at least $\tau_3(\ell)\ge\lceil3\ell/2\rceil+1$ terms. This is exactly the general bound $\gamma(3,3\ell)\ge\lceil\frac32\rceil+\lceil\frac{3\ell}2\rceil-1$ of [[S0317]]. So Corollary 58.4 makes Remark (1) after Reduction 33.5 sharp: the class reduction is useful only past slope $\frac32$, and the unconditional pencil bound now sits exactly at that threshold. No new bound on $\gamma(3,b)$, $\lambda(3)$ or $\chi(D^n_2)$ follows; R1, R2, [[S33629]] stay open.
- *The same wall, shifted by the dimension.* For a single vector ($\dim U=1$) the argument of 58.3 is the row step $\gamma(3,b)\ge\gamma(3,b-2)+1$ of [[S32960]] (the map $\Phi_g$ sends $W_3\otimes W_b$ to $W_3$ times a phased $W_{b-2}$, Clifford-equivalent to $W_3\otimes W_{b-2}$, and kills one term). For the pencil it gives $\dim$ plus slope $\frac12$. Q$\tau$ asks for slope $\frac12+\varepsilon$ in the excess, which is the R1 question for the pencil: in both, every functional kills one term per two coordinates. In the language of [[S0366]]: $\lambda(3)=\frac12+\frac\delta2$ with $\delta$ the density of $+2$ steps of $k\mapsto\gamma(3,2k)$, and here $\lambda_\tau=\frac32+(\frac12-d_1)$.
- *Not circular.* The bound uses neither [[S34072]] nor the value $\tau_3(3)=6$ beyond the base case; with the base $\tau_3(3)\ge5$ alone it gives $\tau_3(2k+1)\ge3k+2$.

### 58.7 Anatomy of a $+1$ step (PROVED)

Call a term $s$ of a minimal family of $U_\ell$ *hard* if no drop-1 map kills it. By Lemma 58.2 and [[S33920]], a hard term satisfies: (h1) its $P$-support meets every $\{x_k=0\}$ (so it is not $\alpha\otimes|y\rangle$); (h2) no $g\in\mathrm{Stab}(s)$ has $L$-part in $U(1)\langle Z_L\rangle$ and $P$-part with $X$-part of weight $2$ ($\mathbb 1$ and $Z_L$ are the only Pauli symmetries of $W_3$ up to phase).

**Proposition 58.7.** Suppose $\tau_3(\ell)=\tau_3(\ell-1)+1$ for some $\ell\ge4$ (a $+1$ step; none exists for $\ell\le3$). Let $F$ be a minimal family of $U_\ell$, $e=\epsilon(\ell)$.
(a) $\Delta_{\ell-1}=\Delta_{\ell+1}=2$; so $e=\epsilon(\ell-1)=\epsilon(\ell-2)+1$ and $\dim V/U=e\ge\lceil\frac{\ell-1}2\rceil+1$.
(b) No term is killed by a stabilizer map $\Phi$ with $\mathrm{ex}(\Phi U_\ell)\ge e$. In particular every term is hard.
(c) Distinct terms have linearly independent images in $V/U$.
(d) A stabilizer map $\Phi$ with $\mathrm{ex}(\Phi U_\ell)\ge e-1$ (every drop-2 map) kills at most one term.
(e) Every term has a drop-2 killer, and distinct terms have disjoint sets of drop-2 killers. In particular no two terms have a common stabilizer element whose $P$-part has nonzero $X$-part, and for each pair $a\ne c$ at most one term has $P$-support inside $\{x_a\ne x_c\}$.

*Proof.* (a) Corollary 58.4(b) and Corollary 58.4(a). (b), (d): Lemma 58.1 with $\mathrm{ex}(U_{\ell-1})=e$, $\mathrm{ex}(U_{\ell-2})=e-1$, together with (c). (c) If $\pi(s),\pi(s')$ are dependent, $W_3\otimes f=\alpha s+\beta s'$ with $f\ne0$ and $\alpha\beta\ne0$, so $\chi(W_3\otimes f)\le2$. If $|\mathrm{supp}f|\ge3$, zero all pencil coordinates but three of the support: this is a stabilizer map, and the image $W_3\otimes f'$ with $f'$ a weighted $W_3$ of full support has $\chi\ge3$ (the weighted two-block form of [[S0317]], as used in [[S34071]] (F4)). If $f=f_ie_i+f_ke_k$, then $\chi(W_3\otimes f)=\chi(W_3\otimes(f_i|0\rangle+f_k|1\rangle))\ge3$ unless $f_k/f_i\in\{\pm1,\pm i\}$ ([[S33120]](4)). So $f\propto e_i$ or $f\propto e_i+\mu e_k$ with $\mu^4=1$, and $\{s,s'\}$ is an optimal decomposition of $W_3\otimes f$. By [[S0316]] (with sign, [[S33920]]) the Pauli $Z_i$ (eigenvalue $-1$), resp. a Hermitian $\theta X_iX_kZ^z$ fixing $f$, passes to $s$: then $s$ has $P$-support in $\{x_i=1\}$, resp. violates (h2). Both contradict (b). (e) Lemma 58.2 and (d); a common $g$ gives the common killer $\Phi_g$, and the projection onto $\{x_a=x_c\}$ is a drop-2 map. $\square$

At $\ell=3$ the hard terms are the pair-type and full-type terms of [[S34071]] (F3) and (a)–(e) recover (F1)–(F4) there. The family of Proposition 58.7 is what remains of every killing argument: all terms hard, in general position in $V/U$, each with its own drop-2 killers. Killing arguments cannot exclude it, since each drop-2 map is allowed to kill exactly one term.

### 58.8 The analogue of NC3, and why its naive form fails (PROVED)

At $\ell=3$ the configuration of 58.7 has $\dim V/U=2$, so any three terms are dependent modulo $U$, and NC3 ([[S34072]]) forbids the resulting relation $a_1M_1+a_2M_2+a_3M_3=hf^T$. The general-$\ell$ analogue: any $e+1$ terms of the family of 58.7 satisfy a relation $\sum_ja_js_j=W_3\otimes f$, $f\ne0$; in the reduced form ([[S34071]]) the terms are $4\times2^{\ell-1}$ matrices, and the hard terms of Schmidt rank $4$ are scaled stabilizer co-isometries $S$ ($SS^\dagger\propto\mathbb 1_4$, rows stabilizer states on $P$). So the literal analogue is

(NC$_k$) *no $k$ hard terms (in particular no $k$ stabilizer co-isometries) combine with nonzero coefficients to $h\otimes f$*,

needed with $k=e+1\ge\lceil\frac{\ell-1}2\rceil+2$. **NC$_k$ is false for every $k\ge6$ and every $\ell\ge3$.** Line 54 (Section 5, (T4)) gives three Cliffords with $\mathbb 1+T_2+T_3=2|00\rangle\langle00|$. Multiplying by Cliffords on both sides, every rank-one matrix $uw^T$ with $u$, $w$ stabilizer vectors is a combination of three Cliffords. With $h=2|{+}{+}\rangle-|00\rangle$, the matrix $h\,\delta_y^T$ is a combination of six Cliffords. These six full-type terms sit on $L\times\{e_1,e_2,e_3,e_1+e_2+e_3\}$ (zero on the other pencil coordinates), satisfy (h1) and (h2) in $U_\ell$ for every $\ell\ge3$ (their $P$-local stabilizers are $Z$-type, Schmidt rank $4$), and combine to $W_3\otimes e_i$. For $\ell\ge8$ the needed $k$ is at least $6$. So no relation statement about boundedly many co-isometries can close the induction. A proof of the $+2$ step has to use more than relations, for instance (e): pairwise disjoint killer sets, i.e. no shared stabilizer element with $P$-$X$-part. (I did not check whether the six terms above satisfy (e); they only show that a relation alone is no contradiction.) This matches the round's wall. NC3 is a classification statement and does not propagate in $\ell$; the killing lemma propagates, but only at rate one term per two coordinates.

### 58.9 Reductions to Q$\tau$ (PROVED reductions, OPEN hypotheses)

**(Q$_5$, OPEN).** $\tau_3(\ell)\ge\tau_3(\ell-3)+5$ for all $\ell\ge3$. Given Corollary 58.4(b), Q$_5$ is equivalent to: no three consecutive increments $(\Delta_{\ell-2},\Delta_{\ell-1},\Delta_\ell)=(1,2,1)$. (Three increments summing to $4$ must be $1,2,1$, since $1,1$ never occurs.) True for $\ell=3$.

**(TK, OPEN; two-kill).** For every $\ell\ge3$ and every minimal family $F$ of $U_\ell$, (i) some term is killed by a stabilizer map $\Phi$ with $\mathrm{ex}(\Phi U_\ell)\ge\epsilon(\ell-1)$, or (ii) two terms with linearly independent images in $V/U$ are killed by one stabilizer map $\Phi$ with $\mathrm{ex}(\Phi U_\ell)\ge\epsilon(\ell-3)$ (for instance a drop-3 map).

**Reduction 58.9.** (a) TK implies Q$_5$. (b) Q$_5$ implies $\tau_3(\ell)\ge\frac53\ell$ for every $\ell$, hence Q$\tau$ ([[S33624]]) with $\varepsilon=\frac16$, $C=0$, hence, by [[S33625]], every decomposition of $\psi_{3,3\ell}$ by $\mathrm{Sym}(3)^\ell$-invariant terms has at least $\frac59\cdot3\ell$ terms ([[S33629]] with slope $\frac59$).

*Proof.* (a) If $\Delta_\ell=2$, then $\tau_3(\ell)-\tau_3(\ell-3)=2+\Delta_{\ell-1}+\Delta_{\ell-2}\ge5$ by Corollary 58.4(b). If $\Delta_\ell=1$, then $\epsilon(\ell)=\epsilon(\ell-1)$ and Lemma 58.1 excludes (i); (ii) and Lemma 58.1 give $\epsilon(\ell)\ge\epsilon(\ell-3)+2$, which is Q$_5$ at $\ell$. (b) Under Q$_5$ every $1$ among the increments is preceded by two $2$'s, so $d_1\le\frac13$ and $\lambda_\tau=2-d_1\ge\frac53$; since $\lambda_\tau=\inf_\ell\tau_3(\ell)/\ell$ (Fekete), $\tau_3(\ell)\ge\frac53\ell$ for all $\ell$. Then Reduction 33.5. $\square$

By Proposition 58.7(d), alternative (ii) can never be met by a drop-2 map at a $+1$ step, so TK asks for genuinely new maps (drop 3) or for drop-1 killers. Similarly the $+2$ step at $\ell$ ($\Delta_\ell=2$, [[S34070]]) holds iff no family as in Proposition 58.7 exists. That sharpens the hyperplane form of [[S34070]]: the cheap hyperplanes that would have to be completed are the zero hyperplanes of a family of hard terms in general position in $V/U$.

## 2 Obstruction

**What is proved.** The excess $\epsilon(\ell)=\tau_3(\ell)-\ell$ grows by at least $1$ every two steps (Theorem 58.3), so $\tau_3(\ell)\ge\lceil3\ell/2\rceil+1$. This answers the third form of the task ($f\to\infty$) and is exactly the threshold of Q$\tau$.

**Where the induction on $\ell$ breaks.** The induction is Lemma 58.1: a killer of drop $k$ raises the excess by the dimension of what it kills in $V/U$. Lemma 58.2 supplies, for every term, a killer of drop $\le2$, and that is all it supplies for hard terms. A $+1$ step at $\ell$ happens exactly when a minimal family consists of hard terms in general position in $V/U$, each killed by its own drop-2 maps and by no drop-1 map (Proposition 58.7). In that configuration every available map kills one term per two coordinates, which is the rate $\frac12$ of the theorem. At $\ell=3$ the configuration is the one of Proposition 43.5, and NC3 kills it by a three-term relation. For $\ell\ge8$ the relations involve at least six terms, and six-term relations among hard co-isometries exist (58.8). So neither the killing lemma nor a bounded NC statement can pass $\frac32$; the step needs a map that kills two independent hard terms at drop $3$ (TK) or a drop-1 killer of a hard term.

**Smallest precise open statements.**
- **Q$_5$** (S34437): $\tau_3(\ell)\ge\tau_3(\ell-3)+5$ for all $\ell$, equivalently no increment pattern $1,2,1$. Implies Q$\tau$ with slope $\frac53$ and R1 in the invariant-term class with slope $\frac59$ (S34439).
- **TK** (S34438): in every minimal family of $U_\ell$, a drop-1 killer or a two-kill of excess $\ge\epsilon(\ell-3)$ exists. Implies Q$_5$ (S34440).
- The $+2$ step at one $\ell\ge4$ (first case $\tau_3(4)=8$): no family of $7$ hard terms as in Proposition 58.7 spans a space containing $U_4$. In reduced form this is a statement about $4\times8$ matrices on $2+3$ qubits.
- For R1 itself nothing changes: the class bound equals [[S0317]] (58.6).

## Hand-back

Line 58 (growth of $\tau_3$). Growth is proved at slope exactly $\frac32$; Q$\tau$ (slope $\frac32+\varepsilon$) is not reached.
- **S34430 (PROVED)** Killing lemma with excess. A stabilizer map $\Phi$ that kills terms $K$ of a minimal family of $U$ satisfies $\dim\pi(\mathrm{span}K)\le\mathrm{ex}(U)-\mathrm{ex}(\Phi U)$, with $\mathrm{ex}=\chi_{\rm sub}-\dim$. Excess is monotone under stabilizer maps.
- **S34431 (PROVED)** Every $P$-odd stabilizer state $s$ is killed by a drop-$\le2$ map of $\phi\otimes\mathbb C^\ell_{(1)}$, for every $\phi$. If $s=\alpha\otimes|y\rangle$, a restriction does it. Otherwise take $g\in\mathrm{Stab}(s)$ with $P$-$X$-part $v\ne0$; diagonal Clifford, CNOTs and controlled-$Q_L$ send $g$ to $\pm X_a$, and then $\langle\mp|_a$ and $x_c=0$ map the pencil onto the $(\ell-2)$-pencil. Equivalently it is the projection onto $\{x_a=x_c\}\cap E_{-1}(g)$. This covers Schmidt rank $4$ and high $P$-dimension, the case that line 33 and Corollary 43.4 regarded as out of reach.
- **S34432 (PROVED)** For every non-stabilizer $\phi$: $\chi_{\rm sub}(\phi\otimes\mathbb C^\ell_{(1)})\ge\chi_{\rm sub}(\phi\otimes\mathbb C^{\ell-2}_{(1)})+3$. One term of a minimal family suffices.
- **S34433 (PROVED)** $\tau_3(\ell)\ge\lceil3\ell/2\rceil+1$ ($\ell\ge2$), exact for $\ell\le3$. New values: $\tau_3(5)\ge9$, $\tau_3(6)\ge10$, $\tau_3(7)\ge12$. Increments are in $\{1,2\}$ with no two consecutive $1$'s. $\lambda_\tau=\lim\tau_3/\ell=2-d_1\in[\frac32,2]$, and Q$\tau$ holds iff $d_1<\frac12$.
- **S34434 (PROVED)** Rows: $\Gamma(a,\ell)\ge\ell+\lfloor\frac{\ell-1}2\rfloor+\lceil\frac a2\rceil-1$. Also $\chi_{\rm sub}(\phi\otimes\mathbb C^\ell_{(1)})\ge\frac32\ell$ for even $\ell$ (e.g. $\phi=|T\rangle$), and the same for generic weights.
- Not new for R1: the class bound via S33622 equals S0317 exactly. R1, R2 and S33629 remain open.
- **S34435 (PROVED)** Anatomy of a $+1$ step at $\ell\ge4$. The neighbouring increments are $2$. All terms are hard (no drop-1 killer), the terms are in general position in $V/U$, and each drop-2 map kills at most one term. No two terms share a stabilizer with nonzero $P$-$X$-part. At $\ell=3$ these are (F1)–(F4) of S34071.
- **S34436 (PROVED)** The naive general-$\ell$ NC3 is false: six full-type co-isometries combine to $W_3\otimes e_i$ (line 54's identity (T4)), while the relations at a $+1$ step involve $\ge\lceil\frac{\ell-1}2\rceil+2$ terms. This is where the induction on $\ell$ breaks: killing works at one term per two coordinates, and NC3 is a classification statement that does not propagate.
- **S34437 (OPEN)** Q$_5$: $\tau_3(\ell)\ge\tau_3(\ell-3)+5$ (no increment pattern $1,2,1$). **S34438 (OPEN)** TK: every minimal family has a drop-1 killer, or one map of excess $\ge\epsilon(\ell-3)$ that kills two independent terms.
- **S34439 (reduction, PROVED)** Q$_5$ $\Rightarrow$ $\tau_3(\ell)\ge\frac53\ell$ $\Rightarrow$ Q$\tau$ $\Rightarrow$ S33629 at slope $\frac59$. **S34440 (reduction, PROVED)** TK $\Rightarrow$ Q$_5$.
- First open cell: $\tau_3(4)\in\{7,8\}$, i.e. whether a $7$-term family of hard terms exists ($4\times8$ matrices).
- Cards in `attacks/round52-first-rungs/cards-58/`: S34430–S34440. Ids S34441–S34459 unused. No ledger edits, no code, no numerics, no 2-adic arguments.
