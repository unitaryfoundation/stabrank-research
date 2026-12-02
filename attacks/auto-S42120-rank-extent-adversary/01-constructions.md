# 01. Constructions: rank $k$ with extent $k^{\omega(1)}$?

Target: card S42120 (is $S_{\rm opt}(k)\le Ak^C$?). This file looks for a NO answer.

Conventions. $\chi$ = stabilizer rank, $\xi$ = extent, $F(v)=\max_\phi|\langle\phi|v\rangle|^2/\|v\|^2$.
Dual bound: $\xi(v)\ge \|v\|^2/F(v)$.

## 0. Status of each candidate

No vector with $\xi/\|v\|^2\ge k^{\omega(1)}$ at rank $k$ was found. S42120 and S39565 stand.

| candidate | outcome | where |
|---|---|---|
| 1. growth gadget S41605/S41606 | fails, proved: ratio $\le2R+2$; family well-conditioned; residual has $F>\frac23$ ($>\frac13$), $\xi<6$ ($<12$) | Props 1.1-1.3 |
| 2. towers, nested near-dependencies | fails for product towers with independent ancillas (proved, polynomial); dependent ancillas and near-kernel steps reduce to postselection = original problem; any tower needs rank $\gtrsim j^2/\log j$ at gain $2^j$ (S2301) | Props 2.1-2.2 |
| 3. fs dictionary (S39404) | test bed gives only $k^{2.137}$ (proved, with S4532); lift fails because the witness is a stabilizer state, price exactly $2^{s_0}$ (proved); Gram-rigidity test proposed | Props 3.1-3.2 |
| calibration | $\mathcal S_{\rm opt}(k)\ge k^{0.830}$ from $|CCZ\rangle^{\otimes m}$ (cited facts) | Prop 4.1 |

No ids taken, no cards proposed: nothing here moves a card except possibly Prop 4.1 (a calibration remark
for the Evidence of S42120).

## 1. The growth gadget (S41605/S41606)

Source: `attacks/round64-spectral-point/10-short-relations.md`, Section 6. Notation there: on
each 2-flat $F_t=\{a_t,b_t,c_t,d_t\}$ of $\mathbb F_2^d$ ($n=2^{d-2}$ flats) the functions
$f_t=\delta_{a_t}+\delta_{b_t}+\delta_{c_t}-\delta_{d_t}$, $p_t=\delta_{a_t}-\delta_{b_t}$,
$p'_t=\delta_{a_t}-\delta_{c_t}$, and links $\ell_t=\delta_{d_t}-\delta_{a_{t+1}}$ ($t<n$). The span
$W$ is the hyperplane $\{w:\sum_x\lambda^0_xw_x=0\}$ with $\lambda^0=3^{t-1}(1,1,1,3)$ on $F_t$.

**Proposition 1.1 (orthonormal-frame cap). PROVED.** If $v$ lies in the span of $N$ mutually
orthogonal stabilizer states, then $\xi(v)\le N\|v\|^2$.

*Proof.* $v=\sum_{x\le N}c_x\phi_x$ with $\|c\|_2=\|v\|$, so $\xi(v)\le\|c\|_1^2\le N\|c\|_2^2$. $\square$

*Consequence.* Every vector built from the gadget of Proposition 6.1 (S41605) or 6.3 (S41606),
including the paddings $s\otimes\delta_0$ and $s\otimes\delta_y$ of Corollary 6.2 and item 2 after
Prop 6.3, lies in the span of the point masses on its support, $N\le 2R+2$ of them. So every such
vector has $\xi/\|v\|^2\le 2R+2$: **linear**, whatever its rank. The gadget is "commutative": all its
states are diagonal combinations of one orthonormal stabilizer basis. A superpolynomial adversary must
use states that do not fit in a polynomial-size orthonormal stabilizer frame.

**Proposition 1.2 (the gadget family is uniformly well-conditioned). PROVED.** Let
$\hat s_1,\dots,\hat s_R$ be the normalised functions of Prop 6.1 ($R=2^d-1$). Every $w\in W$ has
a unique expansion $w=\sum_ic_i\hat s_i$, and $\|c\|_2\le 10\|w\|_2$.

*Proof.* Write $w=\sum_t(\alpha_tf_t+\beta_tp_t+\gamma_tp'_t)+\sum_{t<n}\kappa_t\ell_t$, with
$\kappa_0=\kappa_n=0$. Reading off the entries on $F_t$:
$w_{b_t}=\alpha_t-\beta_t$, $w_{c_t}=\alpha_t-\gamma_t$, $w_{a_t}=\alpha_t+\beta_t+\gamma_t-\kappa_{t-1}$,
$w_{d_t}=-\alpha_t+\kappa_t$. Hence $\alpha_t=(w_{a_t}+w_{b_t}+w_{c_t}+\kappa_{t-1})/3$ and, with
$\sigma_t=w_{a_t}+w_{b_t}+w_{c_t}+3w_{d_t}$,
$$\kappa_t=\tfrac13(\sigma_t+\kappa_{t-1}),\qquad \kappa_t=\sum_{s\le t}3^{-(t-s+1)}\sigma_s .$$
The condition $\kappa_n=0$ is $\sum_s3^{s-1}\sigma_s=\sum_x\lambda^0_xw_x=0$, i.e. $w\in W$, so the
expansion exists and is unique. Weighted Cauchy-Schwarz with weights $3^{-j}$ ($\sum_{j\ge1}3^{-j}=\frac12$):
$|\kappa_t|^2\le\frac12\sum_{s\le t}3^{-(t-s+1)}|\sigma_s|^2$, so
$\sum_t|\kappa_t|^2\le\frac14\sum_s|\sigma_s|^2\le\frac14\cdot12\|w\|^2=3\|w\|^2$ (as
$|\sigma_s|^2\le12\|w|_{F_s}\|^2$). Cauchy-Schwarz on four terms gives
$\sum_t|\alpha_t|^2\le\frac49\sum_t(\|w|_{F_t}\|^2+|\kappa_{t-1}|^2)\le\frac{16}9\|w\|^2$, and
$\beta_t=\alpha_t-w_{b_t}$, $\gamma_t=\alpha_t-w_{c_t}$ give $\sum_t(|\beta_t|^2+|\gamma_t|^2)\le(4\cdot\frac{16}9+2)\|w\|^2=\frac{82}9\|w\|^2$.
The normalising factors are $\|f_t\|=2$, $\|p_t\|=\|p'_t\|=\|\ell_t\|=\sqrt2$, so in units of $\|w\|^2$:
$\|c\|_2^2\le4\cdot\frac{16}9+2\cdot\frac{82}9+2\cdot3=\frac{282}9<32$, and $\sqrt{32}<10$. $\square$

So **the family itself has no near-dependency**: $\|\sum_ic_i\hat s_i\|\ge\|c\|/10$. The growth by
$3$ per flat is a property of the annihilator $\lambda^0$ (the dual, $\ell_1$/$\ell_\infty$ side), not
of the synthesis map. A near-dependency only appears after adjoining a vector outside $W$.

**Proposition 1.3 (the residual is cheap). PROVED.** (a) In Prop 6.1, $\delta_{a_1}=g+r$ with
$g\in W$ the $\ell_2$-nearest point, $r=\lambda^0/\|\lambda^0\|_2^2$, $\|r\|=\|\lambda^0\|_2^{-1}<3^{-n}$,
and the coefficients of $g$ satisfy $\|c\|_2\le10$. The normalised residual $\hat r=\lambda^0/\|\lambda^0\|_2$ has
$$F(\hat r)\ge|\langle\delta_{d_n}|\hat r\rangle|^2>\tfrac23,\qquad \xi(\hat r)\le\frac{\|\lambda^0\|_1^2}{\|\lambda^0\|_2^2}=6\,\frac{3^n-1}{3^n+1}<6 .$$
(b) In Prop 6.3 (target $\tau_d$) the residual of the $\ell_2$ projection is a multiple of
$\overline{\lambda^0}$, with $F>\frac13$ (point $d_{n/2}$) and $\xi<12$.

*Proof.* $W=\{\overline{\lambda^0}\}^\perp$ and $\lambda^0$ is real in (a), so the projection residual of any
$z$ is $\langle\hat\lambda,z\rangle\hat\lambda$; for $z=\delta_{a_1}$ it is $\lambda^0/\|\lambda^0\|_2^2$.
$\|\lambda^0\|_2^2=\sum_{t\le n}(3\cdot9^{t-1}+9^t)=\frac43\sum_t9^t=\frac32(9^n-1)$ and the top entry is
$3^n$, giving $F>9^n/(\frac32\cdot9^n)=\frac23$. $\|\lambda^0\|_1=3^{n+1}-3$, and the computational-basis
decomposition gives the bound on $\xi$. Coefficients of $g$: Prop 1.2 with $\|g\|\le1$. (b) Same, with
$|\lambda^0_x|$ as in Prop 6.3: $\|\lambda^0\|_2^2=3(9^{n/2}-1)$, top entry $3^{n/2}$,
$\|\lambda^0\|_1=2(3^{n/2+1}-3)$, so $\xi\le12(3^{n/2}-1)/(3^{n/2}+1)$. $\square$

**Why it is cheap (one line).** Geometric growth puts a constant fraction of the $\ell_2$ mass of the
annihilator on the last flat, so the residual correlates with one point mass; and the whole construction
sits in one orthonormal stabilizer basis (Prop 1.1). Both features are forced by the gadget's design
("one function per point, four per factor 3"), and the open question of S41606 (growth with
$R\ll2^d$ functions) is exactly the non-commutative regime that Prop 1.1 does not cover.
Outcome for candidate 1: **fails, proved** (ratio $\le2R+2$; residual ratio $<6$, resp. $<12$).

## 2. Towers / nested near-dependencies

Write $\rho(v)=\xi(v)/\|v\|^2$ and $\|v\|_{ST}=\sqrt{\xi(v)}$ (a norm). A tower is a sequence $v_j$ with
known ranks; we ask how $\rho(v_j)$ can grow against $\chi(v_j)$.

**Proposition 2.1 (the profile any tower must have). PROVED (from S2301).** If $\chi(v_j)\le k_j$ and
$\rho(v_j)\ge2^{j}$, then $k_j\ge j^2/(144\log_2(2k_j))$. In particular a tower whose rank grows by
$O(1)$, or by $O(j^{1-\epsilon})$, per factor-2 gain in $\rho$ does not exist; rank increments of order
$j$ per doubling (total rank about $j^2$, extent $2^j$) would be extremal for S2301 and refute S39565.

*Proof.* S2301(3): $2^j\le\rho(v_j)\le2^{12\sqrt{k_j\log_2(2k_j)}}$. Square. $\square$

So "rank $+\mathrm{poly}(j)$, extent $\times$ const" is only possible with increments at least about
$j/\log j$; the tower must spend more terms at each level than at the previous one.

**Proposition 2.2 (towers with independent ancillas are polynomial). PROVED.** Fix stabilizer states
$a_1,\dots,a_r$ on $b$ qubits, linearly independent, with Gram matrix $G_a\succeq g\,I$, $g>0$. Let
$v_{j+1}=\sum_{i\le r}(C_{i,j}v_j)\otimes a_i$ with arbitrary Clifford unitaries $C_{i,j}$. Then
$\chi(v_J)\le K_J:=r^J\chi(v_0)$ and $\rho(v_{j+1})\le\frac rg\rho(v_j)$, hence
$$\rho(v_J)\le\rho(v_0)\Big(\frac{K_J}{\chi(v_0)}\Big)^{1+\log(1/g)/\log r},$$
a polynomial lower bound on $\mathcal S_{\rm opt}(K_J)$ at best.
For $v_{j+1}=v_j\otimes a+(Cv_j)\otimes b$ ($a\ne b$ up to phase): $g\ge1-\frac1{\sqrt2}$, factor $\le6.83$
per doubling of rank, $\rho\le\rho_0(\chi/\chi_0)^{2.78}$.

*Proof.* Rank: each term of a decomposition of $v_j$ yields $r$ terms. Extent: $\|\cdot\|_{ST}$ is a
norm invariant under Cliffords and under $\otimes a_i$ (a dual witness $w$ of $v$ gives the witness
$w\otimes a_i$, because $(I\otimes\langle a_i|)\phi$ is a stabilizer state times a scalar of modulus
at most 1), so $\|v_{j+1}\|_{ST}\le r\|v_j\|_{ST}$. Norm: with $x_i=C_{i,j}v_j$ and $X_{ik}=\langle x_i|x_k\rangle$,
$\|v_{j+1}\|^2=\sum_{ik}X_{ik}(G_a)_{ik}=\mathrm{tr}(X\overline{G_a})\ge g\,\mathrm{tr}X=gr\|v_j\|^2$, both
matrices being PSD and $\overline{G_a}\succeq gI$. So $\rho_{j+1}\le r^2\xi_j/(gr\|v_j\|^2)$. For two
distinct stabilizer states $|\langle a|b\rangle|\le2^{-1/2}$, so $g=1-|\langle a|b\rangle|\ge1-2^{-1/2}$. $\square$

**Reduction for dependent ancillas (PROVED, elementary).** If the $a_i$ are dependent, expand them in an
orthonormal basis $e_1..e_D$ of their span, $a_i=\sum_\beta A_{\beta i}e_\beta$: then
$v_{j+1}=\sum_\beta\big(\sum_iA_{\beta i}C_{i,j}v_j\big)\otimes e_\beta$, and the norm loss comes only from
near-dependencies among the Clifford images $C_{i,j}v_j$ along the relation space $\ker A$. So every
"product" tower reduces to towers of the form $v_{j+1}=\sum_i\alpha_iC_iv_j$ (no ancilla), where gain needs
$v_j$ to be nearly annihilated by the Clifford combination $A_j=\sum_i\alpha_iC_i$.

**Near-kernel towers (heuristic, with one proved step).** For $A_j=\sum_i\alpha_iC_i$ with
$\|Av\|\le\epsilon\|v\|$, write $v=v_0+v_\perp$ with $v_0\in\ker A_j$; then $A_jv=A_jv_\perp$, so
$\|A_jv\|\ge\sigma_{\min}^{+}(A_j)\|v_\perp\|$ and the gain is bounded by
$(\sum|\alpha_i|)^2\|v\|^2/(\sigma^{+2}_{\min}\|v_\perp\|^2)$: it equals the gain of the *projection*
$v\mapsto v_\perp$ up to constants. Example: $A=\sqrt2I-(X_1+Y_1)$ kills $|h\rangle\otimes\mathbb C^{2^{n-1}}$,
$|h\rangle$ the $+1$ eigenvector of $(X+Y)/\sqrt2$, acts as $2\sqrt2$ on the rest, and
$v_\perp=|h^\perp\rangle\otimes\langle h^\perp|_1v$. For a unit single-qubit functional
$\langle\mu|=\alpha\langle0|+\beta\langle1|$ and a stabilizer state $\phi$: either $\phi=|s\rangle\otimes\phi'$ and
$\langle\mu|_1\phi=\langle\mu|s\rangle\phi'$, or $\phi=(|0\rangle\phi_0+|1\rangle\phi_1)/\sqrt2$ with orthogonal
stabilizer $\phi_0,\phi_1$ and $\langle\mu|_1\phi=(\alpha\phi_0+\beta\phi_1)/\sqrt2$. Hence (PROVED)
$\|\langle\mu|_1\phi\|_{ST}\le1$, so $\xi(\langle\mu|_1v)\le\xi(v)$, and $\chi(\langle\mu|_1v)\le2\chi(v)$, with
$\chi(\langle\mu|_1v)\le\chi(v)$ when $\mu$ is a stabilizer functional. A near-kernel tower is therefore a
*postselection* $v_J=\langle\mu_J|\cdots\langle\mu_1|v_0$: with stabilizer $\mu_j$ it is not a new mechanism
($\mathcal S_{\rm opt}$ is already a sup over all $n$, and $\langle s|v_0$ is one more vector of rank
$\le\chi(v_0)$), and with magic $\mu_j$ the rank bound doubles per step, so it is a product tower again,
polynomial unless the norm loss per step tends to $0$, which is the original problem for $v_0$.

**Nested near-dependencies, dual form.** For $r_{j+1}=r_j-u_j$ with $\chi(u_j)\le m_j$, the lower bound on
$\rho(r_J)$ must come from a witness. By LP duality (README of `auto-S39565-dual-witness`),
$\mathcal S_{\rm opt}(k)=\sup\{\mathrm{cap}_V(\psi)/F(\psi)\}$ over unit $\psi$ and $k$-dimensional stabilizer
spans $V$, $\mathrm{cap}_V(\psi)=\|P_V\psi\|^2$. So the telescoping is irrelevant: one needs a low-fidelity
$\psi$ and a span of $k$ stabilizer states capturing $k^{\omega(1)}F(\psi)$ of it. The obstruction met by every
concrete tower above: the only known way to multiply $1/F$ by a constant is to tensor on a fresh magic factor,
and capture of $\psi\otimes\psi'$ by spans is (conjecturally, SA$_T$ S41673) at most the product of captures,
so rank multiplies. Outcome for candidate 2: **fails for all product and near-kernel recursions (proved)**;
non-product spans capturing a product state superadditively are the open core (= SA$_T$).

## 3. Restricted dictionaries (full-support phase states, S39404)

$\mathcal P_{\rm fs}$ = full-support stabilizer states on $l$ qubits ($2^{-l/2}i^{q(x)}$, $q$ a $\mathbb Z_4$
quadratic form), $\mathrm{fs}(v)$ = least number of them spanning $v$, $\xi_{\rm fs}$ = extent over $\mathcal P_{\rm fs}$.
Known (S39404 Description): $\frac{l^2}{288\log_2l+O(1)}\le\mathrm{fs}(|0^l\rangle)\le7^{\lceil l/6\rceil}$ (S2303(3), S4532).

**Proposition 3.1 (the test bed is superlinear but polynomial). PROVED (given S4532).** $\xi_{\rm fs}(|0^l\rangle)=2^l$.
Hence the restricted optimum $\mathcal S^{\rm fs}(k)=\sup\{\xi_{\rm fs}(v)/\|v\|^2:\mathrm{fs}(v)\le k\}$ satisfies
$\mathcal S^{\rm fs}(7^j)\ge64^j$, i.e. $\mathcal S^{\rm fs}(k)\ge k^{\log 64/\log 7}=k^{2.137}$ along $k=7^j$.

*Proof.* Every $g\in\mathcal P_{\rm fs}$ has $|\langle0^l|g\rangle|=2^{-l/2}$, so $w=2^{l/2}|0^l\rangle$ is a dual witness
for $\mathcal P_{\rm fs}$ with $\langle w|0^l\rangle=2^{l/2}$: $\xi_{\rm fs}\ge2^l$. The Walsh expansion
$|0^l\rangle=2^{-l/2}\sum_yH^{\otimes l}|y\rangle$ has $\|c\|_1=2^{l/2}$. Take $l=6j$ and S4532. $\square$

A superpolynomial lower bound for $\mathcal S^{\rm fs}$ from the delta would need $\mathrm{fs}(|0^l\rangle)=2^{o(l)}$,
which is open; S39404 conjectures the other direction and nothing refutes $\mathrm{fs}(|0^l\rangle)\ge2^{l/C}$.
So even in the test bed the known pattern gives a polynomial ($k^{2.137}$), not $k^{\omega(1)}$.

**Proposition 3.2 (the lift loses exactly the witness). PROVED.** (a) For every $l$-qubit $v$,
$\xi(v)\le\xi_{\rm fs}(v)\le2^l\xi(v)$, and the delta attains the right end. (b) The fs witness
$w=2^{l/2}|0^l\rangle$ has full dual norm $\max_\phi|\langle w|\phi\rangle|=2^{l/2}$, attained by
$\phi=|0^l\rangle$; on a stabilizer state with support an affine space of dimension $s$ through $0$ it is
$2^{(l-s)/2}$. (c) Over the dictionary $\mathcal P_{\ge s_0}$ of stabilizer states with support dimension
$\ge s_0$, $\xi_{\ge s_0}(|0^l\rangle)=2^{s_0}$. Each support dimension allowed below $l$ halves the price.

*Proof.* (a) A stabilizer state with support $a+U$, $\dim U=s$, is $2^{-s/2}1_{a+U}(x)i^{q(x)}$ with $q$ extendable
to a $\mathbb Z_4$ quadratic form on $\mathbb F_2^l$, and $1_{a+U}=2^{s-l}\sum_{y\in U^\perp}(-1)^{y\cdot(x+a)}$. Each
$(-1)^{y\cdot x}i^{q(x)}$ is $2^{l/2}$ times an fs state, so the $\ell_1$ cost is $2^{-s/2}2^{s-l}2^{l-s}2^{l/2}=2^{(l-s)/2}\le2^{l/2}$;
substitute into an optimal decomposition of $v$. (b) Direct. (c) Lower bound: $|\langle0^l|\phi\rangle|\le2^{-s/2}\le2^{-s_0/2}$
on $\mathcal P_{\ge s_0}$, so $w=2^{s_0/2}|0^l\rangle$ is a witness with $\langle w|0^l\rangle=2^{s_0/2}$. Upper bound:
$|0^l\rangle=2^{-s_0/2}\sum_{y\in\mathbb F_2^{s_0}}|0^{l-s_0}\rangle\otimes H^{\otimes s_0}|y\rangle$, terms of support dimension $s_0$. $\square$

**What a lift needs (heuristic).** The fs gain is carried by a witness that is a scaled stabilizer state, and
Prop 3.2(c) shows it is destroyed smoothly as small supports are admitted. In the full dictionary the delta is
free, so a lift must replace it by a vector $v'$ that keeps the fs near-dependency but moves the residual off
every stabilizer state. One concrete form, not tested: *Gram-isometric relabelling*. If
$|0^l\rangle=\sum_{i\le s}c_ig_i$ with $g_i\in\mathcal P_{\rm fs}$ and $h_1..h_s$ are stabilizer states (any $n$) with
$\langle h_i|h_k\rangle=\langle g_i|g_k\rangle$, then $v'=\sum c_ih_i$ is a unit vector of rank $\le s$ with
$|\langle h_i|v'\rangle|=2^{-l/2}$ for every $i$ (PROVED: $\langle h_i|v'\rangle=\sum_kc_k\langle g_i|g_k\rangle=\langle g_i|0^l\rangle$).
So no term of its decomposition correlates with it; whether some other stabilizer state does is the whole
question, and only $\xi(v')\ge1/F(v')$ is available. If every family of stabilizer states with
a given Gram matrix is the image of every other under a Clifford isometry with ancillas ("Gram rigidity",
open, a cheap computation for $s=7$, $l=6$), the relabelled $v'$ is a Clifford image of $|0^l\rangle\otimes$ ancilla and
the route is dead; a failure of Gram rigidity on the S4532 family would give an explicit candidate. The fs
decomposition must anyway be ill-conditioned: $\|c\|_1\ge2^{l/2}$ with $s$ terms forces $\|c\|_2\ge2^{l/2}/\sqrt s$.
Outcome for candidate 3: **fails as stated (proved: the delta is a stabilizer state and the gain is exactly the
excluded small supports)**; the test bed itself only gives $k^{2.137}$; Gram rigidity is the test to run next.

## 4. Calibration: a better polynomial lower bound

**Proposition 4.1 ($\mathcal S_{\rm opt}(k)\ge k^{\log_2(16/9)}=k^{0.830}$ along $k=2^m$). PROVED modulo two cited facts.**
Let $|CCZ\rangle=CCZ|{+}{+}{+}\rangle$. Then $\chi(|CCZ\rangle^{\otimes m})\le2^m$ and $\xi(|CCZ\rangle^{\otimes m})=(16/9)^m$.

*Proof.* $(-1)^{x_1x_2x_3}=1-2[x=111]$ gives $|CCZ\rangle=|{+}{+}{+}\rangle-\frac1{\sqrt2}|111\rangle$, rank 2, so the
$m$-fold product has rank $\le2^m$. Cited (Bravyi, Browne, Calpin, Campbell, Gosset, Howard, Quantum 3, 181 (2019)):
$\xi(|CCZ\rangle)=1/F(|CCZ\rangle)=16/9$ (here $F\ge|\langle{+}{+}{+}|CCZ\rangle|^2=(3/4)^2$), and the extent is multiplicative
on products of states of at most three qubits. $\square$

This beats the $k^{0.576}$ of $T^{\otimes m}$ quoted in the brief. It is still a product family, so only polynomial; it
says the constant $C$ in S42120, if it exists, is at least $0.83$ (larger if $\chi(|CCZ\rangle^{\otimes m})<2^m$).
Products of a single rank-$k_0$ state with multiplicative extent give exponent $\log\xi/\log k_0\le\log_2(2^{k_0}-1)/\log_2k_0$,
so S42120 (polynomial) is equivalent, on product families, to a uniform bound on $\log\xi(v)/\log\chi(v)$. Cheap
computation suggested: maximise $\xi$ over the rank-2 family $\alpha|0^d\rangle+\beta|{+}^d\rangle$ (every rank-2 vector is a
Clifford image of one of these tensored with a stabilizer state), $d\le4$; any value above 2 is the first known vector
with $\xi>\chi$ in the full dictionary among those checked here.

## Summary

No superpolynomial family found; S42120, S39565 untouched. Side result: $|CCZ\rangle^{\otimes m}$ gives $\mathcal S_{\rm opt}(k)\ge k^{0.830}$ (Prop 4.1).
1. Growth gadget: fails, proved. It lives in one orthonormal stabilizer basis on $N\le2R+2$ points, so
   $\xi/\|v\|^2\le N$ (Prop 1.1); the family is uniformly well-conditioned, $\|c\|_2\le10\|w\|$ (Prop 1.2); the
   exponential growth is in the annihilator, and the normalised residual is $\lambda^0/\|\lambda^0\|$, with fidelity $>\frac23$
   with one point mass (top of the chain) and $\xi<6$ ($>\frac13$, $<12$ for S41606) (Prop 1.3).
2. Towers: S2301 forces rank $\gtrsim j^2/\log j$ at gain $2^j$ (Prop 2.1). Product towers
   $\sum_i(C_iv)\otimes a_i$ with independent $a_i$ gain at most $r/g$ per $\times r$ in rank, so polynomial
   (e.g. $v\otimes a+Cv\otimes b$: exponent $\le2.78$) (Prop 2.2). Dependent ancillas reduce to near-kernels of Clifford
   combinations, i.e. single-qubit postselections, which either keep rank (stabilizer functional, nothing new) or double it.
3. fs dictionary: $\xi_{\rm fs}(|0^l\rangle)=2^l$ gives $\mathcal S^{\rm fs}(k)\ge k^{2.137}$ only (Prop 3.1); in the full
   dictionary the price is exactly $2^{s_0}$, $s_0$ the least admitted support dimension (Prop 3.2), so the lift dies.
   Untested idea: Gram-isometric relabelling of the S4532 decomposition (needs "Gram rigidity" to fail).
