# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s45062

## Referee report: S45062

**Verdict:** Correct

Fresh-context referee, 2026-12-03. Proof read: `attacks/auto-S44540-two-lagrangian-in-span/README.md`, section "01-reduction". Cited: S44620 (refereed), part 1.

### What was checked

Every step was re-derived; all hold for all $n,k,d$ and all lists (repeated or dependent states included).

- **Setup.** $F_W(u)$ is a maximum over finitely many stabilizer rays, so it exists. Repeated states only change $k$, not $W$; the proof works with the $m\le k$ distinct rays. $k=1$: one ray, $F=1$.
- **One Lagrangian.** Two stabilizer states with the same Lagrangian $\Lambda$ on distinct rays differ in the sign of some Pauli of $\Lambda$, so they are orthogonal. The distinct rays are an orthonormal basis of $W$ and $\max_j|\langle t_j|u\rangle|^2\ge1/m\ge1/k$.
- **Sectors.** $K=\Lambda_1\cap\Lambda_2$ has dimension $n-d$ with $d\ge1$. Hermitian signed Paulis for a basis of $K$ commute, and no nonempty product of them is $\pm I$ (independence in $\mathbb F_2^{2n}$), so each joint sign pattern has a $2^d$-dimensional eigenspace and these sum orthogonally to the whole space. Each list state has $K$ inside its Lagrangian, so it is a $\pm1$ eigenvector of every generator and lies in exactly one sector. The case $d=n$ ($K=0$, one sector) is included.
- **Projection.** $u=\sum_ic_is_i$ gives $\Pi_\sigma u=\sum_{s_i\in\sigma}c_is_i\in W_\sigma\subseteq W$; the sum over the $|\Sigma|\le m\le k$ met sectors is orthogonal, so some $\|\Pi_\sigma u\|^2\ge1/k$. For a stabilizer state $s\in W_\sigma\subseteq\sigma$, $\langle s|u\rangle=\langle\Pi_\sigma s|u\rangle=\langle s|\Pi_\sigma u\rangle$, giving $F_W(u)\ge\frac1kF_{W_\sigma}(w)$.
- **$ab=0$.** The rays of $\sigma$ share one Lagrangian, so they are orthonormal and $F_{W_\sigma}(w)\ge1/(a+b)\ge1/k$, i.e. $F_W(u)\ge1/k^2$. (Also a subcase of the light sector.)
- **Light sector, $4ab\le2^d$.** For a $\Lambda_1$-state and a $\Lambda_2$-state, $D=n-\dim K=d$, so by S44620(1) the overlap has modulus $0$ or $2^{-d/2}$. Diagonal blocks are $I$ (distinct rays, same Lagrangian). $\|M\|\le\|M\|_F\le\sqrt{ab}\,2^{-d/2}\le\frac12$, and the spectrum of $G-I$ is $\pm$ the singular values of $M$ (plus zeros), so $G\succeq\frac12I$ (in particular the rays are independent and $c$ is unique). With $w=\sum c_jt_j$: $g_j=\langle t_j|w\rangle=(Gc)_j$, $c^*Gc=\|w\|^2=1$, and $c^*G^2c=(G^{1/2}c)^*G(G^{1/2}c)\ge\lambda_{\min}c^*Gc\ge\frac12$. Pigeonhole gives a ray with $|\langle t_j|w\rangle|^2\ge\frac1{2(a+b)}\ge\frac1{2k}$, so $F_W(u)\ge\frac1{2k^2}$.
- **Heavy sector, $4ab>2^d$.** $4ab\le(a+b)^2\le m^2\le k^2$ by AM-GM, so $2^d<k^2$.
- **Symplectic frame.** $K\subseteq\Lambda_i$ gives $\Lambda_i=\Lambda_i^\perp\subseteq K^\perp$. $K^\perp/K$ is nondegenerate of dimension $2n-2(n-d)=2d$; $\Lambda_i/K$ is isotropic of dimension $d$, hence Lagrangian. Transversality: $v\in(\Lambda_1+K)\cap(\Lambda_2+K)=\Lambda_1\cap\Lambda_2=K$. The nondegeneracy of the pairing and the dual basis are as written; $\omega(z_i,x_j)=\delta_{ij}$ holds for any lifts because $K$ is the radical of $\omega|_{K^\perp}$. The relations listed ($\{z_i,\kappa_l\}$ and $\{x_j\}$ isotropic, $\omega(z_i,x_j)=\delta_{ij}$, $\omega(\kappa_l,x_j)=0$) are those of a partial symplectic basis. Extension checked directly: $E=\mathrm{span}\{z_i,x_i\}$ is nondegenerate, $\kappa_l\in E^\perp$ (as $\omega(\kappa_l,z_i)=\omega(\kappa_l,x_i)=0$), and $\mathrm{span}\{\kappa_l\}$ is Lagrangian in the $2(n-d)$-dimensional $E^\perp$, so a dual set $y_l\in E^\perp$ exists.
- **Clifford.** Surjectivity of the Clifford group onto $\mathrm{Sp}(2n,\mathbb F_2)$ gives $U_0$ with $U_0P(v)U_0^\dagger=\pm P(Sv)$. A Pauli $Q$ realises any sign pattern on a basis (the map $v\mapsto\omega(q,v)$ is an arbitrary functional), so all signs can be fixed. $U\sigma$ is the joint eigenspace of $\pm Z_{d+l}$, i.e. $\mathbb C^{2^d}\otimes|b\rangle$ for one $b$, and an $X$-Pauli on the last $n-d$ qubits (which commutes with $Z_i,X_i$, $i\le d$) moves it to $|0^{n-d}\rangle$.
- **Images.** $Ut=v\otimes|0^{n-d}\rangle$ with $v$ an eigenvector of every $\pm Z_i$ ($i\le d$) forces $v=\theta|x\rangle$; of every $\pm X_i$ forces $v=\theta H^{\otimes d}|y\rangle$. Distinct rays give distinct $x$ (resp. $y$), so $|S|=a$, $|T|=b$, and $UW_\sigma=V_{S,T}\otimes|0^{n-d}\rangle$. TBF applies since $d\ge1$.
- **Pull-back.** $w\in W_\sigma\subseteq\sigma$ gives $Uw=w'\otimes|0^{n-d}\rangle$ with $w'\in V_{S,T}$ unit. $s=U^\dagger(s'\otimes|0^{n-d}\rangle)$ is a stabilizer state in $U^\dagger(V_{S,T}\otimes|0\rangle)=W_\sigma\subseteq W$, with $|\langle s|w\rangle|^2=|\langle s'|w'\rangle|^2\ge A^{-1}2^{-Cd}\ge A^{-1}k^{-2C}$ (using $C\ge0$, $2^d<k^2$). So $F_W(u)\ge A^{-1}k^{-2C-1}$.
- **Constants.** With $A'=\max(A,2)\ge1$, $C'=\max(2,2C+1)\ge0$ and $k\ge1$: $\frac1k,\frac1{k^2},\frac1{2k^2},A^{-1}k^{-2C-1}$ are each $\ge A'^{-1}k^{-C'}$. Edge cases $k=1$ (one Lagrangian), $d=1$ (heavy only for $a=b=1$, then $k\ge2$), sectors with only one Lagrangian ($ab=0$) and one-Lagrangian lists all covered.
- S44620 is refereed; part 1 is used exactly as stated ($|\langle\phi|\psi\rangle|^2\in\{0,2^{-D}\}$).

### Required fixes

None.

### Optional remarks

1. *Constants line.* It says "the four cases give $\min\{\frac1k,\frac1{2k^2},\dots\}$", but the case $ab=0$ gives $F_W(u)\ge\frac1k\cdot\frac1k=\frac1{k^2}$, not $\frac1k$ (the text gives $F_{W_\sigma}(w)\ge1/k$, before the factor $\frac1k$). The minimum stated is still a valid lower bound since $\frac1{k^2}\ge\frac1{2k^2}$; listing $\frac1{k^2}$, or folding $ab=0$ into the light sector, would make the line literal.
2. *Clifford bullet.* It first asks for $UP_lU^\dagger=Z_{d+l}$ (sign $+$) and then applies an $X$-Pauli on the last $n-d$ qubits; after that Pauli the relation is $\pm Z_{d+l}$. Either drop the $X$-Pauli (with $+$ signs, $U\sigma$ is the $+1$ eigenspace only if $\sigma$ is the all-$+$ sector) or say "with signs $\pm$". Harmless.
3. *Extension of the partial symplectic basis.* One line would make it self-contained: $E=\mathrm{span}\{z_i,x_i\}$ is nondegenerate and $\mathrm{span}\{\kappa_l\}$ is Lagrangian in $E^\perp$.
4. *Card Description.* The heavy-sector bullet writes $A^{-1}2^{-Cd}>A^{-1}k^{-2C}$; with $C=0$ this is an equality, so $\ge$ (as in the proof file) is the correct sign.
5. The light-sector floor $G\succeq\frac12I$ also shows the rays of a light sector are independent; the proof uses this implicitly when writing $w=\sum c_jt_j$ with $c^*Gc=1$, which in fact holds for any representing $c$, so nothing depends on it.
6. The remark that $2^d<k^2$ is the right scale (cosets $U$, $U^\perp$ with $\dim U=d/2$) is consistent: there $k=2^{d/2+1}$ and $k^2=4\cdot2^d$. It is a remark and not needed for the Statement.

# 03-referee-s45063

## Referee report: S45063

**Verdict:** Correct

Fresh-context referee, 2026-12-03. Proof read: `attacks/auto-S44540-two-lagrangian-in-span/README.md`, section "01-reduction", "Proof of S45063".

### What was checked

- **Quantifiers.** TBF$(2^CA,C)$ needs, for each $d\ge1$, $S,T\subseteq\mathbb F_2^d$ and unit $w\in V_{S,T}$, a unit stabilizer state $s$ on $d$ qubits with $s\in V_{S,T}$ and $|\langle s|w\rangle|^2\ge(2^CA)^{-1}2^{-Cd}$. The new constants are admissible: $2^CA\ge1$, $C\ge0$.
- **Empty case.** $S=T=\emptyset$ gives $V_{S,T}=0$, no unit vector, vacuous. Otherwise $k=|S|+|T|\ge1$, as IN-FID-2L requires.
- **Two Lagrangians.** Every $|x\rangle$ is stabilized up to sign by $Z_1,\dots,Z_d$, so all share the $Z$-type Lagrangian; every $H^{\otimes d}|y\rangle$ is stabilized up to sign by $X_1,\dots,X_d$, so all share the $X$-type Lagrangian. The set $\{L_{s_i}\}$ has at most two elements (one if $S$ or $T$ is empty). Apply IN-FID-2L with $n=d\ge1$; the list span is exactly $V_{S,T}=W$, so the state it returns lies in $V_{S,T}$, is a stabilizer state on $d$ qubits, and has $|\langle s|w\rangle|^2\ge A^{-1}k^{-C}$.
- **Constant.** $k\le2^d+2^d=2^{d+1}$ and $C\ge0$ give $k^{-C}\ge2^{-C(d+1)}$, so the bound is $\ge A^{-1}2^{-C}2^{-Cd}=(2^CA)^{-1}2^{-Cd}$. Correct, including $d=1$ and $k=1$.
- The list may be linearly dependent (e.g. $S=T=\mathbb F_2^d$); IN-FID-2L places no independence condition, so this is allowed.
- Remark in the proof file: S44540 implying IN-FID-2L with the same constants is a restriction of quantifiers, not part of this Statement; not checked against S44540's exact wording.

### Required fixes

None.

### Optional remarks

1. The proof writes the $Z$-type Lagrangian as $\{(z,0)\}$ and the $X$-type as $\{(0,x)\}$; which coordinate is which depends on the convention of S0001, but only "one common Lagrangian per family" is used, so the argument does not depend on it.
2. The constant could be stated as $A$ with $k$ replaced by $|S|+|T|$, which is sharper; the $2^C$ factor only comes from $k\le2^{d+1}$.
3. Together with S45062, the round trip TBF$(A,C)\Rightarrow$ IN-FID-2L $\Rightarrow$ TBF gives $(2^{C'}\max(A,2),C')$ with $C'=\max(2,2C+1)$, so "the same question up to constants" is accurate only at the level of polynomial versus non-polynomial; the description says this.
