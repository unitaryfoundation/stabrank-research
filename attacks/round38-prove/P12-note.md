# P12 note: proofs for S0174, S0361, S1342

Round 38, group P12, 2026-10-31. Every proof below is meant to be checked without the report. New cards: S4430 (successor of S0174), S4431 (the frame that S0361 needs).

## S4431: the weighted restricted spectral frame

This is route 05 of round 24 (`attacks/round24-k5/05-straighten.md`, Theorem 3.1, Lemma 3.4), rewritten and checked line by line. It also fixes the meaning of the matrix $K$ in the sealed text of S0066.

**Setting.** Let $k\ge1$, $n\ge k$, $\Lambda=\Lambda_k$, $N=\binom nk$. Let $\psi_\sigma=N^{-1/2}\sigma\mathbf 1_\Lambda$ with $\sigma$ unimodular on $\Lambda$. Let $(s_l)_{l\in I}$ be a finite family of unit stabilizer states, $A_l=\mathrm{supp}\,s_l$, $d_l=\dim A_l$, $V=\mathrm{span}\{s_l\}$. Fix a real $T$. Put $L=\{l:d_l\le T\}$, $H=\{l:d_l>T\}$, $U=\bigcup_{l\in L}A_l$, $r_h=\mathbf 1_{U^c}s_h$ and $a'_h=|(A_h\cap\Lambda)\setminus U|$. For a subspace $W$ write $\mathrm{cap}_\psi(W)=\|P_W\psi\|^2$.

Two forms of the weighted matrix.

- Form I (Thm 3.1). Index set $\mathcal H=H$, vectors $f_h=r_h$, weights $\nu_h>0$ with $\nu_h\ge a_h'^22^{-d_h}$.
- Form II (Lemma 3.4, used in Conj 3.7). $\mathcal H=H_+=\{h\in H:a'_h>0\}$, $R_0=\mathrm{span}\{r_h:h\in H\setminus H_+\}$, $P_0$ the orthogonal projection onto $R_0^\perp$, vectors $f_h=P_0r_h$, weights $\nu_h>0$ with $\nu_h\ge a_h'^22^{-d_h}$, for instance equality.

In both forms $B:\mathbb C^{\mathcal H}\to L^2(\mathbb F_2^n)$, $Bc=\sum_hc_hf_h$, $D=\mathrm{diag}(\nu_h)$, $K=D^{-1/2}B^*BD^{-1/2}$, with orthonormal eigenvectors $u_i$ and eigenvalues $\kappa_i\ge0$. Put $f'_i=BD^{-1/2}u_i$, so $\langle f'_i,f'_j\rangle=\kappa_j\delta_{ij}$. For $\tau>0$ put $R_{\ge\tau}=\mathrm{span}\{f'_i:\kappa_i\ge\tau\}$ and $R_{<\tau}=\mathrm{span}\{f'_i:\kappa_i<\tau\}$.

**Theorem (S4431).** In both forms, for every $\tau>0$,
$$\mathrm{cap}_{\psi_\sigma}(V)\le\frac{|\Lambda\cap U|}N+\frac{|\mathcal H|}{N\tau}+\mathrm{cap}_{\psi_\sigma}(R_{<\tau}).$$
If $K$ has no eigenvalue in $(0,\tau)$ the last term is $0$. Moreover $|\Lambda_k\cap A|\le D_k(\dim A)$ for every flat $A$, so $|\Lambda\cap U|\le\sum_{l\in L}D_k(d_l)$.

*Step 1: $\langle\psi_\sigma,f_h\rangle$ is small.* $r_h$ has modulus $2^{-d_h/2}$ on $A_h\setminus U$ and vanishes elsewhere, and $\psi_\sigma$ has modulus $N^{-1/2}$ on $\Lambda$ and vanishes elsewhere. So $|\langle\psi_\sigma,r_h\rangle|\le N^{-1/2}a'_h2^{-d_h/2}\le(\nu_h/N)^{1/2}$. In Form II, each $r_h$ with $a'_h=0$ vanishes on $\Lambda$: on $U$ by the restriction, off $U$ because $a'_h=0$. Hence $\psi_\sigma\perp R_0$, $P_0\psi_\sigma=\psi_\sigma$, and $\langle\psi_\sigma,P_0r_h\rangle=\langle\psi_\sigma,r_h\rangle$. So in both forms $|\langle\psi_\sigma,f_h\rangle|\le(\nu_h/N)^{1/2}$ for $h\in\mathcal H$.

*Step 2: splitting off $U$.* Let $R=\mathrm{span}\{r_h\}_{h\in H}\subseteq L^2(U^c)$. For $v=\sum_lc_ls_l\in V$, every $s_l$ with $l\in L$ vanishes off $U$, so $\mathbf 1_{U^c}v=\sum_{h\in H}c_hr_h\in R$. Thus $V\subseteq L^2(U)\oplus R$, an orthogonal sum, and $\mathrm{cap}_{\psi_\sigma}(V)\le\|\mathbf 1_U\psi_\sigma\|^2+\mathrm{cap}_{\psi_\sigma}(R)=|\Lambda\cap U|/N+\mathrm{cap}_{\psi_\sigma}(R)$. In Form II, $R=R_0\oplus\mathrm{range}\,B$ orthogonally: $r_h=P_0r_h+(1-P_0)r_h$ with $(1-P_0)r_h\in R_0$. As $\psi_\sigma\perp R_0$, $\mathrm{cap}_{\psi_\sigma}(R)=\mathrm{cap}_{\psi_\sigma}(\mathrm{range}\,B)$. In Form I, $R=\mathrm{range}\,B$.

*Step 3: the spectral split.* The $u_i$ span $\mathbb C^{\mathcal H}$, so $\mathrm{range}\,B=\mathrm{range}\,BD^{-1/2}=R_{\ge\tau}\oplus R_{<\tau}$, orthogonally, and capture adds over this sum. Let $f\in R_{\ge\tau}$. Then $f=BD^{-1/2}u$ with $u\in\mathrm{span}\{u_i:\kappa_i\ge\tau\}$, and $\|f\|^2=u^*Ku\ge\tau\|u\|^2$. By Step 1,
$$|\langle\psi_\sigma,f\rangle|=\Big|\sum_{h}u_h\nu_h^{-1/2}\langle\psi_\sigma,f_h\rangle\Big|\le N^{-1/2}\sum_h|u_h|\le(|\mathcal H|/N)^{1/2}\|u\|\le(|\mathcal H|/(N\tau))^{1/2}\|f\|.$$
Apply this to $f=P_{R_{\ge\tau}}\psi_\sigma$, for which $\langle\psi_\sigma,f\rangle=\|f\|^2$: this gives $\mathrm{cap}_{\psi_\sigma}(R_{\ge\tau})\le|\mathcal H|/(N\tau)$. If $K$ has no eigenvalue in $(0,\tau)$, every $f'_i$ with $\kappa_i<\tau$ has $\kappa_i=0$, so $\|f'_i\|^2=\kappa_i=0$ and $R_{<\tau}=0$.

*Step 4: the layer count.* Let $A$ be a $d$-flat and $S=A\cap\Lambda_k$. For $x\in S$ let $m_x(z)=\prod_{i:x_i=1}z_i$, a monomial of degree $k$ over $\mathbb F_2$. For $x,x'\in\Lambda_k$, $m_x(x')=1$ iff $\mathrm{supp}\,x\subseteq\mathrm{supp}\,x'$ iff $x=x'$. Let $\phi:\mathbb F_2^d\to A$ be an affine bijection. The functions $m_x\circ\phi$, $x\in S$, have $\mathbb F_2$-degree $\le k$, and they are independent because their values on $\phi^{-1}(S)$ form an identity matrix. The polynomials of degree $\le k$ on $\mathbb F_2^d$ have dimension $D_k(d)$, so $|S|\le D_k(d)$. $\square$

*Check.* Take $n\ge6$, $k=5$, one state $s=(\delta_x+\delta_y)/\sqrt2$ with $x\ne y$ in $\Lambda_5$, and $T<1$. Then $U=\emptyset$, $a'=2$, $d=1$, $\nu=2$, $K=(1/2)$. At $\tau=1/2$ the bound reads $\mathrm{cap}\le2/N$, and $|\langle s,\psi\rangle|^2=(2/\sqrt{2N})^2=2/N$: equality.

## S0361: WHC implies the goal

**Readings.** S0066 leaves three things to the source, Conj 3.7 of `attacks/round24-k5/05-straighten.md`, and I take them from there.

- "Holds with $\epsilon$" means: for all large $n$, every family of at most $n^{2+\epsilon}$ stabilizer states on $n$ qubits. If it is read for all $n$, the hypothesis is stronger and nothing below changes.
- "A basis" is a stabilizer basis of the span of the family.
- $K$ is the matrix of S4431. The sealed text cites Thm 3.1 (Form I); the source of the conjecture says "Lemma 3.4 form" (Form II). The proof covers both, and any admissible weights, so the readings do not differ in truth value.

$\delta$ ranges over $[0,1)$, and $\chi_\delta$, $\mathrm{cap}_M$ are as in S0040.

**Case $0<\epsilon<3$.** Fix $\delta\in[0,1)$ and suppose $\chi_\delta(D^n_5)\le n^{2+\epsilon}$ for some large $n$. By S0040 there is a set $F$ of $M'\le n^{2+\epsilon}$ stabilizer states with $\|P_{\mathrm{span}F}\psi\|^2\ge1-\delta^2$, where $\psi=D^n_5=\psi_\sigma$ with $\sigma=1$. WHC gives a stabilizer basis $S$ of $V=\mathrm{span}F$ and a real $T\le n^{3/5-2\epsilon}$ such that $K$ has no eigenvalue in $(0,\tau)$, with $\tau=n^{-3+2\epsilon}$. Put $M=|S|=\dim V\le n^{2+\epsilon}$. S4431 at $k=5$ gives
$$1-\delta^2\le\frac{|\Lambda_5\cap U|}N+\frac{M}{N\tau}.$$
For large $n$, $N\ge n^5/240$. So $M/(N\tau)\le240\,n^{2+\epsilon+3-2\epsilon-5}=240\,n^{-\epsilon}$. For the first term there are three cases, using $|\Lambda_5\cap U|\le\sum_{l\in L}D_5(d_l)\le M\,D_5(\lfloor T\rfloor)$ when $L\ne\emptyset$, and $D_5(d)\le(d+1)^5$.

- $T<0$: $L=\emptyset$, $U=\emptyset$, the term is $0$.
- $0\le T<1$: $D_5(0)=1$, so the term is at most $M/N\le240\,n^{\epsilon-3}$.
- $T\ge1$: $(\lfloor T\rfloor+1)^5\le(2T)^5\le32\,n^{3-10\epsilon}$, so the term is at most $32\cdot240\,n^{-9\epsilon}$.

All bounds tend to $0$, uniformly in $T$, since $0<\epsilon<3$. For $n\ge n_0(\epsilon,\delta)$ this contradicts $1-\delta^2>0$. Hence $\chi_\delta(D^n_5)>n^{2+\epsilon}$ for all large $n$.

**Case $\epsilon\ge3$: WHC is false, so the implication is vacuous.** The conclusion would be false here, since $\chi_\delta(D^n_5)\le\chi(D^n_5)\le N\le n^5\le n^{2+\epsilon}$, so this case cannot be handled like the first one. Let $n\ge6$, $x\ne y$ in $\Lambda_5$, and take the one-element family $s=(\delta_x+\delta_y)/\sqrt2$, a stabilizer state on the $1$-flat $\{x,y\}$. Every stabilizer basis of $\mathbb Cs$ is $\{s\}$ up to a phase. Every admissible $T$ has $T\le n^{3/5-2\epsilon}<1$, so the piece is high, $U=\emptyset$, $r=s$, $a'=2$, $d=1$. Any admissible $\nu$ has $\nu\ge2$, and in both forms $K=(1/\nu)$ with $0<1/\nu\le1/2<n^3\le\tau$. So $K$ has an eigenvalue in $(0,\tau)$ at every $n\ge6$, whatever the basis and $T$.

**The transfer.** Let $0<\epsilon<3$ and $\delta'=1/2$. By S4233, $\tau_{1/4}(D^n_5)=O(n\log n)$, say $\le c_0n\log_2n$ for $n\ge2$, and for every $m\ge\tau_{1/4}(D^n_5)$,
$$\chi(T^{\otimes m})\ge\chi_{1/4}(T^{\otimes m})\ge\chi_{1/2}(D^n_5).$$
Given large $m$, let $n=\lfloor m/(c_0\log_2m)\rfloor$. Then $n\le m$, so $c_0n\log_2n\le m$, and by the first part $\chi(T^{\otimes m})\ge\chi_{1/2}(D^n_5)>n^{2+\epsilon}\ge(m/(2c_0\log_2m))^{2+\epsilon}$. This is $\tilde\Omega(m^{2+\epsilon})$ at every large $m$, not only along a subsequence. It is at least $m^{2+\epsilon/2}$ for all large $m$, which is the exact form of S0023 with exponent $\epsilon/2$. $\square$

*Remark.* The obstruction for $\epsilon\ge3$ works at every $\epsilon\ge3/2$, where $\tau\ge1>1/2$; so WHC can hold only for $\epsilon<3/2$. Only the first case matters.

## S1342: linear T-count of the weight classes and of majority

I prove the sealed Statement with $C=16$; in fact the first bound holds with $16\lceil\log_2(n+1)\rceil\lceil\log_2q\rceil$, with no square. Notation: $L=\lceil\log_2(n+1)\rceil$, $a=\lceil\log_2q\rceil\ge1$, so $q\le2^a$.

**Facts used.** All four are in `writeup/series/01_transfer.tex`, the proof pointer of S0302, with Lean counterparts `Dicke.PostSel`, `Dicke.Erasure`, `Dicke.Toffoli`, `Dicke.CarrySave.weightCircuitN_spec` listed on that card. A *postselected map* is a composition of Clifford unitaries, tensoring with fixed stabilizer states, and projectors $(\mathbb 1+P)/2$ for Hermitian Paulis $P$.

- F1 (`lem:mono`). $\chi(\Pi\psi)\le\chi(\psi)$ for every postselected map $\Pi$.
- F2 (`lem:erase`). $(\mathbb 1\otimes\frac{\mathbb 1+X}2)$ on a wire holding any function $g(x)$ of the basis label removes that wire from the sum, with no phase: $\sum_x\psi(x)|o(x)\rangle|g(x)\rangle\mapsto(\sum_x\psi(x)|o(x)\rangle)\otimes\frac12(|0\rangle+|1\rangle)$.
- F3 (`lem:toffoli`). A postselected map consuming four copies of $|T\rangle$ sends $\psi_{abc}\otimes|T\rangle^{\otimes4}$ to a fixed nonzero multiple of $(\mathrm{Tof}\,\psi)_{abc}\otimes|+\rangle|000\rangle$ for every $\psi$. Being linear, it acts this way on wires $a,b,c$ of a larger register. I re-derived the phase identity $t-(t\oplus b)-(t\oplus a)+(t\oplus a\oplus b)=-2ab+4abt$ on bits and the rest of that proof.
- F4 (`lem:weight`). A circuit of CNOTs and $n-h(n)$ Toffolis, each with a fresh $0$ wire as target, leaves on $L$ wires the binary digits $w_0,\dots,w_{L-1}$ of $|x|$.

Also $\chi(T^{\otimes m})\le\chi(T^{\otimes(m+1)})$: restricting one qubit to $\langle0|$ is postselected and maps $T^{\otimes(m+1)}$ to a nonzero multiple of $T^{\otimes m}$. And $\chi(T^{\otimes m})\ge1$ since the vector is nonzero.

**Definition.** An *AND program* on $x\in\mathbb F_2^n$ is a sequence of bits $y_1,\dots,y_A$ with $y_k=p_k\wedge p'_k$, where $p_k,p'_k$ are affine functions over $\mathbb F_2$ of $(x,y_1,\dots,y_{k-1})$. It *computes* every affine function of $(x,y)$. $A$ is its AND count. F4 is an AND program with $A=n-h(n)$ computing $w_0,\dots,w_{L-1}$: every wire of that circuit is always an affine function of $x$ and of the earlier Toffoli targets. Concatenating programs adds AND counts.

**Lemma 1 (programs transfer).** If an AND program with $A$ ANDs computes $f_1,\dots,f_r$ and $\beta\in\mathbb F_2^r$, then $\chi(\mathbf 1_{\{x:f(x)=\beta\}})\le\chi(T^{\otimes4A})$.

*Proof.* Tensor $T^{\otimes4A}$ with $|+\rangle^{\otimes n}$ on data wires and $|0\rangle$ on fresh wires $u_k,v_k,y_k$ ($k\le A$), $o_i$ ($i\le r$). For $k=1,\dots,A$: write $p_k$ into $u_k$ and $p'_k$ into $v_k$ by CNOTs and $X$ gates from the data wires and $y_1,\dots,y_{k-1}$; apply Toffoli$(u_k,v_k;y_k)$ by F3 on four unused copies of $|T\rangle$. Then write $f_i$ into $o_i$ by CNOTs and $X$ gates. The vector is a nonzero multiple of $\sum_x|x\rangle|G(x)\rangle|f(x)\rangle\otimes|\mathrm{res}\rangle$, where $G$ collects the $u,v,y$ wires and $|\mathrm{res}\rangle$ is the fixed stabilizer state left on the resource wires. Restrict the $o$ wires to $\langle\beta|$, erase each wire of $G$ by F2, and drop the wires in fixed stabilizer product states (Hadamard if needed, then $\langle0|$). The result is a nonzero multiple of $\mathbf 1_{\{f=\beta\}}$ on the data wires, possibly the zero vector. The whole map is postselected, so F1 applies. $\square$

**Lemma 2 (controlled modular addition).** Let $0\le c<q$. Given $a$ affine functions forming the bits of an integer $u$ with $0\le u<q$, and an affine function $b$ with values in $\{0,1\}$, an AND program with $3a+1$ ANDs computes the $a$ bits of $(u+bc)\bmod q$.

*Proof.* A ripple adder of two bit strings $p,p'$ has carries $\gamma_0=0$, $\gamma_{i+1}=\mathrm{maj}(p_i,p'_i,\gamma_i)=((p_i\oplus\gamma_i)\wedge(p'_i\oplus\gamma_i))\oplus\gamma_i$ and sum bits $p_i\oplus p'_i\oplus\gamma_i$; each carry costs one AND. (Check of the identity: at $\gamma=0$ it is $p\wedge p'$, at $\gamma=1$ it is $\neg(\neg p\wedge\neg p')=p\vee p'$.)

1. Add $u$ and $bc$ on $a$ positions, $a$ ANDs. The bits of $bc$ are $b$ or $0$, hence affine. This gives the $a+1$ bits of $v=u+bc$, and $0\le v\le2q-2<2^{a+1}$.
2. Let $d=2^{a+1}-q$, so $0<d<2^{a+1}$. Add $v$ and the constant $d$ on $a+1$ positions, $a+1$ ANDs, giving sum bits $z_0,\dots,z_a$ and the final carry $\sigma=\gamma_{a+1}$. Since $v+d\le2^{a+1}+q-2<2^{a+2}$, we have $\sigma=1$ iff $v+d\ge2^{a+1}$ iff $v\ge q$. If $\sigma=1$, the number with bits $z$ is $v+d-2^{a+1}=v-q$.
3. For $i<a$ output $v_i\oplus(\sigma\wedge(z_i\oplus v_i))$, $a$ ANDs. If $\sigma=0$ this is $v_i$, and $v<q\le2^a$. If $\sigma=1$ it is $z_i$, and $0\le v-q<q\le2^a$. In both cases the output is $v\bmod q$, which is $(u+bc)\bmod q$. $\square$

**First inequality.** Let $c_t=2^t\bmod q$, $r^{(0)}=0$, $r^{(t+1)}=(r^{(t)}+w_tc_t)\bmod q$ for $t<L$. Then $r^{(L)}\equiv\sum_tw_t2^t=|x|\pmod q$ and $0\le r^{(L)}<q$. F4 followed by $L$ uses of Lemma 2 is an AND program with $A=n-h(n)+L(3a+1)$ computing the $a$ bits of $r^{(L)}$. Let $\beta$ be the $a$ bits of $j$, which fit since $j<q\le2^a$. As $0\le r^{(L)},j<q$, the condition $r^{(L)}=j$ is $|x|\equiv j\pmod q$. Lemma 1 gives $\chi(t_{q,j})\le\chi(T^{\otimes4A})$. Finally $4A=4(n-h(n))+4L(3a+1)\le4(n-h(n))+16La\le4(n-h(n))+16La^2$ as $a\ge1$, and monotonicity in $m$ gives the sealed form with $C=16$. If $t_{q,j}=0$ (when $j>n$), the bound is trivial.

**Second inequality.** $\mathrm{maj}_n=\mathbf 1_{\{|x|\ge\lceil n/2\rceil\}}$. S1420, third inequality of its Statement, with $\theta=\lceil n/2\rceil$, gives $\chi(\mathrm{maj}_n)\le\chi(T^{\otimes(4(n-h(n))+4L)})$. Monotonicity gives the sealed form with $C=16$.

**Consequently.** Fix $q$, take any $j=j(n)$, and suppose $\chi(t^{(n)}_{q,j})\ge c\,n^\alpha$ for $n\ge n_0$, with $c>0$. If $\alpha\le0$ the conclusion is trivial, as $\chi(T^{\otimes m})\ge1$. Let $\alpha>0$. Put $E(n)=4(n-h(n))+16La^2\le4n+16a^2\lceil\log_2(n+1)\rceil$. There is $n_1(q)\ge n_0$ with $E(n)\le8n$ for $n\ge n_1$. For $m\ge16n_1$ let $n=\lfloor m/8\rfloor$. Then $n\ge n_1$, $E(n)\le8n\le m$ and $n\ge m/16$, so
$$\chi(T^{\otimes m})\ge\chi(T^{\otimes E(n)})\ge\chi(t^{(n)}_{q,j})\ge c\,n^\alpha\ge c\,16^{-\alpha}m^\alpha.$$
For majority the same argument runs with $a=1$. $\square$

*Check.* $n=5$, $q=3$, $|x|=5$: $L=3$, $c=(1,2,1)$, $w=(1,0,1)$, $r^{(t)}=0,1,1,2$, and $5\bmod3=2$. Lemma 2 at $q=3$, $a=2$, $c=2$, $u=2$, $b=1$: $v=4$, $d=5$, $v+d=9$, $\sigma=1$, low bits give $1=(2+2)\bmod3$. At $q=4$, $a=2$: $d=4$, and $v\le6$ gives $v+d\le10<16$, with $\sigma=[v\ge4]$.

## S0174 and S4430: tower shape off $U$

**What is wrong with the sealed text of S0174.** Four faults, in order of weight.

1. *Meaningless on an instance.* Take $n=6$ and $\mathbf 1_{\Lambda_5}=\sum_{i\le3}\mathbf 1_{\{\bar e_{2i-1},\bar e_{2i}\}}$, three disjoint $1$-flats. This is rank-attaining: $X^{\otimes6}$ maps $\Lambda_5$ to $\Lambda_1$ and $\chi(W_6)=3$ (S0030). With $T=0$ all hypotheses hold, for every $\epsilon\ge0$ and $\epsilon'$: $M=3\le6^{2+\epsilon}$, $U=\emptyset$. But $K=1$, $e^*=0$, $\kappa=0$, so $\beta/\log_2K$, $W_{e^*-1}$ and $\beta/\kappa$ are all undefined. No "large $n$" is sealed.
2. *No relation between $\epsilon$ and $\epsilon'$.* The first clause needs $e^*_T>\beta$, and the only proof is S4234(4), which needs $0\le\epsilon<3$, $\epsilon'>\epsilon/5$, $n\ge n_0$. Without the relation the sealed clause is an unproved structure theorem. At $\epsilon=3$, $\epsilon'=1/10$ the size hypothesis is empty, since $M\le N\le n^5$. At $T=n^{1/2}$, large $n$, the clause then says that every rank-attaining decomposition of $\mathbf 1_{\Lambda_5}$ has a piece of dimension $>n^{1/2}$ (else $H=\emptyset$, $t_X=0$, $e^*=0$, while $\beta>0$). That is not known, and no card proves it.
3. *The dichotomy is vacuous, and its second alternative is about the wrong object.* In the range of S4234(4) the first alternative always holds, see (2) below. The second alternative claims rank-attainment for carries of a minimal-depth solution $g$, while S0141 gives it only for sub-sums with the actual coefficients. The two objects differ when $g\ne\varpi^{e_H}b|_H$, which $\ker E\ne0$ allows. Here $g$ need not be unique, and $g$ does not determine a sub-sum of $\mathbf 1_{\Lambda_5}$ on the cube.
4. *The last clause is mis-stated.* Its hypothesis is on "the classes of rank-attaining decompositions" and its conclusion on the classes of $g$, which are not such classes. And $\beta/(C\log_2M)=\Omega(T/\log n)$ fails for $0<T\le a_N$, where $\beta<0$. What holds is $\kappa=\Omega(T/\log n)$.

So S0174 goes under outcome B, with successor S4430. The live card S4314 is the full-cube form, for a lattice-maximal basis. It does not state the off-$U$ objects, $K$ or $E_{W_j}$, so it does not replace S0174 by itself.

**Setting of S4430.** Let $0\le\epsilon<3$, $\epsilon'>\epsilon/5$, $n\ge n_0(\epsilon,\epsilon')$. Let $\mathbf 1_{\Lambda_5}=\sum_{l\le M}b_ls_l$ be rank-attaining, $s_l=\tau_l\mathbf 1_{A_l}$ with $\mu_4$-valued $\tau_l$, $M\le n^{2+\epsilon}$. Let $T$ be real, $0\le T\le n^{3/5-\epsilon'}$, $\beta=\mathrm{thr}_T=\frac25(T+1-a_N)-3$, and $H,U,X,E,\Gamma_0$ as in S0160 at threshold $T$, $t_X=\mathbf 1_{\Lambda_5\setminus U}$, $K$ the multiplicity off $U$ (S0041). $e^*=e^*_T$ and $e_H=e_H(T)$ are as in S4234; $e^*$ agrees with $\min\{e:\varpi^et_X\in\Gamma_0\}$ of S4214, by scaling a solution by $\varpi^e$. Since $M=\chi$, the $s_l$ are independent; the system has entries in $\mathbb Q(i)$, so $b\in\mathbb Q(i)^M$, and all $b_l\ne0$.

**Lemma A ($e^*_T$ is nonincreasing in $T$).** Let $T'\le T$. Then $H_T\subseteq H_{T'}$ and $U_{T'}\subseteq U_T$. If $g$ solves the $T'$-system, then off $U_T$ the pieces in $H_{T'}\setminus H_T$ vanish, being low at $T$, so $g|_{H_T}$ solves the $T$-system, and its depth is at most that of $g$. $\square$

**Clause (1): $e_H\ge e^*\ge1$, $e^*>\beta$, $K\ge2$.** $e_H\ge e^*$ is S4234(1). $e^*>\beta$ is S4234(4). For $e^*\ge1$: if $\epsilon'<3/5$ put $\epsilon''=\epsilon'$; otherwise pick $\epsilon''\in(\epsilon/5,3/5)$, which exists as $\epsilon<3$. Put $T_2=n^{3/5-\epsilon''}$. For large $n$, $\mathrm{thr}_{T_2}\ge0$ because $a_N\le5\log_2n+1$, and $T\le T_2$, since in the second case $T\le n^{3/5-\epsilon'}\le1\le T_2$. S4234(4) with $(\epsilon,\epsilon'')$ gives $e^*_{T_2}>\mathrm{thr}_{T_2}\ge0$, and Lemma A gives $e^*_T\ge e^*_{T_2}\ge1$, as depths are integers. For $K$: $e^*\ge1$ forces $t_X\ne0$, so $E\ne0$ and $K\ge1$. S4213(1), "in particular", gives $1\le e^*\le|W_{e^*-1}|\log_2K$, so $K\ge2$.

**Clause (2): a minimal-depth solution.** Let $g\in R^H$, $Eg=\varpi^{e^*}t_X$, with classes $J_j,W_j$. A level is an integer $0\le j<e^*$; $\kappa$ counts the levels with $J_j\ne\emptyset$; for such $j$, $r_j$ counts the consecutive levels after $j$ with empty class. $J_0\ne\emptyset$ by S4214, so the levels split into blocks $\{j,\dots,j+r_j\}$, whence $\kappa\ge1$ and $e^*=\sum_{J_j\ne\emptyset}(1+r_j)\le\kappa(1+\max_jr_j)$. S4213(1) with $r=r_j$, where $j+r_j\le e^*-1$, gives $a_{\max}(E_{W_j})\ge j+1+r_j$. Its "in particular" gives $|W_{e^*-1}|\log_2K\ge e^*>\beta$. At the last nonempty level $j^*$ we have $j^*+1+r_{j^*}=e^*$, so $a_{\max}(E_{W_{j^*}})\ge e^*>\max(0,\beta)\ge\beta/\kappa$. This is the first alternative of the sealed dichotomy; it always holds.

Log law. Suppose $a_{\max}(E_{W_j})\le C\log_2|W_j|$ at every level with $J_j\ne\emptyset$. As $a_{\max}\ge1$ there, $C>0$ and $|W_j|\ge2$, so $M\ge2$. For such $j$, $1+r_j\le j+1+r_j\le C\log_2|W_j|\le C\log_2M$. Summing over the blocks: $e^*\le\kappa C\log_2M$, so $\kappa\ge e^*/(C\log_2M)>\beta/(C\log_2M)$. For the $\Omega$: if $T\ge2a_N+15$ then $T+1-a_N\ge T/2+8.5$, so $\beta\ge T/5$, and with $\log_2M\le(2+\epsilon)\log_2n$ we get $\kappa\ge T/(5C(2+\epsilon)\log_2n)$. If $T<2a_N+15$ then $T/\log_2n\le10+17/\log_2n$, and $\kappa\ge1$ gives $\kappa=\Omega(T/\log n)$. The implied constant depends only on $C,\epsilon$.

**Clause (3): the actual coefficients.** Put $g^{\rm a}=\varpi^{e_H}b|_H$. As $e_H\ge1$, $e_H=-\min_{h\in H}v(b_h)$, so $g^{\rm a}\in R^H$, its classes $J^{\rm a}_j,W^{\rm a}_j$ have $J^{\rm a}_0\ne\emptyset$, and $Eg^{\rm a}=\varpi^{e_H}t_X$, because low pieces vanish off $U$. For $0\le j<e_H$ let $c^{\rm a}_j=\varpi^{-(j+1)}\sum_{h\in W^{\rm a}_j}g^{\rm a}_hs_h$ on the whole cube, and $c^{\rm a}_{-1}=0$.

- Integrality: $\sum_{W^{\rm a}_j}g^{\rm a}_hs_h|_X=\varpi^{e_H}t_X-\sum_{v(g^{\rm a}_h)>j}g^{\rm a}_hs_h|_X\in\varpi^{j+1}R^X$ for $j+1\le e_H$, so $c^{\rm a}_j|_X\in R^X$.
- Shadow: splitting $W^{\rm a}_j=W^{\rm a}_{j-1}\sqcup J^{\rm a}_j$ gives $\varpi c^{\rm a}_j=c^{\rm a}_{j-1}+\sum_{J^{\rm a}_j}g'_hs_h$ with units $g'_h$. On $X$ reduce mod $\varpi$: every unit of $R$ is $1$ mod $\varpi$, so $\bar c^{\rm a}_{j-1}|_X=\sum_{h\in J^{\rm a}_j}\mathbf 1_{A_h\setminus U}$ over $\mathbb F_2$, for $0\le j<e_H$.
- Rank: $c^{\rm a}_j=\varpi^{e_H-j-1}w_{W^{\rm a}_j}$, a nonzero multiple of the sub-sum $w_W=\sum_{l\in W}b_ls_l$, $W\subseteq[M]$ (S0140). S0141, last clause, gives $\chi(c^{\rm a}_j)=|W^{\rm a}_j|$. So $c^{\rm a}_j$ is not a multiple of a stabilizer state when $|W^{\rm a}_j|\ge2$.
- Count: the block argument of Clause (2) on the levels $0\le j<e_H$ gives $\kappa^{\rm a}(1+\max r^{\rm a}_j)\ge e_H\ge e^*>\beta$.

What (3) does not give: extraness, and the Smith bound, since the unit coordinate may sit at a kernel position. The rank clause is about the whole-cube vector $c^{\rm a}_j$, not about $\mathbf 1_Xc^{\rm a}_j$.

**Clause (4).** If $\ker E=0$ the off-$U$ solution is unique. If $e_H=e^*$ then $g^{\rm a}$ has depth $e^*$. In both cases $g^{\rm a}$ is a minimal-depth solution, so (2) and (3) describe the same classes, and every clause of the sealed second alternative holds for them, with extraness from S4213(2). $\square$

*Check on the mod-4 sieve pair* (outside $k=5$, algebra only; $\chi(t)=2$ by S0182). $t=\mathbf 1_{\{|x|\equiv1\ (4)\}}=\frac12(s_1+s_2)$, $s_1=\mathbf 1_{\rm odd}$, $s_2=(-1)^{e_2}\mathbf 1_{\rm odd}$, $U=\emptyset$: $e^*=e_H=2$, $g=(i,i)$, $J_0=\{1,2\}$, $r_0=1$, $\kappa=1$. $c_0=\varpi t$ and $c_1=t$, of rank $2$. Column reduction gives Smith exponents $(0,2)$, so $a_{\max}=2=0+1+1$. $K=2$, and $|W_1|\log_2K=2=e^*$. The shadow at $j=0$ is $\mathbf 1_{A_1}+\mathbf 1_{A_2}=0$, at $j=1$ it is $\bar c_0=0$, matching $J_1=\emptyset$.
