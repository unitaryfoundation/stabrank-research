# P05 note: isotropy and phantom-immune slicing

Round 38, group P05, date 2026-10-31. Every proof is by hand. Cards outrank this file. Sections are cited from the cards as `P05-note.md#s4360` and so on.

## 0. Conventions {#sec-0}

$\varpi=1+i$, $R=\mathbb Z_{(2)}[i]$, $v=v_\varpi$, $v(2)=2$, $2=-i\varpi^2$, $\mu_4\subset R^\times$. $D_k(d)=\sum_{j\le k}\binom dj$. $h_E(k)$ is the Hilbert function of S0047; it is subadditive under union, and $h_F(k)\le D_k(\dim F)$ for a flat $F$ (restrict the monomials of degree $\le k$ in $\dim F$ free coordinates).

(RM) A non-zero $\mathbb F_2$-polynomial of degree $\le D$ on a flat of dimension $d$ is non-zero at no fewer than $2^{d-D}$ points. This is the minimum distance of the Reed-Muller code.

(PAR) A function on $\mathbb F_2^r$ with even support has degree $\le r-1$: the coefficient of $x_1\cdots x_r$ is the sum of all its values.

Outcomes of the six cards: all B. The new cards are S4360 (root S3560), S4361 and S4362 (root S3385), S4363 (root S3388), S4364 (root S3354), S4365 and S4366 (root S3564). S3066 goes to live cards.

## S3066 {#s3066}

Outcome B. The sealed text is not a well-posed theorem, and what is sound in it is held by live cards.

**Faults.**

1. Law 3 is meaningless as sealed. It speaks of "pure exchange 3-cell discrepancies $\Delta_e$ in the S2622 cross-shell spanning-forest system" and of $\mathcal G_2(k)\cup\mathcal G_3^{\mathrm{symp}}(k)$. S2622 contains no forest, no $\Delta_e$ and no graph; I checked its text. $\mathcal G_3^{\mathrm{symp}}$ occurs on S3066 and on the deprecated S3062 only, with no definition. S3901 records the same fact for $\mathcal G_2(k)$, $\Delta_e$ and the path formula.
2. Law 4 ends with "the Lagrangian threshold $d_a-m_a$" and "merged flat-phase tree component", objects of the refuted S3064, S3065.
3. Every named source is gone: S3060, S3061, S3062 are deprecated, and S3063, S3064, S3065 are refuted.
4. Laws 1 and 4 fail for general decompositions, by X3 and X1 of `attacks/round35-repair/referee-R14.md` ($k=3$, $n=14$, $r=6$). So a proof must use optimality. No pointer has a step that does; route 39 Theorem 5.2 is a slicing bound for an arbitrary decomposition.

**What this does not say.** I did not refute Laws 1, 2, 4 for optimal decompositions. Their truth is unknown.

- Not A: it would need a lemma of this form. For an optimal decomposition and a pair with $\dim A_{12}\ge6$ and quadratic rank $\ge4$, minimality forces $\Delta q_{12}\equiv0$ on $A_{12}$. I found no card that derives a quadratic part of a relative phase from minimality, and no argument of my own. Deleting a sub-sum that vanishes identically does not help: X3 has no such sub-sum on $A_{12}$.
- Not C: a counterexample needs an optimal decomposition of $D^n_k$ with $n\ge2k+2$ and a large overlap. None is known. At $n=8$, $k=3$ the ledger has only the lower bound 5 of S0328.

**Sound content on live cards** (mapping of `attacks/round35-repair/W3-E-report.md`, History of S3066). Law 1: S3750, S3924, as congruences on pure deep 3-cells, not on all of $A_{12}$. Law 3: S3900, S3901, S3926, and the rooted forest S3902 with the slicing S3693. Law 4: the dichotomy S3903; the merging bounds S3904, S3905. The target for `superseded_by` is S3902, which uses S3693 and states what route 39 Theorem 2.2(2) proves.

## S3354 {#s3354}

Outcome B, target S4364.

**Fault 1: "exact hyperplane" is false.** Take $k\ge2$, $T_*\ge k$, $n>T_*$, $e_{\mathrm{sh}}=0$. Let $A=\mathbb F_2^n$ and four pieces on $A$ with constant phases $\tau=(1,i,i,-1)$ and coefficients $c=(\varpi^{-3},\varpi^{-3},\varpi^{-2},\varpi^{-1})$. They are $\varpi^3$-normalized with $r_l=0$. Their sum is $\varpi^{-3}(1+i)+i\varpi^{-2}-\varpi^{-1}=\varpi^{-2}(1+i)-\varpi^{-1}=0$. With coefficient-$1$ singletons on $\Lambda_k$ this is an exact decomposition (S3688 with $f=0$), $H_{\mathrm{deep}}=T$ has four elements, and $\Omega_T^\circ=A\setminus\Lambda_k\ne\emptyset$. Depths $(3,3,2,1)$: $e_1=e_2\ge e_{\mathrm{sh}}+2$, $m_1=1$, $m_2=1$. Here $\omega_{12}=i$, so $\ell_{12}\equiv1$, $\beta_{12}\equiv0$, $r_{12}=0$, and the only leaf is $F=A$. Also $\omega_{13}=i$ gives $\ell_{13}\equiv1$. The sealed equation reads $0\oplus1=(1\oplus1\oplus1)$, that is $1=1$, at every point. Its solution set is all of $F\cap A_T$, not a hyperplane.

**Fault 2: depth.** The sealed range is $e_1\ge e_{\mathrm{sh}}+2$. Read as a containment of $\Omega_T^\circ$, the lock fails there, by the $m=4$ construction of S3689. It needs $e_1\ge e_{\mathrm{sh}}+3$ (S3681).

**Fault 3: clause 2.** It assumes the "locks of Theorem S3348/S3351", both refuted. "1-flat" and "when the pairwise directions coalesce" are undefined. The route's Theorem 6.1 is a different statement: its parts 1, 2 are S3904, S3905, and part 3 restates S2882, S2883. The same-cost claim has no surviving form beyond S3693; S3351 was refuted exactly for crosstalk on $B_{l_1l_j}\setminus Q$.

## S4364 {#s4364}

**Statement.** See the card. Write $W_{12}^0=\ker\ell_{12}^{\mathrm{lin}}$, and let $Y\le W_{12}^0$ be maximal totally isotropic for $B_{\beta_{12}}$.

*Clause 1.* An alternating form of rank $2r$ on a space of dimension $N$ has radical of dimension $N-2r$, and a maximal isotropic subspace contains the radical and has dimension $N-r$. So $\mathrm{codim}_{W_{12}^0}Y=r_{12}$. Each non-empty fibre of $\ell_{12}$ is a coset of $W_{12}^0$, hence a disjoint union of $2^{r_{12}}$ cosets of $Y$. On a coset $F=y+Y$ and for $u,u'\in Y$, $\beta_{12}(y+u+u')\oplus\beta_{12}(y+u)\oplus\beta_{12}(y+u')\oplus\beta_{12}(y)=B_{\beta_{12}}(u,u')=0$. So $\beta_{12}|_F$ is affine.

*Clause 2.* $\ell_{1j}=\lambda_{l_1}\oplus\lambda_{l_j}$ is affine on $A_T$ (S2860). With clause 1, $\Lambda_T$ is affine on the flat $F\cap A_T$ (if non-empty). An affine function on a flat has as level set the empty set, the flat, or a hyperplane of it. The containment is S3681 at each $x\in\Omega_T^\circ\cap F$. The example under S3354 shows that the middle case occurs.

*Clause 3.* $Q_{12}(i^a(-1)^b)=\{\ell_{12}=a,\ \beta_{12}=b\}$ by the definition in S2860. So on a leaf in the fibre $a$ the atom is a level set of $\beta_{12}|_F$, an affine subflat of $F$ or empty; the fibre $\ell_{12}=a$ has $2^{r_{12}}$ leaves, and the other fibre contributes nothing. If $m_1(T)=0$, S3680 gives $\ell_{12}=0$ on $\Omega_T^\circ$ and S3681 gives $\beta_{12}=(1+m_2)\bmod2$ there, with $J_1=\emptyset$. So $\Omega_T^\circ\subseteq Q_{12}((-1)^{1+m_2})$, the same flats for every such $T$ of a given parity of $m_2$, with no dependence on $T$ or on $M$. $\square$

*Test of the right side.* Depths $(5,5,3)$: $m_1=0$, $m_2=1$, so $\beta_{12}=0$ and $\ell_{12}=0$, that is $\tau_{l_2}=+\tau_{l_1}$, the value of S3750 at $\delta=2$. Depths $(6,6,3)$: $m_1=m_2=0$, so $\beta_{12}=1$, that is $\tau_{l_2}=-\tau_{l_1}$, the value of S3750 at $\delta\ge3$.

## S3385 {#s3385}

Outcome B, targets S4361 and S4362.

**Fault 1: undefined terms.** $\hat q_{\mathrm{lock}}$ occurs in the sealed text with no definition, and "Branch A" depends on the slice $F_E$, while $\mathcal N_{\mathrm{vis}}(T)$ is written as a function of $T$. The route's proof gives only a property, a polynomial of degree $\le2$ vanishing at $x_0$ and off the visible set.

**Fault 2: the first line of $b^*$ is false under the top-down reading.** The first case sets $b^*_{\mu_4}(T,E)=0$ when $P_T^{\in R^\times}|_E\equiv1$. The cases overlap; read top-down, this case wins. Then clauses 2 and 3 fail.

*Counterexample.* Let $k\ge1$, $T_*\ge k$, $n\ge k+T_*+3$. Split the coordinates: a set $B$ of size $k-1$, coordinates $1,2,3$, and a set $J$ of size $T_*+1$. Put $u=\mathbf 1_B$, $x_j=u+e_j$ for $j\le3$, $y=u+e_1+e_2+e_3$, $V=\mathrm{span}(e_j:j\in J)$, $F=\{x_1,x_2,x_3,y\}$, a 2-flat, $A=F+V$ and $Y=y+V$. On $A$ let $s,t$ be the coordinates $2,3$, so $x_1,x_2,x_3,y$ have $(s,t)=(0,0),(1,0),(0,1),(1,1)$ and $Y=A\cap\{st=1\}$. Take the three pieces
$$l_1:\ c_1=\varpi^{-1}-i,\ \tau_1\equiv1\text{ on }A;\qquad l_2:\ c_2=\varpi^{-1}+1,\ \tau_2=i(-1)^{st}\text{ on }A;\qquad l':\ c'=3i,\ \tau'\equiv1\text{ on }Y.$$
Since $\varpi^{-1}(1+i)=1$ and $\varpi^{-1}(1-i)=-i$: $c_1+ic_2=1$ and $c_1-ic_2=-3i$. So the three pieces sum to $\mathbf 1_{A\setminus Y}$. Add a singleton piece of coefficient $\mathbf 1_{\Lambda_k}(z)-\mathbf 1_{A\setminus Y}(z)$ at each $z$ where this is non-zero. The result is an exact decomposition with $H=\{l_1,l_2,l'\}$ and $\dim A=T_*+3$, $\dim Y=T_*+1$. No singleton sits at $x_1,x_2,x_3$ (both terms are $1$) or at $y$ (both are $0$, as $|y|=k+2$). Points of $A\setminus Y$ have the form $x_j+v$, $v\in V$, of weight $k+|v|$.

Let $T=\{l_1,l_2\}$. Then $\Omega_T^\circ=\{x_1,x_2,x_3\}$, one parity stratum, $F_*(T,a)=F$, and $E:=\{x_1,y\}$ is a flat with $E\cap\Lambda_k=\{x_1\}$, $x_0=x_1$. No phantom subcluster of $T$ exists on $A_T$, so $m=2$, with $e_1=e_2=1$. On $E$, $g_T^H=(1,-3i)$: both are units, so $P_T^{\in R^\times}|_E\equiv1$, while $-3i\notin\mu_4$. The closure $\overline{T\cup\{l'\}}^H$ is $H$ and $g_H^H\equiv0$ on $A_H=Y$, with $P_T^{\in\mu_4}|_Y\equiv0$: this is S3981(a), as $c'\notin\mu_4$. There is no lock at $e_1=1$: S3381 needs $e_1\ge2$. So $l'$ is invisible and $U_T^{H,\mathrm{vis}}(E)=\emptyset$. Finally $x_1,y\notin U_{\le T_*}$. With $d_0=1$ and $U=\langle x_1+y\rangle$ the slice $E$ misses $U_{\le T_*}\cup U_T^{H,\mathrm{vis}}(E)$, against clause 2; clause 3 would say $0\ge2^1-1$. Clause 1 holds here: $P_T^{\in\mu_4}|_E=\delta_{x_1}$.

If instead the cases are read as "the largest that applies", the card's first line says nothing. The two readings differ in truth value, which is a fault of the card. The route's proof fails at this point because it passes from $P^{\in R^\times}\equiv1$ to a bound on $\deg P^{\in\mu_4}$.

**Fault 3: Branch A at $e_1=2$ and in invisible flats.** S3381(1) puts Branch-A points into the punctures only at $e_1\ge3$. At $e_1=2$ they may be unpunctured zeros of $g_T^H$. This is the referee's gap, repaired in S4362 by a different polynomial. Also clause 1 names "types S3384(1)-(2)"; S3384 is refuted, and S3700, S3701, S3702 hold its true parts.

**Repair in one sentence.** Do not split into branches. Choose one polynomial of low degree on $E$, equal to $1$ at $x_0$, that vanishes at every unpunctured zero of $g_T^H$. Declare visible exactly the pieces on which it does not vanish.

## S4361 {#s4361}

Notation as on the card: $I=\{l_1,\dots,l_m\}$, $b_{l_j}$, $\hat q=(\hat q_{12},\dots,\hat q_{1m})$, $\Sigma^\flat$, $\mathcal Z$, $\mathcal N$, certificate $\psi$ of degree $t$, $f_\psi=\psi\circ\hat q$, $\mathcal N_\psi$, $U_\psi$. By definition $\Sigma(x)=\Sigma^\flat(\hat q(x))$ for $\Sigma$ of S3987.

*Clause 1.* $0\in\mathcal N$ since $\Sigma^\flat(0)=0\in\mathcal U(\eta_0)$. $\frac12\eta_0\notin\mathcal U(\eta_0)=\frac12(\eta_0-\mu_4)$ since $0\notin\mu_4$, so $\mathcal N\cap\mathcal Z=\emptyset$. Thus $\mathbf 1_{\mathcal N}$ is a certificate, and $f_{\mathbf 1_{\mathcal N}}=P_T^{\in\mu_4}|_E$ by S3987(2). Its degree as a polynomial on $\mathbb F_2^{m-1}$ is at most $m-1$.

*Clause 2.* $f_\psi$ has degree $\le2t$ on $E$ since each $\hat q_{1j}$ has degree $\le2$ (S3761), and $f_\psi(x_0)=\psi(0)=1$ since $\hat q(x_0)=0$. Let $F$ be a flat with $x_0\in F\subseteq E$. Let $y\in F$ with $f_\psi(y)=1$, $y\notin\Lambda_k$, $y\notin U_{\le T_*}$, and suppose $y\notin U_\psi$. If $y\in A_{l'}$ for some $l'\in H\setminus T$, then $y$ witnesses $l'\in\mathcal N_\psi$, so $y\in U_\psi$, a contradiction. So $y\in(C_T^H\setminus U_{\le T_*})\setminus\Lambda_k$, and S3987(4) gives $\Sigma(y)=\frac12\eta_0$, that is $\hat q(y)\in\mathcal Z$, so $f_\psi(y)=0$, a contradiction. Hence $\mathrm{supp}_F(f_\psi)\subseteq(F\cap\Lambda_k)\cup(F\cap(U_{\le T_*}\cup U_\psi))$. By (RM) the support has at least $2^{\dim F-2t}$ points.

*Clause 3.* With $E\cap\Lambda_k=\{x_0\}$, clause 2 gives (a). For (b) divide by $|F|=2^{d'}$ and use the union bound over $l'\in\mathcal N_\psi\cup L$ with $F\cap A_{l'}\ne\emptyset$, where $|F\cap A_{l'}|/|F|=2^{-\mathrm{codim}_F(F\cap A_{l'})}$. For (c), a flat $W$ avoiding the punctures has $\mathrm{supp}_W(f_\psi)=\{x_0\}$ by the inclusion above, so $f_\psi|_W=\delta_{x_0}$, and (a) with $F=W$ reads $0\ge2^{\dim W-2t}-1$, so $\dim W\le2t$. $\square$

*Clause 4.* Let $\psi=\mathbf 1_{\mathcal N}$, so that $f_\psi=P_T^{\in\mu_4}|_E$. Then (c) says: if $W$ avoids $U_{\le T_*}$ and all pieces on which $P_T^{\in\mu_4}\not\equiv0$ off $U_{\le T_*}$, then $P_T^{\in\mu_4}|_W=\delta_{x_0}$, of degree $\dim W\le2(m-1)$. Take $I=I_E(T)$ of S3972, with $m=\rho_{\mathrm{eff}}(T,E)\ge1$ since $g_T^H(x_0)=1$, labelled so that S3987 applies; then $b=2(\rho_{\mathrm{eff}}(T,E)-1)$. By S3981, S3700, S3701 the phantom types listed there have $P_T^{\in\mu_4}\equiv0$ on $A_{T'}$, so a piece $l'$ with $(E\cap A_{l'})\setminus U_{\le T_*}\subseteq A_{T'}$ is not in $\mathcal N_\psi$.

*Check on the counterexample.* There $m=2$, $\mathcal Z=\emptyset$, $\mathcal N=\{0\}$. With $\psi=\mathbf 1_{\mathcal N}$, $t=1$, $\mathcal N_\psi=\emptyset$, and $E$ of dimension $1\le2t$ is allowed. With $\psi\equiv1$, $t=0$, $\mathcal N_\psi=\{l'\}$, and $E$ meets $U_\psi$. Both agree with the theorem.

## S4362 {#s4362}

Setting of S4361 with $b_{l_j}=c_{l_j}\ne0$, $m\in\{3,4\}$. Write $A=c_{l_2}\zeta_{12}^*$, $B=c_{l_3}\zeta_{13}^*$, $C=c_{l_4}\zeta_{14}^*$, and $q=(q_2,q_3)$ or $(q_2,q_3,q_4)$. So $v(A)=-e_2$, $v(B)=-e_3$, $v(C)=-e_4$ when the $c_l$ lie in $\mathbb Q(i)$, and $v(\frac12\eta_0)=-2$. Two small facts.

(i) For $w\ne0$, $\mathbf 1_{\{0,w\}}$ has degree $\le m-2$ by (PAR). It is a certificate iff $w\notin\mathcal Z$.

(ii) For a subspace $Y$ of codimension 1 in $\mathbb F_2^{m-1}$, $\mathbf 1_Y=1\oplus\phi$ with $\phi$ linear, of degree 1. It is a certificate iff $Y\cap\mathcal Z=\emptyset$.

**Case (a), $m=3$, $\Theta=\{q_2\}$.** The values at $(1,0)$, $(1,1)$ are $A$, $A+B$, distinct since $B\ne0$. So one of these points, $w$, is outside $\mathcal Z$. By (i), $\psi=\mathbf 1_{\{0,w\}}$ has degree 1, $b=2$.

**Case (b), $m=4$, $e_1=e_2>e_3>e_4\ge1$, $\Theta=\{q_2,q_3\}$.** Then $e_1\ge3$. If $q_2=1$ then $v(\Sigma^\flat(q))=-e_1\le-3\ne-2$, so $q\notin\mathcal Z$. If $(0,1,0)\notin\mathcal Z$ take $Y=\{q_4=0\}$, with non-zero points $(1,0,0),(0,1,0),(1,1,0)$. If $(0,1,0)\in\mathcal Z$, then $B=\frac12\eta_0$, so $B+C\ne\frac12\eta_0$; take $Y=\{q_3=q_4\}$, with non-zero points $(1,0,0),(0,1,1),(1,1,1)$. In both, no point of $Y$ is in $\mathcal Z$, and each non-zero point has $q_2=1$ or $q_3=1$.

**Case (c), $m=4$, $e_1=e_2>e_3=e_4\ge2$, $\Theta=\{q_2,q_3\oplus q_4\}$.** Then $e_1\ge3$, and if $q_2=1$ then $v(\Sigma^\flat(q))=-e_1$, since the tail has valuation $\ge-e_3>-e_1$; so $q\notin\mathcal Z$.
- If $(0,0,1)\notin\mathcal Z$: $Y=\{q_3=0\}$, non-zero points $(1,0,0),(0,0,1),(1,0,1)$.
- If $(0,0,1)\in\mathcal Z$, $(0,1,0)\notin\mathcal Z$: $Y=\{q_4=0\}$, non-zero points $(1,0,0),(0,1,0),(1,1,0)$.
- If both are in $\mathcal Z$: $B=C=\frac12\eta_0$, so $\Sigma^\flat(0,1,1)=\eta_0\in\mathcal U(\eta_0)$ (take $-\eta_0\in\mu_4$), and $(0,1,1)\in\mathcal N\setminus\mathcal Z$. Take $Y=\{q_3=q_4\}$, non-zero points $(1,0,0),(0,1,1),(1,1,1)$.

In each sub-case $Y\cap\mathcal Z=\emptyset$ and each non-zero point lies in $\mathcal N$ or has $\theta=1$ for some $\theta\in\Theta$.

**Case (d), $m=4$, $\Theta=\{q_2\}$; used for Hierarchy II with $e_3=1$. No valuation enters.** The values at $(1,0,0)$, $(1,1,0)$ are $A$, $A+B$, distinct. Take $w$ among these two outside $\mathcal Z$. By (i), degree $\le2$, $b=4$.

**Case (e), $m=4$, $\Theta=\{q_2\oplus q_3\oplus q_4\}$; used for Hierarchy III. No valuation enters.** If all of $(1,0,0),(0,1,0),(0,0,1),(1,1,1)$ were in $\mathcal Z$, then $A=B=C=\frac12\eta_0$ and $A+B+C=\frac12\eta_0$, so $\eta_0=0$, which is false. Take $w$ among them outside $\mathcal Z$. By (i), degree $\le2$, $b=4$.

**Case (f), $\mathcal Z=\emptyset$.** $\psi\equiv1$ is a certificate of degree 0. Then $\mathcal N_\psi$ is every piece that meets $E$ off $U_{\le T_*}$. This holds when every $q\ne0$ has $v(\Sigma^\flat(q))\ne-2$, for instance for type III with $e=1$ (all values have valuation $\ge-1$), and for $m=3$, $e_1=e_2>e_3$ with $e_1,e_3\ne2$.

**Visible set.** Let $\psi$ be one of these, with support in $\{0\}\cup\mathcal N\cup\bigcup_{\theta}\{\theta=1\}$. If $l'\in\mathcal N_\psi$, there is $y\in(E\cap A_{l'})\setminus U_{\le T_*}$ with $\psi(\hat q(y))=1$. If $\hat q(y)=0$ or $\hat q(y)\in\mathcal N$ then $P_T^{\in\mu_4}(y)=1$; otherwise some $\theta(\hat q(y))=1$. So $\mathcal N_\psi\subseteq\mathcal N_{\mathrm{vis}}$ and $U_\psi\subseteq U^{\mathrm{vis}}$, and S4361(2),(3) hold with $U^{\mathrm{vis}}$, $\mathcal N_{\mathrm{vis}}$ and $2t=b$.

**The identity for $P$.** Let $W\ni x_0$ be a flat in $E$ missing $U_{\le T_*}\cup U^{\mathrm{vis}}$, with $E\cap\Lambda_k=\{x_0\}$, and let $y\in W\setminus\{x_0\}$. If $y$ is on no piece of $H\setminus T$, then $g_T^H(y)=0$. Otherwise it is on an $l'\notin\mathcal N_{\mathrm{vis}}$, so $P_T^{\in\mu_4}(y)=0$ by the definition of $\mathcal N_{\mathrm{vis}}$. And $P_T^{\in\mu_4}(x_0)=1$. $\square$

*Test.* $e=(2,2,1)$, $c=(\varpi^{-2},\varpi^{-2},\varpi^{-1})$, $\tau(x_0)=(1,i,i)$: the sum is $\varpi^{-1}+i\varpi^{-1}=1$. Here $\eta_0=1$, $A=i\varpi^{-2}=\frac12$, $B=i\varpi^{-1}=\frac{1+i}2$. So $\mathcal Z=\{(1,0)\}$, $\mathcal N=\{(0,0),(0,1)\}$, $w=(1,1)$, $f=1\oplus\hat q_{12}\oplus\hat q_{13}$. At an unpunctured zero $\hat q=(1,0)$ and $f=0$. This is the case $e_1=2$ of Fault 3: the bit $\hat q_{12}$ is $1$ at such a zero, so "Branch A" gives no puncture, and a different polynomial does the job. On a pinned flat missing the punctures every $y\ne x_0$ has $\hat q(y)=(1,0)$, as $(0,1)\in\mathcal N$ would make $y$ visible. Then $\hat q_{12}=1\oplus\delta_{x_0}$ has degree $\le2$, so $\dim W\le2$, agreeing with $b=2$.

*When the locks are automatic.* Let $e_1\ge3$, $m=3$ or a top pair. If $T'=T\sqcup S$ is phantom on $A_{T'}$ with $S$ in one of the emptiness cases of S3702, then $\hat q_{12}=0$ on $F_*(T,a)\cap A_{T'}$. So for such $T'$ the lock adds nothing: if also $P_T^{\in\mu_4}\equiv0$ on $A_{T'}$ (S3981, S3700, S3701), then a piece meeting $E$ only inside $A_{T'}$ is invisible. Example: $S=\{l'\}$, $c_{l'}\notin\mu_4$, $e_{l'}\ne e_1-2$. This is what the sealed exclusion "in Branch A" was for.

## S3388 {#s3388}

Outcome B, target S4363. Note $M=\chi(D^n_k)$ in the sealed preamble: the decomposition is optimal. Nothing in the route uses that, and no padded example refutes the sealed text literally.

**Faults.**

1. $\mathrm{Ov}_4^{\mathrm{vis}}$, $\mathrm{Ov}_5^{\mathrm{vis}}$ are undefined. They inherit Fault 1 of S3385.
2. Clause 1, second bullet, and clause 2, second bullet, cite S3386(3) and S3387, refuted with no successor (`attacks/round35-repair/succ-07-report.md`).
3. Clause 2, first sentence, needs single-component cores of size two at every depth. S3985 gives depth $\ge e_{\mathrm{sh}}+5$ and says the threshold is sharp: referee R18's example has $e=4$. Its form for $k\in\{3,5,7\}$ at the sealed $T_*$: singletons on $\Lambda_k$, and $\varpi^{-4}\mathbf 1_W$, $\varpi^{-4}(-1)^{x_{n-1}}\mathbf 1_W$, $i\varpi^{-2}\mathbf 1_{W_0}$ with $W=\{x_n=0\}$, $W_0=W\cap\{x_{n-1}=0\}$, whenever $n-2>T_*$. The three pieces sum to $0$. So for an arbitrary decomposition the sentence is false at depth 4. That decomposition is not optimal, so it does not refute the sealed text. It shows that a proof must use optimality, and none does.
4. Clause 3 lists $d_0^*(D,k)$, defined nowhere, and cites S3205, whose $d_{\mathrm{tr}}$ is undefined (S4024).

**True parts on live cards.** Clause 1, first sentences: S3382(1). First bullet: S3878. Cores of size $\le1$ and size 2 at depth $\ge e_{\mathrm{sh}}+5$: S3983, S3984, S3985.

**Bounds.** The sealed dimension bounds follow from S4363 once visibility is defined: $\lceil\log_2(|L|+1)\rceil\le\lceil\log_2(4|L|+1)\rceil$ and $\le\lceil\log_2(2|L|+1)\rceil+1$. So S4363 at $b=2,4,0$ implies all five sealed displays, with the visibility of S4362, and with all high pieces in the case $\mathcal Z=\emptyset$.

**The table.** Reading $d_0^*(D,k):=\min\{d:2^{d-D}>D_k(d)\}$, every pair in the sealed table is $(d_0^*(b,k),d_0^*(b+1,k))$, and every entry is right. See S4363.

## S4363 {#s4363}

Setting of S4362 with $E=F_*(T,a)$, not assumed pinned, $n\ge k\ge1$, $a_N=\lceil\log_2\binom nk\rceil$, integer $T_*\ge a_N$. The sealed $T_*=a_N-1+\lceil5k/2\rceil$ qualifies.

*Clause 1.* Let $\psi$ be the certificate of S4362 with $2t=b$, and suppose no piece of $\mathcal N_\psi$ exists. Put $d=d_*(T,a)$. S4361(2) with $F=E$ gives $2^{d-b}\le|E\cap\Lambda_k|+|E\cap U_{\le T_*}|$. Here $|E\cap\Lambda_k|\le\binom nk\le2^{a_N}\le2^{T_*}$, and $|E\cap U_{\le T_*}|\le|L|2^{T_*}$ since each low flat has at most $2^{T_*}$ points. So $2^{d-b}\le(|L|+1)2^{T_*}$. The hypothesis holds if $\mathcal N_{\mathrm{vis}}=\emptyset$, as $\mathcal N_\psi\subseteq\mathcal N_{\mathrm{vis}}$. In case (f) it says that every piece of $H\setminus T$ meets $F_*(T,a)$ only inside $U_{\le T_*}$.

*Clause 2.* If $2^{d-D}>D_k(d)$, then $2^{d+1-D}>2D_k(d)\ge D_k(d+1)$ by Pascal's rule. So the inequality persists above $d_0^*(D,k)$. The table is a finite check. The values of $D_k$ used:

- $k=3$, $d=3,\dots,17$: $8,15,26,42,64,93,130,176,232,299,378,470,576,697,834$.
- $k=5$, $d=5,\dots,23$: $32,63,120,219,382,638,1024,1586,2380,3473,4944,6885,9402,12616,16664,21700,27896,35443,44552$.
- $k=7$, $d=7,\dots,28$: $128,255,502,968,1816,3302,5812,9908,16384,26333,41226,63004,94184,137980,198440,280600,390656,536155,726206,971712,1285624,1683218$.

For each $(D,k)$, $d=d_0^*(D,k)$ is the first value with $2^{d-D}>D_k(d)$. The decisive comparisons:

| $k$ | $D=0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ |
|---|---|---|---|---|---|---|---|---|
| 3 | 4 ($16>15$; $8=8$) | 8 ($128>93$; $64=64$) | 10 ($256>176$; $128<130$) | 11 ($256>232$; $128<176$) | 13 ($512>378$; $256<299$) | 14 ($512>470$; $256<378$) | 16 ($1024>697$; $512<576$) | 17 ($1024>834$; $512<697$) |
| 5 | 6 ($64>63$; $32=32$) | 12 ($2048>1586$; $1024=1024$) | 14 ($4096>3473$; $2048<2380$) | 16 ($8192>6885$; $4096<4944$) | 18 ($16384>12616$; $8192<9402$) | 20 ($32768>21700$; $16384<16664$) | 21 ($32768>27896$; $16384<21700$) | 23 ($65536>44552$; $32768<35443$) |
| 7 | 8 ($256>255$; $128=128$) | 16 ($32768>26333$; $16384=16384$) | 18 ($65536>63004$; $32768<41226$) | 21 ($262144>198440$; $131072<137980$) | 23 ($524288>390656$; $262144<280600$) | 25 ($1048576>726206$; $524288<536155$) | 26 ($1048576>971712$; $524288<726206$) | 28 ($2097152>1683218$; $1048576<1285624$) |

Below the second comparison the inequality fails too: if it held at some smaller $d$ it would hold at the failing value by persistence.

*Clause 3.* Let $F$ be a flat with $x_0\in F\subseteq F_*(T,a)$, $d'=\dim F\ge d_0^*(b+1,k)$. S4090(1) gives $|F\cap\Lambda_k|\le D_k(d')<2^{d'-b-1}$. S4361(2) gives $|F\cap(U_{\le T_*}\cup U_\psi)|\ge2^{d'-b}-D_k(d')>2^{d'-b-1}$. And $U_\psi\subseteq U^{\mathrm{vis}}$. $\square$

## S3560 {#s3560}

Outcome B, target S4360. Clauses 1, 2 are true as sealed: see S4360(1). Clause 3 has two faults.

1. It has no parameter fixing the closure. $T_*\ge k$ and $e_{\mathrm{sh}}$ are arbitrary, and the coefficient depth at level $m$ is not named. "Zero closure cost" read as "the added pieces are annihilated by closure" is false at small $T_*$. Example: $n>k$, $T_*=k$, and the Fourier expansion of $\mathbf 1_{\Lambda_k}$ in characters on $\mathbb F_2^n$. All pieces are high, $U_{\le T_*}=\emptyset$, and at the deepest level the single cell is all of $\mathbb F_2^n$. An annihilation would give $\binom nk\le0$. Read as "the added pieces have dimension $>T_*$ and depth at most the given ceiling", it is true. The readings differ in truth value.
2. "For every $m\ge2$" points to "the corrections of S2941-S2942", which exist for $3\le m\le8$ only. S2942 is deprecated, and S3840 stops at $\mu_0=8$. At $m=2$ there is no $\tilde h$, and at $m\ge9$ no web is carded.

## S4360 {#s4360}

Notation as on the card. $\Omega_{T,a}^\circ=\Omega_T^\circ\cap A_{T,a}$, $\Omega_T^\circ=C_T^{\mathrm{deep}}\setminus U_{\le T_*}$.

*Clause 1.* If $x\in A_{T,a}$ then $T\subseteq T_{\mathrm{deep}}(x)$. If also $x\notin\mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$ then $T_{\mathrm{deep}}(x)=T$, so $x\in C_T^{\mathrm{deep}}$. If also $x\notin U_{\le T_*}$ then $x\in\Omega_{T,a}^\circ$. The reverse inclusion is the definition. The rest is S2940(1),(2). Disjointness of the fibres $\Omega_{T,a}^\circ$: distinct $T$ have distinct $T_{\mathrm{deep}}(x)$, and for one $T$ the classes $a$ are disjoint. $\dim F_*(T,a)\le\dim A_{T,a}$ gives $\mathrm{Ov}_m^{\mathrm{amb\text{-}lo}}\subseteq\mathrm{Ov}_m^{\mathrm{lo}}$.

*Clause 2.* Let $(T,a)$ have $3\le|T|\le\mu_0$ and $\Omega_{T,a}^\circ\ne\emptyset$, and let $\bar e\ge s_{\mathbb R}(\rho)$ for all $\rho\le\mu_0$. By S2940(4), on $A_{T,a}$, $\tau_l=\eta_l\tau_{l_1}(-1)^{\tilde q_l}$ with $\eta_l\in\mu_4$. Let $N=((-1)^{\tilde q_l(x)})_{x\in\Omega_{T,a}^\circ,\,l\in T}$, of rank $\rho\le|T|$, and $J$ a set of $\rho$ independent columns. On the cell $t_{\mathrm{deep}}=\sum_{l\in T}c_l\tau_l$, so the vector $(\overline{\tau_{l_1}(x)}\,t_{\mathrm{deep}}(x))_x$ equals $N(c_l\eta_l)_l$, and it lies in $\varpi^{-e_{\mathrm{sh}}}R^{\Omega_{T,a}^\circ}$ by S2240(1). So it is $N_Jz$ with $\varpi^{e_{\mathrm{sh}}+s_{\mathbb R}(\rho)}z\in R^J$, by the definition of the real Smith ceiling. Set $f_{l,T,a}:=\bar\eta_lz_l$ on $J$, $0$ off $J$. Then $\sum_lf_{l,T,a}\tau_l=t_{\mathrm{deep}}$ on the fibre, with $f\in\varpi^{-e_*}R$. For $\mu_0\le8$ the table $s_{\mathbb R}=0,2,2,4,4,6,8,10$ is increasing: S2100(ii) for $\rho\le6$, S2260(b) for $\rho=7$, S4243(1) for $\rho=8$. So $\bar e=s_{\mathbb R}(\mu_0)$ qualifies. For $\mu_0\ge9$, S2100(ii) gives the finite bound $s_{\mathbb R}(\rho)\le2\lfloor\frac\rho2\log_2\rho\rfloor-2(\rho-2)$. This is the argument of `attacks/round35-repair/W2-D-note.md`, section 1; it never uses the dimension of a hull.

*Clause 3.* $\tilde c_l\in\varpi^{-(e_{\mathrm{sh}}+2)}R\subseteq\varpi^{-e_*}R$ by S2343(2) and $\bar e\ge2$. By induction on $|T|$, $\widehat c_{l,T,a}$ and $f_{l,T,a}-\widehat c_{l,T,a}$ lie in the $R$-module $\varpi^{-e_*}R$. Pieces of $\widetilde G_H^{(2)}$ are on the original high flats, and the corrections are on flats $A_{T,a}$ of dimension $>T_*$, with phases $\tau_l|_{A_{T,a}}$.

*Clause 4.* Let $x$ be off the excluded set, $T_0:=T_{\mathrm{deep}}(x)$, $m_0:=|T_0|\le\mu_0$.

If $m_0\le2$: every correction vanishes at $x$, since its flat lies in some $A_T$, $|T|\ge3$. By S2343(1) and S2240(1), $G(x)=t_{\mathrm{sh}}^H(x)+t_{\mathrm{deep}}(x)=\mathbf 1_{\Lambda_k}(x)$.

If $m_0\ge3$: let $a_0$ be the class of $x$ in $W_{T_0}$, so $x\in\Omega_{T_0,a_0}^\circ$. As $x\notin\mathrm{Ov}_{m_0}^{\mathrm{amb\text{-}lo}}$, $(T_0,a_0)\in\mathcal H_{m_0}^{\mathrm{amb}}$. A correction $\tilde h_{S,b}^{\mathrm{amb}}$ is non-zero at $x$ only if $x\in A_{S,b}$, that is, $S\subseteq T_0$ and $b=a_0|_S$. For $l\in T_0$ the coefficient of $\tau_l(x)$ in $G(x)$ is
$$\tilde c_l+\sum_{j=3}^{m_0-1}\ \sum_{\substack{S\subset T_0,\ |S|=j,\ l\in S\\(S,a_0|_S)\in\mathcal H_j^{\mathrm{amb}}}}\big(f_{l,S,a_0|_S}-\widehat c_{l,S,a_0|_S}\big)+\big(f_{l,T_0,a_0}-\widehat c_{l,T_0,a_0}\big)=f_{l,T_0,a_0},$$
because the first two terms are $\widehat c_{l,T_0,a_0}$ by definition. Hence $G(x)=t_{\mathrm{sh}}^H(x)+\sum_{l\in T_0}f_{l,T_0,a_0}\tau_l(x)=t_{\mathrm{sh}}^H(x)+t_{\mathrm{deep}}(x)=\mathbf 1_{\Lambda_k}(x)$.

*Clause 5.* Put $E_0:=U_{\le T_*}\cup\bigcup\mathcal A_{\mathrm{lo}}\cup E$. It contains the excluded set of clause 4, since each low fibre lies in its flat. Apply S4170(3) with $a=a_N$, $e=e_*$, $T=T_*$ and the web $G$: its coefficients lie in $\mathbb Q(i)$ with $v\ge-e_*$ (shallow ones have $v\ge-e_{\mathrm{sh}}$), and its flats have dimension $>T_*$. So $\binom nk\le h_{E_0}(k)$, and subadditivity with $h_F(k)\le D_k(\dim F)$ gives the bound. $\square$

*Test.* $\mu_0=3$, $\bar e=2$: $\widehat c=\tilde c$, and clauses 4, 5 become S3000(2),(3).

## S3564 {#s3564}

Outcome B, targets S4366 and S4365. Clause 1 and the first three displays of clause 2 are true; S4365, S4366(1) hold them. The last sentence of clause 2 leaves $x$ unquantified, and the readings differ in truth value.

- Reading "for all $x$ there is $v$", which is also the reading "there are $x$, $v$": true, S4366(2).
- Reading "there is $v$ such that for all $x$": false, S4366(3), at $M=8$, weight 8.

The route's proof picks $v\in\ker(B_{l_2}-B_{l_*})\setminus\{0\}$. This kernel may be $\{0\}$, as the review said. The proof below does not use it.

## S4365 {#s4365}

Let $\zeta,\eta,\xi\in\mu_4$ with $\tau_{l_2}=\zeta\tau_{l_1}$, $\tau_{l_3}=\eta\tau_{l_1}$, $\tau_{l_4}=\xi\tau_{l_3}$ on a set $\Omega\subseteq A_Q$. Here $\xi$ is the sealed $\zeta_{34}$. Put $u_1=\bar\xi\bar\eta$, $u_2=\bar\xi\bar\eta\zeta$, $u_3=\bar\xi$, $u_4=1$, all in $\mu_4$.

*Clause 1.* Solving the relations gives $\tau_{l_3}=\bar\xi\tau_{l_4}$, $\tau_{l_1}=\bar\eta\tau_{l_3}=\bar\xi\bar\eta\tau_{l_4}$, $\tau_{l_2}=\zeta\tau_{l_1}=\bar\xi\bar\eta\zeta\tau_{l_4}$. So $\tau_{l_j}=u_j\tau_{l_4}$ on $\Omega$, and $\sum_jd_j\tau_{l_j}=(\sum_ju_jd_j)\tau_{l_4}$. Also $\sum_ju_jd_j=d_4+\bar\xi(d_3+\bar\eta(d_1+\zeta d_2))$, the sealed bracket.

*Clause 2.* $d_p:=-\bar u_p\sum_{j\ne p}u_jd_j$ makes $\sum_ju_jd_j=0$. With $c'_j=c_j+d_j$ for all $j$: $u_pc'_p=u_pc_p-\sum_{j\ne p}u_jd_j=u_pc_p-\sum_{j\ne p}u_j(c'_j-c_j)=\sum_ju_jc_j-\sum_{j\ne p}u_jc'_j$. Since $\bar u_p$ is a unit, the membership follows. At $p=4$ this is the sealed display, with $\tilde c^{(b)}_{l_4}(Q)=\sum_ju_jc_j$.

*Clause 3.* For $x\in\Omega$, $T_{\mathrm{deep}}(x)=Q$, so $t_{\mathrm{deep}}(x)=\sum_jc_{l_j}\tau_{l_j}(x)=(\sum_ju_jc_j)\tau_{l_4}(x)$ by clause 1. S2240(1) at $e_{\mathrm{sh}}=e$ puts it in $\varpi^{-e}R$, and $\tau_{l_4}(x)$ is a unit.

*Clause 4.* $c_u+\zeta_ud_p=(c_u-\zeta_uc_p)+\zeta_uc'_p$. $\square$

*Test.* Take $Q$ of the S3354 example: $\tau=(1,i,i,-1)$, so $\zeta=\eta=\xi=i$ and $\bar\xi\bar\eta=-1$. Then $u=(-1,-i,-i,1)$, and $u_j\tau_{l_4}=(1,i,i,-1)$, as it should be. Since the four pieces sum to $0$ there, $\sum_ju_jc_j=0$.

## S4366 {#s4366}

*Clause 1.* Put $S_b(x;v):=\sum_{l\in I_b(x;v)}w_l\sigma_l(x)$. Since $\sigma_l(x+v)=(-1)^{D_vq_l(x)}\sigma_l(x)$, evaluating the relation at $x$ and at $x+v$ gives $S_0+S_1=0$ and $S_0-S_1=0$. So $S_0=S_1=0$. A one-element index set would give $w_l\sigma_l(x)=0$ with $w_l\ne0$, which is impossible. So a non-empty $I_b$ has at least 2 elements. As $\sigma_l(x)\equiv1\pmod2$, $0=S_1\equiv\sum_{l\in I_1(x;v)}w_l=\sum_lw_lD_vq_l(x)\pmod2$.

*Clause 2.* Fix $l_*\in\mathrm{supp}(w)$. Multiplying the relation pointwise by $\sigma_{l_*}$ shows $\sum_lw_l\tilde\sigma_l\equiv0$, with $\tilde\sigma_l=(-1)^{\tilde q_l}$, so clause 1 applies to $(\tilde q_l)$. If every $\tilde\sigma_l$, $l\in\mathrm{supp}(w)$, were constant, then $\sigma_l=\pm\sigma_{l_*}$ for those $l$, which gives null vectors $e_l\mp e_{l_*}$ for all $l\in\mathrm{supp}(w)\setminus\{l_*\}$. There are at least 2 independent ones as $\mathrm{wt}(w)\ge3$, against a null space of dimension 1. So some $\tilde\sigma_l$ with $l\in\mathrm{supp}(w)$ takes both values. Let $x\in K$ and choose $y$ with $\tilde\sigma_l(y)\ne\tilde\sigma_l(x)$; put $v=x+y\ne0$. Then $l\in\tilde I_1(x;v)$, and $l_*\in\tilde I_0(x;v)$ as $\tilde q_{l_*}\equiv0$. By clause 1, $|\tilde I_1|\ge2$ and $|\tilde I_0|\ge2$, and they partition $\mathrm{supp}(w)$. So $2\le|\tilde I_1(x;v)|\le\mathrm{wt}(w)-2$. In particular $\mathrm{wt}(w)\ge4$.

*Clause 3.* Let $K=\mathbb F_2^2\times\mathbb F_2^2\ni(s,y)$, and for a $2\times2$ matrix $C=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ over $\mathbb F_2$ put $q_C(s,y):=s^{\mathsf T}Cy$. Take the eight $C$ of odd weight $a+b+c+d=1$, and $w_C:=(-1)^{a+d}$. Put $\beta=sy^{\mathsf T}$, a matrix of rank $\le1$, and let $\langle C,\beta\rangle=\sum C_{ij}\beta_{ij}=q_C(s,y)$. With $\mathbb 1$ the identity, $\mathbb S$ the swap and $\mathbb D=\mathbb 1+\mathbb S$ the all-ones matrix,
$$\sum_{C\text{ odd}}(-1)^{a+d}(-1)^{\langle C,\beta\rangle}=\frac12\sum_{\text{all }C}\big(1-(-1)^{\langle C,\mathbb D\rangle}\big)(-1)^{\langle C,\beta+\mathbb 1\rangle}=8\big(\delta_{\beta=\mathbb 1}-\delta_{\beta=\mathbb S}\big)=0,$$
as $\mathbb 1,\mathbb S$ have rank 2. So $w$ is a null vector, of weight 8, primitive.

The null space is one-dimensional. Let $w'$ be a null vector on the odd $C$, extended by $0$ to all $C$, and $\hat w'(\beta):=\sum_Cw'_C(-1)^{\langle C,\beta\rangle}$. Then $\hat w'$ vanishes on rank $\le1$ matrices, and $\hat w'(\beta+\mathbb D)=-\hat w'(\beta)$ since every $C$ in the support is odd. The six invertible matrices, as $(a,b,c,d)$, are $1001$, $0110$, $1101$, $1011$, $0111$, $1110$. Adding $\mathbb D=1111$ sends the last four to rank-1 matrices $0010,0100,1000,0001$, and swaps the first two. So $\hat w'$ vanishes off $\{\mathbb 1,\mathbb S\}$ and $\hat w'(\mathbb S)=-\hat w'(\mathbb 1)$. Fourier inversion determines $w'$ up to a scalar. So the $8$ columns have rank 7: corank 1.

Every $q_C$ vanishes on $\{s=0\}$ and on $\{y=0\}$, so every $\tilde q_C=q_C\oplus q_{C_*}$ does too. Given $v=(v_s,v_y)$, take $x=(0,v_y)$, so that $x+v=(v_s,0)$. Then $\tilde q_C(x)=\tilde q_C(x+v)=0$ for all $C$, so $\tilde I_1(x;v)=\emptyset$. $\square$

*Test of clause 2.* $K=\mathbb F_2^2$, $M=4$, $(q_l)=(0,\ x_1,\ x_1(1+x_2)+1,\ x_1x_2+1)$, $w=(1,1,1,1)$. The rows of signs are $(1,1,-1,-1)$ twice, $(1,-1,1,-1)$, $(1,-1,-1,1)$: sum zero, rank 3. At $x=0$, $v=(1,0)$: $I_1=\{2,3\}$, $I_0=\{1,4\}$, sizes $2=\mathrm{wt}-2$.
