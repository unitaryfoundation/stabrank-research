# Referee report: S41001

Card: ledger/cards/S41001-gram-matrix-barrier-pauli-energy-equivalence-and-linear-shift-fidelity-for-FID-fs.md
Proof sources: attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md, 16-referee-13.md

## 1. Statement under review

Clause 1: exact in-span maxima on the S4541 two-arm chain, the witness value
$(1-2^{-L})/2\ge\frac14$, and the sentence "Thus no lower bound using only $G(\Phi)$ (or all
stabilizer overlaps inside $\mathrm{span}(\Phi)$) can prove $F_{\mathrm{fs}}(f)\ge2^{-o(s)}$".
Clause 2: Parseval/Pauli-energy identity and $F^2\le\max_B\mathbb E_a E_f(a,Ba)\le F$.
Clause 3: definition of $F_{\mathrm{lin}}$; (a) both directions of the link to $E_\infty$;
(b) $F_{\mathrm{lin}}\ge2^{-12\sqrt{s\log_2(2s)}}$.
Everything was recomputed by hand; no code was run.

## 2. Clause-by-clause check

Conventions: quantum normalization on $\mathbb C^{2^n}$ (counting measure),
$\psi_{B,d}(x)=2^{-n/2}i^{q_B(x)}(-1)^{d\cdot x}$ with
$q_B(x)=\sum_j b_{jj}x_j+2\sum_{j<k}b_{jk}x_jx_k \bmod 4$. Every $\mathbb Z_4$-quadratic
phase is of this form up to a global phase (split the $\mathbb Z_4$ linear coefficient
$a_j=b_{jj}+2d_j$), so $\mathcal P_{\mathrm{fs}}=\{\psi_{B,d}\}$ up to scalars. For clause 1
I use the averaged inner product on $\mathbb F_2^L$ as in S4541 (all vectors there are unit).

### Clause 1 (recomputed by hand)

On $\mathbb F_2^L$, $\alpha=(1+i)/2$. $\mathbb E B_k=\alpha^{k-1}\bar\alpha$, so
$|\mathbb E B_k|^2=2^{-k}$. For $j<k$, $\bar B_jB_k$ carries the factor $i^{x_j}i^{x_j}=(-1)^{x_j}$,
so $B_1,\dots,B_L$ are orthonormal. From $i^{x}=(1+i)-i(-i)^x$ on one bit,
$\psi_k=(1+i)\psi_{k-1}-iB_k$, so $\psi_L\in C_L$; and $\langle B_k,\psi_L\rangle$ carries
$(-1)^{x_k}$, so $\psi_L\perp A_L$. Hence $C_L=A_L\oplus\mathbb C\psi_L$ and
$1=u+\gamma_L\psi_L$ with $\gamma_L=\langle\psi_L,1\rangle=\mathbb E\bar\psi_L=\bar\alpha^L$,
$|\gamma_L|^2=2^{-L}$. So $u(x)-u(y)=\gamma_L(\psi_L(y)-\psi_L(x))$, as the card says.

$\langle\psi_L(x),\psi_L(y)\rangle=|\gamma_L|^2=2^{-L}$, so
$\|u(x)-u(y)\|^2=2^{1-L}(1-2^{-L})$ and, up to a unimodular scalar,
$n=(\psi_L(y)-\psi_L(x))/\sqrt{2(1-2^{-L})}$.

- Witness: $|\langle\psi_L(x),n\rangle|^2=(1-2^{-L})^2/(2(1-2^{-L}))=(1-2^{-L})/2\ge1/4$
  for $L\ge1$. Correct. $\chi_{e_L}B_L=\psi_{L-1}(-1)^{x_L}(-i)^{x_L}=\psi_L$: correct.
  $\psi_L(x)$ is a $\mathbb Z_4$-linear phase, so a full-support stabilizer state.
  $\psi_L(x)\notin V_L$: if $\psi_L(x)=a(x)+a'(y)$ then $a'$ is constant, hence $0$
  (as $1\notin A_L$), so $\psi_L\in A_L\perp\psi_L$, impossible. Correct.
- Phases in $V_L$: by S4541(2) (given) exactly $F_L$ up to scalars. Since
  $\langle B_k(x),\psi_L(x)\rangle=0$ and $|\langle B_k(x),\psi_L(y)\rangle|^2=2^{-k}2^{-L}$,
  $|\langle B_k(x),n\rangle|^2=2^{-k-L-1}/(1-2^{-L})$, symmetric in $x\leftrightarrow y$.
  Maximum at $k=1$: $2^{-L-2}/(1-2^{-L})$. Correct. It is $<2^{-L}$ iff $2^{-L}<3/4$: true.
- Stabilizer states in $V_L$: by S4541(3), rays of $F_L$ and $\sigma$. $\|\sigma\|^2=2-2|\mathbb EB_1|^2=1$.
  $\langle\sigma,\psi_L(y)-\psi_L(x)\rangle=2\,\overline{\mathbb EB_1}\,\mathbb E\psi_L$, modulus
  squared $4\cdot\frac12\cdot2^{-L}$, so $|\langle\sigma,n\rangle|^2=2^{-L}/(1-2^{-L})$, which
  exceeds the $F_L$ value, so it is the maximum. $\le2^{1-L}$ iff $2^{-L}\le\frac12$: true,
  equality at $L=1$ (where $n=\sigma$ up to the scalar $i$, checked on the two support
  classes). Correct.
- Note: "Stab$_n$" uses $n$ both for the vector and for the qubit number $2L$; harmless.

What the "Thus" sentence can mean. The example has large $F_{\mathrm{fs}}(n)\ge\frac14$, so it
cannot by itself show that some function $h(G,c)$ fails to be a valid lower bound; it only
shows that in-span quantities are small. The content the computation does prove is the
witness-in-span version named in the parenthesis: any method
whose certificate is a stabilizer state inside $\mathrm{span}(\Phi)$ (overlaps
$\langle\phi_j,f\rangle=(Gc)_j$ for the spanning phases are Gram-determined; the extra ray
$\sigma$ is covered by the second maximum) certifies at most $2^{-L}/(1-2^{-L})\le2^{1-s/2}$
on this instance, so cannot reach $2^{-o(s)}$ uniformly, while the truth is $\ge\frac14$.
Because $s=2L$ ranges over all even integers, this is an honest $s\to\infty$ family, no
hidden parameter.

But the sentence as written says "no lower bound using only $G(\Phi)$ (or all stabilizer
overlaps inside $\mathrm{span}(\Phi)$) can prove $F_{\mathrm{fs}}(f)\ge2^{-o(s)}$". Under the
reading "a lower bound that is a function of these data", it is false, and the card itself
refutes it: by clause 3(b) and $F_{\mathrm{lin}}\le F_{\mathrm{fs}}$,
$h(G):=2^{-12\sqrt{s\log_2(2s)}}$ ($s$ = size of $G$) is a valid lower bound on $F_{\mathrm{fs}}(f)$
that depends on $G(\Phi)$ only through its size, and it is $2^{-o(s)}$ (likewise S4394(A),
$2^{-4\sqrt{s\log_2(2s)}}$, quoted in S40648). On $V_L$ this $h$ exceeds every in-span overlap
once $s$ is large, so "Gram-determined bound" and "in-span witness" are different classes.
The sentence is true only in the witness sense: no proof whose certificate is a stabilizer
state in $\mathrm{span}(\Phi)$ (equivalently, which lower-bounds the in-span fidelity
$\max_{\sigma\in\mathrm{span}(\Phi)\cap\mathrm{Stab}}|\langle\sigma,f\rangle|^2$) can give
$2^{-o(s)}$. That is what the computation proves, and it is the content to keep.

### Clause 2 (recomputed by hand)

Put $g=\overline{\omega_B}f$, $\omega_B=i^{q_B}$. Then $\langle\psi_{B,d},f\rangle=\hat g(d)$
(unitary Walsh–Hadamard). With $R(a)=\sum_x\bar g(x)g(x\oplus a)$,
$|\hat g(d)|^2=2^{-n}\sum_a(-1)^{d\cdot a}R(a)$ and Parseval gives
$\sum_d|\hat g(d)|^4=2^{-n}\sum_a|R(a)|^2=\mathbb E_a|R(a)|^2$.

Phase law: $(x\oplus a)_j=x_j+a_j-2a_jx_j$, so the diagonal term gives
$i^{b_{jj}(x_j-(x\oplus a)_j)}=i^{-b_{jj}a_j}(-1)^{b_{jj}a_jx_j}$ (the card's
$-a_j+2a_jx_j$), and each off-diagonal term gives $(-1)^{b_{jk}(a_jx_k+a_kx_j+a_ja_k)}$.
Thus $\omega_B(x)\overline{\omega_B(x\oplus a)}=c(a)(-1)^{(Ba)\cdot x}$, $|c(a)|=1$, and
$|R(a)|=|\sum_x\bar f(x)f(x\oplus a)(-1)^{(Ba)\cdot x}|=|\langle f|X^aZ^{Ba}|f\rangle|$
(since $(X^aZ^bf)(y)=(-1)^{b\cdot(y+a)}f(y\oplus a)$). Identity correct for every unit $f$, every $B$.

Sandwich: $\sum_d|\hat g(d)|^2=\|f\|^2=1$, so
$\max_d|\hat g(d)|^4\le\sum_d|\hat g(d)|^4\le\max_d|\hat g(d)|^2$; maximize over $B$ and use
$F_{\mathrm{fs}}(f)=\max_{B,d}|\hat g(d)|^2$. Both inequalities correct. Clause 2: Correct.

### Clause 3, definition and (a)

$F_{\mathrm{lin}}\le F_{\mathrm{fs}}$: $\chi_d\phi_j=\psi_{B_j,d'}$ is a full-support phase. Trivial.

Gauss law (direct, also S3505 with $J=[n]$): for $\omega=i^{q_B}$,
$|\mathbb E\omega\chi_d|^2=\mathbb E_a c(a)\mathbf 1[Ba=0]$ with $c$ a $\pm1$ character on
$\ker B$, so it is $2^{-\mathrm{rank}B}$ or $0$, and some $d$ makes the character trivial.
So $\max_d|\langle\chi_d\phi_j,1\rangle|^2=2^{-\mathrm{rank}B_j}$ and the displayed equality
$F_{\mathrm{lin}}(\Phi;1)=2^{-\min_j\mathrm{rank}B_j}$ is an identity; the hypothesis is just
$\min_j\mathrm{rank}B_j\ge R$.

$E_\infty(R)$ is well defined for integers $R\ge1$: $E'(w,w-R)$ needs $0\le w-R<w$, i.e.
$w\ge R\ge1$; tensoring with $|0\rangle$ shows $E'(w+1,w+1-R)\le E'(w,w-R)$, a nonincreasing
sequence of positive integers, so the limit exists and is attained. (The card defines
$E_\infty$ itself; S39561 only supplies $E'$.)

Forward direction: $H^{\otimes n}\phi_j$ has support of size $2^{\mathrm{rank}B_j}$ (flat
moduli $2^{-r}$ summing to 1), an affine flat of dimension $\ge R$, codimension $\le n-R$,
with $n\ge\mathrm{rank}B_j\ge R$. So $|0^n\rangle$ is in the span of $s$ such states and
$s\ge E'(n,n-R)\ge E_\infty(R)$ by monotonicity. Correct.

Converse: pick $n\ge d$ with $E'(n,n-d)=s$ (attained, see above); $|0^n\rangle=\sum c_i\sigma_i$,
$\dim\mathrm{supp}\,\sigma_i=r_i\ge d$. S2322(2) (given) gives $B$ with $\sum_i2^{t_i}\le2s-1$,
$t_i=\mathrm{codim}\,\mathrm{supp}(H^{\otimes n}D_B\sigma_i)$. $H^{\otimes n}D_B|0^n\rangle=|+^n\rangle$.
Each $\tau_i$ is a quadratic phase on a flat $x_i+W_i^\perp$ ($\dim W_i=t_i$); extending the phase
to a full-support $\tilde\phi_i$ and writing the flat indicator as $2^{-t_i}\sum_{w\in W_i}
(-1)^{w\cdot(x+x_i)}$ gives $r=\sum 2^{t_i}\le2s-1$ full-support phases $\chi_w\tilde\phi_i$, all
with matrix $\tilde B_i$, spanning $1$. Undoing $H^{\otimes n}$ ($H\chi_w=X^wH$), the support of
$D_B\sigma_i$ (size $2^{r_i}$) lies in a union of $2^{t_i}$ translates of
$\mathrm{supp}(H^{\otimes n}\tilde\phi_i)$ (size $2^{\mathrm{rank}\tilde B_i}$), so
$\mathrm{rank}\tilde B_i\ge r_i-t_i>d-\log_2(2s)$ since $2^{t_i}\le 2s-1$. Hence
$F_{\mathrm{lin}}(\widetilde\Phi;1)\le2^{-(d-\log_2(2s))}$. Correct (indeed with strict
inequality, and the choice of extension $\tilde\phi_i$ does not matter).

### Clause 3(b): the local invariant $\mathcal L_m$ (file 13, (3)(b) proof)

Single Pauli projection $Q_g$ on $\sigma\in\mathcal L_m$ (support $A=x_0+W$, codim $t$):
- $a\notin W$: $Q_g\sigma=\sigma/2$ on $A$ and $-g\sigma/2$ on $A+a$; the relative phase is
  $\eta^{e\cdot x}(-1)^{(e\cdot x)(r\cdot x)}$ times a linear character, $r=b+B_\sigma a$, and
  in $\mathbb Z_4$-quadratic form this shifts $B_\sigma$ by $er^T+re^T+c\,ee^T$, column space in
  $\mathrm{span}(e,r)$, rank $\le2$; codim drops to $t-1$. Checked.
- $a\in W$: $g\sigma=\eta(-1)^{r\cdot x}\sigma$ on $A$; $g^2=I$ forces $\eta^2(-1)^{r\cdot a}=1$, so
  $\eta\in\mu_4$. If $r\in W^\perp$ then $g\in\pm G_\sigma$. Else $\eta=\pm1$ halves the
  support (codim $t+1$, no rank change) and $\eta=\pm i$ multiplies by
  $i^{\pm(r\cdot x\bmod2)}$ up to a constant (shift $rr^T$, rank $\le1$). Checked.
So one nontrivial Pauli projection maps $\mathcal L_m\to\mathcal L_{m+1}$. Correct.

Code expansion: if $\sigma\in\mathcal C\cap\mathcal L_m$ then the stabilizer group of
$D_\sigma^\dagger\mathcal C$ lies in $\pm K$, $K=\langle X^W,Z^{W^\perp}\rangle$ Lagrangian; $K$
commutes with it, so $D_\sigma^\dagger\mathcal C$ is a sum of joint $K$-eigenlines
$|a+W,\chi_b\rangle$, and expanding each over $W^\perp$ gives $2^t$ full-support phases with
matrix exactly $B_\sigma$ (coefficients of modulus $2^{-t/2}$, $\ell_1$ cost $2^{t/2}$).
Correct. Note the rank bound of the output comes from the cluster member $\sigma\in\mathcal C$,
not from the state being projected.

### Clause 3(b): the recursion and the arithmetic

Dependence on S4271. The proof needs the *decomposition built by* S4271's proof, not only
its statement (S4271's statement says nothing about the matrices of the output phases). I
reconstructed that recursion (Sinha–Lovitz Lemmas 4.5–4.7 as transcribed in
`attacks/round31-argon/05-qup2-warning-sigma-clustering.md`, Properties 1–4 and the proof of
Theorem 2.2): at each level S2300(3) either gives a code $\mathcal C$ ($\dim\le(2s)^{4r}$)
containing $\ge r$ current states, and one writes $v=P_{\mathcal C}v+2\,\mathbb E_{g\in H_{\mathcal C}}Q_gv$
($\mathbb E_gg=P_{\mathcal C}$); $Q_g$ kills the cluster and applies ONE Pauli projection to each
other state; or the terminal branch expands each cluster code. So every final phase comes
from a code expansion relative to a state reached by at most (number of levels) single
Pauli projections, and the induction "combinations of $k$ states of $\mathcal L_m$ have a
full-support decomposition with $\ell_1^2\le2^mb_k\|v\|^2$ and all matrices in
$\mathcal L$-rank $\le2(m+\text{levels})$" goes through with $b_k=D+4b_{k-r}$ (factor 2 from
$2\mathbb E_g$, factor 2 from codim $+1$). The coset-character basis used for the expansion is
orthonormal with $\ell_1$ cost $2^{t/2}$ per vector, the same as Property 4, so S4271's
constants hold for this specific decomposition. Levels: $\le s-1$ for $r=1$, $\le\lfloor s/r\rfloor$
in general. Correct, but the card should say it uses the proof of S4271, not its statement.

Final step. $1=\langle f,f\rangle\le(\sum|\beta_\alpha|)\max_\alpha|\langle\psi_\alpha,f\rangle|$.
$\{\chi_d\phi_j\}_d$ is an orthonormal basis; $\bar\phi_j\psi_\alpha$ has $\mathbb F_2$ matrix
$B_{\psi_\alpha}+B_j$ (diagonal $-1\equiv1+2$ moves into the linear part), so by the Gauss law
$\psi_\alpha$ has $2^{r_\alpha}$ coefficients of modulus $2^{-r_\alpha/2}$ in that basis and
$|\langle\psi_\alpha,f\rangle|^2\le2^{r_\alpha}\max_d|\langle\chi_d\phi_j,f\rangle|^2$. Correct.

Arithmetic, $L=\log_2(2s)$:
- $s\le8L$ (includes $s=1$, where $F_{\mathrm{lin}}=1$): exponent $\le2s+2(s-1)<4s\le4\sqrt{8sL}
  =8\sqrt2\sqrt{sL}<12\sqrt{sL}$. Correct.
- $s>8L$: $r=\lceil\sqrt{s/(2L)}\rceil\ge3$, $\le s$. $\log_2\big((2s)^{4r}\tfrac{4^{\lfloor s/r\rfloor+1}-1}3\big)
  <4rL+2s/r+1\le(2\sqrt2\sqrt{sL}+4L)+2\sqrt2\sqrt{sL}+1$, and $4L<\sqrt2\sqrt{sL}\iff s>8L$; so
  $\le5\sqrt2\sqrt{sL}+1$. Rank term $2\lfloor s/r\rfloor\le2\sqrt{2sL}$. Total
  $7\sqrt2\sqrt{sL}+1<12\sqrt{sL}$ since $(12-7\sqrt2)\sqrt{sL}>2>1$. Correct.
All constants explicit, valid for every $n,s\ge1$: no hidden asymptotics. Clause 3(b): Correct.

## 3. Quantifier and asymptotic check

- Clause 1: exact formulas for every $L\ge1$; the inequalities $<2^{-s/2}$, $\le2^{1-s/2}$,
  $\ge\frac14$ hold for every $L\ge1$ (equality in the second at $L=1$). No $o(1)$ hidden.
  The only asymptotic phrase is "$2^{-o(s)}$" in the Thus sentence (see Section 2).
- Clause 2: exact, every $n$, unit $f$, $B$.
- Clause 3(a): $R$, $d$ integers $\ge1$; $E_\infty$ well defined and attained at finite $w$
  (checked). The converse bound may be vacuous for small $d$; still true.
- Clause 3(b): explicit constant, all $n,s\ge1$; both arithmetic cases checked.
- The file-13 phrase "$\gamma=\frac12+o(1)$" is not in the card. The S40648 Attempts line
  still says "$F_{\mathrm{fs}}>\frac12$" (the S40886 error); that is S40648's text, not this
  card's, but the coordinator may want to correct it to $\ge\frac14$.

## 4. Counterexample attempts

- Clause 1 at $L=1$ by hand: $n=i^{-1}\sigma$-type half-support state, in-span phase maximum
  $2^{-3}/2^{-1}=\frac14<\frac12$, $\sigma$ gives $1=2^{1-1}$, witness $\frac14$; true
  $F_{\mathrm{fs}}(n)=\frac12$. All as stated.
- Clause 2 at $n=1$, $f=|0\rangle$: for $B=0$, $\sum_d|\langle\psi_{0,d},f\rangle|^4=2\cdot\frac14=\frac12$;
  $E_f(0,0)=1$, $E_f(1,0)=|\langle0|X|0\rangle|^2=0$, mean $\frac12$. For $B=1$: same,
  $E_f(1,1)=0$. Identity holds; $F_{\mathrm{fs}}=\frac12$, $\frac14\le\frac12\le\frac12$.
- Clause 3(b): the only route to a counterexample would be a final phase whose matrix is
  far from every $B_j$; the $\mathcal L_m$ invariant rules this out (every case of a single
  Pauli projection checked, $\eta\in\mu_4$ forced by $g^2=I$).
- Thus sentence of clause 1, literal reading: counterexample $h\equiv2^{-12\sqrt{s\log_2(2s)}}$
  from clause 3(b) of this card (Section 2).

## 5. Summary

Clauses 2, 3(a), 3(b): Correct (3(b) uses the internal recursion of S4271's proof, which I
reconstructed and checked; the card should cite the proof, not the statement). Clause 1:
all formulas Correct ($\frac{2^{-L-2}}{1-2^{-L}}$, $\frac{2^{-L}}{1-2^{-L}}$, $\frac{1-2^{-L}}2$,
$\psi_L(x)=\chi_{e_L}B_L(x)\notin V_L$), and the S40886 error is properly fixed. The closing
"Thus" sentence does not follow as written: read as "no lower bound that is a function of
$G(\Phi)$ (or of the in-span overlaps) gives $2^{-o(s)}$", it is contradicted by clause 3(b)
itself, since $2^{-12\sqrt{s\log_2(2s)}}$ depends only on $s$ and is $2^{-o(s)}$. What is proved
is the witness form. Suggested successor wording: "Thus no argument that certifies
$F_{\mathrm{fs}}(f)$ by a stabilizer state inside $\mathrm{span}(\Phi)$ (i.e. lower-bounds
$\max_{\sigma\in\mathrm{span}(\Phi)\cap\mathrm{Stab}}|\langle\sigma,f\rangle|^2$) can give
$2^{-o(s)}$; here that maximum is $\le2^{1-s/2}$ while $F_{\mathrm{fs}}(f)\ge\frac14$."
If the coordinator reads the sentence in this witness sense already, the card is Correct
as it stands.

Verdict: Gap — clause 1, final "Thus" sentence: as written ("no lower bound using only $G(\Phi)$ or in-span overlaps can prove $2^{-o(s)}$") it is refuted by clause 3(b) ($2^{-12\sqrt{s\log_2(2s)}}$ depends only on $s$); only the in-span-witness version is proved. All formulas in clauses 1–3 are correct.
