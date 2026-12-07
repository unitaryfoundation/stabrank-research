# Claim: the stabilizer Renyi moment of clustered decompositions and at rank three (S43108)

Agent B, 2026-12-07 (run 99). Card ids reserved: S46860 to S46899 (open blocks: PR 198 holds
S46700-S46739, PR 201 holds S46820-S46859).

## Card and link to the goals

S43108 (SRE_5, open) asks for $A$ with $\Psi_2(f)\ge A^{-1}\chi(f)^{-5}$ for every unit vector
$f$, with $\Psi_2$ the second stabilizer Renyi moment of S41400. It has a refereed one-hop chain
to the goal S43105 ($c_T\ge0.07$) through S43109. Known:
- rank two has floor degree $3.3997$ (S41480);
- near-orthogonal decompositions have degree exactly 3 (S44140, S44141);
- an adversary search found no counterexample, with ratios up to about $3.36$ at rank 3.

## Method

The fidelity analogue was carried out in PR 201 (not yet on main; its proof file is
`attacks/auto-S43021-rank-three-fidelity/README.md` on that branch, quoted here only as
inspiration, not cited). Its two tools were a normal form for triples of stabilizer states and a
parallel-sum bound for separated clusters. This run asks for the Renyi versions:
1. Separated clusters: if a decomposition splits into clusters whose centre Lagrangians are far
   apart, bound $\Psi_2(f)$ below in terms of the clusters' $\Psi_2$ with polynomial loss.
   Decide whether degree $C\ge3$ on the clusters transfers to the sum, and with which constant.
2. Rank three: $\Psi_2$ of the span of three stabilizer states, through the Lagrangian data of
   the triple. The goal is a bound independent of $n$ with degree at most 5, or the reduction of
   rank three to a bounded number of qubits.
3. Outcome: theorems for these classes, or a barrier. No BWX, HF or SPLIT variants.

## Log

- 2026-12-07: claim opened.
- 2026-12-07: `README.md#01-agent-renyi`: two codes are a far sum and the cube-root parallel sum
  (S46860); lossless separated induction for degree $C>3$ (S46861); $m$ separated codes
  (S46862); explicit rank-two floor $0.05398$ (S46863); rank three at least $0.00444>3^{-5}$
  outside a residue on 8 to 11 qubits (S46864). Fresh referees started (`02` to `06`).
- 2026-12-07: all five referees Correct. Required fix (S46863): the tensor-power remarks only
  exclude refutations through the count $\chi(f^{\otimes m})\le s^m$; reworded on S46863, S46864
  and in the proof file. Optional fixes applied. All five cards set refereed.

# 01-agent-renyi

## S43108 (SRE_5): separated clusters and rank three for $\Psi_2$

Agent 01, 2026-12-07. Status: done; S43108 not settled. Pure reasoning, no computation.
Anchors: 1.1 Lemma, 1.2 Theorem F, 1.3 Theorem T, 1.4 Theorem S, 2.1 Proposition R2, 2.3 Theorem R3.

### 0 Setup

**Normalisation** (S41400). $\Psi_2(f)=2^{-n}\sum_{P}x_P(f)^4$ over the $4^n$ Hermitian Pauli strings,
$x_P(f)=\langle f|P|f\rangle$. Write $N_4(z)=(2^{-n}\sum_P|z_P|^4)^{1/4}$ and
$N_{4/3}(z)=(2^{-n}\sum_P|z_P|^{4/3})^{3/4}$; Holder reads $2^{-n}\sum_Py_Pz_P\le N_{4/3}(y)N_4(z)$.
For unnormalised $g$ put $w=\|g\|^2$, $\hat g=g/\sqrt w$, so $x_P(g)=w\,x_P(\hat g)$ and $N_4(x(g))^4=w^4\Psi_2(\hat g)$.
Check: $\Psi_2(|0\rangle)=\frac12(1+1)=1$; $\Psi_2(|T\rangle)=\frac12(1+2\cdot\frac14)=\frac34=\frac12+\frac14$ as in S41400(1).

**Facts used.**
- (P) Pauli completeness: $\sum_P|\langle u|P|v\rangle|^2=2^n\|u\|^2\|v\|^2$. So $2^{-n}\sum_Px_P(\hat g)^2=1$ and $|x_P(\hat g)|\le1$.
- (C) Code floor, S41400(3): if $f$ lies in a stabilizer code of dimension $2^R$ then $\Psi_2(f)\ge2^{-R}$.
- (A) Frame inequality, S44140(1): $\Psi_2(f)\ge(\sum_ip_i)^4/(kS^2)$ for any stabilizer states $s_1..s_k$.
- (O) Overlaps: for stabilizer states $\sigma,\tau$ with Lagrangians at distance $d=n-\dim(L_\sigma\cap L_\tau)$,
  $|\langle\sigma|\tau\rangle|^2=\mathrm{tr}(\Pi_\sigma\Pi_\tau)=2^{-n}\sum_P\epsilon_\sigma(P)\epsilon_\tau(P)$, which is
  $2^{-d}$ if the signs agree on $L_\sigma\cap L_\tau$ and $0$ otherwise.

**Codes and the pairing rank.** A stabilizer code $\mathcal C$ is given by a signed abelian group whose
unsigned part is an isotropic $K\subseteq\mathbb F_2^{2n}$; $\dim\mathcal C=2^R$ with $R=n-\dim K$. The
*hull* of stabilizer states $s_i$, $i\in I$, is the code of their common signed stabilizer group; it is
the smallest stabilizer code containing all of them. For two codes put
$$\rho(\mathcal C_A,\mathcal C_B):=\dim K_A-\dim(K_A\cap K_B^\perp)=\mathrm{rank}\big(K_A\times K_B\to\mathbb F_2,\ (u,v)\mapsto\omega(u,v)\big),$$
the rank of the commutation pairing; it is symmetric. For two stabilizer states it is the Lagrangian distance.

**What is known.** Rank 2: the calibration $|f_6^-\rangle^{\otimes k}$ gives degree $3.3997$ from above (S41480(2)).
Near-orthogonal spans: degree exactly 3 (S44140, S44141). Fidelity: $\Psi_2\ge F_S^4$ (S41400(4)).
Note that for each fixed rank $s$ a positive floor $\Psi_2^{\min}(s)>0$ already follows from the qubit
reduction S41400(5) and compactness; the content of a rank-3 theorem is therefore an *explicit*
constant, namely whether $\Psi_2\ge3^{-5}$, which decides whether tensor powers of a rank-3 state
can refute S43108 through the count $\chi(f^{\otimes m})\le3^m$.

### 1 Separated clusters

#### 1.1 Lemma (two codes are a far sum)

Let $\mathcal C_A,\mathcal C_B$ be stabilizer codes with pairing rank $\rho$. There is a Clifford $U$ with
$U\mathcal C_A=\mathcal C_A'\otimes|0^\rho\rangle$ and $U\mathcal C_B=\mathcal C_B'\otimes|{+}^\rho\rangle$, with $\mathcal C_A',\mathcal C_B'$ stabilizer codes on $n-\rho$ qubits.

*Proof.* A bilinear map of rank $\rho$ has dual families: $z_1..z_\rho\in K_A$, $x_1..x_\rho\in K_B$ with
$\omega(z_i,x_j)=\delta_{ij}$. Put $V=\mathrm{span}(z,x)$, symplectic of dimension $2\rho$. $K_A\cap V$ is isotropic in
$V$ and contains $\mathrm{span}(z)$, so equals it; $K_A\cap V^\perp$ is the kernel of $u\mapsto(\omega(u,x_j))_j$ on
$K_A$, which is onto (the $z_i$ hit a basis), so $K_A=\mathrm{span}(z)\oplus(K_A\cap V^\perp)$. Likewise
$K_B=\mathrm{span}(x)\oplus(K_B\cap V^\perp)$. Take a Clifford sending $V^\perp$ to the first $n-\rho$ qubits and
$z_i\mapsto Z_{n-\rho+i}$, $x_i\mapsto X_{n-\rho+i}$. The signed elements $\pm Z_i$ of the $A$-group fix the last
register of $\mathcal C_A$ to a computational basis state, and the $\pm X_i$ of the $B$-group fix that of
$\mathcal C_B$ to an $X$-basis state. Conjugating by $X_i$'s on the last register flips the chosen $Z$-signs and
keeps all $X$-signs; then $Z_i$'s flip the chosen $X$-signs and keep all $Z$-signs. This makes the last
registers $|0^\rho\rangle$ and $|{+}^\rho\rangle$. $\square$

So every pair of clusters, each enclosed in a code, *is* a far sum $g\otimes|0^\rho\rangle+h\otimes|{+}^\rho\rangle$
with $g,h$ arbitrary vectors on the core; the cluster radii play no role.

#### 1.2 Theorem F (two clusters, exact far-sum bound)

Let $f=g\otimes|0^a\rangle+h\otimes|{+}^a\rangle$ be a unit vector, $g,h$ any vectors on $n_c$ qubits,
$w_g=\|g\|^2$, $w_h=\|h\|^2$, $W=w_g+w_h$, $\psi_g=\Psi_2(\hat g)$, $\psi_h=\Psi_2(\hat h)$, $\epsilon=2^{-a/2}$. Then
$W\ge(1+\epsilon)^{-1}$ and
$$\Psi_2(f)\ \ge\ (1-2^{-a})\,W^4\,\frac{\big(1-\epsilon(\psi_g^{-1/4}+\psi_h^{-1/4})\big)_+^4}{(\psi_g^{-1/3}+\psi_h^{-1/3})^{3}}.$$

*Proof.* Paulis are $A\otimes B$, $A$ on the core, $B$ on the $a$ qubits. With $\alpha_A=\langle g|A|g\rangle$,
$\beta_A=\langle h|A|h\rangle$, $\gamma_A=\langle g|A|h\rangle$ and $\langle0|P|{+}\rangle=2^{-1/2}$ for $P=I,X,Z$, $=-i2^{-1/2}$ for $P=Y$:
$$x_{A\otimes B}(f)=\alpha_A[B\in\{I,Z\}^a]+\beta_A[B\in\{I,X\}^a]+2^{1-a/2}\mathrm{Re}\big((-i)^{\#Y(B)}\gamma_A\big).$$
Keep only the $2(2^a-1)$ strings $B\ne I$ in $\{I,Z\}^a\cup\{I,X\}^a$ (all summands are $\ge0$). With
$\varepsilon_A=2^{1-a/2}\mathrm{Re}\gamma_A$,
$$\Psi_2(f)\ge(1-2^{-a})\big[N_4(\alpha+\varepsilon)^4+N_4(\beta+\varepsilon)^4\big]$$
($N_4$ on the core). By (P), $2^{-n_c}\sum_A|\gamma_A|^4\le\max|\gamma_A|^2\,2^{-n_c}\sum|\gamma_A|^2\le w_g^2w_h^2$, so
$N_4(\varepsilon)\le2^{1-a/2}\sqrt{w_gw_h}\le\epsilon W$. Minkowski and $N_4(\alpha)=w_g\psi_g^{1/4}$ give
$\Psi_2(f)\ge(1-2^{-a})[(w_gc_g-\epsilon W)_+^4+(w_hc_h-\epsilon W)_+^4]$, $c=\psi^{1/4}$. Put $t=w_g/W$,
$u=c_gt-\epsilon$, $v=c_h(1-t)-\epsilon$; then $u/c_g+v/c_h=\Lambda:=1-\epsilon(c_g^{-1}+c_h^{-1})$, and by Holder
$\Lambda\le(u^4+v^4)^{1/4}(c_g^{-4/3}+c_h^{-4/3})^{3/4}$ for $u,v\ge0$. If $u<0$ the value is
$v^4\ge(c_h\Lambda)^4\ge\Lambda^4(c_g^{-4/3}+c_h^{-4/3})^{-3}$; same for $v<0$. Finally
$1=\|f\|^2=W+2^{1-a/2}\mathrm{Re}\langle g|h\rangle$ gives $|1-W|\le\epsilon W$. $\square$

*Checks.* (i) $n_c=0$, $a=1$, $f=\sqrt w|0\rangle+\sqrt{w'}|{+}\rangle$: the formula gives
$x_Z=w+\sqrt{2ww'}$, $x_X=w'+\sqrt{2ww'}$, $x_Y=0$, which is the direct computation. (ii) $f_6^-$ of S41480:
$\psi_g=\psi_h=1$, $a=6$, $W=8/7$: bound $\frac{63}{64}(\frac87)^4\frac{(3/4)^4}{8}=0.0664\le\frac{65}{686}=0.0948$.

**Sharpness (the right combination).** For fixed $g,h$ and $a\to\infty$: the strings $B\notin\{I,Z\}^a\cup\{I,X\}^a$
contribute at most $2^{-n_c-a}\cdot4^a\cdot16\cdot2^{-2a}\sum_A|\gamma_A|^4\le16\,w_g^2w_h^2\,2^{-a}$, the $B=I$ term
at most $2^{-a}$, and $N_4(\varepsilon)\to0$, $W\to1$. Hence
$$\Psi_2(f)\ \to\ w_g^4\psi_g+w_h^4\psi_h,\qquad \min_{w_g+w_h=1}\big(w_g^4\psi_g+w_h^4\psi_h\big)=\big(\psi_g^{-1/3}+\psi_h^{-1/3}\big)^{-3}.$$
So the Renyi analogue of the fidelity parallel sum $(F_g^{-1}+F_h^{-1})^{-1}$ is the **cube-root parallel sum**
$(\sum_a\psi_a^{-1/3})^{-3}$ with weights $w_a^4$, and Theorem F attains it up to $1+O(2^{-a/2})$. Far sums of two
product states ($\psi=1$) give $1/8$, the orthogonal value $k^{-3}$ of S44140(2) at $k=2$.

#### 1.3 Degree transfer and an induction that loses nothing in the constant

If $\psi_a\ge A^{-1}k_a^{-C}$ with $C\ge3$ and $k=\sum_ak_a$, then $(\sum_a\psi_a^{-1/3})^{-3}\ge A^{-1}(\sum_ak_a^{C/3})^{-3}\ge A^{-1}k^{-C}$,
since $t\mapsto t^{C/3}$ is superadditive. For $C>3$ there is slack: with $p=C/3>1$, $x=k_2/k\le\frac12$, convexity
of $\phi(x)=(1-x)^p+x^p$ on $[0,\frac12]$ gives $\phi(x)\le1-c_Cx$, $c_C:=2(1-2^{1-C/3})$ ($c_5=0.740$).

**Theorem T (separated induction).** Fix $C>3$ and $A\ge1$ and put
$a^*(k):=(2+\frac C2)\log_2k+\frac12\log_2A+2\log_2(13/c_C)$. Let $f$ be a unit vector with a decomposition
$f=\sum_{i\in I\sqcup J}c_is_i$ into $k=|I|+|J|$ stabilizer states such that the hulls of $\{s_i\}_{i\in I}$ and
$\{s_j\}_{j\in J}$ have pairing rank $\rho\ge a^*(k)$. If $\Psi_2(u)\ge A^{-1}\chi(u)^{-C}$ for every unit $u$ with
$\chi(u)<k$, then $\Psi_2(f)\ge A^{-1}k^{-C}$, with the same $A$.

*Proof.* Lemma 1.1 puts $f$ in the form of Theorem F with $a=\rho$, $g$ and $h$ the two partial sums,
$\chi(\hat g)\le k_1=|I|$, $\chi(\hat h)\le k_2=|J|$ (if one part is $0$, $\chi(f)<k$ and we are done). Say
$k_2\le k_1$, $x=k_2/k\ge1/k$. By hypothesis $\psi_g\ge A^{-1}k_1^{-C}$, $\psi_h\ge A^{-1}k_2^{-C}$, so
$(\psi_g^{-1/3}+\psi_h^{-1/3})^{-3}\ge A^{-1}(k_1^p+k_2^p)^{-3}=A^{-1}k^{-C}\phi(x)^{-3}$, and Theorem F gives
$\Psi_2(f)\ge A^{-1}k^{-C}\cdot(1-2^{-\rho})W^4\Lambda^4/\phi(x)^3$. Now $\phi(x)^3\le\phi(x)\le1-c_Cx$. Also
$\psi_g^{-1/4}+\psi_h^{-1/4}\le2A^{1/4}k^{C/4}$, so with $\epsilon=2^{-\rho/2}$, using $W^4\ge(1+\epsilon)^{-4}\ge1-4\epsilon$,
$(1-2^{-\rho})W^4\Lambda^4\ge(1-\epsilon^2)(1-4\epsilon)(1-8\epsilon A^{1/4}k^{C/4})\ge1-13\epsilon A^{1/4}k^{C/4}$.
The choice of $a^*$ makes $13\epsilon A^{1/4}k^{C/4}\le c_C/k\le c_Cx$, so the ratio is $\ge1$. $\square$

**Consequence (where a counterexample must live).** Let $k$ be the least rank at which
$\Psi_2\ge A^{-1}\chi^{-C}$ fails ($C>3$). Every length-$k$ decomposition of a failing $f$ is *tight*: each of
its $2^{k-1}-1$ bipartitions has hulls with pairing rank $<a^*(k)=O_C(\log k)+\frac12\log_2A$. Together with
S44140(3) (near-orthogonal terms give degree 3), a counterexample to S43108 needs a decomposition that is both
tight at every bipartition and far from orthogonal. This is the precise sense in which far clusters are harmless:
**degree $C>3$ on the clusters transfers to the separated sum with no loss at all in $A$**, once the separation is
logarithmic in the rank. At $C=3$ the slack $c_C$ vanishes, matching the sharpness of degree 3 (S44141).

#### 1.4 Theorem S ($m$ clusters at once)

Lemma 1.1 is only pairwise; $m\ge3$ codes need not decouple simultaneously. A direct bound:

Let $f=\sum_{a=1}^mg_a$ be a unit vector with $g_a\in\mathcal C_a$ (codes with groups $K_a$, $\dim\mathcal C_a=2^{R_a}$),
$R=\max R_a$, $\rho=\min_{a\ne b}\rho(\mathcal C_a,\mathcal C_b)$, $w_a=\|g_a\|^2$, $\psi_a=\Psi_2(\hat g_a)$, $M=\sum_aw_a^4\psi_a$. Then
$$\Psi_2(f)\ \ge\ M\,\frac{(1-\theta)_+^4}{(1+\kappa)^3},\qquad \theta=m\,2^{2R-\rho}+m^2\,2^{R-\rho/2},\quad\kappa=m^{4/3}2^{2R-\rho},$$
and $|1-\sum_aw_a|\le m2^{-\rho/2}\sum_aw_a$.

*Ingredients.* (F1) For $u\in\mathcal C_a$, $v\in\mathcal C_b$ and any Pauli $P$: $|\langle u|P|v\rangle|\le2^{-\rho_{ab}/2}\|u\|\|v\|$.
Indeed $\|\Pi_aP\Pi_b\|^2=\|\Pi_a\Pi_b'\Pi_a\|$ with $\Pi_b'=P\Pi_bP$ a code projector with the same unsigned group
$K_b$; expanding $\Pi_b'=2^{-\dim K_b}\sum_{h}\sigma_hh$, the terms with $h\notin K_a^\perp$ vanish between two $\Pi_a$, and
the rest give $2^{-(\dim K_b-\dim J)}\Pi_J\Pi_a$ with $J=K_b\cap K_a^\perp$ and $\Pi_J$ a projector commuting with $\Pi_a$.
(F2) $x_P(g_a)=0$ unless $P\in K_a^\perp$ (if $P$ anticommutes with $\pm k\in$ group, $\langle g|P|g\rangle=-\langle g|P|g\rangle$).
(F3) $\dim(K_a^\perp\cap K_b^\perp)=R_a+R_b+\dim(K_a\cap K_b)\le n+R-\rho_{ab}$, because $K_a\cap K_b\subseteq K_a\cap K_b^\perp$.

*Proof.* Test vector $y_P=\sum_aw_a^3x_P(\hat g_a)^3$. Holder: $2^{-n}\sum_Py_Px_P(f)\le N_{4/3}(y)\Psi_2(f)^{1/4}$.
Write $x_P(f)=\sum_bw_bx_P(\hat g_b)+\sum_{b\ne c}\langle g_b|P|g_c\rangle$. The numerator is
$M$ $+$ (pairs $a\ne b$: supported on $K_a^\perp\cap K_b^\perp$ by (F2), entries $\le1$ by (P), so at most
$2^{R-\rho}\sum_aw_a^3W$ by (F3)) $+$ (cross terms: by (F1) and $2^{-n}\sum_P|x_P(\hat g_a)|^3\le1$, at most
$2^{-\rho/2}\sum_aw_a^3\,mW$), where $W=\sum w_a$. Use $\sum_aw_a^3\le m^{1/4}(\sum w_a^4)^{3/4}$, $\sum w_a^4\le2^RM$ (code floor
(C): $\psi_a\ge2^{-R}$) and $M\ge W^4(\sum_a\psi_a^{-1/3})^{-3}\ge W^4m^{-3}2^{-R}$: the numerator is $\ge M(1-\theta)$.
For the denominator, on strings in one support only $|y_P|^{4/3}=w_a^4x_P(\hat g_a)^4$; on the at most
$(m-1)2^{n+R-\rho}$ strings of $K_a^\perp$ shared with another support, $|\sum_at_a|^{4/3}\le m^{1/3}\sum|t_a|^{4/3}$. So
$N_{4/3}(y)^{4/3}\le M+(m^{1/3}-1)(m-1)2^{R-\rho}\sum_aw_a^4\le M(1+\kappa)$. The normalisation claim is (F1) at $P=I$. $\square$

With $\rho\ge2R+4\log_2m+10$ this gives $\theta\le0.033$, $\kappa\le0.001$, $\sum w_a\ge(1+2^{-5})^{-1}$, so
$\Psi_2(f)\ge0.77\,(\sum_a\psi_a^{-1/3})^{-3}$ (weights optimised: $M\ge W^4(\sum_a\psi_a^{-1/3})^{-3}$ with
$W=\sum_aw_a\ge32/33$, so the constant is $(32/33)^4\cdot0.967^4/1.001^3=0.7708$; optional fix of `04-referee-S46862`). Compared with Theorem F it needs $\rho\gg R$,
and its constant $0.77$ compounds if it is iterated over nested scales; Theorem F/T avoids both for bipartitions.

### 2 Rank three

#### 2.1 Proposition R2 (explicit rank-two floor)

Every unit $f$ with $\chi(f)\le2$ has $\Psi_2(f)\ge\psi_2^*:=\frac{(1-2^{-5/2})^4}{2(2+2^{-4})^2}=0.053982=2^{-4.211}$. More
precisely, if $f\in\mathrm{span}(s_1,s_2)$ with Lagrangian distance $d$:
- $s_1\perp s_2$: $\Psi_2(f)\ge\max(\frac18,2^{-d-1})$;
- $s_1\not\perp s_2$: $\Psi_2(f)\ge\max\big(2^{-d},\ \frac{(1-2^{-d/2})^4}{2(2+2^{1-d})^2}\big)$, which is $\frac12,\frac14,\frac18,\frac1{16}$ for $d=1..4$,
  $0.053982$ at $d=5$, $0.071035$ at $d=6$, $0.084995$ at $d=7$, and increasing for $d\ge5$.

*Proof.* Non-orthogonal: by (O) the signs agree on $L_1\cap L_2$, so $f$ lies in the hull, a code of dimension
$2^d$: (C) gives $2^{-d}$. (A) with $k=2$: $\sum_ip_i=c^*G^2c\ge\lambda_{\min}(G)c^*Gc=1-2^{-d/2}$ and $S=2+2\cdot2^{-d}$.
Orthogonal: S44140(2) gives $2^{-3}$; the hull has dimension $2^{d+1}$ (the common signed group has
codimension 1 in $L_1\cap L_2$), so (C) gives $2^{-d-1}$. The minimum over all cases is at $d=5$. $\square$

So rank 2 has degree at most $4.211$ (the true value is about $3.40$, S41480(2) and the adversary README),
and no tensor power of a rank-2 state refutes S43108 through the count $\chi(f^{\otimes m})\le2^m$ (a tensor-power
refutation would need $\chi(f^{\otimes m})\le2^{0.843m}$; required fix of `05-referee-S46863`).

#### 2.2 Splitting a triple

Let $s_1,s_2,s_3$ be stabilizer states, label them so that $d_{12}=\min_{i<j}d_{ij}$, let $\mathcal H_{12}$ be the hull of
$s_1,s_2$ ($R_{12}=d_{12}$ if $s_1\not\perp s_2$, $R_{12}=d_{12}+1$ if $s_1\perp s_2$), and let
$a:=\rho(\mathcal H_{12},s_3)$. By Lemma 1.1 there is a Clifford with
$$Us_1=s_1'\otimes|0^a\rangle,\quad Us_2=s_2'\otimes|0^a\rangle,\quad Us_3=s_3'\otimes|{+}^a\rangle .$$
The hull of all three is a code of dimension $2^N$ with $N\le R_{12}+a+1$: the unsigned common group
$K_{12}\cap L_3$ has dimension $n-R_{12}-a$ (definition of $a$, $L_3^\perp=L_3$), and the sign characters of
$\mathcal H_{12}$ and $s_3$ agree on a subgroup of codimension $\le1$. Also $a\ge d_{13}-R_{12}$, since
$\dim(K_{12}\cap L_3)\le\dim(L_1\cap L_3)$. So $f$ is Clifford-equivalent to $f'\otimes|0^{n-N}\rangle$ with $\chi(f')\le3$.

#### 2.3 Theorem R3 (rank three, outside a finite residue)

Let $f$ be a unit vector in $\mathrm{span}(s_1,s_2,s_3)$, labelled as in 2.2. Then $\Psi_2(f)\ge0.00444>3^{-5}=0.004115$
in each of the following cases, which cover everything except the residue below.
1. *All $d_{ij}\ge5$.* Gershgorin: $\lambda_{\min}(G)\ge1-2\cdot2^{-5/2}=0.64645$ and $S\le3+6\cdot2^{-5}=3.1875$; (A) gives
   $\Psi_2\ge0.64645^4/(3\cdot3.1875^2)=0.005730=3^{-4.70}$.
2. *$d_{12}\le4$ and $a\ge a_0$*, with $\psi_{12}$ the floor of 2.1 for the pair and $a_0$ from the table. Theorem F with
   $g=$ the $s_1,s_2$ part, $h=c_3s_3'$ ($\psi_h=1$), $\psi_g\ge\psi_{12}$; its right side increases in $a$ and $\psi_g$:

| pair | $\psi_{12}$ | $a_0$ | Theorem F at $a=a_0$ | value at $a_0-1$ |
|---|---|---|---|---|
| $\not\perp$, $d=1$; $\perp$, $d=0$ | $1/2$ | 5 | $0.006180$ | $0.001397$ |
| $\not\perp$, $d=2$; $\perp$, $d=1$ | $1/4$ | 6 | $0.008432$ | $0.003149$ |
| $\not\perp$, $d=3$; $\perp$, $d=2,3,4$ | $1/8$ | 6 | $0.004445$ | $0.001431$ |
| $\not\perp$, $d=4$ | $1/16$ | 7 | $0.004728$ | $0.002150$ |
| any (uses $\psi_2^*$) | $0.05398$ | 8 | $0.006870$ | $0.004105$ |

3. *$N\le7$.* (C): $\Psi_2\ge2^{-7}=0.0078$.

**Residue.** $d_{12}\le4$, $a<a_0$ and $N\ge8$. Then $N\le R_{12}+a_0$, which is $6$ in row 1, $8$ in row 2,
$9$ to $11$ in row 3 ($\perp$, $d=4$: $R_{12}=5$, $a\le5$, $N\le11$) and $11$ in row 4. Row 1 never reaches the residue.
So $8\le N\le11$: the residue is a finite set of triples of stabilizer states on at most 11 qubits (up to
Clifford), each with a 3-dimensional coefficient space, and
$$\Psi_2^{\min}(3)\ \ge\ \min\big(0.00444,\ \Psi_2^{\min}(3,11)\big),$$
with no loss factor (compare the factor $6^{-4}$ of the general reduction S41400(5) at $s=3$).

*Checks.* The adversary optimum of the README of `auto-S43108-low-rank-renyi-adversary` ($n=12$, ten active qubits,
pairwise distances $7,7,9$, $\Psi_2=0.02495$) has $d_{12}=7\ge5$, so it falls in case 1, whose bound $0.00573$ is
indeed below $0.02495$. The symmetric optimum ($|0\rangle,|{+}\rangle,|{+i}\rangle$ at $n=10$: all distances 10) is also case 1
($0.00573\le0.03198$). Two-qubit check of case 3: $f\in\mathrm{span}(|00\rangle,|{+}{+}\rangle,|0{+}\rangle)$ lies in $(\mathbb C^2)^{\otimes2}$,
$N\le2$, and indeed $\Psi_2\ge\frac14$ by (C).

**Why the residue is not closed here.** In the residue every bipartition is close ($a\le6$, $d_{12}\le4$) and the
cross terms $\langle g|A|h\rangle 2^{-a/2}$ are of the same size as the main terms, so neither Theorem F nor (A)
nor (C) suffices by itself (at $a=a_0-1$ Theorem F gives the last column, below $3^{-5}$). The residue is a finite
computation: by the normal form of triples (background item (i) of the brief, not re-proved here) each triple
is a product over one- and two-qubit blocks, so $\Psi_2$ is a sum over $3^8$ index patterns of products of
block tensors, the $O(k^8n)$ method of the adversary run; it was not run (no shell in this run).

### 3 What remains

1. **Rank-3 residue (finite).** Decide $\Psi_2\ge3^{-5}$ on the triples of 2.3 with $d_{12}\le4$, $a<a_0$,
   $8\le N\le11$. This is a computation on at most 11 qubits; the adversary data (best rank-3 ratio $3.36$,
   i.e. $\Psi_2\approx0.025$) suggest it passes with room. If it passes, no rank-3 state refutes S43108 by tensor powers through the count $\chi(f^{\otimes m})\le3^m$.
2. **What Theorem T leaves for general $k$.** A minimal counterexample to SRE$_C$ ($C>3$) has a decomposition
   all of whose bipartitions have hull pairing rank $<a^*(k)=O_C(\log k)$. This is weaker than it looks: the
   pairing rank is at most $\min(\dim K_I,\dim K_J)$, so any bipartition in which one part has a large hull
   (small common stabilizer group) is automatically tight. Kerdock-type orthogonal sums are tight in this
   sense (hulls of two terms already have $\dim K\le\log_2k$), and they are handled instead by S44140. The
   open class is: tight at every bipartition **and** far from orthogonal (large $S$ or small $\sum_ip_i$ in (A)).
3. **Several scales.** Nested clusters are handled by iterating Theorem T as long as some bipartition at each
   level has pairing rank $\ge a^*(k)$; the constant does not compound (this is where $C>3$ is used). What is
   not handled are *chains*: decompositions in which consecutive terms are close and no bipartition is far,
   e.g. $s_i=|0^{(k-i)t}\rangle|{+}^{it}\rangle$ type families where the prefix and suffix hulls overlap in a
   large common group yet interfere at every scale. For these neither the pairwise picture (Theorem S needs
   $\rho\ge2R+4\log_2m+10$) nor Lemma 1.1 applies; the pairing rank between $\{s_1..s_j\}$ and $\{s_{j+1}..s_k\}$ is
   only about $t$.
4. **Barrier status.** No barrier for S43108 is found. The methods here have one structural limit: Theorem F's
   error is $2^{-\rho/2}\psi^{-1/4}$, so separations below $\frac C2\log_2k$ cannot be certified by it; the S41480
   example ($a=6$, $\psi=1$) shows the far-sum approximation is genuinely off at small $\rho$ (bound $0.066$, truth $0.095$),
   so small-$\rho$ configurations need exact (computational or structural) treatment.

### 4 What is proved / what is not

Outcome: S43108 is **not settled**. Proved: the two-cluster law (exact, sharp), a lossless separated
induction for every degree $C>3$, an $m$-cluster bound, an explicit rank-2 floor, and rank 3 outside a finite
residue on at most 11 qubits. Candidate cards (ids to be assigned from S46860-S46899 by the coordinator):

1. **theorem, two codes are a far sum and the cube-root parallel sum** (anchors 1.1, 1.2). If $f=g+h$ is a unit
   vector with $g,h$ in stabilizer codes whose groups have commutation-pairing rank $\rho$, then after a Clifford
   $f=g'\otimes|0^\rho\rangle+h'\otimes|{+}^\rho\rangle$, and with $W=\|g\|^2+\|h\|^2\ge(1+2^{-\rho/2})^{-1}$,
   $\Psi_2(f)\ge(1-2^{-\rho})W^4\big(1-2^{-\rho/2}(\psi_g^{-1/4}+\psi_h^{-1/4})\big)_+^4(\psi_g^{-1/3}+\psi_h^{-1/3})^{-3}$, where
   $\psi_g=\Psi_2(g/\|g\|)$; as $\rho\to\infty$ with $g',h'$ fixed, $\Psi_2(f)\to\|g\|^8\psi_g+\|h\|^8\psi_h$, so the bound is sharp.
   Uses: S41400.
2. **theorem, separated induction for Renyi degree $C>3$** (anchor 1.3). For $C>3$, $A\ge1$ and
   $a^*(k)=(2+\frac C2)\log_2k+\frac12\log_2A+2\log_2(13/c_C)$, $c_C=2(1-2^{1-C/3})$: if $\Psi_2(u)\ge A^{-1}\chi(u)^{-C}$
   for all $\chi(u)<k$ and $f$ has a length-$k$ decomposition with a bipartition whose hulls have pairing rank
   $\ge a^*(k)$, then $\Psi_2(f)\ge A^{-1}k^{-C}$. Hence a minimal-rank counterexample to S43108 has every
   bipartition of every length-$\chi$ decomposition at pairing rank $<a^*$. Uses: S41400, card 1.
3. **theorem, $m$ separated clusters** (anchor 1.4). With codes $\mathcal C_a\ni g_a$ of dimension $\le2^R$, pairwise
   pairing rank $\ge\rho$, $M=\sum_a\|g_a\|^8\Psi_2(\hat g_a)$:
   $\Psi_2(f)\ge M(1-m2^{2R-\rho}-m^22^{R-\rho/2})_+^4(1+m^{4/3}2^{2R-\rho})^{-3}$; for $\rho\ge2R+4\log_2m+10$ this is
   $\ge0.77(\sum_a\Psi_2(\hat g_a)^{-1/3})^{-3}$. Uses: S41400.
4. **proposition, explicit rank-two floor** (anchor 2.1). $\chi(f)\le2$ implies
   $\Psi_2(f)\ge(1-2^{-5/2})^4/(2(2+2^{-4})^2)=0.05398=2^{-4.211}$, with the per-distance table. Uses: S41400, S44140.
5. **theorem, rank three outside a finite residue** (anchors 2.2, 2.3). If $\chi(f)\le3$ then $\Psi_2(f)\ge0.00444>3^{-5}$
   unless $f$ is Clifford-equivalent to $f'\otimes|0\cdots0\rangle$ with $\chi(f')\le3$ on $N\in[8,11]$ qubits (with the
   distance constraints of 2.3); hence $\Psi_2^{\min}(3)\ge\min(0.00444,\Psi_2^{\min}(3,11))$. Uses: S41400, S44140, cards 1, 4.

Stalled methods (one line each, for `ledger/attempts/S43108-2026-12-07-separated-renyi.md`):
- **partial** frame inequality S44140(1) alone at rank 3: fine when all distances are $\ge5$ ($0.00573$), gives only
  $0.0017$ when one pair is at distance $\le4$.
- **superseded** Theorem S applied to rank 3: needs $\rho\ge2R+14$, i.e. $d_{13}$ up to about 29; Theorem F needs $a\ge8$.
- **not tried** fidelity route $\Psi_2\ge F_S^4$: needs $F_S\ge3^{-5/4}=0.253$ at rank 3, too close to the fidelity
  floor $3^{-1.263}$ to be safe.
- **open** rank-3 residue ($8\le N\le11$): needs the block-tensor computation, not run (no shell).
- **reduced** general $k$: counterexamples confined to decompositions tight at every bipartition and far from
  orthogonal; chains (section 3, item 3) are the untreated case.

Novelty: not checked against the literature in this run.
