# Referee report: S42129

Referee: independent (fresh), 2026-12-02. Sources: card S42129, 03-successor-S42129.md,
round62 file 13 Section 1.7, file 16 Section 2, cards in `uses`.

## 0. Statement under review

The `## Statement` of `ledger/cards/S42129-...md`, clauses 1 (both displays, witness value,
"Consequently" sentence), 2, 3(a) and 3(b). I checked every step by hand. Cards in `uses` were
taken as given: S4541(2),(3) for the phases and stabilizer rays of $V_L$, S2300(3), S2322(2),
and S39561 for the definition of $E'$. S4271 was not used as given, because 3(b) uses its proof
rather than its statement. I did not open the S41001 referee file.

Summary: clauses 1, 2 and 3(a) are correct as stated and proved. Clause 3(b) is true as stated,
but the cited proof does not prove it for $38\le s\le54$ (Section 4.2). Section 4.3 gives a
complete repair.

## 1. Clause 1: in-span maxima and witness value on the two-arm chain

Normalisation: $\langle f,g\rangle=\mathbb E\,\bar f g$, so phases are unit vectors; this matches
S4541 (its referee's $\|n\|^2$ value uses it). Recomputed from the definitions of S4541:

- $|\langle 1,B_k\rangle|^2=|(\tfrac{1+i}2)^{k-1}\tfrac{1-i}2|^2=2^{-k}$; for $j<k$,
  $\bar B_jB_k=(-1)^{x_j}\cdot(\dots)$ so $B_j\perp B_k$: $A_L$ has orthonormal basis $B_1..B_L$.
- $u=P_{A_L}1=\sum_k\langle B_k,1\rangle B_k$, $\|u\|^2=\langle1,u\rangle=1-2^{-L}$.
  $\langle u(x),u(y)\rangle=|\mathbb Eu|^2=\|u\|^4$, so
  $N^2:=\|u(x)-u(y)\|^2=2\|u\|^2(1-\|u\|^2)=2^{1-L}(1-2^{-L})$.
- $\langle B_k(x),n\rangle=[\langle B_k,1\rangle-\overline{\mathbb EB_k}\,\mathbb Eu]/N
  =\langle B_k,1\rangle2^{-L}/N$, hence $|\cdot|^2=2^{-k-L-1}/(1-2^{-L})$; the $y$-arm gives the
  same with a sign. Since the phases of $V_L$ are exactly $F_L$ up to unimodular scalars
  (S4541(2), taken as given), the max is at $k=1$: $2^{-L-2}/(1-2^{-L})$. It is $<2^{-L}$ iff
  $2^{-L}<3/4$: true for $L\ge1$.
- $\sigma=B_1(x)-B_1(y)$ has $\|\sigma\|^2=2-2|\mathbb EB_1|^2=1$ (values $\pm(1+i)$ on
  $\{x_1\ne y_1\}$), and $\langle\sigma,n\rangle=2\langle B_1,1\rangle2^{-L}/N$, so
  $|\langle\sigma,n\rangle|^2=2^{-L}/(1-2^{-L})$, which beats every $B_k$ overlap. By S4541(3)
  the stabilizer rays of $V_L$ are $F_L\cup\{\sigma\}$, so this is the stabilizer max. Since
  $1-2^{-L}\ge\frac12$ it is $\le2^{1-L}=2^{1-s/2}$ (equality at $L=1$).
- Witness: $\psi_L=B_L(-1)^{x_L}=\chi_{e_L}B_L$, a full-support stabilizer state
  ($i^{\ell(x)}$, $\ell$ linear). $\bar\psi_LB_k=(-1)^{x_k}(-i)^{x_{k+1}+\dots+x_L}$ has mean 0,
  so $\psi_L\perp A_L$, and $\langle\psi_L(x),n\rangle=-\overline{\mathbb E\psi_L}(1-2^{-L})/N$
  with $|\mathbb E\psi_L|^2=2^{-L}$. So $|\langle\psi_L(x),n\rangle|^2=(1-2^{-L})/2\ge\frac14$.
  $\psi_L(x)\notin V_L$: it is a phase not proportional to any element of $F_L$ (it is
  orthogonal to every $B_k(x)$ and depends on $x$ only).

Explicit checks. $L=1$: $V_1=\mathrm{span}(B_1(x),B_1(y))$, $n=\sigma$ up to a phase; fs max
$=\frac18/\frac12=\frac14<\frac12$; stabilizer max $=1=2^{0}$ (equality, still $\le$); witness
$\frac14$. $L=2$: $\|u\|^2=\frac34$, $N^2=\frac38$; $B_1$-overlap $=\frac1{16}/\frac34=\frac1{12}<\frac14$,
$B_2$-overlap $\frac1{24}$; $\sigma$-overlap $\frac13\le\frac12$; witness: $\mathbb E\psi_2=\frac i2$,
$|\cdot|^2=\frac14\cdot\frac9{16}/\frac38=\frac38=\frac{1-1/4}2$. All displays of clause 1 hold.

## 2. Clause 2: Pauli-energy identity and sandwich

Every full-support stabilizer state is, up to a global phase, $\psi_{B,d}=i^{q_B(x)+2d\cdot x}$
with $q_B(x)=\sum_jB_{jj}x_j+2\sum_{j<k}B_{jk}x_jx_k$: the linear $\mathbb Z_4$ coefficients
$B_{jj}+2d_j$ run over all of $\mathbb Z_4$. So $F_{\mathrm{fs}}(f)=\max_{B,d}|\langle\psi_{B,d},f\rangle|^2$.

- Put $h=\overline{\psi_{B,0}}f$; then $\langle\psi_{B,d},f\rangle=\hat h(d):=\mathbb E_x(-1)^{d\cdot x}h(x)$
  and $p_d:=|\hat h(d)|^2$ sums to $\|h\|^2=1$.
- With $g(a)=\mathbb E_x\overline{h(x)}h(x+a)$, the substitution $y=x+a$ gives
  $\mathbb E_a(-1)^{d\cdot a}g(a)=|\hat h(d)|^2$, so Parseval gives
  $\sum_d|\hat h(d)|^4=\mathbb E_a|g(a)|^2$.
- Phase cocycle (checked termwise, mod 4): $x_j-(x_j\oplus a_j)=-a_j+2a_jx_j$ and
  $x_jx_k-(x_j\oplus a_j)(x_k\oplus a_k)\equiv a_kx_j+a_jx_k+a_ja_k\pmod 2$, so
  $q_B(x)-q_B(x\oplus a)\equiv c(a)+2(Ba)\cdot x\pmod 4$. The diagonal entries enter $(Ba)_j$
  correctly. Hence $\psi_{B,0}(x)\overline{\psi_{B,0}(x+a)}=\eta_{B,a}(-1)^{(Ba)\cdot x}$, $|\eta|=1$.
- $(X^aZ^bf)(x)=(-1)^{b\cdot(x+a)}f(x+a)$, so
  $|\langle f|X^aZ^b|f\rangle|=|\mathbb E_x\overline{f(x)}(-1)^{b\cdot x}f(x+a)|$, which is $|g(a)|$ at
  $b=Ba$. That gives the identity.
- Sandwich: $(\max_dp_d)^2\le\sum_dp_d^2\le\max_dp_d\sum_dp_d=\max_dp_d$. Taking the max over $B$ on
  both sides gives $F_{\mathrm{fs}}^2\le\max_B\mathbb E_a E_f(a,Ba)\le F_{\mathrm{fs}}$.

Clause 2 is correct. Also, $F_{\mathrm{lin}}\le F_{\mathrm{fs}}$ in clause 3 holds because each
$\chi_d\phi_j$ is some $\psi_{B_j,d'}$ up to a phase.

## 3. Clause 3(a): E_infty link

Gauss sum (rechecked directly, not only from S3505): for $\phi=\psi_{B,d_0}$,
$|\langle\chi_d\phi,1\rangle|^2=\mathbb E_a\,i^{-c'(a)}\mathbb E_x(-1)^{(Ba)\cdot x}=2^{-n}\sum_{a\in\ker B}i^{-c'(a)}$;
on $\ker B$ the map $a\mapsto i^{-c'(a)}$ is a $\pm1$ character, so the value is $2^{-\mathrm{rank}B}$
or $0$, and Parseval ($\sum_d=1$) forces exactly $2^{\mathrm{rank}B}$ nonzero $d$. Hence
$F_{\mathrm{lin}}(\Phi;1)=2^{-\min_j\mathrm{rank}B_j}$, as the clause says.

Forward. $\min_j\mathrm{rank}B_j\ge R\ge1$. $H^{\otimes n}$ sends $1=|+^n\rangle$ to $|0^n\rangle$ and
$\phi_j$ to a stabilizer state whose support $\{d:\langle\chi_d,\phi_j\rangle\ne0\}$ is a flat of
dimension $\mathrm{rank}B_j\ge R$, so of codimension $\le n-R$, with $0\le n-R<n$. By the definition
in S39561, $s\ge E'(n,n-R)$. Monotonicity (my check): tensoring a decomposition of $|0^w\rangle$ with
$|0\rangle$ keeps support dimensions, so $E'(w+1,w+1-R)\le E'(w,w-R)$. The sequence is
nonincreasing in $w$, the limit $E_\infty(R)$ exists, equals the infimum, and
$E'(n,n-R)\ge E_\infty(R)$. Correct (the direction of monotonicity is the one needed).

Converse. The nonincreasing integer sequence is eventually equal to $s=E_\infty(d)$, so some
$n\ge d$ has $E'(n,n-d)=s$: $|0^n\rangle=\sum_{i\le s}c_i\sigma_i$, $\dim\mathrm{supp}\,\sigma_i=r_i\ge d$.
S2322(2) gives $B$ with $\sum_i2^{t_i}\le2s-1$, $t_i=\mathrm{codim\,supp}(\tau_i)$,
$\tau_i=H^{\otimes n}D_B\sigma_i$; and $H^{\otimes n}D_B|0^n\rangle=|+^n\rangle=1$. Writing
$\mathbf 1_{x_i+U_i}=2^{-t_i}\sum_{w\in U_i^\perp}(-1)^{w\cdot(x+x_i)}$ and extending the quadratic
phase of $\tau_i$ from its flat to a full-support phase $\tilde\phi_i$ (always possible) puts
$1$ in the span of $r=\sum2^{t_i}\le2s-1$ phases $\chi_w\tilde\phi_i$, each with matrix
$\tilde B_i$. The rank bound does not depend on the chosen extension: applying $H^{\otimes n}$ back,
$D_B\sigma_i$ is a combination of $2^{t_i}$ translates $X^wH^{\otimes n}\tilde\phi_i$, each
supported on $2^{\mathrm{rank}\tilde B_i}$ points, and $|\mathrm{supp}\,D_B\sigma_i|=2^{r_i}$ because $D_B$
is diagonal unitary. So $\mathrm{rank}\tilde B_i\ge r_i-t_i\ge d-t_i>d-\log_2(2s)$, using
$2^{t_i}\le2s-1$. Hence $F_{\mathrm{lin}}(\widetilde\Phi;1)\le2^{-(d-\log_2(2s))}$. Correct.

## 4. Clause 3(b): recursion and constants

### 4.1 Rank bookkeeping (file 13, the classes $\mathcal L_m(\Phi)$): correct

Rechecked each case of the Pauli projection of $\sigma\in\mathcal L_m$ (support $A=x_0+W$, codim $t$).
- $a\notin W$: $Q_g\sigma$ lives on $A\sqcup(A+a)$ (codim $t-1$). Using
  $q_B(y+a)\equiv q_B(y)+\mathrm{const}+2(Ba)\cdot y$, the phase on $A+a$ is
  $\eta(-1)^{r\cdot x}$ times $\chi_vD_{B_\sigma}$, with $r=b+B_\sigma a$, $\eta\in\mu_4$. With
  $\ell(x)=e\cdot(x+x_0)$ the factor is $\eta^{\ell}(-1)^{\ell\,(r\cdot x)}$: matrix shift
  $er^T+re^T+c\,ee^T$ (Lucas for $i^{\ell}$), rank $\le2$.
- $a\in W$: $g\sigma=\eta(-1)^{r\cdot x}\sigma$ on $A$. If $r\cdot x$ is constant on $A$ then
  $g\in\pm G_\sigma$ (the value $\pm i$ is impossible for Hermitian $g$). Otherwise $\eta=\pm1$
  halves the support (codim $t+1$, no shift), and $\eta=\pm i$ multiplies by $i^{\pm(r\cdot x\bmod2)}$
  (shift $rr^T$).
- Code expansion: $D_\sigma^\dagger\sigma\propto|A\rangle$, so $D_\sigma^\dagger H_{\mathcal C}D_\sigma\le\mathrm{Stab}(|A\rangle)$.
  The joint eigenbasis $|a+W,\chi_b\rangle$ of that group spans $D_\sigma^\dagger\mathcal C$. Each
  basis vector has codim $t$ and expands into $2^t$ full-support phases of matrix $B_\sigma$, with
  coefficient sum $2^{t/2}$.

So a node at depth $k$ has terms in $\mathcal L_k$ (codim $\le k$, $\min_j\mathrm{rank}(B+B_j)\le2k$),
and every leaf phase at depth $k$ has rank $\le2k$. The final Cauchy-Schwarz step
($\psi_\alpha$ has $2^{r_\alpha}$ coefficients of modulus $2^{-r_\alpha/2}$ in the basis
$\{\chi_d\phi_j\}$, by the Gauss-sum fact of Section 3) is correct.

### 4.2 Coefficient bound: the written constants are not justified

The proof takes $(\sum|\beta_\alpha|)^2\le\frac{4^s-1}3$ (resp. $(2s)^{4r}\frac{4^{\lfloor s/r\rfloor+1}-1}3$)
for the decomposition that the recursion produces, i.e. $b=D+4b'$ with no codimension
factor. But the recursion raises codimension. Example: $\sigma_1=|{+}{+}\rangle$,
$\sigma_2=CZ|{+}{+}\rangle$, $g=X_1\in H_{\sigma_1}$: $Q_g\sigma_2=CZ|{+}1\rangle/\sqrt2=|{-}1\rangle/\sqrt2$, codim 1.
A leaf at depth $k$ is $P_{\mathcal C}v$, where $\mathcal C$ contains a term of codim $c\le k$.
Expanding it costs $\Lambda_{\mathrm{fs}}(P_{\mathcal C}v)^2\le2^c\dim\mathcal C\|P_{\mathcal C}v\|^2$, and this
cannot be improved: for $\dim\mathcal C=1$, $\Lambda_{\mathrm{fs}}(\sigma)\ge\|\sigma\|_\infty=2^{c/2}$.
So the honest recursion is $b_k\le2^kD+4b_{k+1}$: base 8, not base 4. An induction
"for all $t_0$ with prefactor $2^{t_0}$" also gives $2^{t_0}(D+8B)$, not $D+4B$. I could not
find, in `05-qup2-...md` Section 2.1, in referee N79's note, or in the S4271 card, a step that
stops this growth. Whatever the status of the statement of S4271 (taken as given here), its
statement does not say that the recursion's own decomposition, the one carrying the rank
bookkeeping, meets the base-4 bound.

Referee N118's note on S4271 confirms this. Its elimination line reads
$\Lambda\le2^{a/2}\sqrt D\|Pv\|+2\cdot2^{(a+1)/2}\sqrt b\,\mathbb E\|Q_gv\|\le2^{a/2}\sqrt{D+4b}\|v\|$, but
$2\cdot2^{(a+1)/2}\sqrt b=2^{a/2}\sqrt{8b}$, so Cauchy-Schwarz gives $\sqrt{D+8b}$. The codimension
step is written in, and the 4 is an arithmetic slip.

What fails. With base 8 the $r=1$ branch gives $(\sum|\beta|)^2\le\frac{8^s-1}7$, so
$-\log_2F_{\mathrm{lin}}<3s-\log_27+2(s-1)=5s-4.807$. That is $\le12\sqrt{sL_s}$ only for $s\le37$
($s=37$: $180.2\le181.9$; $s=38$: $185.2>184.9$). The branch $s\le8L_s$ covers $2\le s\le54$
($54\le8\log_2108=54.04$, $55>8\log_2110$). So the written case split does not prove 3(b)
for $38\le s\le54$.

### 4.3 Repair: the Statement of 3(b) holds

Honest recursion: a node at depth $k$ has $\le s-kr$ terms in $\mathcal L_k$. Case (B) of
S2300(3) (with $K=s$, $2\le r\le s$) gives $v=P_{\mathcal C}v+2\mathbb E_{g\in H_{\mathcal C}}Q_gv$, where
$Q_g$ kills the $\ge r$ cluster terms and $Q_gv=Q_g(I-P_{\mathcal C})v$. Case (A) is terminal:
$\|v\|^2\ge\frac12\sum\|v_j\|^2$ and $\sum d_j\le s(2s)^{2(r-2)}$. Each leaf costs
$\le2^kD\|\cdot\|^2$. Cauchy-Schwarz with $\|P_{\mathcal C}v\|^2+\|(I-P_{\mathcal C})v\|^2=\|v\|^2$ gives
$b_k\le2^kD+4b_{k+1}$, so $(\sum|\beta|)^2\le D\frac{8^{K+1}-1}7$ with $K\le\lfloor s/r\rfloor$. For
$r=1$ take $D=1$ and $K\le s-1$. All leaf phases have rank $\le2K$, so
$-\log_2F_{\mathrm{lin}}\le\log_2D+3K+0.2+2K$.
- $2\le s\le37$, $r=1$: $5s-4.807\le12\sqrt{sL_s}$. Check: $h(s)=12\sqrt{s\log_2(2s)}-5s$ is concave
  ($\sqrt{s\log_2(2s)}$ is concave for $s\ge1$, since $2hh''=2L/\ln2<(L+1/\ln2)^2=h'^2$), and
  $h+4.807>0$ at $s=2$ ($24-10$) and at $s=37$ ($181.9-180.2$).
- $38\le s\le54$, $r=3$: $12L_s+5\lfloor s/3\rfloor+0.2\le12\cdot6.755+90+0.2=171.3<184.9\le12\sqrt{sL_s}$.
- $s\ge55$ ($s>8L_s$), $r=\lceil\sqrt{s/(2L_s)}\rceil\in[3,s]$:
  $4rL_s+5s/r+0.2\le2\sqrt2\sqrt{sL_s}+4L_s+5\sqrt2\sqrt{sL_s}+0.2<8\sqrt2\sqrt{sL_s}+0.2<12\sqrt{sL_s}$,
  using $4L_s<\sqrt2\sqrt{sL_s}$.
- $s=1$: $f=c\phi_1$ with $|c|=1$, so $F_{\mathrm{lin}}=1$.

So clause 3(b) is true as stated, with $12$. The proof in the cited sources does not establish
it for $38\le s\le54$, and it quotes base-4 constants that its recursion does not give.

## 5. Scope of the "Consequently" sentence

What is proved: for $\Phi=F_L$ and $f=n$, $\max_{\sigma\in V_L\cap\mathrm{Stab}}|\langle\sigma,n\rangle|^2=\frac{2^{-L}}{1-2^{-L}}\le2^{1-s/2}$,
while $F_{\mathrm{fs}}(n)\ge\frac{1-2^{-L}}2\ge\frac14$. The min-max display follows by evaluating at
$f=n$; the minimum exists because the maximum is over a finite set of rays. The prose that
follows says exactly this. A certificate of the form $|\langle\sigma,f\rangle|^2$ with $\sigma$ a
stabilizer state in $\mathrm{span}(\Phi)$ is $\le2^{1-s/2}=2^{-\Omega(s)}$ on this family, so it
cannot certify $2^{-o(s)}$ uniformly. Full-support certificates in the span are even smaller,
by the first display. The sentence does not overreach. It speaks only about certificates from
states inside the span, so it does not conflict with 3(b): the phases $\chi_d\phi_j$ there
generally lie outside $\mathrm{span}(\Phi)$, and here $\psi_L(x)=\chi_{e_L}B_L(x)\notin V_L$ is such a
shift. It does not repeat the refuted "Gram-matrix-only" claim of S41001. Two minor points:
$\mathrm{Stab}_n$ reuses the letter $n$ of the vector (here the qubit count is $2L$), and at $L=1$
the stabilizer bound is attained ($n=\sigma$), which "$\le$" allows.

## 6. Flags outside this card

- S4271, clauses 1-2: the recursion with support codimension gives base 8, not
  $\frac{4^{\cdot}-1}3$. Referee N118's own displayed inequality yields $\sqrt{D+8b}$ (Section 4.2).
  The base-4 constants of clauses 1-2 then look unproved. Clause 3 of S4271 survives with base 8:
  the exponent is $\le3s\le6\sqrt2\sqrt{sL}$ for $s\le8L$, and about $5\sqrt2\sqrt{sL}+4L+1$ otherwise,
  both below $12\sqrt{sL}$. Worth a separate referee.
- File 13, proof of (1), says $u(x)=1-2^{-L/2}\psi_L(x)$. The correct coefficient is
  $\langle\psi_L,1\rangle$, which has modulus $2^{-L/2}$ but is not real. Only moduli are used, so
  nothing breaks.

## Verdict

Clauses 1, 2 and 3(a) and the "Consequently" sentence are correct, and I checked them
independently (including $L=1,2$ explicitly). Clause 3(b) is true, but its cited proof uses the
base-4 S4271 recursion constant. With the codimension growth that the recursion really has, the
base is 8, and the $r=1$ branch then fails for $38\le s\le54$. The repair in Section 4.3
(choose $r=3$ there) closes it. To make 3(b) proved, attach this report (Section 4.3) to `proofs`.

Verdict: Gap (clause 3(b): the S4271-recursion coefficient bound $\frac{4^s-1}3$, resp. base 4, is quoted for the rank-tracked decomposition but the recursion gives base 8; the $s\le8L_s$, $r=1$ branch then fails for $38\le s\le54$; closed by the repair in Section 4.3, Statement unchanged)
