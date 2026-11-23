# Line 31 (round 52, wave 3): a quadratic third layer

Status: DONE. No superlinear bound on $\chi(D^n_3)$; S33281 and the quadratic bound stay open. Proved: the exact Pascal step as a Pauli-twist problem (Theorem A, valid for every slice), class bounds, the classification of the odd Hamming terms (dimension $n-\log_2(n+1)-1$, full reach, an STS of target points) with the sharp singleton-class bound $\chi\ge n-2$, and a junk lemma from Jamison's covering theorem. The odd Hamming terms satisfy every counting constraint of routes (ii) and (iii) (LP value $\le n-2$), so those routes need a junk argument. Ids used S33560–S33565, cards in `cards-31/`; S33566–S33589 unused.

Notation as in line 15: $\delta_{n,k}=\sum_{|x|=k}|x\rangle$, $f_k(n)=\chi(D^n_k)$; for a stabilizer state $s$: support $A_s$ (affine), $d_s=\dim A_s$, $T_\beta(s)$, reach $N(s)$, balanced set $B(s)$ ([[S33286]]).

## 0 Inputs read

- Briefs `00-brief-wave3.md`, `00-brief.md`; `README.md` (waves 1–2).
- Line 15 in full (`15-layer-amplification.md`) and its referee `25-referee-15.md` in full; cards S33281, S33300 (`cards-15/`), S33421 (`cards-25/`); `cards-03/` S32861, S32862, S32863.
- Ledger: [[S0302]], [[S0311]], [[S0351]], [[S0373]], [[S0031]], [[S0408]] (Pascal defect), [[S2605]] (column-class identity for $A\cap\Lambda_3$), [[S3826]], [[S3827]] (weight-3 counting bounds), [[S4481]] (full-support rank, upper bounds only), `ledger/TEMPLATE.md`.
- INDEX searched for: third-layer and weight-3 cards (round-31 flat combinatorics S2542, S2605, S2700, S2701, S3825–S3827, S3952: used only for the column-class count), Pascal (S0408, S0211), lifting identities beyond the equality case of [[S0373]](4) (none), Jamison/hyperplane covering (none), Hamming-code terms (none).

Novelty baseline. Unconditionally $\chi(D^n_3)\ge\lceil n/2\rceil$ for $n\ge8$ ([[S33280]]), against $O(n^3)$ from above ($c^*_3\le\frac1{12}$, [[S0312]]). Extent methods give nothing useful for a fixed layer, whose extent is polynomial in $n$. So any superlinear bound on $\chi(D^n_3)$ is new for Dicke states; only $\Omega(n^2)$ is new for $T^{\otimes m}$ through [[S0302]] (Sinha–Lovitz 2026 have $\Omega(m^2/\log m)$).

## 1 Claims

### 1.1 The exact Pascal step: twisted lifting (PROVED, S33560, S33561)

**Theorem A.** Let $a,b$ be vectors on $m$ qubits and $t=|0\rangle\otimes a+|1\rangle\otimes b$. Then
$$\chi(t)=\min\Big\{\,r+\chi\Big(b-\sum_{j=1}^rc_j\mu_jP_ju_j\Big)\Big\},$$
the minimum over $r\ge0$, stabilizer states $u_1,\dots,u_r$ and scalars $c_j$ with $\sum_jc_ju_j=a$ (an indexed family, repeats allowed), $\mu_j\in\{0,\pm1,\pm i\}$, and Pauli operators $P_j=X^{\alpha_j}Z^{z_j}$ on $m$ qubits. ($\chi(0)=0$.)

Proof. ($\ge$) Let $t=\sum_{s\in T}c_ss$ with $|T|=\chi(t)$ and write $s=|0\rangle u_s+|1\rangle v_s$. By [[S0373]](1) $u_s,v_s$ are $0$ or stabilizer states. Put $T'=\{s:u_s\ne0\}$, $T''=T\setminus T'$. For $s\in T'$, [[S0373]](2) gives $v_s=0$ (take $\mu_s=0$) or $v_s=\mu_sP_su_s$. Comparing slices, $a=\sum_{T'}c_su_s$ and $b-\sum_{T'}c_s\mu_sP_su_s=\sum_{T''}c_sv_s$, which has rank $\le|T''|$. So the bracket at $r=|T'|$ is $\le|T'|+|T''|=\chi(t)$.
($\le$) Given the data and $b-\sum_jc_j\mu_jP_ju_j=\sum_{l=1}^qd_lw_l$ with $q$ its rank, the vectors $|0\rangle u_j+|1\rangle\mu_jP_ju_j$ are stabilizer states ([[S0373]](3), including $\mu_j=0$), and so are $|1\rangle w_l$. Their combination $\sum_jc_j(\cdot)+\sum_ld_l|1\rangle w_l$ equals $|0\rangle a+|1\rangle b=t$. So $\chi(t)\le r+q$. $\square$

[[S0373]](4) is the case $\chi(t)=\chi(a)$ (then the minimiser has $r=\chi(a)$ and defect $0$). The general identity is not in the ledger.

**Corollary A1 (Dicke).** For $3\le m$, with $f_k(m)=\chi(D^m_k)$: for a decomposition $U=(u_j,c_j)_{j\le r}$ of $\delta_{m,3}$ put $\mathrm{ex}(U)=r-f_3(m)$ and the *twist defect* $\tau(U)=\min_{\mu,P}\chi(\delta_{m,2}-\sum_jc_j\mu_jP_ju_j)$. Then
$$f_3(m+1)-f_3(m)=\min_U\big(\mathrm{ex}(U)+\tau(U)\big).$$
The same holds at every layer with $(\delta_{m,k},\delta_{m,k-1})$. One may restrict to odd-supported $u_j$ and odd X-parts $|\alpha_j|$ (apply $\Pi_{\rm odd}$ to an optimal $T$ for $\delta_{m+1,3}$ first; then $u_s$ is odd on $m$ qubits and $v_s$ even).

Proof. $\delta_{m+1,3}=|0\rangle\delta_{m,3}+|1\rangle\delta_{m,2}$; apply Theorem A and subtract $f_3(m)$. $\square$

Readings (PROVED, each one line from A1).
- $\tau(U)\le f_2(m)$ (all $\mu_j=0$): this is the Pascal bound, and the Pascal defect of [[S0408]] is $\delta(m+1,3)=\max_U\big(f_2(m)-\tau(U)-\mathrm{ex}(U)\big)$, the best saving a Pauli twist of a near-optimal layer-3 decomposition achieves on the layer-2 state.
- IL3 ([[S33292]]) is equivalent to *twist rigidity*: for all large $m$ and every $U$, $\mathrm{ex}(U)+\tau(U)\ge\epsilon f_2(m)$.
- A linear third layer ($f_3(n)\le\Lambda n$) gives, for at least half of the $m\le N$, a decomposition $U$ of $\delta_{m,3}$ with excess $\le2\Lambda$ that Pauli-twists, term by term, into $\delta_{m,2}$ up to $2\Lambda$ extra terms.
- (Remark, SKETCH as a guide.) Each $P_j$ is a product of one-qubit Paulis, so the twisted family $(P_ju_j)$ has the same coefficients and, term by term, the same local-unitary invariants (support dimension, Schmidt ranks across every cut, rank of the phase form) as $U$. A bound that sees only these data cannot tell $U$ from its twist; a proof of twist rigidity has to use where the supports sit, i.e. the translations $\alpha_j$.
- IIL3 ([[S33421]]) says $f_3(n)\ge\epsilon\sum_{m<n}f_2(m)-C$; the Pascal bound $\delta\ge0$ gives $f_3(n)\le f_3(6)+\sum_{m=6}^{n-1}f_2(m)$. So IIL3 holds iff the Pascal recursion is optimal up to a constant factor at layer 3.

### 1.2 Weight-3 traces of single terms, and class bounds (PROVED, S33562)

Notation of [[S2605]]: $A_s=\{x:Hx=\sigma\}$ with $H\in\mathbb F_2^{c\times n}$, $c=n-d_s$, labels $\lambda(i)=He_i$, column classes $C_v=\{i:\lambda(i)=v\}$, $m_v=|C_v|$, and $K(s)=\max_vm_v$. Write $t_3(s)=|A_s\cap\Lambda_3|$.

**Lemma 1.2.** (i) $e_a+e_b\in V_s$ iff $\lambda(a)=\lambda(b)$, and $e_a\in V_s$ iff $\lambda(a)=0$. So $K(s)=1$ and $m_0=0$ iff the direction space $V_s$ has minimum distance $\ge3$ (the *singleton class*). (ii) For $i\ne j$ the number of $k$ with $e_i+e_j+e_k\in A_s$ is at most $m_{\sigma+\lambda(i)+\lambda(j)}\le K(s)$; hence $t_3(s)\le\frac13\binom n2K(s)$. (iii) $t_3(s)\le\sum_{j\le3}\binom{d_s}j$. (iv) $t_3(s)\le\binom{|N(s)|}3$.

Proof. (i) $Hw=0$ for $w=e_a+e_b$ iff $\lambda(a)=\lambda(b)$. (ii) $e_i+e_j+e_k\in A_s$ iff $\lambda(k)=\sigma+\lambda(i)+\lambda(j)$; count each triple from its three pairs. (iii) An information set $I$ of $V_s$ ($|I|=d_s$) makes $A_s\to\mathbb F_2^I$ bijective, and a weight-3 point maps to a pattern of weight $\le3$. (iv) Weight-3 points of $A_s$ are supported in $N(s)$. $\square$

(ii) is [[S3826]] at $s_0=0$, without its hypothesis $A\cap(\Lambda_0\cup\Lambda_1)=\emptyset$.

**Theorem B (class bounds).** Let $T$ decompose $\delta_{n,3}$. Covering gives $\sum_st_3(s)\ge\binom n3$. Hence:
- (a) all $|N(s)|\le R$: $|T|\ge\max\{nf_2(n-1)/R,\ \binom n3/\binom R3\}$ (first bound: the reach inequality, [[S33286]](b) in the card's labels);
- (b) all $d_s\le w$: $|T|\ge\binom n3/\sum_{j\le3}\binom wj$; so $w\le n^\gamma$ gives $|T|\ge c\,n^{3-3\gamma}$, superlinear for $\gamma<\frac23$;
- (c) all $K(s)\le K$: $|T|\ge(n-2)/K$; in the singleton class $|T|\ge n-2$.

These are one-line calibrations, not progress on S33281. Classes (a) and (b) exclude what a linear third layer needs (average reach $\Theta(n)$ by line 15's calibration, and by (iii) $\sum_s(d_s+1)^3\ge\binom n3$ with only $O(n)$ terms); they are the classes of the upper-bound tiles ([[S0309]]), and there the bound is cubic. Class (c) does not exclude a linear third layer and gives only $n-2$, but it is the interesting one: Section 1.3 shows it contains terms of dimension $n-\log_2(n+1)-1$, full reach and full balanced set, and that covering is exactly tight on them.

### 1.3 Odd Hamming terms: the economical full-reach terms (PROVED, S33563)

Let $n=2^m-1$, $m\ge3$, index the coordinates by the nonzero $g_i\in\mathbb F_2^m$, and put $A_H=\{x:|x|\text{ odd},\ \sum_ix_ig_i=0\}$, the odd half of the Hamming code; $s_H=\mathbf 1_{A_H}$ (normalised).

**Lemma 1.3.** (1) $A_H$ is affine of dimension $n-m-1$, has no point of weight $\le2$ or of even weight, and its direction space (inside the even Hamming subcode) has minimum distance $4$, so $K(s_H)=1$. (2) $A_H\cap\Lambda_3$ is the line set of $PG(m-1,2)$, an STS($n$): $t_3=\frac13\binom n2$, the maximum in (ii) at $K=1$. (3) $N(s_H)=B(s_H)=[n]$. For every $i$ the slice $x_i=1$ has exactly $\frac{n-1}2$ weight-2 points, a perfect matching of $[n]\setminus\{i\}$ ($g_b+g_c=g_i$); for every pair $\{i,j\}$ the pair slice has exactly one weight-1 point. (4) Its junk is at odd weights $\ge5$ only.

Proof. The Hamming code $C=\{x:\sum x_ig_i=0\}$ has dimension $n-m$ and odd words (lines), so $C\cap O_n$ is a coset of $C\cap E_n$. No $g_i=0$, so no weight $1$. For $a\ne b$ the unique $c$ with $g_c=g_a+g_b$ is distinct from $a,b$: this gives (2) and the pair-slice count. In the slice at $i$, each $b\ne i$ has the unique partner $c$ with $g_c=g_b+g_i$, and $c\ne i$ since $g_b\ne0$. Every $i$ lies on a line and misses one, so $x_i$ is balanced. $\square$

**Proposition 1.3.** Let $s$ be a stabilizer state with $A_s\subseteq O_n$ in the singleton class. Then $t_3(s)\le\frac13\binom n2$, with equality iff $n=2^m-1$ and $A_s=A_H$ for some bijection $[n]\to\mathbb F_2^m\setminus\{0\}$.

Proof. $A_s\subseteq O_n$ means $\mathbf 1\in V_s^\perp$ with $\mathbf 1\cdot p=1$, so a functional $\varphi$ has $\varphi(\lambda_i)=1$ for all $i$ and $\varphi(\sigma)=1$. Equality in (ii) says every pair $\{a,b\}$ has $c\notin\{a,b\}$ with $\lambda_c=\sigma+\lambda_a+\lambda_b$. If $\sigma=\lambda_a$, the pair $\{a,b\}$ would need $c=b$; so $\sigma\notin\{\lambda_i\}$. Put $g_i=\lambda_i+\sigma$: nonzero, distinct, in $\ker\varphi$, and $g_a+g_b=\lambda_a+\lambda_b=g_c$ for $a\ne b$. So $G=\{0\}\cup\{g_i\}$ is a subspace of size $n+1=2^m$. On points with $Hx=\sigma$, $\varphi$ gives $|x|$ odd, and then $Hx=\sigma$ iff $\sum x_ig_i=0$. So $A_s=A_H$. Conversely Lemma 1.3. $\square$

**Corollary 1.3.** In the singleton class every decomposition of $\delta_{n,3}$ has $\ge n-2$ terms. Equality forces $n=2^m-1$ and, after $\Pi_{\rm odd}$ (which keeps the class), $n-2$ relabelled odd Hamming terms whose line systems partition $\binom{[n]}3$ (a large set of projective triple systems), with all junk at weights $\ge5$ cancelling. (For $n=7$ no large set of Fano planes exists, classically; compare $\chi(D^7_3)=3$, [[S0371]], reached with large column classes.)

Proof. $\Pi_{\rm odd}$ maps the class to itself (it adds the check $\mathbf 1$; labels stay distinct and nonzero) and cannot lower the count below $n-2$; then every term has $t_3=\frac13\binom n2$ and every triple is covered exactly once. $\square$

### 1.4 Junk above a singly covered point: the Jamison lemma (PROVED, S33564)

**Lemma J.** Let $\psi=\sum_{s\in T}c_ss$ with stabilizer states $s$ and all $c_s\ne0$. Let $F$ be an affine subspace (a window) with $\psi|_F=\kappa\,\delta_{x_0}$, $x_0\in F$, $\kappa\ne0$, and suppose exactly one $s_0\in T$ has $x_0\in A_{s_0}$. Then at least $\dim(A_{s_0}\cap F)$ terms $s\ne s_0$ meet $A_{s_0}\cap F$.

Proof. $S=A_{s_0}\cap F$ is affine, contains $x_0$, of dimension $D$. For $x\in S\setminus\{x_0\}$ the identity gives $\sum_{s\ne s_0}c_ss(x)=-c_{s_0}s_0(x)\ne0$, so $S\setminus\{x_0\}\subseteq\bigcup_{s\ne s_0}(A_s\cap S)$, and no $A_s\cap S$ ($s\ne s_0$) contains $x_0$. Translate $x_0$ to $0$, $S\cong\mathbb F_2^D$. An affine subspace $q+V'\not\ni0$ lies in a hyperplane $\{\ell=1\}$ ($\ell\in V'^\perp$, $\ell(q)=1$). So $k$ affine hyperplanes avoiding $0$ cover $\mathbb F_2^D\setminus\{0\}$, where $k$ is the number of $s\ne s_0$ meeting $S$. Then $P(y)=\prod_{l\le k}(1+\ell_l(y))$ over $\mathbb F_2$ is the function $\delta_0=\prod_{i\le D}(1+y_i)$, whose multilinear form has degree $D$, while $P$ has degree $\le k$ and multilinear reduction does not raise degree. So $k\ge D$. (This is the theorem of Jamison 1977 and Brouwer–Schrijver 1978 for $q=2$.) $\square$

**Corollary J1 (third layer).** Let $T$ decompose $\delta_{n,3}$ and $Q$ a 3-set. The window $F_Q=\{x_Q=1\}$ has $\delta_{n,3}|_{F_Q}=\delta_{\mathbf 1_Q}$ (so do $F_{Q,R}=\{x_Q=1,x_R=0\}$). If $Q$ is covered by exactly one term $s$, then at least $\dim(A_s\cap F_Q)\ge d_s-3$ other terms meet the junk of $s$ above $Q$; in particular $|T|\ge d_s-2$. For an odd Hamming term with $m\ge4$ and $Q$ a line, $\dim(A_H\cap F_Q)=n-m-4$ (the dual of its direction space is the simplex code plus $\mathbf 1$, of minimum weight $2^{m-1}-1>3$), so $|T|\ge n-\log_2(n+1)-3$ as soon as one triple is covered only by an odd Hamming term.

Proof. Lemma J with $\psi=\delta_{n,3}$, $x_0=\mathbf 1_Q$. Three coordinate conditions lower the dimension by at most $3$. For $A_H$, the coordinate functions $x_a,x_b,x_c$ restricted to the direction space are independent unless some nonzero $\mathbf 1_{Q'}$, $Q'\subseteq Q$, lies in its dual. $\square$

What J says: a high-dimensional term cannot be the only cover of a weight-3 point unless about $d_s$ other terms clean up above it. It is the first junk-cancellation inequality I know of at layer 3 that holds for arbitrary terms. Its bound is $\le n$ (a dimension), so on its own it cannot amplify: summed over singly covered triples it gives $|T|\binom n3\ge\sum_Q(d_{s_Q}-3)$ (every term meets $F_Q$ for at most all $\binom n3$ triples), again linear. With $p\ge2$ covering terms the lemma fails as stated (two full-support terms on $\mathbb F_2^2$ already combine to $\delta_0$: $(1,1,1,-1)+(1,-1,-1,1)=2\delta_{00}$), and no analog with a bound growing in $D$ is known to me for $p\ge4$: three proper linear subspaces already cover $\mathbb F_2^D$.

### 1.5 Routes (ii) and (iii) against the odd Hamming terms (PROVED)

Route (iii) counts, for each slice, the terms that serve it, against the slice rank, and asks how many slices one term can serve. Lemma 1.3(3) answers: all of them, usefully. An odd Hamming term has a weight-2 point in every slice $x_i=1$ (indeed a perfect matching) and a weight-1 point in every pair slice. So for these terms every per-slice count used so far (reach $N_1$, pair reach $N_2$, triple reach $N_3$, useful reach, i.e. slices in which the term has a target point) is maximal, and Theorem B(c) is tight on covering: $n-2$ of them cover every triple once if a large set exists, and the uniform average over relabelings does so fractionally for every $n=2^m-1$. Consequences, each PROVED from Lemma 1.3:
- (LP cap.) Consider the linear constraints "every weight-3 point has cover weight $\ge1$" and "every slice $x_J=1$, $|J|\le3$, is met by terms of total weight $\ge F_J$" with floors $F_J\le n-2$ (the proved lower bounds $f_2(n-1)\ge\lfloor\frac{n-1}2\rfloor+1$, $f_1(n-2)=\lceil\frac{n-2}2\rceil$ and $1$ are, and so is Jamison's $1+\dim(A_s\cap F_Q)\le n-2$; a floor $f_2(n-1)>n-2$ would need a layer-2 slope $\ge1$, far beyond [[S32867]]). The uniform average over all relabelings of $s_H$, with total weight $n-2$, satisfies every one of them: each triple gets cover weight $(n-2)t_3/\binom n3=1$, and every relabelled $s_H$ meets every slice ($x_Q$ is onto $\mathbb F_2^3$ or contains $111$). So no lower bound that follows from these constraints alone exceeds $n-2$, in any class containing the odd Hamming terms.
- So routes (ii) and (iii) must charge a term for its junk, not for what it serves. The junk of $s_H$ is at every odd weight from $5$ to $n-4$ and at weight $n$ (the Hamming code contains $\mathbf 1$ and all weights $3,\dots,n-3$), $2^{n-m-1}-\frac{n(n-1)}6$ points; Lemma J is the only junk charge proved here.
- (Contrast with layer 2.) A pair $\{i,k\}$ lies in $A_s$ iff $\lambda(k)=\sigma+\lambda(i)$, so a term covers at most $\frac n2K(s)$ weight-2 points: quadratic coverage at layer 2 needs a column class of size $\Theta(n)$. Layer 3 is the first layer where a term with all column classes of size $1$ covers $\Theta(n^2)$ target points, through the additive structure of its labels. A superlinear proof at layer 3 has to handle these terms; the layer-2 picture of [[S4100]] (cliques and bicliques of large classes) does not contain them.

## 2 Obstruction

No superlinear bound on $\chi(D^n_3)$, in general or in a class that contains the terms a linear third layer would need. Where each route stops (labels per item):

1. (Route (i), IIL3; PROVED reformulations.) By Corollary A1 every Pascal step is exactly a twist problem: $f_3(m+1)-f_3(m)=\min_U(\mathrm{ex}(U)+\tau(U))$. IL3 is twist rigidity at every step; IIL3 is the statement that the Pascal recursion is optimal up to a constant factor. I found no handle on $\tau(U)$ beyond $\tau\le f_2(m)$: the twist keeps every local-unitary invariant of every term (Section 1.1, remark), and Lemma J does not see twists.
2. (Route (ii), reach; PROVED barrier.) The reach law is the only multiplicative mechanism in the slice picture, and odd Hamming terms (Lemma 1.3) have full reach, full balanced set, and a target point in every slice and every pair slice. The LP of covering plus slice counts with the proved floors has value $\le n-2$ (Section 1.5). So "a term serving many slices must pay" has to be proved through junk.
3. (Route (iii), slice incidences; PROVED.) Same cap: with floors $\le n-2$ the incidence count cannot pass $n-2$; with the floor $f_2(n-1)$ it gives $|T|\ge f_2(n-1)$, the slicing bound of [[S33280]]. Averaging over pair slices ([[S32861]] with the maps $\Pi_{ij}$, [[S33287]]) kills a term with probability $\approx2^{-d_s}$ or (for small reach) $\binom{n-|N(s)|}2/\binom n2$; on odd Hamming terms the first is $2^{-(n-m-1)}$ and the pair cuts never kill them (their dual has no word of weight $2$).
4. (Junk; PROVED, Lemma J.) The one junk charge proved here bounds the number of cleaners above a singly covered point by a dimension, hence by $n$. It fails for doubly covered points: two full-support terms on $\mathbb F_2^2$ combine to a point mass, and three proper linear subspaces cover $\mathbb F_2^D$, so combinatorial covering of junk by other covering terms is free. What remains is exact cancellation of phases. One rigidity fact is available (PROVED, one line): if $cs+c's'$ vanishes on more than $\frac34$ of an affine subspace $B\subseteq A_s\cap A_{s'}$, it vanishes on all of $B$, because $s'/s$ on $B$ is $\kappa\,i^{\ell}(-1)^q$ with $\ell$ affine and $q$ of degree $\le2$ over $\mathbb F_2$ (normal form of stabilizer amplitudes), a level set is $\{\ell=a,q=b\}$, and if the function is nonconstant this has density $\le\frac12$ ($\ell$ nonconstant) or $\le\frac34$ ($q-b-1$ is a nonzero function of degree $\le2$, nonzero on $\ge\frac14$ of $B$). So two terms that cancel junk on most of a common flat also cancel the target points in it, which other terms must then restore. I did not turn this into a count.
5. (NORM-BASED, not used.) $|\langle\delta_{m,3},u\rangle|\le\frac{15}{2\sqrt2}$ for every normalised stabilizer state and $m\ge10$ ([[S0063]]), so $\sum|c_j|\ge\frac{2\sqrt2}{15}\binom m3$; without a Gram floor this does not count terms (round 21).
6. No 2-adic or valuation arguments.

Smallest precise open statements found:
- **HW (S33565)**, the singleton-class case of [[S33281]]: there is $\epsilon>0$ with $|T|\ge n^{1+\epsilon}$ for every decomposition of $\delta_{n,3}$ all of whose terms have direction spaces of minimum distance $\ge3$. Proved: $|T|\ge n-2$, equality only for a large set of odd Hamming terms with cancelling junk. It isolates exactly the new layer-3 feature (bounded column classes with $\Theta(n^2)$ coverage), removes the large-class terms that the layer-2 analyses ([[S4100]]) handle, and implies nothing about $T^{\otimes m}$ by itself; even its weak form "$|T|-n\to\infty$" is open.
- **Twist rigidity** at one step (equivalent to IL3 by Corollary A1, so not carded separately): for every decomposition $U$ of $\delta_{m,3}$ with $\mathrm{ex}(U)\le\epsilon m$, every per-term Pauli twist leaves defect $\ge\epsilon m$. Telescoped, it gives $\chi(D^n_3)\ge\frac\epsilon2n^2-O(n)$ and $\chi(T^{\otimes m})=\Omega(m^2)$.
- For the goal, the line-15 list stands: IIL3 ([[S33421]]), SL3 ([[S33298]]), RL3 ([[S33300]]), MW($\theta$) ([[S33303]]). Section 1.5 shows RL3 and SL3 must be proved by a junk argument, since the odd Hamming terms satisfy all counting constraints.

## Hand-back

No superlinear bound on $\chi(D^n_3)$; neither $\Omega(n^2)$ nor [[S33281]] is reached. Cards in `cards-31/`, ids S33560–S33565 (S33566–S33589 unused). No 2-adic arguments; one NORM-BASED remark, unused.
- PROVED (S33560, Theorem A) exact lifting identity for any slice: $\chi(|0\rangle a+|1\rangle b)=\min\{r+\chi(b-\sum_jc_j\mu_jP_ju_j)\}$ over decompositions $\sum c_ju_j=a$ and per-term Pauli twists. [[S0373]](4) is its equality case; the general form is new to the ledger.
- PROVED (S33561) Dicke form: $\chi(D^{m+1}_k)-\chi(D^m_k)=\min_U(\mathrm{ex}(U)+\tau(U))$, $\tau$ the twist defect. So IL3 is equivalent to twist rigidity; IIL3 holds iff the Pascal recursion is constant-factor optimal at layer 3; a linear third layer means near-optimal layer-3 decompositions Pauli-twist into $\delta_{m,2}$ up to $O(1)$ terms.
- PROVED (S33562) class bounds by covering: bounded reach or dimension give cubic, dimension $\le n^\gamma$ gives $n^{3-3\gamma}$, column classes of size $\le K$ give $(n-2)/K$. One-line calibrations; the per-pair count is [[S3826]] without its hypothesis.
- PROVED (S33563) the singleton-class terms with the most weight-3 points are exactly the odd halves of Hamming codes ($n=2^m-1$): dimension $n-\log_2(n+1)-1$, full reach, an STS of target points, a perfect matching in every slice $x_i=1$, one point in every pair slice. Hence $\chi\ge n-2$ in the singleton class, with equality only for a large set of them with cancelling junk. Barrier: their fractional average satisfies covering and every slice count with the proved floors at total weight $n-2$, so routes (ii) reach and (iii) slice incidences cannot pass $n-2$ by counting. Layer 3 is the first layer where class-size-1 terms cover $\Theta(n^2)$ target points; at layer 2 such terms cover $O(n)$.
- PROVED (S33564, Jamison junk lemma) a target point that is a point mass in a window and is covered by a single term $s$ forces $\dim(A_s\cap F)$ other terms into the window; at layer 3, $|T|\ge d_s-2$. It is a valid junk charge, but its size is at most $n$, and it fails for points covered twice.
- PROVED (route file, Section 2 item 4) phase rigidity: if $cs+c's'$ vanishes on more than $\frac34$ of a flat inside both supports, it vanishes on the whole flat.
- OPEN, smallest statements: HW (S33565), the singleton-class case of S33281, open even as $|T|-n\to\infty$; and twist rigidity at one step (equivalent to IL3). For the goal the line-15 list stands (IIL3, SL3, RL3, MW($\theta$)). By S33563, RL3 and SL3 need a junk argument.
- Novelty checked against [[S0311]], [[S33280]], [[S0302]], [[S2605]], [[S3826]], [[S0408]]. Nothing here improves a known value of $\chi(D^n_3)$.
