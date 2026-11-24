# Line 04: constructions (refute GAIN)

Status: DONE. GAIN neither proved nor refuted. New: $\mathrm{fs}(W_3)=4$, so $G(3)=2$ (S40020); the ball gain is exactly 1 for $N\le5$, with explicit two-quadric decompositions (S40021); the Warning barrier for quadric-product ("mod-4 kill") constructions, an exponential loss (S40022); a block-recursion barrier (S40023); the translate-sharing identity: a refutation of GAIN reduces to the operator $\sum_iX_i$ acting cheaply on point decompositions; full-rank terms cost $\ge\lceil m/2\rceil$ each, so that route needs almost only degenerate terms (S40024, open S40025).

## 0 Inputs read

- `attacks/round61-gain/00-brief.md` (in full).
- Ledger: S4481, S4483, S4484, S4485, S4532, S4542; `ledger/TEMPLATE.md`; index rows S4440–S4551.
- Round 60: `README.md` (Outcome), cards S39600, S39601 (`cards-06/`), Hand-back of `06-referee-01.md`.
- Also used, as stated in the brief: S0030 ($\chi(W_n)=\lceil n/2\rceil$), S39401 (restriction of a phase to a flat is a phase), S2303 (support form), invariance of $\chi$ and $\mathrm{fs}$ under the Clifford maps $x\mapsto Ax+b$ and diagonal $\mathbb Z_4$ phases.

Notation. $Q(n)=\mathrm{fs}(|0^n\rangle)$, $Q(0)=1$. $B_N=\mathbf 1\{x\in\mathbb F_2^N:|x|\le1\}$ (radius-1 ball, $N+1$ points). $\mathrm{ph}(f)=\mathrm{fs}(f)$ for $f$ on $\mathbb F_2^N$; by S39601(b), with $O\cong\mathbb F_2^{m-1}$, $\mathrm{ph}_O(W_m|_O)=\mathrm{ph}(B_{m-1})$. A $\mathbb Z_4$-quadratic phase is $\kappa\,i^{a(x)}$, $a(x)=\sum_ic_ix_i+2\sum_{i<k}b_{ik}x_ix_k$ (mod 4); then $a(x+y)=a(x)+a(y)+2\beta(x,y)$ with $\beta(x,y)=x^{\mathsf T}My$, where $M$ is the symmetric $\mathbb F_2$ matrix with $M_{ii}=c_i\bmod2$, $M_{ik}=b_{ik}$ (the *polar matrix*). Products and $\mathbb F_2$-linear substitutions of such phases are such phases.

<!-- MARK-0 -->

## 1 Claims

### 1.1 Ball gain and quadric constructions (S40021, PROVED)

Ball gain $H(N)=\mathrm{ph}(B_N)/Q(N-1)$.

**(a) $\frac12H(m-1)\le G(m)\le2H(m-1)$.** By S39601(b) and restriction, $\mathrm{ph}(B_{m-1})\le\mathrm{fs}(W_m)\le2\,\mathrm{ph}(B_{m-1})$. Divide by $Q(m-1)$ and use $Q(m-2)\le Q(m-1)\le2Q(m-2)$ (monotone; $Q(a+b)\le Q(a)Q(b)$). So $G$ and $H$ are bounded, tend to infinity, or grow polynomially together.

**(b) Quadric products.** If $p_1,\dots,p_K\in\mathbb F_2[x]$ have degree $\le2$ and common zero set $Z$, then
$$\mathbf 1_Z=\prod_{k\le K}\tfrac12\big(1+(-1)^{p_k}\big)=2^{-K}\sum_{S\subseteq[K]}(-1)^{\sum_{k\in S}p_k},$$
a combination of $2^K$ real quadratic phases. So $\mathrm{ph}(\mathbf 1_Z)\le2^K$.

**(c) Explicit balls.** Write $e_2(x)=\sum_{i<k}x_ix_k$, so $(-1)^{e_2(x)}=(-1)^{\binom{|x|}2}$ is $+1$ exactly on weights $\equiv0,1\pmod 4$; $t_{abc}=x_ax_b+x_ax_c+x_bx_c$.
- $N=2$: $B_2=\frac12(1+(-1)^{x_1x_2})$. $N=3$: $B_3=\frac12(1+(-1)^{e_2})$.
- $N=4$: $B_4=\frac14(1+(-1)^{e_2})(1+(-1)^{x_1x_2})$. Weight 4 has $e_2=6$, $x_1x_2=1$.
- $N=5$: $B_5=\frac14(1+(-1)^{e_2})(1+(-1)^{t_{123}})$. Weight 4 is $\mathbf 1-e_v$: $t_{123}=1$ if $v\le3$, $=3$ if $v\ge4$; weight 5: $e_2=10$, $t_{123}=3$.
- $N=6$: $B_6=\frac18(1+(-1)^{e_2})(1+(-1)^{t_{123}})(1+(-1)^{t_{456}})$. $e_2$ is odd on weights 2, 3, 6. Weight 5 ($\mathbf 1-e_v$): $t_{123}\in\{1,3\}$. Weight 4 ($\mathbf 1-e_u-e_v$): if $u,v\le3$ then $t_{456}=3$; otherwise $t_{123}\in\{1,3\}$.

Each identity was checked at every weight class by hand (the values above). All factors vanish on the ball.

**(d) Exact values.** S39601(b) gives $Q(N-1)\le\mathrm{ph}(B_N)$. With (c) and S4485 ($Q(1)=Q(2)=2$, $Q(3)=Q(4)=4$): $\mathrm{ph}(B_N)=Q(N-1)$, i.e. $H(N)=1$, for $1\le N\le5$ ($B_1=\mathbf 1$). Also $\mathrm{ph}(B_6)\le8$, so $H(6)\le8/Q(5)\le2$. Hence $\mathrm{fs}(W_m)\le2Q(m-2)$ for $2\le m\le6$.

**(e) Gain table.**

| $m$ | $\mathrm{fs}(W_m)$ | $Q(m-1)$ | $G(m)$ | source |
|---|---|---|---|---|
| 2 | 2 | 2 | 1 | $W_2=\frac12(1-(-1)^{x_1+x_2})$, not a phase |
| 3 | 4 | 2 | **2** | S40020 |
| 4 | 4 | 4 | 1 | S4485 |
| 5 | $[4,8]$ | 4 | $[1,2]$ | (d), S4481 |
| 6 | $[Q(5),8]$ | $Q(5)\in[4,7]$ | $[1,8/Q(5)]\subseteq[1,2]$ | (d), S4481 |

The upper bounds for $m=5,6$ coincide with S4481(3), $2^{\lceil m/2\rceil}$; what is new is that they come from $Q(m-2)$ exactly. $G$ is not monotone: $G(3)=2>G(4)=1$. At $N=6$ the quadric route stops matching: it needs $K\ge3$ quadrics (S40022, $N$ even), so it gives 8, while $Q(5)\le Q(6)\le7$ (S4532). Whether $\mathrm{ph}(B_6)=Q(5)$ is open.

### 1.2 $\mathrm{fs}(W_3)=4$, $G(3)=2$ (S40020, PROVED)

Upper: $W_3=\frac12(1-(-1)^{|x|})\cdot\frac12(1+(-1)^{x_1x_2})$ (on $O$, $W_3$ is $B_2$ in $x_1,x_2$), 4 phases; also S4481(3). Lower, by hand. $E=\{000,110,101,011\}$, $Z=E\cup\{111\}$ (the zeros of $W_3$), $O=e_1+E$.

**Lemma Z.** A phase $\psi$ with $\psi=1$ on $Z$ has $\psi(e_i)=(-1)^{b_{jk}}$ ($\{i,j,k\}=[3]$) with $b_{12}+b_{13}+b_{23}$ even. *Proof.* Normalise $\psi=i^a$. $a(110)=c_1+c_2+2b_{12}\equiv0$, and cyclically; $a(111)=\sum c_i+2\sum b\equiv0$. Adding the three pair equations, $2\sum c+2\sum b\equiv0$; with the last, $2\sum b\equiv0$, so $\sum b$ is even and $\sum c\equiv0$. Then $c_3\equiv-(c_1+c_2)\equiv2b_{12}$, and cyclically. $\square$

**Two terms.** If $W_3=c\varphi+c'\varphi'$ then $\rho=\varphi/\varphi'$ is constant ($\kappa$) exactly on $Z$. By Lemma Z, $\rho/\kappa=-1$ at all three $e_i$ is odd: impossible. One term is impossible too.

**Three terms.** Let $W_3=c_0\varphi_0+c_1\varphi_1+c_2\varphi_2$, all $c\ne0$, no two phases proportional. Divide by $c_1\varphi_0$: with phases $\rho_1,\rho_2$, $\alpha\in\mathbb C^*$, $w_0\in\mathbb C$, $\gamma\ne0$, $\omega_i\in\mu_4$:
$$\rho_1+\alpha\rho_2=w_0\ \text{on }Z,\qquad \rho_1+\alpha\rho_2=w_0+\gamma\omega_i\ \text{at }e_i.$$
(i) *$(\rho_1,\rho_2)$ is not constant on $E$.* Else $\rho_k=\kappa_ki^{a_k}$ with $a_k|_E\equiv0$, so $\beta_k|_{E\times E}=0$ and $\rho_k(e_1+y)=\rho_k(e_1)(-1)^{\beta_k(e_1,y)}$ is a character of $E$ on $O$. Then $(\gamma\omega_1,\gamma\omega_2,\gamma\omega_3,0)$ (at $e_1,e_2,e_3,111$) lies in the span of three characters of $E\cong\mathbb F_2^2$, one of them trivial, so it is orthogonal to a nontrivial character: $\omega_1\pm\omega_2\pm\omega_3=0$. But a sum of three elements of $\mu_4$ is $\equiv1\bmod(1+i)$ in $\mathbb Z[i]$.

(ii) *$\alpha$.* So two pairs $(u,v)\ne(u',v')$ in $\mu_4^2$ occur on $E$ with $u+\alpha v=u'+\alpha v'$; then $u\ne u'$, $v\ne v'$, and $\alpha=-(u-u')/(v-v')\in\mu_4\cup(1+i)\mu_4\cup\frac{1+i}2\mu_4$. Swapping $\rho_1,\rho_2$ inverts $\alpha$; units go into $\rho_2$. So $\alpha\in\{1,1+i\}$.

(iii) *$\alpha=1$.* $w_0$ has two representations as $u+v$: $w_0=0$ or $w_0=(1+i)\epsilon$. If $w_0=0$, $\rho_1/\rho_2=-1$ exactly on $Z$, excluded as for two terms. Else rotate to $\epsilon=1$: on $Z$, $(\rho_1,\rho_2)\in\{(1,i),(i,1)\}$, so $\sigma=\rho_1\rho_2=i$ on $Z$, and by Lemma Z $\sigma(e_i)\in\pm i$ with an even number of $-i$. At $e_i$, $u+v=s_i$ with all $s_i-(1+i)=\gamma\omega_i$ in one $\mu_4$-orbit. The orbits: $s\in\{0,2,2i\}$ and $s\in\{-2\}$, $\{-2i\}$ give $\sigma=\pm1$; $s\in\{-1+i,1-i\}$ gives $\sigma=-i$ three times (odd); $s=-1-i$ gives $\rho_2=i\bar\rho_1$ everywhere and $\rho_1=i^a$ with $a\in\{0,1\}$ on $Z$, $\{2,3\}$ on the $e_i$. Write $a=\mathrm{lift}(\ell)+2h$ ($\ell=a\bmod2$ linear, $h$ an $\mathbb F_2$-quadratic, since $\mathrm{lift}(x\oplus y)=x+y-2xy$ makes $\mathrm{lift}(\ell)$ $\mathbb Z_4$-quadratic). Then $h=\mathbf 1_{\{e_1,e_2,e_3\}}=x_1+x_2+x_3+x_1x_2x_3$ (mod 2) is cubic. Contradiction in every case.

(iv) *$\alpha=1+i$.* A value $u+(1+i)v$ has at most the two representations $(u,v)$, $(-u,v+u(1-i))$. Rotating, either $\{(1,i),(-1,1)\}$ on $Z$ with $w_0=i$, or its complex conjugate (same argument). $\tau=\rho_1\rho_2^2=-1$ on $Z$, so by Lemma Z $\tau(e_i)=\pm1$ with an even number of $+1$; this forces $u=\pm1$ at $e_i$. The candidates $t=u+(1+i)v\ne i$ with $u=\pm1$ are $2\pm i$, $-2\pm i$, $-i$; $t-i$ in one orbit gives either $t\in\{2+i,-2+i,-i\}$, where $\tau=+1$ at all three $e_i$ (odd), or $t\in\{2-i,-2-i\}$, where $\tau=-1$. In the last case $\rho_1=(-1)^{q_1}$ is real, $\rho_2^2=-\rho_1$ makes $q_1$ affine, and $\rho_2=i^b$ with $b=1-\mathrm{lift}(q_1)+2\cdot\mathbf 1_{\{e_1,e_2,e_3\}}$, again forcing the cubic $\mathbf 1_{\{e_i\}}$ to be $\mathbb F_2$-quadratic. $\square$

So $\mathrm{fs}(W_3)=4=2Q(2)$: $G(3)=2$, and $\mathrm{fs}(W_3)=2\,\mathrm{ph}(B_2)$ (the factor 2 of S39601(b) is attained). Hand check of the upper identity: at $e_i$, $\frac12\cdot2\cdot\frac12\cdot2=1$; at $111$, $x_1x_2=1$ kills; even weights killed by the first factor.

### 1.3 Mod-4 kill by quadrics: Warning barrier (S40022, PROVED)

The symmetric construction is: $[\,|x|\equiv0,1\ (4)]=\frac12(1+(-1)^{e_2})$ (2 phases), then kill the weights $4,5,8,9,\dots$ by further factors. Section 1.1 does this with quadric indicators, which is optimal for $N\le5$. The class: $\mathbf 1_Z=\prod_{k\le K}\frac12(1+(-1)^{p_k})$ with $\deg p_k\le2$, cost $2^K$.

**Claim.** If the common zero set of $p_1,\dots,p_K$ ($\deg\le2$) on $\mathbb F_2^N$ is $B_N$, then $2K\ge N$ for $N$ even and $2K\ge N-\log_2(N+1)$ always; so the cost is $2^K\ge2^{N/2}/\sqrt{N+1}$. The same holds for $W_m$ ($Z$ = the $m$ units): $2K\ge m$ for $m$ odd, $2K\ge m-\log_2m$ always.

*Proof.* Chevalley–Warning: if $\sum_k\deg p_k<N$ then $|Z|$ is even, and (Warning's second theorem) if moreover $Z\ne\varnothing$ then $|Z|\ge2^{N-\sum\deg p_k}\ge2^{N-2K}$. Apply with $|Z|=N+1$ (resp. $m$). $\square$

Linear factors are included (degree 1, cost 2 each, so cost $\ge2^{\sum\deg/2}$ still). A $\mathbb Z_4$ factor $[a\equiv0\ (4)]$ (4 phases) is a linear and a quadric condition, degree 3 for cost $4\ge2^{3/2}$, so it is covered too.

**Loss against $Q$.** $Q(N-1)\le Q(6\lceil(N-1)/6\rceil)\le7^{\lceil(N-1)/6\rceil}\le7^{(N+4)/6}$ (S4532, monotonicity). So every quadric-product decomposition of $B_N$ costs at least
$$2^{N/2}(N+1)^{-1/2}\,7^{-(N+4)/6}\,Q(N-1)\ \ge\ 2^{(\frac12-\frac{\log_27}6)N-O(\log N)}Q(N-1)=2^{0.032N-O(\log N)}Q(N-1).$$
An exponential loss, unconditionally. The class realises the tower rate $2^{N/2}$ and nothing better; it is exact only while $Q$ is on the tower ($N\le5$). Symmetric phases alone cannot do even this (they see $|x|\bmod4$: round 15, S38645), so any symmetric-start construction must leave the symmetric world in its kill step, and if the kill step is a product of low-degree indicators it pays $2^{N/2-o(N)}$.

### 1.4 Block recursion barrier (S40023, PROVED)

The recursion behind S4532 is tensoring. For $W_m$ the natural analogue splits the units into blocks: $W_m=\sum_\beta W_\beta\otimes\delta_0^{[m]\setminus\beta}$ over a partition of $[m]$ into $k$ blocks, priced $P=\sum_\beta\mathrm{fs}(W_{|\beta|})\,Q(m-|\beta|)$ (any priced sum of this shape, e.g. iterated).

**Claim.** $P\ge k\,Q(m-1)$. So a block recursion certifies at best $G(m)\le P/Q(m-1)$ with $P/Q(m-1)\ge k$; to reach $G=m^{o(1)}$ it must use $m^{o(1)}$ blocks, i.e. blocks of size $m^{1-o(1)}$, and cannot be iterated to a fixed block size.

*Proof.* $\mathrm{fs}(W_b)\ge Q(b-1)$ (S39601(a) for $b\ge2$; $\mathrm{fs}(W_1)=\mathrm{fs}(|1\rangle)=2\ge Q(0)$). By the tensor bound $Q(m-1)\le Q(b-1)Q(m-b)$, each block costs $\ge Q(m-1)$. $\square$

Pairs priced as stabilizer states (S4483, codimension $m-1$) cost $Q(m-1)$ each, so the upper bound of S39601(a) sits exactly on the barrier with $k=\lfloor m/2\rfloor$. The barrier says block recursions only move the constant, never the order, of the linear gain.

### 1.5 Translates share quadratic parts (S40024, PROVED; S40025, OPEN)

**Identity.** Let $D:\ \delta_0=\sum_jc_j\varphi_j$ on $\mathbb F_2^m$, $\varphi_j=\kappa_ji^{a_j}$, polar matrices $M_j$, linear coefficients $c_{ji}$. Since $\varphi_j(x+e_i)=i^{c_{ji}}(-1)^{(M_jx)_i}\varphi_j(x)$,
$$W_m=\Big(\sum_iX_i\Big)\delta_0=\sum_jc_j\,\varphi_j\,S_j,\qquad S_j(x)=\sum_{i=1}^m\varepsilon_{ji}(-1)^{(M_jx)_i},\quad\varepsilon_{ji}=i^{c_{ji}},\ \varepsilon_{ji}^2=(-1)^{(M_j)_{ii}}.$$
Multiplying by a phase preserves $\mathrm{fs}$, so $\mathrm{fs}(W_m)\le\mathrm{TS}(D):=\sum_j\mathrm{fs}(S_j)$ and, for optimal $D$, $G(m)\le2\,\mathrm{TS}(D)/Q(m)$. (For the ball, $1+S_j$.) TS is exactly "one point decomposition, all $m$ translates, shared quadratic parts".

**Dual form.** $(-1)^{(Mx)_i}=(-1)^{\langle Me_i,x\rangle}$, so $H^{\otimes m}S_j\propto C_j:=\sum_i\varepsilon_{ji}\delta_{M_je_i}$, the *column state* (equal columns merge). Full-support phases are stabilizer states and $\chi$ is Clifford invariant, so $\mathrm{fs}(S_j)\ge\chi(C_j)$.

**(a) Full-rank terms cost $\lceil m/2\rceil$.** If $M_j$ is invertible, the CNOT map $M_j^{-1}$ and the diagonal Clifford $\mathrm{diag}(1,\varepsilon_{ji}^{-1})$ take $C_j$ to $W_m$, so $\mathrm{fs}(S_j)\ge\chi(W_m)=\lceil m/2\rceil$ (S0030). Hence $\mathrm{TS}(D)\ge\lceil m/2\rceil\cdot\#\{j:M_j\text{ invertible}\}$.

**(b) Degenerate terms are Pauli eigenvectors.** $M_j$ is singular iff $X_r\varphi_j=\pm\varphi_j$ for some $r\ne0$: if $M_jr=0$ then $\varphi_j(x+r)=i^{a_j(r)}\varphi_j(x)$ and $a_j(r)\equiv r^{\mathsf T}M_jr\equiv0\pmod2$; conversely $X_r\varphi=\lambda\varphi$ forces $(-1)^{\langle M r,x\rangle}$ constant.

**(c) The uniform route is linear.** $S_j=g\circ M_j$ with $g(y)=\sum_i\varepsilon_i(-1)^{y_i}=\sum_i\varepsilon_i-2\sum_{\zeta\in\mu_4}\zeta\,|y_{P_\zeta}|$ ($P_\zeta=\{i:\varepsilon_i=\zeta\}$), and linear substitution preserves phases. So $\mathrm{fs}(S_j)\le1+4h(m)$ with $h(n)=\mathrm{fs}(x\mapsto|x|)$ on $\mathbb F_2^n$, and $G(m)\le2+8h(m)$. But $h(n)\ge\lceil n/2\rceil-1$: $H^{\otimes n}|x|\propto n\delta_0-W_n$ and $\lceil n/2\rceil=\chi(W_n)\le1+\chi(n\delta_0-W_n)$. With $h(n)\le n+1$, this route gives only $G=O(m)$, worse than S39601(a). Any TS refutation must use the structure of the particular $D$.

**(d) Calibration: the tower loses linearly.** For $D$ the tower on $m=2t$ bits ($\delta_0^{(2)}=\frac12(\varphi+\psi)$, $\varphi=i^{x_1+x_2}$ with $M=I_2$, $\varepsilon=(i,i)$; $\psi=i^{-x_1-x_2}(-1)^{x_1x_2}$ with $M=J_2$, $\varepsilon=(-i,-i)$), a term with $s$ blocks of type $\varphi$ has $C_j=\sum_{\varphi\text{-blocks}}i(\delta_{e_{2k-1}}+\delta_{e_{2k}})-2i\sum_{\psi\text{-blocks}}\delta_{e_{2k-1}+e_{2k}}$. Restricting to the coordinate subspace of the $\varphi$-blocks (a projection, which maps stabilizer states to stabilizer states or 0) leaves $iW_{2s}$, so $\chi(C_j)\ge s$. Hence
$$\tfrac m4\,2^{m/2}=\sum_s\tbinom ts\,s\ \le\ \mathrm{TS}(\text{tower})\ \le\ \sum_s\tbinom ts(t+s)=\tfrac{3m}4\,2^{m/2}$$
(upper: $S_j$ is a sum of $2s+(t-s)$ characters). At $m=2$: $\mathrm{TS}=2+1=3>\mathrm{fs}(W_2)=2$. So on the tower TS is no better than pairs, even though only one of its $2^t$ terms has invertible $M$: degenerate terms can still be expensive through restriction to coordinate subspaces.

**(e) What a TS refutation needs** (S40025, OPEN). TS$_{o(1)}$: near-optimal decompositions $D$ of $\delta_0$ ($|D|\le m^{o(1)}Q(m)$) with $\mathrm{TS}(D)\le m^{o(1)}Q(m)$. It gives $G(m)\le m^{o(1)}$, refuting GAIN$_\eta$ for every $\eta$. By (a), all but $m^{-1+o(1)}Q(m)$ terms of such a $D$ are Pauli eigenvectors (b), and by the argument of (d) their column states must have small $\chi$ on every coordinate subspace.

### 1.6 Coefficient extraction, and what S4484 blocks

- **Coefficient extraction** (SKETCH, no card). $W_m$ is the $t^1$ coefficient of $\Psi_t=(|0\rangle+t|1\rangle)^{\otimes m}$. For $t\in\mu_4$, $\Psi_t$ is one phase, and the four of them give exactly $f_4=[\,|x|\equiv1\ (4)]$ (S38645); every combination sees only $|x|\bmod4$. Any other node $t\notin\mu_4\cup\{0\}$ is, for all but finitely many $t$, priced $S_{\mathrm{fs}}(m)$, the cost of the whole symmetric space (S4481, via S0335), known only to lie in $[\max(Q(m),m+2),\,2^{(m+1)/2}]$. Node-by-node pricing is then $\ge S_{\mathrm{fs}}(m)$ per generic node. So extraction is either blind beyond mod 4 or prices symmetric spaces, not points; no barrier follows, since $S_{\mathrm{fs}}(m)$ versus $Q(m)$ is open.
- **S4484 at $k=1$** (PROVED there). It says: a gain $g$ over $Q(m)$ forces $\chi(W_m)\ge g$, i.e. $g\le\lceil m/2\rceil$, and $Q(m)\le\frac32 2^{\lceil m/2\rceil}/g$. Exactly what it blocks: gains above $\lceil m/2\rceil$ relative to $Q(m)$ (already excluded by S39601(a) up to the factor $Q(m)/Q(m-1)\le2$). Its second clause bounds $Q(m)$ by $\frac32 2^{\lceil m/2\rceil}/g\ge3\cdot2^{\lceil m/2\rceil}/(m+1)$, weaker than S4532, so it has no force here. It says nothing about $G\in[1,m/2]$: it blocks neither GAIN$_\eta$ nor any construction here. All values in 1.1 are consistent with it (S4484 measures gain over $Q(m)$, not $Q(m-1)$; at $m=3$ that gain is $4/Q(3)=1\le\chi(W_3)=2$).

### 1.7 Labels

| claim | label | card |
|---|---|---|
| $\mathrm{fs}(W_3)=4$, $G(3)=2$ | PROVED | S40020 |
| $H/2\le G\le2H$; quadric balls; $H(N)=1$ for $N\le5$; $\mathrm{ph}(B_6)\le8$; table | PROVED | S40021 |
| Warning barrier for quadric products, loss $2^{0.032N-O(\log N)}$ | PROVED | S40022 |
| block recursions: gain $\ge$ number of blocks | PROVED | S40023 |
| TS identity, full-rank terms $\ge\lceil m/2\rceil$, Pauli eigenvectors, Hamming route linear ($h(n)\ge\lceil n/2\rceil-1$), tower TS $\ge\frac m4 2^{m/2}$ | PROVED | S40024 |
| TS$_{o(1)}$ (would refute GAIN) | OPEN | S40025 |
| coefficient extraction blind or symmetric-priced | SKETCH | none |

Not done: a lower bound $\mathrm{fs}(W_5)\ge5$ or $\mathrm{ph}(B_6)\ge8$ (would need $Q(5)$); a TS lower bound for general $D$.

<!-- MARK-1 -->

## 2 Obstruction

**What the line establishes.** Every natural construction class examined either loses polynomially or exponentially against $Q$, or reduces to one open statement about point decompositions:
- quadric products / mod-4 kill: exponential loss (S40022);
- block recursions: loss $\ge$ number of blocks (S40023);
- coefficient extraction: blind beyond mod 4 or priced by symmetric spaces (SKETCH);
- translate sharing: loses $\lceil m/2\rceil$ on every full-rank term and linearly on the tower (S40024), and otherwise reduces to TS$_{o(1)}$.

At small $m$ there is no gain to refute: $H(N)=1$ for $N\le5$, and $G(m)\le2$ for $m\le6$ with $G(3)=2$ exactly.

**Smallest precise open statement (S40025, TS$_{o(1)}$).** For every $\epsilon>0$ and all large $m$ there is a decomposition $D:\ \delta_0=\sum_jc_j\varphi_j$ on $\mathbb F_2^m$ into $\mathbb Z_4$-quadratic phases with $|D|\le m^\epsilon Q(m)$ and
$$\mathrm{TS}(D)=\sum_j\mathrm{fs}\Big(\big(\textstyle\sum_iX_i\big)\varphi_j\Big)\le m^\epsilon Q(m).$$

Restatement check.
- *Consequence, proved:* TS$_{o(1)}$ ⇒ $\mathrm{fs}(W_m)\le m^{o(1)}Q(m)\le2m^{o(1)}Q(m-1)$, so GAIN$_\eta$ fails for every $\eta$ (S40024 identity). It does not refute the weak form $G\to\infty$.
- *Not a restatement of ¬GAIN:* TS is one specific construction (one point decomposition, all $m$ translates). ¬GAIN could hold through decompositions of $W_m$ unrelated to any decomposition of $\delta_0$. The converse implication is not known.
- *Not implied by, and not refuted by, any card read.* $\mathrm{TS}(D)\ge\mathrm{fs}(W_m)\ge Q(m-1)$ is consistent with it. The tower violates it (S40024(d)), but the tower is not near-optimal (S4532). For the gadget of S4532 it is unchecked: $\omega_1=1$ has $S_1=6$ (cost 1), and $q_6$ has a polar matrix of rank 2 (vertices $x_2,x_5$ isolated, two equal rows), so its terms are degenerate. Computing $\mathrm{TS}$ of $V_t$ is a finite hand calculation left open.
- *Necessary conditions, proved:* all but $2m^{\epsilon-1}Q(m)$ terms of $D$ are eigenvectors of a Pauli $X_r$, $r\ne0$ (S40024(a),(b)). Every coordinate-subspace restriction of every column state $C_j$ must have small $\chi$ on average (S40024(d)).
- *Not a growth or stall statement* (S38721, S39063 do not apply). Not base-uniform: it quantifies over decompositions of $\delta_0$ only.
- *The complementary barrier* TSB$_c$, "$\mathrm{TS}(D)\ge m^c|D|$ for every $D$", would close the translate-sharing class. It is proved for the tower ($c=1$, up to constants) and open in general. It would not imply GAIN.

Also noted, not new: "$H$ bounded" is the negation of $G\to\infty$ by S40021(a), so it is not carded separately.

**Product decompositions do not reach TS$_{o(1)}$** (SKETCH). For a tensor power $D^{\otimes t}$ of a fixed block decomposition, the translate sum of a product term is the sum over the $t$ blocks of the block translate sums: $S_\varphi=\sum_kS_{j_k}(x^{(k)})$. Even if every block sum is a single phase, this is a sum of $t$ phases on disjoint blocks, a W-state over the blocks. For characters (as in the tower) it is the Hamming weight in disguise, with $\chi\ge\lceil t/2\rceil-1$ by S40024(c), so the loss is linear in $t$. The general block case (non-orthogonal block phases) is not proved. So TS$_{o(1)}$, if true, needs genuinely non-product point decompositions, which are exactly the ones no one has. The finite check worth doing next: the seven $S_j$ of the S4532 gadget, by hand.

<!-- MARK-2 -->

## Hand-back

Line 04 (constructions), ids S40020–S40025 used. GAIN is neither proved nor refuted, and no exponent moved.
- **Exact small values (PROVED).**
  - $\mathrm{fs}(W_3)=4$, so $G(3)=2$, by hand case analysis.
  - Ball gain $H(N)=\mathrm{ph}(B_N)/Q(N-1)$ satisfies $H/2\le G\le2H$, and $H(N)=1$ for $N\le5$ via explicit two-quadric decompositions; $\mathrm{ph}(B_6)\le8$.
  - Table: $G(2)=1$, $G(3)=2$, $G(4)=1$, $G(5)\in[1,2]$, $G(6)\in[1,8/Q(5)]\subseteq[1,2]$.
- **Barriers (PROVED).**
  - Mod-4 kill by quadric/linear indicators: Chevalley–Warning forces $2^K\ge2^{N/2}/\sqrt{N+1}$, a loss $\ge2^{0.032N}$ against $Q$ (by S4532).
  - Block recursions: gain $\ge$ number of blocks.
- **Translate sharing (PROVED identity).** $\mathrm{fs}(W_m)\le\sum_j\mathrm{fs}((\sum_iX_i)\varphi_j)$ over a point decomposition. Each full-rank term costs $\ge\lceil m/2\rceil$; degenerate terms are Pauli eigenvectors; the tower loses $\ge m/4$.
  - The uniform route via the Hamming weight is linear: new fact $\mathrm{fs}(|x|)\ge\lceil n/2\rceil-1$.
- **OPEN, restatement-checked:** TS$_{o(1)}$ (S40025). A near-optimal point decomposition on which $\sum X_i$ acts cheaply would refute GAIN$_\eta$ for every $\eta$. Unchecked on the S4532 gadget; that is a finite hand calculation.
- **SKETCH:** coefficient extraction is blind beyond mod 4 or priced by symmetric spaces; product decompositions should fail TS.
- **S4484** blocks only gains $>\lceil m/2\rceil$ over $Q(m)$: nothing in GAIN's range.

Cards in `attacks/round61-gain/cards-04/`:
- `S40020-fs-W3-equals-four.md`
- `S40021-ball-gain-and-quadric-balls.md`
- `S40022-warning-barrier-quadric-products.md`
- `S40023-block-recursion-barrier.md`
- `S40024-translate-sharing-identity-and-costs.md`
- `S40025-Q-TS-translate-sharing-near-optimal.md`

<!-- MARK-H -->
