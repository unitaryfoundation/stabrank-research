# 06: referee of S42129 (fresh, after repair file 05)

Referee: independent agent, 2026-12-02. Read: the card, files 03 and 05, file 13 Section 1.7,
file 16 Section 2.7, and the Statements of S2300, S2322, S3505, S4271, S4541, S39561 (S0001 is
the definition card). Not read: files 01, 02, 04, the README, other referee reports.

## Clause 1 (inside-span witness barrier)

Recomputed from the S4541 Statement with $\langle f,g\rangle=\mathbb E\bar fg$.

- $B_k$ are orthonormal ($\overline{B_j}B_k$ contains $(-1)^{x_j}$ for $j<k$), $\langle B_k,1\rangle$ has
  modulus $2^{-k/2}$ ($|\mathbb Ei^{x}|^2=\frac12$), and $\psi_L\perp B_k$ (factor $(-1)^{x_k}$).
  Since $i^{x}=\frac{1+i}2+\frac{1-i}2(-1)^x$, induction gives $\psi_L\in C_L$, so
  $C_L=A_L\oplus\mathbb C\psi_L$ and $u=P_{A_L}1=1-\gamma_L\psi_L$, $\gamma_L=\langle\psi_L,1\rangle$,
  $|\gamma_L|^2=2^{-L}$, $\|u\|^2=\langle1,u\rangle=1-2^{-L}$. (File 13 writes $2^{-L/2}\psi_L$; the
  phase of $\gamma_L$ is irrelevant to every modulus below.)
- $u(x)-u(y)=\gamma_L(\psi_L(y)-\psi_L(x))$, $\langle\psi_L(x),\psi_L(y)\rangle=2^{-L}$, so
  $\|u(x)-u(y)\|^2=2^{1-L}(1-2^{-L})$.
- $\langle B_k(x),u(x)-u(y)\rangle=\langle B_k,1\rangle(1-(1-2^{-L}))$, giving
  $|\langle B_k(x),n\rangle|^2=\frac{2^{-L-k-1}}{1-2^{-L}}$ (same for $B_k(y)$), max at $k=1$:
  $\frac{2^{-L-2}}{1-2^{-L}}<2^{-L}$ as $1-2^{-L}\ge\frac12>\frac14$. By S4541(2) these are all phases
  in $V_L$. Correct.
- $\sigma=B_1(x)-B_1(y)$ has $\|\sigma\|^2=2-2\cdot\frac12=1$ and
  $\langle\sigma,u(x)-u(y)\rangle=2\cdot2^{-L}\langle B_1,1\rangle$, so $|\langle\sigma,n\rangle|^2=
  \frac{2^{1-2L}}{2^{1-L}(1-2^{-L})}=\frac{2^{-L}}{1-2^{-L}}\le2^{1-L}$. By S4541(3) the stabilizer rays
  in $V_L$ are $F_L$ and $\sigma$, and this value exceeds the $F_L$ values, so it is the max. Correct.
- $\langle\psi_L(x),u(x)\rangle=0$, $\langle\psi_L(x),u(y)\rangle=\gamma_L(1-2^{-L})$, so
  $|\langle\psi_L(x),n\rangle|^2=\frac{2^{-L}(1-2^{-L})^2}{2^{1-L}(1-2^{-L})}=\frac{1-2^{-L}}2\ge\frac14$.
  This is the value of file 16 Section 2.7 (file 13's $\frac1{2(1-2^{-L})}$ is wrong; the card
  uses the corrected value). $\chi_{e_L}B_L=\psi_{L-1}(-1)^{x_L}(-i)^{x_L}=\psi_L$; it is a
  full-support phase not proportional to any element of $F_L$, hence $\notin V_L$ by S4541(2).
- Small cases. $L=1$: $n\propto\sigma$, values $\frac14<\frac12$, $1\le1$ (tight), $\frac14$ (direct:
  $\langle i^{x_1},\sigma\rangle=0-(\frac{1-i}2)^2=\frac i2$). $L=2$: $\frac1{12}<\frac14$,
  $\frac13\le\frac12$, $\frac38$.
- "Consequently": the min over the unit sphere of $V_L$ of a max over finitely many rays exists
  and is at most the value at $f=n$, i.e. $\le2^{1-s/2}$, while $F_{\mathrm{fs}}(n)\ge\frac14$. The
  interpretive sentence is exactly this witness statement. Correct (file 03).

## Clause 2 (Pauli-energy reformulation)

$\psi_{B,d}=\psi_{B,0}\chi_d$, so with $h=\overline{\psi_{B,0}}f$, $\langle\psi_{B,d},f\rangle=\hat h(d)$ and
$\sum_d|\hat h(d)|^2=1$. The autocorrelation $A(a)=\mathbb E_x\overline{h(x)}h(x+a)$ has
$\hat A(d)=|\hat h(d)|^2$ (substitute $y=x+a$), so Parseval gives $\sum_d|\hat h(d)|^4=\mathbb E_a|A(a)|^2$.
Phase identity rechecked including diagonal entries: $x_j-(x_j\oplus a_j)=-a_j+2a_jx_j$ and
$2[x_jx_k-(x_j\oplus a_j)(x_k\oplus a_k)]\equiv2(a_jx_k+a_kx_j+a_ja_k)\pmod4$, whose $x$-linear part
sums to $(Ba)\cdot x$. So $|A(a)|=|\langle f|Z^{Ba}X^a|f\rangle|=\sqrt{E_f(a,Ba)}$ ($X^aZ^b$ and
$Z^bX^a$ differ by a sign). Then $(\max p)^2\le\sum p^2\le\max p$ for a probability vector, and
$F_{\mathrm{fs}}=\max_B\max_dp^{(B)}_d$ since $\{\psi_{B,d}\}$ is all of $\mathcal P_{\mathrm{fs}}$ up to phase
(linear coefficient $B_{jj}+2d_j$ covers $\mathbb Z_4$). Correct.

## Clause 3, definition and 3(a)

$F_{\mathrm{lin}}\le F_{\mathrm{fs}}$: each $\chi_d\phi_j\in\mathcal P_{\mathrm{fs}}$. Correct.

3(a), forward. $|\langle\chi_d\phi_j,1\rangle|^2$ is the Gauss sum of $\phi_j$: $2^{-\mathrm{rank}B_j}$ on
$2^{\mathrm{rank}B_j}$ values of $d$, else $0$ (S3505 with $J=[n]$, or directly). So the equality
$F_{\mathrm{lin}}(\Phi;1)=2^{-\min_j\mathrm{rank}B_j}$ holds and the hypothesis means all ranks $\ge R$.
$H^{\otimes n}\phi_j$ is supported on a flat of dimension $\mathrm{rank}B_j\ge R$, codimension
$\le n-R<n$ ($R\ge1$; if $R>n$ the hypothesis is void). Hence $s\ge E'(n,n-R)$. The step
$E'(n,n-R)\ge E_\infty(R)$ needs that $w\mapsto E'(w,w-R)$ is nonincreasing, so the limit is the
infimum: tensoring a decomposition of $|0^w\rangle$ with $|0\rangle$ raises each codimension by one,
so $E'(w+1,w+1-R)\le E'(w,w-R)$. Not written in file 13 but immediate. Correct.

3(a), converse. The nonincreasing integer sequence is eventually equal to $E_\infty(d)$, so some
$n\ge d$ attains $E'(n,n-d)=s$. S2322(2) with $k=s$ applies (no hypotheses beyond normalized
stabilizer states) and gives $B$ with $\sum_i2^{t_i}\le2s-1$. $H^{\otimes n}D_B|0^n\rangle=|+^n\rangle=1$.
A unit state on $x_i+W_i^\perp$ (codim $t_i$) has amplitude $2^{t_i/2}$ there, and
$\mathbf 1_{x_i+W_i^\perp}=2^{-t_i}\sum_{w\in W_i}(-1)^{w\cdot(x+x_i)}$, so it is
$2^{-t_i/2}\sum_w\pm\chi_w\tilde\phi_i$: $r=\sum2^{t_i}\le2s-1$ phases, $1$ in their span. Applying
$H^{\otimes n}$ ($HZ^w=X^wH$): $2^{r_i}=|\mathrm{supp}\,\sigma_i|\le2^{t_i}2^{\mathrm{rank}\tilde B_i}$, so
$\mathrm{rank}\tilde B_i\ge d-t_i>d-\log_2(2s)$, and $F_{\mathrm{lin}}(\widetilde\Phi;1)\le2^{-(d-\log_2(2s))}$.
Correct.

## Clause 3(b): recursion, bookkeeping, leaf costs (file 05 Sections 1-4)

File 05 rebuilds the recursion in full and uses no clause of S4271's Statement; every step it
attributes to "the internal recursion of S4271" is proved in 05 itself or in file 13 Section 1.7.

- Split. $\mathbb E_{g\in H}Q_g=(I-P_{\mathcal C})/2$, so $v=P_{\mathcal C}v+2\mathbb E_gQ_gv$. For $g\in H$,
  $gP_{\mathcal C}=P_{\mathcal C}$, so $Q_gP_{\mathcal C}=0$, $Q_gv=Q_g(I-P_{\mathcal C})v$, $\|Q_gv\|\le\|(I-P_{\mathcal C})v\|$.
  $Q_g$ kills the terms in $\mathcal C$. Correct.
- S2300(3) hypotheses: $K=s\ge2$, $2\le r\le s$ ($r=3$ for $s\ge38$, and $r\le s$ in general),
  $D=(2s)^{4r}$, node terms are normalized stabilizer states, at most $s$ of them. The cluster
  form used in (A) is in S2300's proof, not its Statement, but it follows from S2300(2)'s
  Statement: merging at $\|P_iP_j\|\ge(2s)^{-1}$ gives a stabilizer code containing both, of
  dimension $\le d_id_j(2s)^2$, so $q$ indices give $\le(2s)^{2(q-1)}$; a first cluster of size
  $\ge r$ has size $\le2r-2$, dimension $\le(2s)^{4r-6}\le D$, which (A) excludes; terminal
  clusters ($h\le s$) have $d_j\le(2s)^{2(r-2)}$, and $\|v\|^2\ge(1-\frac{h-1}{2s})\sum\|v_j\|^2\ge
  \frac12\sum\|v_j\|^2$. Rechecked. $r=1$, $D=1$, $\mathcal C=\mathbb C\sigma$ does not use S2300. Correct.
- Pauli projection (file 13). Rechecked the three cases: $a\notin W$: support $A\sqcup(A+a)$,
  codim $t-1$, phase factor $1$ on $A$ and $\eta'(-1)^{r\cdot x}$ on $A+a$ ($r=b+B_\sigma a$,
  $\eta'\in\mu_4$ since the result is a stabilizer state equal to $1$ on $A$), i.e. matrix shift
  $er^T+re^T+c\,ee^T$, rank $\le2$. $a\in W$, $\eta=\pm1$: codim $t+1$, shift $0$. $a\in W$,
  $\eta=\pm i$: values $\frac{1\mp i}2,\frac{1\pm i}2$ with ratio $\pm i$, factor $i^{(r\cdot x\bmod2)}$,
  shift $rr^T$, codim $t$. So depth-$k$ terms have codim $\le k$ and
  $\min_j\mathrm{rank}(B+B_j)\le2k$ (rank is subadditive). Correct.
- Depth. Terms in $\mathcal C$ ($\ge r$) die, others map to $\le1$ term, so depth $k$ has
  $\le s-kr$ terms; (B) needs $\ge r$, so depth $\le\lfloor s/r\rfloor=K$ and depth-$K$ nodes are
  (A) leaves. For $r=1$ a one-term node $c\sigma$ has $P_{\mathcal C}v=v$ and zero children, so
  $K=s-1$ suffices. Correct.
- Leaf cost. $D_\sigma^\dagger H_{\mathcal C}D_\sigma$ fixes $|A\rangle$, hence lies in its stabilizer
  group $\langle X^u(u\in W),\pm Z^w(w\in W^\perp)\rangle$; joint eigenvectors are coset-character
  states of codim $c$; times $D_\sigma$ each is $2^{-c/2}\sum_{w\in W^\perp}\pm\chi_w\psi$ with matrix
  $B_\sigma$, coefficient sum $2^{c/2}$. Cauchy-Schwarz: $\Lambda^2\le2^c\dim\mathcal C\|w\|^2$.
  Type (A): $2^k(\sum d_j)(\sum\|v_j\|^2)\le2^k\cdot2s(2s)^{2r-4}\|v\|^2=2^k(2s)^{2r-3}\|v\|^2\le
  2^kD\|v\|^2$. Correct.
- Base 8. $\Lambda(v)\le\sqrt{2^kD}\|P_{\mathcal C}v\|+2\sqrt{b_{k+1}}\|(I-P_{\mathcal C})v\|\le
  \sqrt{2^kD+4b_{k+1}}\|v\|$ (average $\le$ max over $g$; Cauchy-Schwarz in $\mathbb R^2$). With
  $b_K\le2^KD$: $b_0\le D\sum_{k=0}^K8^k=D\frac{8^{K+1}-1}7$. Correct.
- To $F_{\mathrm{lin}}$. $\overline{\phi_j}\psi_\alpha$ is a phase of matrix $B_\alpha+B_j$ (integer
  diagonal $2$ is a character), Gauss expansion has $2^{r_\alpha}$ coefficients of modulus
  $2^{-r_\alpha/2}$, so $|\langle\psi_\alpha,f\rangle|\le2^{r_\alpha/2}F_{\mathrm{lin}}^{1/2}\le2^KF_{\mathrm{lin}}^{1/2}$;
  $1\le\sqrt{b_0}2^KF_{\mathrm{lin}}^{1/2}$; $-\log_2F_{\mathrm{lin}}<\log_2D+3(K+1)-\log_27+2K$, and
  $3-\log_27=0.193<0.2$. Correct.

## Clause 3(b): case split (file 05 Section 5)

- $s=1$: $f=c\phi_1$, $|c|=1$, $F_{\mathrm{lin}}=1\ge2^{-12}$. Correct.
- $2\le s\le37$, $r=1$, $D=1$, $K=s-1$: $\log_2b_0+2K<3s-\log_27+2s-2=5s-4.807$. With $u=sL_s$:
  $u'=L_s+1/\ln2$, $u''=1/(s\ln2)$, $4u^{3/2}g''=2L_s/\ln2-(L_s+1/\ln2)^2<0$, so $h=12g-5s+4.807$
  is concave. $h(2)=24-5.19>0$; at $s=37$: $L=\log_274=6.2095$, $sL=229.75$, $\sqrt{\cdot}=15.157$,
  $12g=181.89>180.19$. Positive on $[2,37]$. Spot checks: $s=10$: $45.2$ vs $78.9$. Note
  $s=38$ with $r=1$ gives $185.19>184.9$, so the switch at $38$ is necessary. Correct.
- $38\le s\le54$, $r=3$, $D=(2s)^{12}$, $K=\lfloor s/3\rfloor\le18$: bound $\le12L_{54}+90.2$ with
  $L_{54}=\log_2108=6.7549$, i.e. $171.26$; $12g(38)=12\sqrt{38\cdot6.2479}=12\cdot15.408=184.9$, and
  $g$ is increasing. Spot checks: $s=38$ ($K=12$): $135.2$; $s=54$: $171.3$ vs $12g=229.2$. Correct.
- $s\ge55$: $8L_{55}=8\log_2110=54.25$ (05 says $54.27$; immaterial) $<55$, and $s-8L_s$ is
  increasing for $s>8/\ln2$. $r=\lceil\sqrt{s/(2L_s)}\rceil$: $\sqrt{55/13.56}=2.014$, $s/L_s$
  increasing, so $3\le r\le s$. $\log_2D=4rL_s\le2\sqrt2g+4L_s$, $5K\le5s/r\le5\sqrt2g$;
  $4L_s<\sqrt2g\iff8L_s<s$; total $<8\sqrt2g+0.2\le12g$ since $(12-8\sqrt2)g=0.686g>0.2$.
  Spot checks: $s=55$ ($r=3,K=18$): $171.6$ vs $231.8$; $s=1000$ ($r=7,K=142$): $1017.2$ vs
  $1256.6$. Correct.

All $s\ge1$ are covered; clause 3(b) holds.

## Minor remarks (no effect on the verdict)

1. File 05 Section 1 says a Pauli projection has codimension $t-1$ or $t+1$; file 13 also has
   the case codim $t$ (rank shift $\le1$). The bound "codim $\le k$" is unaffected.
2. The cluster form of the second alternative of S2300(3) is from its proof (Description), not
   its Statement; it follows from S2300(2)'s Statement as checked above. A future edit could
   cite S2300(2) for it.
3. 3(a) uses, without saying so, that $E'(w,w-R)$ is nonincreasing in $w$ (tensor with $|0\rangle$),
   which gives both $E'(n,n-R)\ge E_\infty(R)$ and an $n$ attaining $E_\infty(d)$.
4. File 13 Section 1.7 still carries the wrong value $\frac1{2(1-2^{-L})}$ and the old base-4
   case split for 3(b); the card's proof chain does not use either (file 16 Section 2.7 corrects
   the first, file 05 replaces the second). S4271's base-4 clauses 1-2 are not used.

Verdict: Correct
