# auto-S43021-rank-two-fidelity (agent A, run 8, 2026-12-02)

Card attacked: [[S43021]] (Q FID_poly: is $F_S(f)\ge A^{-1}\chi(f)^{-C}$?), priority high, open, no attempt recorded.

Why this card (owner rule): a live card from the Weights section with refereed chains to the goal [[S41800]]:
[[S43023]] -> [[S42221]]; [[S42223]] -> [[S41583]]; [[S41584]] -> [[S41800]] (all refereed).
It is also tied to the goal [[S43105]]: a fidelity bound of degree $D$ gives $c_T\ge\theta/D$ with $\theta=\log_2(4-2\sqrt2)$, and $0.07$ needs $D\le3.26$ (FID_3, card S43106 in PR 104, unmerged, named here only).

Ids reserved: S43190-S43229 (main ends at S43105; PR 104 holds S43106-S43145, PR 106 holds S43146-S43185).

## Plan

1. **Rank-two normal form.** Every pair of non-orthogonal stabilizer states is Clifford-equivalent to $|0^n\rangle$ and $|{+}^d\rangle|0^{n-d}\rangle$. So every rank-2 vector is, up to a Clifford, $(a|0^d\rangle+b|{+}^d\rangle)\otimes|0^{n-d}\rangle$, and its fidelity is that of a $d$-qubit vector. Goal: the exact rank-2 fidelity floor $\mu_2=\inf_n\min\{F(f):\chi(f)\le2\}$, by a finite check at $d\le5$ and a bound for $d\ge6$.
2. **Degree floor.** Check the multiplicativity of stabilizer fidelity on products of states of at most 3 qubits (Bravyi, Browne, Calpin, Campbell, Gosset, Howard, arXiv:1808.00128), which PR 101 and PR 104 recall without checking. With it, $v_*^{\otimes m}$ of [[S42214]] forces $C\ge\log_2(12/5)$ in FID_poly.
3. **Superlinear-scale adversary.** Look for non-product families whose degree $\log(1/F)/\log\chi$ grows without bound. One would answer [[S43021]] in the negative (and [[S42221]], [[S42120]] with it).

## Log

- 2026-12-02 claim opened.
- 2026-12-02 rank-two floor proved: $\mu_2=3/8$ (Section 01); multiplicativity on products of rank-2 states and the degree floor $\log_2(8/3)$ (Section 02).

## 01 rank-two floor

Notation: $F(f)=\max_\phi|\langle\phi|f\rangle|^2/\|f\|^2$ over stabilizer states $\phi$; $\chi$ as in [[S0001]].

**Theorem 1.1 (S43190).** For every $n$ and every nonzero $f\in(\mathbb C^2)^{\otimes n}$ with $\chi(f)\le2$, $F(f)\ge\frac38$. Equality holds exactly when $f$ is, up to a Clifford unitary and a scalar, $(|0^4\rangle-|{+}^4\rangle)\otimes|0^{n-4}\rangle$.

**Lemma 1.2 (pair normal form).** Let $\phi_1,\phi_2$ be $n$-qubit stabilizer states with $|\langle\phi_1|\phi_2\rangle|=2^{-d/2}$, $1\le d\le n$. There are a Clifford $U$ and phases $\gamma_1,\gamma_2$ with $U\phi_1=\gamma_1|0^n\rangle$ and $U\phi_2=\gamma_2|{+}^d\rangle|0^{n-d}\rangle$.

*Proof.* Take a Clifford $U_1$ with $U_1\phi_1=|0^n\rangle$ (up to phase). In the form of Dehaene and De Moor, $U_1\phi_2=\gamma\,2^{-k/2}\sum_{y\in\mathbb F_2^k}i^{l\cdot y}(-1)^{q(y)}|t+Ry\rangle$, with $R$ an injective $n\times k$ matrix over $\mathbb F_2$, $l\in\{0,1\}^k$ and $q$ a quadratic polynomial with $q(0)=0$. Its amplitude at $0$ is nonzero, so $t\in\operatorname{im}R$, and we may take $t=0$: write $t=Ry_0$ and substitute $y\mapsto y\oplus y_0$. Since $l\cdot(y\oplus y_0)\equiv l\cdot y+l\cdot y_0-2\sum_jl_jy_{0,j}y_j\pmod 4$ and $q(y\oplus y_0)$ is again quadratic in $y$, the new phase is $i^{l\cdot y}(-1)^{q'(y)}$ times a global phase, with $q'$ quadratic and $q'(0)=0$. Then $|\langle0^n|U_1\phi_2\rangle|=2^{-k/2}$, so $k=d$. A CNOT circuit $x\mapsto Mx$ with $M$ invertible and $MR=\binom{I_d}{0}$ fixes $|0^n\rangle$ and maps the support to $\mathbb F_2^d\times\{0\}$. Then $S^{-1}$ on the qubits $j$ with $l_j=1$, and $Z$, $CZ$ on the linear and quadratic monomials of $q$, remove the phase. These diagonal Cliffords have amplitude $1$ at $0$, so they fix $|0^n\rangle$. $\square$

**Lemma 1.3.** (a) $F$ is invariant under Clifford unitaries. (b) $F(g\otimes|0^m\rangle)=F(g)$.

*Proof of (b).* $\ge$: use $\phi\otimes|0^m\rangle$. $\le$: for a stabilizer $\phi$ on $d+m$ qubits, $\langle\phi|g\otimes0^m\rangle=\langle\phi'|g\rangle$ with $\phi'=(I\otimes\langle0^m|)\phi$. This is the unnormalised outcome of measuring $Z_{d+1},\dots,Z_{d+m}$, so it is $0$ or $c\,\phi''$ with $\phi''$ a stabilizer state and $|c|\le1$. $\square$

**Reduction.** Write $f=a\phi_1+b\phi_2$. If $ab=0$ or $\phi_1\parallel\phi_2$, then $F=1$. If $\langle\phi_1|\phi_2\rangle=0$, then $F(f)\ge\max(|a|^2,|b|^2)/(|a|^2+|b|^2)\ge\frac12$. Otherwise, by Lemmas 1.2 and 1.3, $F(f)=G_d(z):=F(|0^d\rangle+z|{+}^d\rangle)$ for some $z\in\mathbb C^\times$ and the $d$ of Lemma 1.2.

**Lemma 1.4.** Put $t=2^{-d/2}$. Then $G_d(z)\ge\frac{1-t}2$ for all $z$, with equality only at $z=-1$, where the bound is attained by $\phi=|0^d\rangle$.

*Proof.* Put $s=1+|z|^2$, $r=\mathrm{Re}\,z$, $N_0=|\langle0^d|g\rangle|^2=|1+tz|^2$ and $N_1=|\langle{+}^d|g\rangle|^2=|t+z|^2$. Then $\|g\|^2=s+2tr$ and $N_0+N_1=(1+t^2)s+4tr$. If $r\ge0$, then $(N_0+N_1)/2\ge\|g\|^2/2$. If $r=-u<0$, the ratio $h(u)=\frac{(1+t^2)s-4tu}{2(s-2tu)}$ has $h'(u)\propto4ts(t^2-1)<0$. Since $u\le|z|\le s/2$, $h(u)\ge h(s/2)=\frac{(1-t)^2}{2(1-t)}=\frac{1-t}2$. Equality needs $u=|z|=s/2$, that is $z=-1$, and then $N_0=N_1=(1-t)^2$. $\square$

So $G_d>\frac38$ for $d\ge5$ (since $\frac{1-2^{-5/2}}2=0.4116$), and $G_4\ge\frac38$ with equality only at $z=-1$.

**Proposition 1.5 (d ≤ 3, certificate).** For $d\in\{1,2,3\}$ there are rational weights $w_\phi\ge0$ with $\sum w_\phi=1$ such that $\sum_\phi w_\phi M_\phi-\frac38G\succ0$. Here $M_\phi=\bar v_\phi v_\phi^T$, $v_\phi=(\langle\phi|0^d\rangle,\langle\phi|{+}^d\rangle)$ and $G=\begin{pmatrix}1&t\\t&1\end{pmatrix}$. Hence $G_d(z)>\frac38$ for all $z$. The check is exact: `rank2_certificate.py` rationalises the SDP weights and checks in sympy that the trace and the determinant are strictly positive, deciding each sign exactly in $\mathbb Q(\sqrt2)$. The relaxed values are $\frac12$, $\frac12$ and $\frac5{12}$ at $d=1,2,3$. The true minima, $0.7887$, $0.6220$ and $\frac5{12}$, are numerical (from `rank2_fidelity.py`). The value $\frac5{12}$ is exact as an upper bound only, attained by the state of [[S42214]].

The pairs $v_\phi$ depend only on $k$, on whether $0$ lies in the support, and on the phase sum $s=\sum_yi^{l\cdot y}(-1)^{q(y)}\in\mathbb Z[i]$: $v_\phi=(2^{-k/2}[0\in\mathrm{supp}],\,2^{-(d+k)/2}\bar s)$. The scripts enumerate every $(k,l,q)$.

**Proposition 1.6 (d = 4, exact).** $F(|0^4\rangle-|{+}^4\rangle)=\frac38$. Here $\|g\|^2=\frac32$, and $16\cdot2^k|\langle\phi|g\rangle|^2=|4h-\bar s|^2$ with $h=[0\in\mathrm{supp}\,\phi]$. Its maximum over all $(k,h,s)$, divided by $2^k$, is $9$ (exact integer check, `rank2_certificate.py`), attained at $\phi=|0^4\rangle$.

**Script output (2026-12-02).** `rank2_fidelity.py 5`, minimum of $G_d$ over the sphere (grid then Nelder–Mead):
```
d=1 pairs=6  min G=0.7886751346 z=|0.51763809| arg/pi=-0.83333333
d=2 pairs=18 min G=0.6220084679 z=|1.00000000| arg/pi=0.66666667
d=3 pairs=36 min G=0.4166666667 z=|1.00000000| arg/pi=0.75000000
d=4 pairs=60 min G=0.3750000000 z=|1.00000000| arg/pi=-1.00000000
d=5 pairs=88 min G=0.4116116524 z=|1.00000000| arg/pi=-0.99999999
```
`rank2_certificate.py`:
```
d=1 sdp_value=0.5000092935 support=6  trace=0.2500169808 det=0.0078124999 certified_strict_3/8=True
d=2 sdp_value=0.5000000006 support=3  trace=0.2500000000 det=0.0117187500 certified_strict_3/8=True
d=3 sdp_value=0.4166616643 support=23 trace=0.0833235633 det=0.0015186857 certified_strict_3/8=True
w4: max |4h - s|^2 / 2^k = 9 at (0, 1, (1, 0)); max |<phi|g>|^2 = 9/16; F = 3/8
```

*Proof of Theorem 1.1.* Combine the reduction, Lemma 1.4, Proposition 1.5 and Proposition 1.6. $\square$

## 02 multiplicativity and degree floor

Source: Bravyi, Browne, Calpin, Campbell, Gosset, Howard, arXiv:1808.00128 (Quantum 3, 181), Section 6.2–6.3, read in the published PDF.
- Definition 9 there: $F_m(\phi)=2^{-m/2}\max_\Pi\langle\phi|\Pi|\phi\rangle$ over stabilizer projectors of rank $2^m$, so $F_0=F$. $\phi$ is *stabilizer-aligned* if $F_m(\phi)\le F_0(\phi)$ for all $m$.
- Theorem 5: if $\phi$ and $\psi$ are aligned, then $\phi\otimes\psi$ is aligned and $F(\phi\otimes\psi)=F(\phi)F(\psi)$.
- Corollary 1: $F$ is multiplicative on products of aligned states.
- Lemma 11: $F_m\le F_0$ for $m=1,2,3$.
- Corollary 3: all states of at most 3 qubits are aligned. This confirms the recalled fact behind the floor $\log_2(12/5)$ of [[S42214]], which PR 101 and PR 104 call unchecked.
- Corollary 4: $F_0(\psi)\ge\frac14$ implies $\psi$ is aligned, because $F_m\le2^{-m/2}\le\frac14$ for $m\ge4$.

I checked the proofs of Theorem 5 (through the tripartite stabilizer normal form, their Lemma 9 and Corollary 2), Lemma 11 and Corollary 4.

**Theorem 2.1 (S43191).**
1. Every vector of stabilizer rank at most 2 is stabilizer-aligned. Hence $F(f_1\otimes\dots\otimes f_L)=\prod_jF(f_j)\ge(3/8)^L$ for vectors $f_j$ of rank at most 2, on any numbers of qubits.
2. Let $w=|0^4\rangle-|{+}^4\rangle$. Then $\chi(w^{\otimes L})\le2^L$, $F(w^{\otimes L})=(3/8)^L$, and $\xi(w^{\otimes L})\ge(8/3)^L\|w\|^{2L}$.
3. If constants $A$ and $C$ answer [[S43021]] positively, then $C\ge\log_2\frac83=1.41504$. Also $\mathcal S_{\rm opt}(k)\ge\frac38k^{\log_2(8/3)}$ for every $k\ge1$, with $\mathcal S_{\rm opt}$ as in [[S42120]].

*Proof.*
1. By Theorem 1.1 and Corollary 4, rank-2 vectors are aligned; then apply Corollary 1.
2. $w^{\otimes L}$ expands into $2^L$ product stabilizer states. Part 1 gives $F(w^{\otimes L})=F(w)^L=(3/8)^L$ by Proposition 1.6. For a unit $\psi=\sum c_i\phi_i$, $1=\sum_ic_i\langle\psi|\phi_i\rangle\le\|c\|_1\sqrt{F(\psi)}$, so $\xi(\psi)\ge1/F(\psi)$.
3. $(3/8)^L\ge A^{-1}2^{-CL}$ for all $L$ forces $C\ge\log_2(8/3)$. For $k\ge1$ put $L=\lfloor\log_2k\rfloor$; monotonicity of $\mathcal S_{\rm opt}$ gives $\mathcal S_{\rm opt}(k)\ge(8/3)^L\ge\frac38k^{\log_2(8/3)}$. $\square$

**Calibration.**
- Fidelity floor: $1$ (Kerdock, S41480(1)) → $\log_2(12/5)=1.263$ (now unconditional) → $1.415$.
- Extent floor of [[S42214]]: $1.263$ → $1.415$.
- The window for FID_3 (S43106, PR 104, unmerged) narrows to $[1.415,3.26]$. It does not close: a degree-$C$ fidelity bound still gives $c_T\ge\theta/C$ with $\theta=\log_2(4-2\sqrt2)$, and $0.07$ needs $C\le3.26$.
- Tensor powers of an aligned state $\psi$ (for example any state with $F\ge\frac14$) have degree $\log_2(1/F(\psi))/r(\psi)$, with $r(\psi)=\lim_L\frac1L\log_2\chi(\psi^{\otimes L})$. This is bounded exactly when $r(\psi)>0$. That is open in general, and for $|T\rangle$ it rests on the unchecked import S43101 (through S43103). So this is **not** a barrier: an aligned state of amortised rank rate zero would itself refute [[S43021]]. The adversary search found nothing beyond $w^{\otimes L}$.

Does not move [[S41800]] or [[S43105]].
