# Route 08: joint recursion systems mixing $T$-powers and cat states

Started 2026-09-19. Pure hand work, no computation (brief `00-brief.md`).

## Plan

1. Set up the general framework: a finite list of state families $X^{(1)}_n,\dots,X^{(s)}_n$ (e.g. $T^{\otimes n}$, $\mathrm{cat}_n$, $T^{\otimes a}\otimes\mathrm{cat}_b$, Pauli projections) with identities $X^{(i)}_n=\sum F(X^{(j)}_{n-d})$; rate = Perron root of a transfer matrix in the shift variable. Prove the rate theorem, including the real-linear ($\mu_8$-closed) version.
2. Write down all known identities (gluing, Lemma P, $T=\mathrm{cat}+\omega D$, parity picture, block splitting) in this language and compute their system rate. Check that it is exactly $3^{1/4}$ or worse.
3. Look for new identities, especially ones mixing families, with transfer-matrix spectral radius $<3^{1/4}$.
4. Prove caps: a "system complement bound" generalising Theorem 3.3 (README) and Theorem L (route 23) to prune systems.

## Progress log

### 2026-09-19, entry 1: the system rate theorem, and why mixing families collapses

**1.1 Setting.** A *family* is a sequence of states $X_s$ indexed by a size $s$ together with an *extension*: a uniform way to build $X_{s+N}$ from $X_s$. For $T$-powers the extension is $\otimes T^{\otimes N}$. For cats it is gluing on a fixed *bond qubit* $q$: $\mathrm{cat}_{s+N}=\langle\mathrm{cat}_2\rvert_{qq'}(\mathrm{cat}_s\otimes\mathrm{cat}_{N+2})$. Note that this makes sense for $N=-1$ too, because $\mathrm{cat}_1=\ket0$ and $\langle\mathrm{cat}_2\rvert_{qq'}(\psi\otimes\ket0_{q'})=\bra0_q\psi$. An identity $X^{(i)}_s=\sum_kF_k(X^{(j_k)}_{s-d_k})$ with stabilizer maps $F_k$ is *extensible* if applying the extension to both sides gives the same identity at $s+N$ with maps $F_k\otimes I$. For $T$ this is automatic. For cats it holds when every $F_k$ acts as the identity (or a diagonal Clifford) on the bond qubit. I call such a qubit *passive*.

**1.2 Proposition (system rate, Proved).** Let a finite set of extensible identities be given, one for each family $i$ in a strongly connected system. Put $M(\lambda)_{ij}=\sum_{k:\,i\to j}\lambda^{-d_k}$. Then every rank $r_i(s)=\chi(X^{(i)}_s)$ is $O(\lambda_*^s)$, where $\lambda_*$ is the unique $\lambda>1$ with $\rho(M(\lambda))=1$.
*Proof.* Extend and apply term by term: $r_i(s+N)\le\sum_kr_{j_k}(s-d_k+N)$ for all $N\ge0$. For a Perron vector $v$ of $M(\lambda_*)$, the function $Cv_i\lambda_*^{s}$ is a supersolution, and induction on $s$ does the rest. $\square$

**1.3 Proposition (collapse, Proved).** Eliminate every family except one, $X^{(1)}$, by substituting its identities. This expands $X^{(1)}_s$ as a sum over paths in the system graph, and the expansion is finite at each fixed $s$ because sizes decrease. The composite maps are stabilizer maps. The Perron root does not change: $\rho(M(\lambda))=1$ holds iff the Schur complement $f(\lambda)=M_{11}+M_{1R}(I-M_{RR})^{-1}M_{R1}$ equals $1$, where $\rho(M_{RR}(\lambda))<1$ at $\lambda_*$ by strong connectivity. The rate is therefore that of a single-family heterogeneous recursion $X^{(1)}_s=\sum_jF_j(X^{(1)}_{s-D_j})$, with the pattern $\{D_j\}$ given by the path savings.

**Consequence (Proved).** A joint system beats QPG iff some single-family heterogeneous identity does. Mixing families is bookkeeping and adds no mechanism of its own. The only real content is in the identities. In particular every test of `README.md` §§1–3 (counting test, complement bound, Cor. 3.4) applies to the collapsed identity.

**1.4 Comparability of the natural families (Proved, collected).**
- $c_s\le\chi(s)\le2c_s$.
- $\chi(\Pi_QT^{\otimes s})\in[\min(\chi(s-2),c_s),\chi(s)]$ (Lemma 3.2).
- $\chi(s-2+b)\le\chi(T^{\otimes s}\otimes\mathrm{cat}_b)\le\chi(s)c_b$. The lower bound comes from gluing one $T$ with one cat qubit.

So all natural families have the same exponent $\alpha$, and only the constant changes along a path.

**1.5 Bridges between $T$ and cats (new, Proved).**

(a) *Pairs from cats.* $(\bra{00}-i\bra{11})_{qq'}(\psi\otimes\ket T_{q'})=\bra0_q\psi+\bar\omega\bra1_q\psi$, because $-i\omega=\bar\omega$. With the brief's gluing identity this reads $T^{\otimes n}=(\bra0+\bar\omega\bra1)_q\,\mathrm{cat}_{n+1}$. Apply it to an optimal decomposition $\mathrm{cat}_{n+1}=\sum_kc_ks_k$. By the fibre lemma, for a stabilizer state $s$ either one of $\bra0_qs,\bra1_qs$ vanishes, or $\bra1_qs=\lambda P\bra0_qs$ with $\lambda\in\mu_4$ and $P$ a Pauli. So each term is a stabilizer ray or a Pauli pair $a+\bar\omega\lambda Pa$ with ratio in $\omega\mu_4$, which is a unit. Hence
$$\nu(T^{\otimes n})\ \le\ c_{n+1}\qquad\text{for all }n .$$
Check against the data: $\nu(T^{\otimes4})=3=c_5$, $\nu(T^{\otimes5})=3=c_6$, $\nu(T^{\otimes7})=6=c_8$ (the last one computed exactly in round 13, so here it becomes a hand upper bound), and $\nu(T^{\otimes6})\ge5$ with $c_7=6$. This is the $\le$ half of route 09's conjecture $\nu(T^{\otimes(b+1)})=c_{b+2}$.

(b) *Cats from pairs.* Route 23's parity picture gives $\mathrm{cat}_{n+1}\cong g_n=\tfrac{1+\omega}2T^{\otimes n}+\tfrac{1-\omega}2(ZT)^{\otimes n}$, where $(ZT)^{\otimes n}$ is the Galois conjugate ($\omega\mapsto-\omega$). Suppose $T^{\otimes n}=\sum_kc_k(a_k+\omega\mu_kP_ka_k)$ with all $c_k$ in $\zeta\,\mathbb Q(i)$ for one common $\zeta$, and $a_k$ $\mu_4$-normalised. Conjugating gives $(ZT)^{\otimes n}=\sum_kc_k(a_k-\omega\mu_kP_ka_k)$ (up to $\sigma(\zeta)/\zeta$, absorbed below). Then
$$g_n=\sum_kc_k\Big(a_k+\big[\tfrac{1+\omega}2-\tfrac{1-\omega}2\big]\omega\mu_kP_ka_k\Big)=\sum_kc_k\,(a_k+i\mu_kP_ka_k),$$
and each $(I+i\mu_kP_k)a_k$ is a stabilizer state or $0$. So $c_{n+1}\le\nu_{\mathbb Q(i)}(T^{\otimes n})$, where $\nu_{\mathbb Q(i)}$ requires Galois-rational coefficients. (This needs $\sigma(c_k)=c_k$, i.e. all $c_k\in\mathbb Q(i)$ up to one common factor. **Correction (entry 4):** $\mu_8$ phases alone do **not** suffice. With $c_k=\rho_k\zeta_k$ and $\rho_k\in\mathbb Q(\sqrt2)$, we get $\sigma(\rho_k)\ne\rho_k$ in general, and then each unit contributes two terms to $g_n$.)

(c) *For odd $n$, $T^{\otimes n}$ is a real-linear image of $\mathrm{cat}_n$.* From $T^{\otimes n}=\mathrm{cat}_n+\omega D_n$, $D_n=-i\,\mathrm{cat}^o_n$ and route 23 (1.2),
$$T^{\otimes n}=L_n(\mathrm{cat}_n),\qquad L_n\psi=\psi+\omega\,i^{(n-1)/2}X^{\otimes n}\bar\psi\qquad(n\ \text{odd}).$$
Check at $n=1$: $L_1\ket0=\ket0+\omega\ket1$. On a $\mu_8$-phased stabilizer vector $v=\rho\zeta t$ with $\bar t=\lambda Qt$, $L_nv=\rho\zeta\big(t+\omega\,i^{(n-1)/2}\bar\zeta^2\lambda\,X^{\otimes n}Qt\big)$ is a unit, since $\bar\zeta^2\in\mu_4$. So $\nu(T^{\otimes n})\le\chi_8(\mathrm{cat}_n)$ for odd $n$. This is (a) again, via Lemma P.

**Upshot.** The pair recursion ($\nu$) and the cat-gluing recursion are the same mechanism, with the same rate at matching sizes: $\log_2\nu(T^{\otimes(b+1)})/b\le\log_2c_{b+2}/b$. The two-family system $\{T,\mathrm{cat}\}$ with the edges (a), (b), gluing and $T=\mathrm{cat}+\omega D$ has Perron root $\min_m c_m^{1/(m-2)}=3^{1/4}$ on known data.

### 2026-09-19, entry 2: a complement bound for cats with no exceptions except $Z^{\otimes m}$

**2.1 Lemma K+ (Proved; strengthens route 23 Lemma K(3)).** Let $m\ge3$, and let $Q$ be a Hermitian Pauli with at least two sites of type $X$ or $Y$. Then $\chi(\Pi_{\pm Q}\mathrm{cat}_m)\ge c_{m-2}$ for both signs.
*Proof.* Pick two $X/Y$ sites $A=\{1,2\}$ and write $Q=P_A\otimes Q_R$, where $Q_R$ is an **arbitrary** Hermitian Pauli on $R$ (route 23 needed $Q_R=Z^{b_R}$). The identity
$$\Pi_{\sigma Q}=\sum_{\eta=\pm}\Pi_{\eta P_A}\otimes\Pi_{\sigma\eta Q_R}$$
holds because $\tfrac14\sum_\eta(I+\eta P_A)(I+\sigma\eta Q_R)=\tfrac12(I+\sigma P_AQ_R)$. Block splitting gives $\mathrm{cat}_m=\mathrm{cat}_A\otimes\mathrm{cat}_R-i\,\mathrm{cat}^o_A\otimes\mathrm{cat}^o_R$. Take $P_A=XX$:
- $\bra{00}$ kills $\Pi_{\eta XX}\,\mathrm{cat}^o_A$, since $\mathrm{cat}^o_A=i\Psi^+$ and $\mathrm{span}(\ket{01},\ket{10})$ is $XX$-invariant.
- $\bra{00}\Pi_{\pm XX}\mathrm{cat}_A=\tfrac{1\pm i}2$.

Hence
$$\bra{00}_A\Pi_{\sigma Q}\mathrm{cat}_m=\tfrac{1+i}2\big(\Pi_{\sigma Q_R}-i\,\Pi_{-\sigma Q_R}\big)\mathrm{cat}_R=\tfrac{1+i}2\cdot\tfrac{1-i}2\,(I+i\sigma Q_R)\,\mathrm{cat}_R ,$$
and $(I+i\sigma Q_R)/\sqrt2=e^{i\sigma\pi Q_R/4}$ is a Clifford for every Hermitian Pauli $Q_R$, including $I$. For $P_A\in\{XY,YX\}$ contract with $\bra{01}$; for $YY$ with $\bra{00}$. These are route 23's cases, where the $R$-part enters in the same way and gives a Clifford image of $\mathrm{cat}_{m-2}$ or of $\mathrm{cat}^o_{m-2}=S_1X_1\mathrm{cat}_{m-2}$. $\square$

**2.2 Corollary (every nontrivial check except $Z^{\otimes m}$ is non-cheap, Proved).** For every Hermitian Pauli $Q\notin\{I,Z^{\otimes m}\}$ and both signs, $\chi(\Pi_{\pm Q}\mathrm{cat}_m)\ge c_{m-2}$. The cases:
- $X$-part empty: route 23 K(2).
- $X$-part of weight 1: $Q$ anticommutes with $Z^{\otimes m}$, so the bound is $c_m$ (K(1)).
- $X$-part of weight $\ge2$: 2.1.

So Lemma V of route 23 is no longer needed, and Theorem L follows directly.

**2.3 Theorem (cat complement bound, Proved).** Let $\mathrm{cat}_m=A+B$.
- If $A$ is fixed by a signed Pauli $\sigma Q$ with $Q\notin\{I,Z^{\otimes m}\}$, then $\chi(B)\ge c_{m-2}$.
- If $A$ is fixed by $-Z^{\otimes m}$, then $\chi(B)\ge c_m$.
*Proof.* $\Pi_{-\sigma Q}\mathrm{cat}_m=\Pi_{-\sigma Q}B$, and 2.2 applies. $\square$

Unlike the $T$ version (README Thm 3.3), this needs only **one** check, and the only exception is $+Z^{\otimes m}$.

**2.4 Lemma (images of cats carry an extra check, Proved).** Let $F$ be a stabilizer map from $m'$ to $m=m'+d$ qubits with $d\ge0$. Then $F(\mathrm{cat}_{m'})$, if nonzero, is fixed by an isotropic group of signed Paulis of dimension $\ge d+1$.
*Proof.* Use the normal form $F(v)=C_{\rm out}((\bra{0^k}C_{\rm in}v)\otimes\ket{0^{d+k}})$. The $d+k$ ancilla checks $C_{\rm out}Z_aC_{\rm out}^\dagger$ fix the image. If $k\ge1$ we are done. If $k=0$, the image $C_{\rm out}(C_{\rm in}\mathrm{cat}_{m'}\otimes\ket{0^d})$ is also fixed by $C_{\rm out}(C_{\rm in}Z^{\otimes m'}C_{\rm in}^\dagger\otimes I)C_{\rm out}^\dagger$, which is independent of the ancilla checks. $\square$

For $T$-images the same count gives only $\ge d$, because $T^{\otimes m'}$ has no Pauli symmetry. This is exactly why the $T$-side keeps a $d=1$ exception and the cat side does not.

**2.5 Corollary (Proved).** In any identity $\mathrm{cat}_m=\sum_jF_j(\mathrm{cat}_{m_j})$ with $m_j<m$, every term is fixed by a group of dimension $\ge2$. Such a group contains some $\sigma Q$ with $Q\notin\{I,Z^{\otimes m}\}$, because at most one of its non-identity elements is $\pm Z^{\otimes m}$. Hence
$$\sum_{i\ne j}c_{m_i}\ \ge\ c_{m-2}\qquad\text{for every }j .$$
If two terms share a signed check $\sigma Q$ with $Q\ne Z^{\otimes m}$, then the sum over the **other** terms is $\ge c_{m-2}$.

### 2026-09-19, entry 3: the bond test, and every cat pattern up to $m=9$

**3.1 Bond test (Proved for a passive bond).** Let $\mathrm{cat}_m=\sum_jF_j(\mathrm{cat}_{m_j})$ be extensible, with passive bond qubit $q$. Extending with $N=-1$, i.e. contracting with $\bra0_q$ (which is gluing with $\mathrm{cat}_1=\ket0$), gives a valid identity
$$\mathrm{cat}_{m-1}=\sum_jF'_j(\mathrm{cat}_{m_j-1}),\qquad\mathrm{cat}_1=\ket0 .$$
So an extensible cat identity must pass the counting test and the complement bound (2.5) **at both $m$ and $m-1$**. By contrast, $T$-identities extend only upward.

Also, contracting the bond with $\bra0+\bar\omega\bra1$ (1.5a) turns any extensible cat identity at $m$ into a $T$-identity $T^{\otimes(m-1)}=\sum_jF'_j(T^{\otimes(m_j-1)})$ with the same savings. So cat patterns are a subclass of $T$ patterns, shifted by one.

**3.2 Why the bond is needed (Proved remark).** Without a passive, or bond-compatible, qubit, extending $\mathrm{cat}_m=\sum_jF_j(\mathrm{cat}_{m_j})$ inside $\mathrm{cat}_{m+N}=\langle\mathrm{cat}_2\rvert(\mathrm{cat}_m\otimes\mathrm{cat}_{N+2})$ only gives terms $G_j(\mathrm{cat}_{m_j}\otimes\mathrm{cat}_{N+2})$ of rank $\le c_{m_j}c_{N+2}$. That is the multiplicative gluing bound, not a linear recursion. (Sketch: a general bond-compatible map, e.g. a diagonal Clifford on $q$, still allows the $N=-1$ contraction, because $\mathrm{cat}_1=\ket0$ is a legitimate cat.)

**3.3 Table: winning extensible cat patterns (Proved, hand enumeration).** Notation: savings $d_j=m-m_j$ with $m_j\ge2$, since images of $\mathrm{cat}_2$ are the stabilizer terms. Weights $w_d=3^{-d/4}$: $0.760,0.577,0.439,0.333,0.253,0.192,0.146$ for $d=1..7$. The conditions are:
- (W) $\sum w_{d_j}<1$;
- (C0) $S=\sum c_{m_j}\ge c_m$;
- (C1) $S'=\sum c_{m_j-1}\ge c_{m-1}$ (bond test);
- (K) for every $j$, $S-c_{m_j}\ge c_{m-2}$ (2.5).

Data used: $c=1,1,2,2,3,3,6,6$ for $m=1..8$, $c_9\ge7$.

- **$m=6$.** Only $\{2,4\}$ passes (W) and (C1) ($S'=2+1$). (K) kills it: the $d=2$ term's complement is $1<c_4=2$. QPG $\{4,4,4\}$ is the tie $W=1$. **None.**
- **$m=7$.** (W) forces $S\le5<c_7=6$. **None.**
- **$m=8$.** The best $S'$ under (W) is $5<c_7=6$. The ratios $c_{m_j-1}/w$ are at most $6$, at $d=4$, and $\{4,4,4\}$ is the tie. **None.** Without the bond test, $\{3,5,6\}$ (cat_8 = image of $\mathrm{cat}_5$ + image of $\mathrm{cat}_3$ + stabilizer, $\alpha\approx0.355$) would survive (C0) and (K). The bond test kills it: $c_7=6>2+1+1$.
- **$m=9$.** $d=1,2,3$ terms all fail (K): their complement is at most $3,4,5$ where $6$ is needed. $d=4$ terms need $S\ge c_{m_j}+6=9$. Checking all multisets over $\{4,5,6,7\}$ with (W), (C0), (C1), (K) leaves exactly:

| pattern $\{d_j\}$ | inputs | $S$ | $S'$ | $W$ | $\alpha$ (approx.) |
|---|---|---|---|---|---|
| $\{5,5,6,6\}$ | $\mathrm{cat}_4^2\,\mathrm{cat}_3^2$ | 8 | 6 | 0.890 | 0.366 |
| $\{5,6,6,7,7\}$ | $\mathrm{cat}_4\,\mathrm{cat}_3^2\,\mathrm{cat}_2^2$ | 8 | 6 | 0.929 | 0.379 |
| $\{5,5,5,6\}$ | $\mathrm{cat}_4^3\,\mathrm{cat}_3$ | 8 | 7 | 0.951 | 0.382 |
| $\{6,6,7,7,7,7\}$ | $\mathrm{cat}_3^2\,\mathrm{cat}_2^4$ | 8 | 6 | 0.968 | 0.389 |
| $\{4,5,6,6\}$ | $\mathrm{cat}_5\,\mathrm{cat}_4\,\mathrm{cat}_3^2$ | 9 | 6 | 0.970 | 0.388 |
| $\{5,6,6,6,7\}$ | $\mathrm{cat}_4\,\mathrm{cat}_3^3\,\mathrm{cat}_2$ | 9 | 6 | 0.975 | 0.390 |
| $\{5,5,6,7,7\}$ | $\mathrm{cat}_4^2\,\mathrm{cat}_3\,\mathrm{cat}_2^2$ | 8 | 7 | 0.990 | 0.394 |

(The $\alpha$ values are hand estimates, $\lambda\approx3^{1/4}W^{1/\bar d}$, labelled **Heuristic**.) Everything else is killed. For example, $\{4,4,5\}$ and $\{4,5,5,7\}$ die by (K), $\{6,6,6,6,6\}$ by (C1) ($S'=5$), and $\{5,5,5\}$ by (C0) ($6<c_9$).

**3.4 What the survivors need (Proved implications).**
1. Five of the seven have $S=8$, so they need $c_9\le8$, which is open ($7\le c_9\le9$). The two with $S=9$ ($\{4,5,6,6\}$, $\{5,6,6,6,7\}$) are compatible with QPG's count. They are **9-term decompositions of $\mathrm{cat}_9$ with a passive qubit and a finer internal structure than QPG's $\{4,4,4\}$**: two of QPG's $\mathrm{cat}_5$-images are replaced by images of smaller cats.
2. Rows with $S'=6=c_8$ are **tight at $N=-1$**. Contracting the bond must give an optimal 6-term decomposition of $\mathrm{cat}_8$ whose terms group as images of $\mathrm{cat}_3,\mathrm{cat}_2,\mathrm{cat}_1$ under maps that were passive on a 9th qubit. For $\{6,6,7,7,7,7\}$ this means $\mathrm{cat}_8=\sum_{k\le6}(\text{stabilizer})$, and each term lifts to 9 qubits as an image of $\mathrm{cat}_3$ or $\mathrm{cat}_2$ through the bond. So route 23's (R8) rigidity question (are all optimal $\mathrm{cat}_8$ decompositions QPG-shaped?) decides these rows. QPG-shaped $\mathrm{cat}_8$ decompositions have $\{4,4,4\}$ structure relative to every bond I can see, and so give no win.
3. Pairwise check sharing is restricted by 2.5 at $N=0$: two terms may share a signed check $\ne Z^{\otimes9}$ only if the remaining ranks sum to $\ge6$. In $\{4,5,6,6\}$ no two terms may share, since every pair leaves at most $5$.

**3.5 Cat-side heuristic (analogue of README Cor 3.4).** At rate $\mu$, (K) demands $1-\mu^{-d}\gtrsim\mu^{-2}$ for **every** term, since cats have no $d=1$ exception. At $\mu=3^{1/4}$ that is $d\ge4$. The bond test adds $S'\ge c_{m-1}$, i.e. roughly $\sum_j\mu^{-d_j}\cdot\frac{c_{m_j-1}}{c_{m_j}}\gtrsim\frac{c_{m-1}}{c_m}$. Because of pairing ($c_{2j-1}=c_{2j}$), the ratio $c_{k-1}/c_k$ alternates between $1$ and $\approx3^{-1/2}$. So a winning pattern needs its inputs $\mathrm{cat}_{m_j}$ at sizes of **opposite parity** to $m$ (the even/odd "phase" of the pairing staircase). This is why all $m=9$ survivors live on $\mathrm{cat}_4$ and $\mathrm{cat}_2$ inputs, which sit at the top of a pairing step, plus $\mathrm{cat}_3$ fillers.

### 2026-09-19, entry 4: the $\mu_8$-closed theory. $T$-pairing and the parity bump (main new mechanism)

**4.1 Definitions.** A vector is *$\mu_8$-phased stabilizer* if it is $\rho\zeta t$ with $\rho>0$, $\zeta\in\mu_8$ and $t$ a $\mu_4$-normalised stabilizer vector (route 23). $\chi_8(\psi)$ is the least number of such vectors summing to $\psi$. A real-linear map $R$ is *$\mu_8$-closed* if it sends $\mu_8$-phased stabilizer vectors to $\mu_8$-phased stabilizer vectors or $0$. Then $\chi_8(R\psi)\le\chi_8(\psi)$.

Examples:
- Linear stabilizer maps built from Cliffords, $\mu_4$-bras, $\langle\mathrm{cat}_2\rvert$-gluing and unit maps $E(\ket0)=a$, $E(\ket1)=\mu Pa$. The image of a $\mu_4$ stabilizer vector then has entries in $\{0\}\cup\mu_4\cup(1+i)\mu_4\cup2\mu_4$, and a stabilizer vector with such entries is $\mu_8$-phased.
- The conjugation lifts of Lemma P.

We also have $\chi\le\chi_8\le2\chi$ (route 23 P1).

**4.2 Lemma ($T$-pairing in the $\mu_8$ world, Proved).** For odd $u$, $\chi_8(T^{\otimes(u+1)})=\chi_8(T^{\otimes u})$.
*Proof.*
- ($\le$) For every $n$, $T^{\otimes(n+1)}=T^{\otimes n}\ket0+\omega^{n+1}(X^{\otimes n}\overline{T^{\otimes n}})\ket1$ (route 23). Check: on $\ket{x'}\ket1$ the right side gives $\omega^{n+1}\bar\omega^{\,n-\lvert x'\rvert}=\omega^{\lvert x'\rvert+1}$. Call the right side $L_n(T^{\otimes n})$. For $v=\rho\zeta t$ with $\bar t=\pm Z^ct$ (conjugation flips the sign of $i^{\ell}$ along a linear form),
$$L_nv=\rho\zeta\big(t\ket0\pm\omega^{n+1}\bar\zeta^{2}X^{\otimes n}Z^ct\ket1\big).$$
For odd $n$, $\omega^{n+1}\bar\zeta^2\in\mu_4$, so this is a controlled-Pauli image of $t\otimes(\ket0+\kappa\ket1)$ with $\kappa\in\mu_4$, a $\mu_8$-phased stabilizer vector. Apply $L_n$ termwise.
- ($\ge$) Contract with $\bra0$.

$\square$

The data agree: $\chi_8(T^{\otimes1})=\chi_8(T^{\otimes2})=2$ (use $T^{\otimes2}=\mathrm{cat}_2+\omega D_2$), and $\chi_8(T^{\otimes3})=\chi_8(T^{\otimes4})=4$ (route 23 P'). The step $\chi_8(T^{\otimes5})=\chi_8(T^{\otimes6})$ is consistent with $\chi(T^{\otimes5})=\chi(T^{\otimes6})=6$. This lemma is the exact $T$-analogue of cat pairing $c^8_{2j-1}=c^8_{2j}$.

**4.3 Theorem (parity bump, Proved).** Suppose
$$T^{\otimes n}=\sum_jF_j\big(T^{\otimes(n-d_j)}\big)$$
with $\mu_8$-closed linear stabilizer maps $F_j$ and $\mu_8$-phased scalars absorbed into the $F_j$. Then $\chi(T^{\otimes N})=O(\lambda^N)$, where $\lambda$ solves
$$\sum_{d_j\ \mathrm{odd}}\lambda^{-(d_j+1)}+\sum_{d_j\ \mathrm{even}}\lambda^{-d_j}=1 .$$
In words, **every odd saving is rounded up to the next even number for free.**
*Proof.* Write $O_u=\chi_8(T^{\otimes u})$ for odd $u$ and $E_t=\chi_8(T^{\otimes t})$ for even $t$.
- Tensoring the identity with $T^{\otimes(u-n)}$ and applying it to $\mu_8$ decompositions gives $O_u\le\sum_j\chi_8(T^{\otimes(u-d_j)})$ for odd $u\ge n$.
- By 4.2, $E_t\le O_{t-1}$.

Put $\chi_8(T^{\otimes s})$ for odd $s$ back in terms of $E_{s+1}$ (equal by 4.2). Then for even $t$,
$$E_t\ \le\ \sum_{d_j\ \mathrm{odd}}E_{t-1-d_j}+\sum_{d_j\ \mathrm{even}}E_{t-d_j} ,$$
and all indices are even. The rest is Prop. 1.2. $\square$

Checks:
- QPG in pair form, $\nu(T^{\otimes4})=3$ with savings $3$ and $\mu_8$ coefficients, bumps to $\{4,4,4\}$: exactly $\log_23/4$. This is QPG's rate, i.e. cat pairing ($c_5=c_6$) seen on the $T$ side.
- $T^{\otimes2}=\ket0T+\omega\ket1T$ is $\{1,1\}$ and bumps to $\{2,2\}$: rate $1/2$.
- No known exact value is contradicted. The smallest consequences below are $\chi(T^{\otimes8})\le10$-type bounds, and $\chi(T^{\otimes8})$ is only known to be $\ge7$.

**4.4 Corollary (relaxed pair targets, Proved implication).** For odd $b$, a $\mu_8$-coefficient unit decomposition $T^{\otimes(b+1)}=\sum_{k\le r}\rho_k\zeta_k(a_k+\omega\mu_kP_ka_k)$ gives
$$\alpha\ \le\ \frac{\log_2r}{b+1}\qquad\text{instead of}\quad\frac{\log_2r}{b}.$$
Write $\nu_8$ for the least such $r$. The round-13 targets change as follows:

| object | old target (round 13) | **new target** | gives |
|---|---|---|---|
| $T^{\otimes6}$ ($b=5$) | $\nu\le3$ | $\nu_8(T^{\otimes6})\le5$ | $\log_25/6=0.387$ |
| $T^{\otimes8}$ ($b=7$) | $\nu\le6$ | $\nu_8(T^{\otimes8})\le8$ | $3/8=0.375$ |
| $T^{\otimes10}$ ($b=9$) | $\nu\le11$ | $\nu_8(T^{\otimes10})\le15$ | $0.391$ |

Known facts:
- $5\le\nu(T^{\otimes6})\le\nu_8(T^{\otimes6})\le6$. The upper bound comes from 1.5(a) applied to QPG's $\mu_8$-phased $\mathrm{cat}_7$ decomposition; the lower bound is round 13 (exact).
- $\nu_8(T^{\otimes8})\le c^8_9\le9$.

So **$\nu_8(T^{\otimes6})=5$ is a single finite question, one unit away from the known value, and it would beat QPG ($0.387$).** Consistency with the cat side: via 1.5(a), $\nu_8(T^{\otimes(b+1)})\le c^8_{b+2}=c^8_{b+3}$, so the bumped pair rate is never worse than cat gluing, and it is strictly better exactly when units beat cats: $\nu_8(T^{\otimes(b+1)})<c_{b+2}$. At $b=5$ that means $5<c_7=6$.

**Caveat (Proved).** $\nu_8(T^{\otimes6})=5$ implies $\chi(T^{\otimes8})\le\chi_8(T^{\otimes7})\le5\,\chi_8(T^{\otimes2})=10$. That refutes route 21's Conjecture P ($\chi(T^{\otimes n})=2c_n$ for even $n$, predicting $12$). So the two conjectures are incompatible, and the new target is "Conjecture P fails at $n=8$ in the most structured way".

**4.5 The README's $n=6$ table after the bump (Proved enumeration; the bump applies to $\mu_8$-closed identities).** Bumped weights at $3^{1/4}$ are $w'_d=0.577,0.577,0.333,0.333,0.192,0.192$ for $d=1..6$. The existence tests are those of README (counting; complement $\ge\chi(4)=4$ for $d\ge2$ terms, $\ge3$ for $d=1$ terms with a $Z^{\otimes6}$-like check, $\ge4$ otherwise). These are unchanged, because the identity itself is linear. Winning survivors:
- **all-unit patterns** $\{5^k6^{5-k}\}$, $k\ge1$, $W'=0.96$. These are exactly $\nu_8(T^{\otimes6})=5$.
- $\{3,5,5\}$ and $\{4,5,5\}$: $W'=0.717$, $\alpha\approx0.30$.
- $\{3,4,5\}$, $\{3,3,5\}$, $\{3,3,6\}$ and $\{4,4,5\}$: $W'=0.859$.
- $\{4,5,5,5\}$, $\{4,5,5,6\}$ and $\{4,5,6,6\}$: $W'\approx0.91$.
- $\{2,5,5\}$ and $\{1,5,5\}$: $0.961$.
- conditional on a $Z^{\otimes6}$-type or full-weight single-$X$ check on the $d=1$ term: $\{1,3\}$ ($0.910$, which bumps to the Fibonacci rate $0.347$) and $\{1,5,6\}$ ($0.961$).

Everything else at $n=6$ is killed or non-winning.

The earlier kills stay: the Fibonacci identity $\{2,4\}$ as a *linear* identity. The bumped $\{1,3\}$ is a different, real-linear object. The README's Cor. 3.4 does not reach it, because the bumped terms $L\circ F_j$ act on $T$-powers as $F_j\ket0+cX\bar F_jX\ket1$-type **sums of two stabilizer maps**. These need not be fixed by any Pauli, so Theorem 3.3 has no check to use.

**4.6 A partial obstruction for $\{1,3\}$ (Sketch).** The $d=1$ term must be $F(T^{\otimes5})=c\,C(T^{\otimes5}\otimes\ket0)$ with $C Z_6C^\dagger=Z^{\otimes6}$, because $k\ge1$ would give it two checks and complement $\ge4>3$. In the parity picture ($U^\dagger T^{\otimes6}=g_5\ket0+\omega h_5\ket1$, $h_5=\sum_yi^{\lfloor\lvert y\rvert/2\rfloor}\ket y$), the $\ket1$-slice forces $G(T^{\otimes3})$ to be an optimal 3-term decomposition of $h_5\cong D_6$. The $\ket0$-slice gives $cV''T^{\otimes5}=g_5-\sum_k\lambda_kP_k\beta_k$. The obvious solutions have $c=\frac{1\pm\omega}2$ (from $g_5=\frac{1+\omega}2T^{\otimes5}+\frac{1-\omega}2(ZT)^{\otimes5}$), whose argument is $\pm\pi/8$, **not** $\mu_8$. So the parity picture naturally produces exactly the phases the bump forbids. I could not close the general case by hand.

## Small computations that would settle things (not run)

1. **$\nu_8(T^{\otimes6})\le5$?** Round 13's exact $\nu$ machinery at $k=5$, restricted to $\mu_8$ coefficient phases. By 4.4 a "yes" gives $\alpha\le\log_25/6=0.387$. The known range is $5\le\nu\le\nu_8\le6$. Even the unrestricted "$\nu(T^{\otimes6})=5$?" is the natural first run: if $\nu(T^{\otimes6})=6$ the target is dead.
2. $\nu_8(T^{\otimes8})\le8$ (gives $0.375$). This is weaker than $c^8_9\le8$, so it is the easiest form of the $\mathrm{cat}_9/\mathrm{cat}_{10}$ target.
3. The $m=9$ cat survivors of 3.3, in particular $\{5,5,6,6\}$. Tightness at $N=-1$ means optimal $\mathrm{cat}_8$ decompositions with a 9th passive qubit; route 23's (R8) classification of optimal $\mathrm{cat}_8$ decompositions decides them.
4. The bumped $n=6$ patterns of 4.5 with $\mu_8$-closed maps, especially $\{4,5,5\}$ and $\{3,5,5\}$ ($\alpha\approx0.30$ if realised).

## Verdict

- **Proved (framework and caps).**
  - The system rate theorem for joint families, and the **collapse theorem**: a joint $T$/cat/projection system beats QPG iff a single-family heterogeneous identity does. Mixing families adds nothing by itself.
  - All natural families share the exponent.
  - **Bridge** $\nu(T^{\otimes n})\le c_{n+1}$, a one-line gluing with $\ket T$. It gives the $\le$ half of route 09's conjecture, and it gives $\nu(T^{\otimes7})\le6$ by hand. Also $c_{n+1}\le\nu_{\mathbb Q(i)}(T^{\otimes n})$.
  - **Lemma K+**: every Pauli check except $Z^{\otimes m}$ projects $\mathrm{cat}_m$ to rank $\ge c_{m-2}$. Hence a **one-check cat complement bound**, and images of cats carry $\ge d+1$ checks.
  - The **bond test** ($N=-1$) for extensible cat identities.
  - Complete hand table of winning extensible cat patterns: none for $m\le8$; exactly 7 survivors at $m=9$, all needing 8- or 9-term $\mathrm{cat}_9$ decompositions with a passive qubit.
- **Proved (new mechanism, the main outcome).** In the $\mu_8$-closed theory $T$-powers pair exactly: $\chi_8(T^{\otimes(2j-1)})=\chi_8(T^{\otimes2j})$. Consequently every $\mu_8$-closed heterogeneous $T$-identity has its **odd savings rounded up to even for free** (parity bump). QPG is the bump of $\nu(T^{\otimes4})=3$. The pair targets relax: **$\nu_8(T^{\otimes6})=5$ would give $\alpha\le\log_25/6\approx0.387$** (known: $5\le\nu(T^{\otimes6})\le\nu_8\le6$), and $\nu_8(T^{\otimes8})\le8$ would give $0.375$.
- **Caveat.** $\nu_8(T^{\otimes6})=5$ contradicts route 21's Conjecture P ($\chi(T^{\otimes8})=12$). It would give $\chi(T^{\otimes8})\le10$.
- **Confidence.**
  - Rate/collapse, bridge, K+, bond test: 90%.
  - $m\le9$ cat table: 80%. It is hand enumeration.
  - Parity bump (4.2–4.4): 85%. The key checks are $\omega^{n+1}\bar\zeta^2\in\mu_4$ for odd $n$, and the $\mu_8$-closedness of unit maps.
  - That $\nu_8(T^{\otimes6})=5$ actually holds: 15%.
  - That this route beats $0.3963$ at all: about 10%.
