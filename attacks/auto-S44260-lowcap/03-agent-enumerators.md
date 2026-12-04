# Agent 03: weight enumerators at an 8th root of unity (LOWCAP, S44260)

Target: Conjecture LOWCAP (S44260). Method: weight enumerators $W_w(z)=\sum_x \overline{w(x)} z^{|x|}$ evaluated at $\omega=e^{i\pi/4}$.

## 1. Prior art

Read: S44260, S43700, S43701, S43703, S42040 (deprecated, superseded by S4550; proof pointer
`attacks/auto-S41673-three-dim-spans/01-three-dim.md`, Lemma C), S41670, S42043, S43861, the object index
`ledger/objects/object-S0040--capture.md`, `attacks/auto-S42940-symmetric-capture/README.md` sections 01-03,
`attacks/round15-symmetric/README.md` (via search), and the hand-backs of 01 and 02 in this directory.
Search terms (cards): "Dicke profile", "mod 4", "mod-4", "symmetric stabilizer", "weight enumerator",
"MacWilliams", "Gleason", "Krawtchouk", "Gauss sum". Findings:

1. **Symmetric stabilizer states (round 15, S1664, S1661, S43700 at $J=0$).** For $n\ge3$ there are exactly 18
   $S_n$-invariant stabilizer rays: 8 full-support $i^{c|x|}(-1)^{d\binom{|x|}2}$, 4 on even/odd weights, 4 GHZ
   $|0^n\rangle+\lambda|1^n\rangle$ ($\lambda^4=1$), and $|0^n\rangle,|1^n\rangle$. Their amplitudes depend only on $|x|\bmod4$ in the
   interior $1\le|x|\le n-1$; they span $V_n$ with $\dim V_n=\min(n+1,6)$, and $T^{\otimes n}\in V_n$ iff $n\le5$.
   S4488 and S4495 are the "mod-4 wall" for near-symmetric terms and low-defect phases.
2. **Projection to $\mathrm{Sym}^n$ (S43701, S43700, S43703).** For a permutation-invariant $W$, $P_Wv\in W\cap\mathrm{Sym}^n$
   (Lemma 2 of the symmetric-capture README); for one orbit, $W\cap\mathrm{Sym}^n=\mathbb C\,\Pi_{\rm sym}s$, and S43701 proves
   $\mathrm{cap}\le2^{24}d^9F^n$ on single orbit spans. S43700: a stabilizer state in $\bigoplus_{j\le J}E_j$ (total spin
   $\ge n/2-J$) is a Pauli-basis GHZ block on all but $8J$ qubits ($J\le n/64$). S43703: the orbit weight
   $d\|\Pi_{\rm sym}s\|^2$ can drop below 1. **Nothing is carded for sums of several orbits or for general lists.**
3. **Code capture as a Pauli weight enumerator (S42040 description, S4550).** $\|P_Cv\|^2\le F^{n-D}$; equivalently the
   signed $\{I,X,Y\}$ weight enumerator of a rank-$r$ group is $\le(1+2^{-1/2})^r$. This is the Pauli-side enumerator;
   the Hamming-weight enumerator of the amplitudes (this file) is its symmetric-sector dual.
4. **Restricted classes already settled for LOWCAP:** block-local lists (S43861, S43901, also at mass $2^{-\eta n}$),
   few quadratic classes (S44940, see 02 Sec. 1), $\{+,+i\}$ products (S41670), sector-admissible product spans
   (S42043, S42045), single orbit spans (S43701).
5. **Weight enumerators / MacWilliams / Gleason** occur in the ledger only as Krawtchouk tooling (S2563, S2564,
   S4110, S3480, S2569) and in the code-capture cards; no card states a constraint on the Hamming-weight
   enumerators of stabilizer states, and no card uses the coherent-state (Majorana/Husimi) picture below.

Notation. $F=\cos^2\frac\pi8$, $\beta=\log_2\frac1F\approx0.22845$, $\omega=e^{i\pi/4}$, $\Pi=\Pi_{\rm sym}$, $v=|T\rangle^{\otimes n}$.
States are written $|w\rangle=\sum_xw(x)|x\rangle$ (unnormalised allowed). $D_k=\binom nk^{-1/2}\sum_{|x|=k}|x\rangle$ (Dicke),
$D^\sigma_k$ the same in the eigenbasis $\{|0_\sigma\rangle,|1_\sigma\rangle\}$ of $\sigma\in\{X,Y,Z\}$. $E_j$ = total-spin-$(\frac n2-j)$
isotypic component; the *defect* $J(w)$ is the largest $j$ with $P_{E_j}w\ne0$. $\mathrm{cap}_V(h)=\|P_Vh\|^2$.

## 2. Structure of $\mathcal W_n$

**Lemma 2.1 (dictionary; complete).** For $z\in\mathbb C$ put $v_z=\big((|0\rangle+z|1\rangle)/\sqrt{1+|z|^2}\big)^{\otimes n}$ (spin-coherent
states; $v=v_\omega$, $v_\theta=v_{e^{i\theta}}$). For every $w$, with $a_k=\sum_{|x|=k}\overline{w(x)}=\binom nk^{1/2}\langle w|D_k\rangle$ and $W_w(z)=\sum_ka_kz^k$:
(a) $\langle w|v_z\rangle=(1+|z|^2)^{-n/2}W_w(z)$, so $W_w=W_{\Pi w}$ and $\langle w|v_z\rangle=\langle\Pi w|v_z\rangle$;
(b) $Q_V(z):=\mathrm{cap}_V(v_z)=\langle v_z|P_V|v_z\rangle=\max_{w\in V}|W_w(z)|^2/(\|w\|^2(1+|z|^2)^n)$ is the Husimi function of $P_V$,
and $\int_{S^2}Q_V\,d\mu=\mathrm{tr}(P_V\Pi)/(n+1)\le\min(\dim V,n+1)/(n+1)$ ($\mu$ the normalised area);
(c) $W_w(\omega)=\sum_{r\in\mathbb Z_8}\omega^rb_r$ with $b_r=\sum_{|x|\equiv r\,(8)}\overline{w(x)}$.
*Proof.* (a) $\langle x|v_z\rangle=z^{|x|}(1+|z|^2)^{-n/2}$. (b) First form is the definition of $P_V$; the integral is the
coherent-state resolution $(n+1)\int|v_z\rangle\langle v_z|d\mu=\Pi$. (c) $\omega^8=1$. $\square$
The six stabilizer points of the sphere are $z\in\{0,\infty,\pm1,\pm i\}$; $v$ sits at $z=\omega$, midway between $+$ and $+i$.

**Proposition 2.2 (no linear constraint; the norm is the whole problem; complete).**
(a) $\mathrm{span}\{W_s:s\text{ stabilizer}\}=\mathbb C[z]_{\le n}$, since $W_{|x\rangle}=z^{|x|}$. So no linear identity, vanishing
pattern or mod-8 periodicity holds for all $W_s$; in particular none holds on $\{W_w:w\in V\}$ for every stabilizer span.
(b) $V_0=\mathrm{span}\{|1^k0^{n-k}\rangle:0\le k\le n\}$ has $\Pi V_0=\mathrm{Sym}^n\ni v$ but $\mathrm{cap}_{V_0}(v)=(n+1)2^{-n}$.
*Proof.* (b) $\Pi|1^k0^{n-k}\rangle=\binom nk^{-1/2}D_k$; the $n+1$ basis states are orthonormal with overlap $2^{-n/2}$ each. $\square$
Consequence: a bound on $\mathrm{cap}_V(v)$ that sees $V$ only through $\Pi V$ (equivalently through the set of
enumerators $\{W_w\}$, without the $\ell^2$ norms $\|w\|$) is trivial (equal to $1$) already at length $n+1$.

**Proposition 2.3 (single values: Hamming enumerator at $\omega$ = Pauli enumerator at $2^{-1/2}$; complete).**
Let $s$ be a normalised stabilizer state with signed stabilizer group $G$ (elements $\pm P$, $P$ a Hermitian Pauli string).
(a) At the four stabilizer points, $|W_s(i^j)|^2=2^n|\langle s|v_{i^j}\rangle|^2\in\{0\}\cup\{2^{n-k}:0\le k\le n\}$.
(b) $|W_s(\omega)|^2=\mathcal E_G:=\sum_{g=\pm P\in G,\ P\in\{I,X,Y\}^n}\pm2^{-\mathrm{wt}(P)/2}$, and $\mathcal E_G\le(1+2^{-1/2})^n=(2F)^n$ (S4550).
*Proof.* (a) overlap of two stabilizer states. (b) $|s\rangle\langle s|=2^{-n}\sum_{g\in G}g$ and $\langle T|P|T\rangle=1,2^{-1/2},2^{-1/2},0$ for
$P=I,X,Y,Z$; multiply by $2^n$ using (a) of Lemma 2.1. The bound is S4550 with $\ell=n$. $\square$
So $|W_s(\omega)|^2\in\mathbb Z[2^{-1/2}]$; the Hamming-weight enumerator at the 8th root and the Z-free Pauli enumerator
of S42040 are the same number. The constraint every $W_s$ satisfies is the *normed* bound $|W_s(\omega)|^2\le(2F)^n\|s\|^2$;
for spans it does not pass to combinations except through the extent (Section 3).

**Proposition 2.4 (mod-8 reduction to the third weight bit; complete).** For $r\in\mathbb Z_4$ let
$u_r=\sum_{|x|\equiv r\,(4)}(-1)^{\lfloor|x|/4\rfloor}|x\rangle$, $N_r=\|u_r\|^2=2^{n-2}+O(2^{n/2})$, $\hat u_r=u_r/\sqrt{N_r}$, and $S$ the phase gate. Then
$v=2^{-n/2}\sum_r\omega^ru_r$ and for every subspace $V$
$$\mathrm{cap}_V(v)\le\sum_{r\in\mathbb Z_4}\mathrm{cap}_V(\hat u_r),\qquad \mathrm{cap}_V(\hat u_r)\le\frac{2^n}{4N_r}\sum_{j=0}^3\mathrm{cap}_{S^{-j\otimes n}V}(v).$$
*Proof.* $\omega^{|x|}=\omega^r(-1)^{\lfloor|x|/4\rfloor}$ for $|x|\equiv r\ (4)$ gives the expansion; then
$|\langle w|v\rangle|\le2^{-n/2}\sum_r\sqrt{N_r}|\langle w|\hat u_r\rangle|$ and Cauchy-Schwarz with $\sum_rN_r=2^n$. Next
$\mathbf 1_{|x|\equiv r(4)}=\frac14\sum_ji^{-jr}i^{j|x|}$, so $\omega^ru_r=\frac{2^{n/2}}4\sum_ji^{-jr}S^{j\otimes n}v$; hence
$|\langle w|u_r\rangle|^2\le\frac{2^n}{16}\cdot4\sum_j|\langle S^{-j\otimes n}w|v\rangle|^2$; divide by $N_r\|w\|^2$. $N_r=\frac14\sum_ji^{-jr}(1+i^j)^n$. $\square$
Since $S^{-j\otimes n}V$ is a stabilizer span of the same length, **LOWCAP for $v$ is equivalent (factor $4+o(1)$ in
capture, same length) to LOWCAP for the four symmetric vectors $\hat u_r$**, which carry exactly the bit
$\lfloor|x|/4\rfloor\bmod2$ that the symmetric stabilizer states cannot see (Sec. 1 item 1). This is the symmetric-sector
form of 02 Prop. 3.1 ($f=P(-1)^{e_4}$, $e_4\equiv\lfloor|x|/4\rfloor$ by Lucas).

## 3. Capture as an extremal problem

### 3.1 Exact form

For a list $s_1,\dots,s_d$ with Gram matrix $G$ and $\beta_i=\langle s_i|v\rangle=2^{-n/2}W_{s_i}(\omega)$ (Lemma 2.1),
$$\mathrm{cap}_V(v)=\beta^*G^+\beta,\qquad \mathrm{cap}_V(v)^{-1}=\min\{\|w\|^2:\ w\in V,\ W_w(\omega)=2^{n/2}\}.$$
(Standard: $P_Vv=\sum_i c_is_i$ with $Gc=\beta$, and the second is the dual minimum-norm form.) So in enumerator
language LOWCAP says: **every $w$ in a span of $n^{2+\epsilon}$ stabilizer states whose weight enumerator takes the value
$2^{n/2}$ at $\omega$ has $\|w\|^2\ge2^{\eta n}$.** The enumerator data $\beta$ is $d$ numbers bounded by $F^{n/2}$ each (Prop. 2.3);
all the difficulty is in $G^+$, i.e. in the norm, as Prop. 2.2(b) already shows.

### 3.2 Interpolation from the stabilizer points carries no information

**Proposition 3.1 (complete).** Let $g_4=(|0000\rangle-|1111\rangle)/\sqrt2$ (a GHZ stabilizer state) and $s=g_4\otimes|{+}\rangle^{\otimes(n-4)}$.
Then $W_s(z)=2^{-(n-3)/2}\,(1-z^4)\,(1+z)^{n-4}$ vanishes at all four stabilizer points $z\in\{\pm1,\pm i\}$ of the
equator, while $\mathrm{cap}_{\mathbb Cs}(v)=F^{n-4}/8=(8F^4)^{-1}F^n\approx0.236\,F^n$.
*Proof.* $W_{g_4}=(1-z^4)/\sqrt2$ and $W_{|+\rangle}=(1+z)/\sqrt2$, and $W$ is multiplicative under $\otimes$. At $\omega$:
$|1-\omega^4|^2=4$, $|1+\omega|^2=4F$, so $2^{-n}|W_s(\omega)|^2=2^{-n}\cdot\frac42\cdot\frac{(4F)^{n-4}}{2^{n-4}}=F^{n-4}/8$. $\square$
So no inequality of the form $|W_w(\omega)|\le\Psi\big(\|w\|,W_w(1),W_w(i),W_w(-1),W_w(-i)\big)$ with $\Psi(\cdot,0,0,0,0)<cF^{n/2}\|w\|$
can hold, already for single stabilizer states. (By Prop. 2.4 the only values that do determine $W_w(\omega)$ are the
four odd 8th roots, i.e. the capture of $v$ and of its three $S$-images: no gain.)

### 3.3 Analytic inequalities on the sphere

**Proposition 3.2 (what holds for every subspace; complete).** For every subspace $V$:
(i) $Q_V\le1$, $Q_V$ is monotone in $V$, and $\int Q_Vd\mu\le\dim V/(n+1)$ (Lemma 2.1(b));
(ii) $\log Q_V(z)+n\log(1+|z|^2)=\max_{w\in V,\|w\|=1}\log|W_w(z)|^2$ is subharmonic on $\mathbb C$ (a supremum of
$\log|\text{holomorphic}|^2$), so Bernstein, Markov, Remez and sub-mean-value inequalities apply to it;
(iii) the one-dimensional space $V=\mathbb Cv$ satisfies (i)-(ii) and has $Q_V(\omega)=1$.
Hence a proof of LOWCAP from (i)-(ii) must add a stabilizer-specific input. *Proof:* (iii) is immediate. $\square$

**Proposition 3.3 (no small arc on the equator; complete).** Let $V_4=\mathrm{span}\{|{+}\rangle^{\otimes n},|{+i}\rangle^{\otimes n},|{-}\rangle^{\otimes n},|{-i}\rangle^{\otimes n}\}$.
Then $Q_{V_4}(e^{i\theta})\ge\cos^{2n}(\mathrm{dist}(\theta,\frac\pi2\mathbb Z)/2)\ge F^n$ for every $\theta$, with equality in the last step only at
the odd multiples of $\pi/4$; and $Q_{V_4}(\omega)\le2F^n(1+o(1))$.
*Proof.* $|\langle{+}|v_{e^{i\phi}}\rangle_1|^2=\cos^2(\phi/2)$, and $S$-images move $\phi$ by $\pi/2$. Upper bound: $V_4$ is spanned by the
orthogonal mod-4 class indicators $\mathbf 1_r=\mathbf 1_{|x|\equiv r(4)}$ (norms $N_r$), so $\mathrm{cap}=\sum_r|\langle\mathbf 1_r|v\rangle|^2/N_r$ with
$\langle\mathbf 1_r|v\rangle=\frac{2^{-n/2}}4\sum_ji^{-jr}(1+i^j\omega)^n$. Here $(1+\omega)^n=(4F)^{n/2}e^{in\pi/8}$, $(1+\omega^7)^n=(4F)^{n/2}e^{-in\pi/8}$, and the
terms $j=1,2$ have modulus $(4(1-F))^{n/2}$. So $|\langle\mathbf 1_r|v\rangle|^2=2^{-n}\frac{(4F)^n}{16}\,2(1+\cos(\frac{r\pi}2-\frac{n\pi}4))(1+o(1))$; dividing by
$N_r=2^{n-2}(1+o(1))$ and summing over $r$ (the cosines sum to $0$) gives $2F^n(1+o(1))$. $\square$
So for four product states the equatorial Husimi function never drops below $F^n$: Remez/Markov-type arguments
("small off an arc around $\omega$, hence small at $\omega$") have no small region to start from, and any arc avoiding
the stabilizer points costs a factor $e^{\Theta(n\ell)}$ for arc length $\ell$, of the same order as $F^{-n}$. Within the
analytic picture, the stabilizer input available is the single-state bound $Q_s(z)\le F_z^n$ (S4550 for the product
$v_z$), and passing it to combinations goes through $|W_w|\le\sum|c_i||W_{s_i}|$, i.e. the extent route (S2305), capped at
the $n^2/\log n$ scale. I record this as a barrier *for this route*, not as a theorem about all proofs.

### 3.4 Symmetrization: a proof for near-symmetric lists of any length

**Lemma 3.4 (complete).** For every subspace $V$, with $\bar V=\mathrm{span}(S_n V)$:
$\ \mathrm{cap}_V(v)\le\mathrm{cap}_{\Pi V}(v)=\mathrm{cap}_{\bar V}(v)$.
*Proof.* For $w\in V$, $\langle w|v\rangle=\langle\Pi w|v\rangle$ and $\|\Pi w\|\le\|w\|$. $\bar V$ is $S_n$-invariant, so by Lemma 2 of
`attacks/auto-S42940-symmetric-capture/README.md` $\mathrm{cap}_{\bar V}(v)=\mathrm{cap}_{\bar V\cap\mathrm{Sym}}(v)$; and $\bar V\cap\mathrm{Sym}=\Pi\bar V$ ($\Pi$ maps the
invariant $\bar V$ into $\bar V\cap\mathrm{Sym}$ and fixes it), while $\Pi\bar V=\mathrm{span}\{\Pi\pi w\}=\Pi V$. $\square$

**Theorem 3.5 (near-symmetric lists; complete).** Let $n\ge300$, let $J$ be an integer with $0\le J\le n/80$ (the defects are integers, so a real bound may be replaced by its floor), $r=8J$, and let $s_1,\dots,s_d$ ($d$ arbitrary)
be stabilizer states with defect $J(s_i)\le J$, i.e. $s_i\in\bigoplus_{j\le J}E_j$. Then for $V=\mathrm{span}\{s_i\}$
$$\mathrm{cap}_V(v)\le\frac{6(r+1)\binom nr F^n}{1-\epsilon}\le9(r+1)\tbinom nrF^n,\qquad \epsilon=6(r+1)\tbinom nr2^{-n/2}\le0.3 .$$
(Referee note R4: each Gram row has at most $4(r+1)$ off-diagonal entries, so $6(r+1)$ in $\epsilon$ is a loose but valid count.)
*Proof.* (1) By S43700(3) (hypotheses: $n\ge6$, $16J(n+1)/n\le n/2$, $J\le n/64$), $s_i=|0_\sigma\rangle^{\otimes B}\phi_0+|1_\sigma\rangle^{\otimes B}\phi_1$
with $\sigma=\sigma_i\in\{X,Y,Z\}$ and $|[n]\setminus B|\le r$. In the $\sigma$-basis every string in its support has weight in
$K=[0,r]\cup[n-r,n]$. $\Pi$ commutes with $U^{\otimes n}$ and preserves $\sigma$-weight, so $\Pi s_i\in U_\sigma:=\mathrm{span}\{D^\sigma_k:k\in K\}$.
By Lemma 3.4, $\mathrm{cap}_V(v)\le\mathrm{cap}_U(v)$ with $U=U_X+U_Y+U_Z$.
(2) $U$ is spanned by $m\le6(r+1)$ unit vectors $e_\alpha=D^\sigma_k$. Within one $\sigma$ they are orthonormal. The three
eigenbases are mutually unbiased, so any $\sigma$-string and $\tau$-string ($\sigma\ne\tau$) overlap in modulus $2^{-n/2}$, and
$|\langle D^\sigma_k|D^\tau_l\rangle|\le\sqrt{\binom nk\binom nl}\,2^{-n/2}\le\binom nr2^{-n/2}$ for $k,l\in K$ ($r\le n/2$). By Gershgorin the Gram matrix $\Gamma$
has $\lambda_{\min}\ge1-\epsilon$. For $u=\sum c_\alpha e_\alpha$: $|\langle u|v\rangle|^2\le\|c\|^2\sum_\alpha|\langle e_\alpha|v\rangle|^2$ and $\|u\|^2\ge(1-\epsilon)\|c\|^2$.
(3) $v$ is a product, so $|\langle D^\sigma_k|v\rangle|^2=\binom nkp^{n-k}(1-p)^k$ with $p=|\langle0_\sigma|T\rangle|^2\in\{\frac12,F\}$; as $\max(p,1-p)\le F$, each
term is $\le\binom nrF^n$, and there are $\le6(r+1)$ terms.
(4) $r/n\le\frac1{10}$, so $\binom nr\le2^{H(0.1)n}\le2^{0.469n}$ and $\epsilon\le6(\frac n{10}+1)2^{-0.031n}$, which is decreasing for $n\ge300$ and
equals $0.295$ at $n=300$. $\square$

**Corollary 3.6 (LOWCAP for near-symmetric lists; complete).** If every $s_i$ has defect $\le n/240$, then for $n\ge300$
$\mathrm{cap}_V(v)\le9(\frac n{30}+1)2^{H(1/30)n}F^n\le2^{-(0.0176-o(1))n}$, *with no bound on the list length*.
($H(1/30)=0.2109<\beta=0.22845$.)

**Corollary 3.7 (CAP_poly on all permutation-invariant stabilizer spans; complete).** Let $W$ be an $S_n$-invariant
subspace spanned by stabilizer states, $D=\dim W$. Then $\mathrm{cap}_W(v)\le2^{70}D^9F^n$.
*Proof.* $n<300$: $\mathrm{cap}\le1\le F^{-299}F^n$ and $F^{-299}=2^{68.31}$. $n\ge300$: pick a spanning list of stabilizer states in $W$
and let $J$ be the largest defect among them, attained by $s_1$. $P_{E_J}$ lies in the group algebra, so $0\ne P_{E_J}s_1\in W$
and $W\supseteq$ a copy of the Specht module $S_J$: $D\ge f_J\ge\binom nJ/(n+1)$, and $D\ge\frac12\binom nJ$ when $J\le n/64$
(Lemma 3 of the README). *Case $J>n/80$:* with $j_0=\lceil n/80\rceil$, $\binom nJ\ge\binom n{j_0}\ge(n/j_0)^{j_0}\ge80^{n/80}\ge2^{0.079n}$
($(n/j)^j$ increases for $j<n/e$), so $D^9F^n\ge2^{0.482n}(n+1)^{-9}>1\ge\mathrm{cap}$ for $n\ge300$. *Case $J\le n/80$:* Theorem 3.5 gives $\mathrm{cap}\le9(r+1)\binom nrF^n$. If $J=0$ this
is $9F^n$. If $J\ge1$: $\binom n{8J}\le(en/8J)^{8J}\le(n/J)^{8J}\le\binom nJ^8\le(2D)^8$ (as in S43701) and $r+1\le\frac n{10}+1\le\frac n2\le D$,
so $\mathrm{cap}\le9\cdot2^8D^9F^n$. $\square$
This extends S43701 (one orbit, same exponent 9) to sums of orbits; the new step is (2) of Theorem 3.5, which
handles symmetric parts living in the Dicke families of three different Pauli bases at once.

### 3.5 Limits of symmetrization

**Proposition 3.8 (complete).** Let $s_k=|{+}\rangle^{\otimes(n-k)}|{-}\rangle^{\otimes k}$ (an $X$-basis string; defect $\min(k,n-k)$).
(a) $\mathrm{cap}_{\mathbb Cs_k}(v)=F^{n-k}(1-F)^k$ but $\mathrm{cap}_{\Pi\mathbb Cs_k}(v)=\binom nkF^{n-k}(1-F)^k$: Lemma 3.4 loses exactly $\binom nk$, and at
$k=\lfloor(1-F)n\rfloor\approx0.146n$ the symmetrised bound is $\Theta(n^{-1/2})$ for **one** stabilizer state.
(b) For $V=\mathrm{span}\{s_0,\dots,s_n\}$, $\Pi V=\mathrm{Sym}^n$, so the bound is $1$, while $\mathrm{cap}_V(v)=F^n\sum_k\kappa^k\le1.21F^n$, $\kappa=\frac{1-F}F$.
*Proof.* $\Pi s_k=\binom nk^{-1/2}D^X_k$ and $|\langle D^X_k|v\rangle|^2=\binom nkF^{n-k}(1-F)^k$; the $s_k$ are orthonormal. $\square$
So the symmetric route is exact on permutation-invariant spans (Cor. 3.7) and on lists of defect $\le n/240$
(Cor. 3.6), and useless for single states of defect $\gtrsim0.146n$. A typical stabilizer state has defect close to $n/2$.

## 4. Where it fails

1. **Enumerator values carry no constraint without norms** (Prop. 2.2): the $W_s$ span all of $\mathbb C[z]_{\le n}$ and
   $n+1$ basis states have $\Pi V=\mathrm{Sym}^n\ni v$. With norms, capture is $\beta^*G^+\beta$ (Sec. 3.1): the enumerator
   vector $\beta$ is harmless ($|\beta_i|\le F^{n/2}$, Prop. 2.3) and the whole problem is the Gram matrix, as before.
   The one $\omega$-specific identity, Prop. 2.4, is an equivalence (LOWCAP for $v$ $\iff$ LOWCAP for the four
   third-weight-bit vectors $\hat u_r$), not a bound; it is the symmetric form of 02 Prop. 3.1.
2. **Interpolation from the stabilizer points fails for one state** (Prop. 3.1, $g_4\otimes|{+}\rangle^{\otimes n-4}$): the four
   even 8th-root values vanish, the capture is $0.236F^n$.
3. **Analytic inequalities** (Bernstein, Markov, Remez, sub-mean-value for the Husimi function $Q_V$) hold for every
   subspace including $\mathbb Cv$ (Prop. 3.2); on the equator four product states already keep $Q_V\ge F^n$
   everywhere (Prop. 3.3), so there is no small region to propagate from. The available stabilizer input, the
   single-state bound $Q_s(z)\le F_z^n$, is uniform over the Clifford orbit of $v$, so its use for spans falls under the
   Clifford-invariant case of 02 Sec. 4 (extent, $n^2/\log n$ scale).
4. **Symmetrization works exactly where terms are near-symmetric**: Thm. 3.5 / Cor. 3.6 (LOWCAP for lists of any
   length whose terms have defect $\le n/240$) and Cor. 3.7 (CAP_poly, exponent 9, for every permutation-invariant
   stabilizer span). It fails per state at defect about $0.146n$ (Prop. 3.8). A general list has terms of defect near
   $n/2$, and then the only quantity that matters is the symmetric efficiency $\|\Pi w\|^2/\|w\|^2$ of span vectors
   aligned with $v$; bounding it is LOWCAP restated. I found no reduction of it to a stated open card.

Open directions that stay inside the method:
- *Young subgroups.* Lemma 3.4 holds for $\Pi_Y$, $Y=S_{B_1}\times\dots\times S_{B_m}$, and $v$ is $Y$-invariant. A blockwise
  analogue of S43700 (a stabilizer state of small defect on every block is GHZ-like on most of each block) would
  extend Thm. 3.5 to lists that are near-symmetric on each block of one partition, with a Gram over at most
  $(6(r+1))^m$ product Dicke vectors; a different class from S43861 (block products) and S44940. Not attempted.
- *Mixed lists.* Whether a list mixing near-symmetric terms with $o(n)$ high-defect terms obeys LOWCAP: Lemma 3.4
  gives nothing once the high-defect terms' symmetric parts reach $v$ (Prop. 3.8(a)).

## Hand-back

Verdict: LOWCAP not proved, not refuted. No ledger edits, no ids used. Proved (all proofs complete):
- Lemma 2.1 (Sec. 2): $\langle w|v_z\rangle=(1+|z|^2)^{-n/2}W_w(z)$ (spin-coherent / Husimi picture); capture of $v$ = Husimi
  function of $P_V$ at $z=\omega$; only $\Pi w$ enters the numerator.
- Prop. 2.2: stabilizer enumerators span $\mathbb C[z]_{\le n}$ (no linear/mod-8 constraint); $n+1$ basis states have $\Pi V\ni v$
  but capture $(n+1)2^{-n}$.
- Prop. 2.3: $|W_s(\omega)|^2$ = signed Z-free Pauli enumerator of the stabilizer group at $2^{-1/2}$, $\le(2F)^n$ (S4550).
- Prop. 2.4: LOWCAP for $v$ $\iff$ LOWCAP for the four symmetric vectors $u_r=\mathbf 1_{|x|\equiv r(4)}(-1)^{\lfloor|x|/4\rfloor}$
  (factor $4+o(1)$, same length); symmetric form of 02 Prop. 3.1.
- Props. 3.1-3.3 (Sec. 3.2-3.3): $g_4\otimes|{+}\rangle^{n-4}$ has $W$ zero at $\pm1,\pm i$ and capture $0.236F^n$; on the
  equator, four product states keep $Q_V\ge F^n$ everywhere, and $Q_{V_4}(\omega)=2F^n(1+o(1))$.
- Lemma 3.4 + Thm. 3.5 + Cor. 3.6 (Sec. 3.4): $\mathrm{cap}_V\le\mathrm{cap}_{\Pi V}=\mathrm{cap}_{\mathrm{span}(S_nV)}$; via S43700 and a Gram bound
  over Dicke states in the three mutually unbiased Pauli bases, **LOWCAP (η = 0.017) holds for lists of any
  length whose terms have total-spin defect at most n/240** ($n\ge300$).
- Cor. 3.7: CAP_poly with exponent 9, $\mathrm{cap}\le2^{70}D^9F^n$, for every permutation-invariant stabilizer span
  (sums of orbits). This extends S43701, which covers one orbit; not found in the ledger search of Sec. 1.
Barriers (complete examples): enumerator values without norms are useless (Prop. 2.2); interpolation from the
  stabilizer points fails (Prop. 3.1); analytic inequalities hold for $\mathbb Cv$ and have no small region (Props. 3.2-3.3);
  symmetrization loses $\binom nk$ per state of defect k and gives $\Theta(n^{-1/2})$ at defect $0.146n$ (Prop. 3.8).
Open: general lists (high-defect terms); Young-subgroup version (needs a blockwise S43700); mixed lists.
Methods:
- Husimi/enumerator dictionary and mod-8 class sums: equivalence only, no bound (partial)
- interpolation from the four stabilizer points / Remez on the circle: GHZ and product examples (barrier)
- symmetrization plus S43700 plus a three-basis Dicke Gram bound: LOWCAP for defect at most n/240, CAP_poly on permutation-invariant spans (proved)
- symmetrization for general lists: loses binom(n,k) per state (barrier)
