# Round 35, succ-01 note: per-piece closure, the ambient phase web, and the k=7 residual

Date 2026-10-30. Agent succ-01. Proofs for the cards in `cards-succ-01/` (S3620-S3631). Nothing was run. Notation of S0041, S2240, S2940, and Definition 2.0 of `attacks/round24-k5/02-schur.md`: $\mathrm{cl}_k(U)$ is the set of points where every polynomial of degree $\le k$ vanishing on $U$ vanishes, and $h_U(k)$ is the dimension of the space of degree-$\le k$ polynomial functions on $U$.

## 0. What goes wrong in S3261 {#sec-0}

Three independent defects.

(a) Exactness. The pairing of `attacks/round24-k5/04-slack.md` Theorem 4.2 reads $\sum_x\tilde G(x)p(x)$ with $p$ a product of a closure witness and an isolating flat. The flat $\{p_2=1\}$ has dimension at least $n-\lceil\log_2N\rceil$, so $p$ sees almost nothing of the layer and a great deal off it. The left side is under control only if $\tilde G$ is known on the whole of that flat off the exception set. A hypothesis on $S_t$ alone is useless. Example from the review: $\tilde G=\mathbf 1_{x\supseteq x_*}$, $|x_*|=k$, $U_{\mathrm{lo}}=\emptyset$. It vanishes on $\Lambda_k\setminus\{x_*\}$, equals $1$ at $x_*$, has depth $0$ and dimension $n-k$.

(b) The route's web. Route 01 Theorem 4.1 adds $D\,\mathbf 1_{A_{S,b}}$ with a constant $D=1-c^{(2)}_{S,b}$. Two things fail. The value of $\widetilde G_H^{(2)}$ on an atom is $\sum_{l\in S}\tilde c_l\tau_l(x)+t^H_{\mathrm{sh}}(x)$, which is not constant: the atom fixes relative parities, not the quadratic signs. And a correction flat of dimension $>k$ through a layer point $y$ contains points above $y$ of weight $>k$, where the target is $0$ and not $1$. The sound correction is the phase-weighted coefficient replacement of S3000(2) and S2941(2): $\sum_{l\in T}(\text{new}-\text{old})\tau_l\mathbf 1_{A_{T,a}}$, which reproduces $t_{\mathrm{deep}}$ at off-layer points of the atom as well. R11 reached the same conclusion for S3000 (`referee-R11.md`, last section).

(c) The threshold. $a_N:=v_2(\chi_{\mathrm{odd}})$ has no meaning in the ledger ($\chi_{\mathrm{odd}}$ is defined on no card) and $r_t=v_2(|S_t|)$ is false even with exactness repaired; see the example in Section 2.

## 1. Local per-piece closure (S3620) {#sec-1}

Let $R=\mathbb Z_{(2)}[i]$, $v=v_\varpi$. Let $\tilde G=\sum_{\alpha\in I}b_\alpha\tau_\alpha\mathbf 1_{F_\alpha}$ be a finite sum with $b_\alpha\in\mathbb Q(i)$, $F_\alpha$ affine flats, $\tau_\alpha$ Clifford phases on $F_\alpha$, and put $e_\alpha=\max(0,-v(b_\alpha))$.

**Lemma 1.1 (S3620).** Let $k\ge2$, $E\subseteq\mathbb F_2^n$, $W$ an affine flat, $y\in W\setminus E$. Suppose
(i) for each $\alpha$, either $F_\alpha\cap W\subseteq E$ or $\dim(F_\alpha\cap W)\ge\frac k2(e_\alpha+3)$;
(ii) for each $x\in W\setminus E$, $\tilde G(x)\in R$ and $\tilde G(x)\equiv\delta_{x,y}\pmod\varpi$.
Then $y\in\mathrm{cl}_k(E\cap W)$.

*Proof.* Suppose $p$ has degree $\le k$, $p|_{E\cap W}=0$, $p(y)=1$. Read $p$ as a $\{0,1\}$-valued integer function and put $\Sigma=\sum_{x\in W}\tilde G(x)p(x)$. Terms with $x\in E\cap W$ vanish, whatever $\tilde G(x)$ is. By (ii) the remaining terms lie in $R$ and sum to $p(y)=1$ modulo $\varpi$. So $v(\Sigma)=0$.

Expand instead: $\Sigma=\sum_\alpha b_\alpha\Sigma_\alpha$ with $\Sigma_\alpha=\sum_{x\in F_\alpha\cap W}\tau_\alpha(x)p(x)$. If $F_\alpha\cap W\subseteq E$ then $\Sigma_\alpha=0$. Otherwise $A'=F_\alpha\cap W$ is a flat of dimension $d'\ge\frac k2(e_\alpha+3)$ and $p=\frac12(1-(-1)^p)$, so
$$\Sigma_\alpha=\tfrac12\Big(\sum_{A'}\tau_\alpha-\sum_{A'}\tau_\alpha(-1)^p\Big).$$
Lemma 4.1 of `04-slack.md` (the ingredient of S0052) gives valuation $\ge d'$ for the first sum and $\ge2d'/k$ for the second. For $k\ge2$, $v(\Sigma_\alpha)\ge2d'/k-2\ge e_\alpha+1$, and $v(b_\alpha)\ge-e_\alpha$, so $v(b_\alpha\Sigma_\alpha)\ge1$. Hence $v(\Sigma)\ge1$, a contradiction. $\square$

Comments.
- The depth cancels per piece, so no scaling by $\varpi^{e_{\max}}$ is needed. This is the true content of S3261(1).
- (ii) is a congruence, and only on $W\setminus E$. Exactness on $S_t$ is not a substitute: in the review's example take $W=\{x\supseteq x_*\}$; (ii) fails at every point of $W$ other than $x_*$.
- The conclusion is stronger than $y\in\mathrm{cl}_k(E)$, and the pieces need only be large inside $W$. A flat that misses $W$ costs nothing.
- If $W=\{x\supseteq y\}$ with $|y|=k$ and $n\ge2k+1$: writing $\mathrm{ev}_y$ as a sum of evaluations at points $Z\subseteq E\cap W$ on $\mathrm{RM}(k,n-k)$ makes $\mathbf 1_{Z\cup\{y\}}$ a word of $\mathrm{RM}(n-2k-1,n-k)$, of weight $\ge2^{k+1}$. So every layer point off $E$ has at least $2^{k+1}-1$ points of $E$ strictly above it.

## 2. Global form, threshold, Hilbert count (S3621, S3631) {#sec-2}

**Corollary 2.1 (S3621).** Let $k\ge2$, $n\ge k$, $E\subseteq\mathbb F_2^n$, $P=\Lambda_k\setminus E\ne\emptyset$, $a$ an integer with $a\ge\min(k,\lceil\log_2|P|\rceil)$, and $T_*^a(e):=a-1+\lceil\frac k2(e+3)\rceil$. Suppose
(i) for each $\alpha$, either $F_\alpha\subseteq E$ or $\dim F_\alpha>T_*^a(e_\alpha)$;
(ii) for each $x\notin E$, $\tilde G(x)\in R$ and $\tilde G(x)\equiv\mathbf 1_{\Lambda_k}(x)\pmod\varpi$.
Then $P\subseteq\mathrm{cl}_k(E)$ and $\binom nk\le h_E(k)$. If moreover $a\ge k$, then $y\in\mathrm{cl}_k(E\cap W_y)$ for every $y\in P$, with $W_y$ as below, and with $E^+=\{x\in E:|x|>k\}$ one has $\binom nk\le|E\cap\Lambda_k|+h_{E^+}(k)$.

*Proof.* Let $y\in P$. Choose $W$ as follows. If $k\le\lceil\log_2|P|\rceil$ take $W_y=\{x:x_i=1\ \forall i\in\mathrm{supp}\,y\}$, of codimension $k$; every other point of it has weight $>k$, so $W_y\cap\Lambda_k=\{y\}$. Otherwise take the flat of codimension $\le\lceil\log_2|P|\rceil$ with $W\cap P=\{y\}$ from the proof of S0047 (02 Lemma 2.1, halving by one affine form at a time). In both cases $\mathbf 1_{\Lambda_k}=\delta_{\cdot,y}$ on $W\setminus E$, which is (ii) of Lemma 1.1. For (i): if $F_\alpha\subseteq E$ then $F_\alpha\cap W\subseteq E$; otherwise, if the intersection is non-empty, its dimension is $\ge\dim F_\alpha-a\ge\lceil\frac k2(e_\alpha+3)\rceil$. So $y\in\mathrm{cl}_k(E\cap W)\subseteq\mathrm{cl}_k(E)$. For the count, $\mathrm{cl}_k(E)\supseteq E\cup P\supseteq\Lambda_k$ makes restriction from $E\cup\Lambda_k$ to $E$ injective on degree-$\le k$ functions, so $h_E(k)=h_{E\cup\Lambda_k}(k)\ge h_{\Lambda_k}(k)=\binom nk$, the last step by the monomials $x^{\mathrm{supp}\,y}$. With $a\ge k$ we may use $W_y$ for every $y$, and $E\cap W_y\subseteq E^+$ since $y\notin E$; then $|P|=h_P(k)\le h_{E^+\cup P}(k)=h_{E^+}(k)$. $\square$

**Threshold.** The right quantity is the codimension of a flat through $y$ isolating $y$ in $\Lambda_k\setminus E$, not a 2-adic valuation. So $a=\min(k,\lceil\log_2|\Lambda_k\setminus E|\rceil)\le k$. The value $\lceil\log_2|\Lambda\setminus U|\rceil$ of S0052 and S0620 is correct but not needed: the subcube $W_y$ does the isolation at codimension $k$, for free. For fixed $k$ this removes every $\log n$ from the thresholds.

*Example: the 2-adic threshold is false for an honest exact decomposition.* Take $k=3$, $n=7$, so $N=35$ and $v_2(N)=0$. Let $F=\mathbb F_2^5\times\{0\}$, $Z=\{123,145,124,135\}$ (as subsets of $[5]$) and $S=Z\cup\{234\}$. The XOR of the four words of $Z$ is $0$ and $|Z|$ is even, so $\mathbf 1_Z\perp\mathrm{RM}(1,5)$, i.e. $\mathbf 1_Z$ is a polynomial $p$ of degree $\le3$ in $x_1,\dots,x_5$. Decompose
$$\mathbf 1_{\Lambda_3}=\mathbf 1_F-\sum_{x\in F\setminus S}\mathbf 1_{\{x\}}+\sum_{x\in\Lambda_3\setminus S}\mathbf 1_{\{x\}}.$$
With $E=U=(F\setminus S)\cup(\Lambda_3\setminus S)$, the only non-point piece is $F$: depth $0$, dimension $5$, and $5>v_2(N)-1+\lceil\frac92\rceil=4$, also $5>v_2(|S|)-1+\lceil\frac92\rceil$ since $|S|=5$. Yet $y=123\notin\mathrm{cl}_3(U)$: the polynomial $p+\sum\{x^{z}:z\in\Lambda_3\setminus F,\ p(z)=1\}$ has degree $\le3$, equals $p$ on $F$, vanishes on $\Lambda_3\setminus F$, and is $1$ at $y$. Corollary 2.1 asks for dimension at least $3+5=8$.

**Corollary 2.2 (S3631).** In the setting of S0620, with $a=\min(k,\lceil\log_2N\rceil)$,
$$M\cdot D_k\big(a-1+\lceil\tfrac k2(e+3)\rceil\big)\ge N.$$
*Proof.* A basis attaining $e=e^{\min}(V,\mathbf 1_{\Lambda_k})$ (S0100) is an exact decomposition with all $e_l\le e$. Take $T=a-1+\lceil\frac k2(e+3)\rceil$, $E=U_{\le T}$, and $\tilde G$ the high part. Then $\tilde G=\mathbf 1_{\Lambda_k}$ off $E$, and Corollary 2.1 gives $N\le h_U(k)\le MD_k(T)$. $\square$

Consequently $e^{\min}\ge\frac2k\big(\frac n{kM^{1/k}}-k-1\big)-3$, against the $-k\log_2n-2$ of S0620. At fixed $e$ this gives $M\ge c_{k,e}n^k$ with no logarithm. It changes no exponent.

**What per-piece thresholds buy.** Uniform threshold $T_*(e_{\mathrm{sh}}+4)$ (S2941) against $T_*(e_{\mathrm{sh}}+2)$ for the pieces of depth $\le e_{\mathrm{sh}}+2$: a saving of exactly $k$ dimensions. That is a constant factor in $D_k$ and never an exponent. The per-piece refinement is correct and it is not where the k=7 route stands or falls.

## 3. The ambient phase web (S3622, S3623) {#sec-3}

Setting of S2240: an exact decomposition $\mathbf 1_{\Lambda_k}=\sum_lc_l\tau_l\mathbf 1_{A_l}$, $c_l\in\mathbb Q(i)$, cutoff $T_{\mathrm b}\ge k$ (the cards call it $T$; here $T$ is a cell), shallow cutoff $e_{\mathrm{sh}}\ge0$, sets $L,H,U=U_{\le T_{\mathrm b}},H_{\mathrm{sh}},H_{\mathrm{deep}}$, $T_{\mathrm{deep}}(x)=\{l\in H_{\mathrm{deep}}:x\in A_l\}$, $t_{\mathrm{deep}}=\sum_{l\in H_{\mathrm{deep}}}c_l\tau_l\mathbf 1_{A_l}$, $t^H_{\mathrm{sh}}=\sum_{l\in H_{\mathrm{sh}}}c_l\tau_l\mathbf 1_{A_l}$. Off $U$: $t^H_{\mathrm{sh}}+t_{\mathrm{deep}}=\mathbf 1_{\Lambda_k}$ and $t_{\mathrm{deep}}\in\varpi^{-e_{\mathrm{sh}}}R$ (S2240(1)). Normalize phases by S2342(1), which changes no term of the sum, and let $\tilde c_l$ be the pair-web coefficients of S2343, so $\tilde c_l\in\varpi^{-(e_{\mathrm{sh}}+2)}R$ and $\sum_{l\in H_{\mathrm{deep}}}\tilde c_l\tau_l\mathbf 1_{A_l}=t_{\mathrm{deep}}$ off $U\cup\mathrm{Ov}_3(H_{\mathrm{deep}})$.

For $m\ge3$, $T\in\binom{H_{\mathrm{deep}}}m$, $a\in W_T$: $A_{T,a}$ is the relative-phase subflat of S2940, and $\Omega_{T,a}^\circ:=\{x\in A_{T,a}\setminus U:T_{\mathrm{deep}}(x)=T\}$, a subset of $\mathbb F_2^n$, not of the layer. The atom is active if this set is non-empty. Every $x\notin U$ with $|T_{\mathrm{deep}}(x)|=m$ lies in exactly one atom of $T=T_{\mathrm{deep}}(x)$. If $S\subseteq T$, then $A_{T,a}\subseteq A_{S,a|_S}$ and $A_{S,b}\cap A_{T,a}=\emptyset$ for $b\ne a|_S$ (S2940(3)). All non-empty atoms of a cell have the same dimension, being fibres of one affine map on $A_T$.

**Lemma 3.1 (S3622, local replacement).** On an active atom, let $N$ be the $\pm1$ matrix $(\epsilon_l(x))_{x\in\Omega_{T,a}^\circ,\,l\in T}$ of the signs in $\tau_l=\eta_l\tau_{l_1}\epsilon_l$ on $A_{T,a}$, and let $\epsilon(T,a)$ be the $\varpi$-valuation of its last non-zero invariant factor over $R$. There are $f_{l,T,a}\in\varpi^{-(e_{\mathrm{sh}}+\epsilon(T,a))}R$ with $\sum_{l\in T}f_{l,T,a}\tau_l=t_{\mathrm{deep}}$ on $\Omega_{T,a}^\circ$. Moreover $\epsilon(T,a)\le2$ for $|T|=3$; for $|T|=4$, $\epsilon(T,a)\le2$ unless $N$ has exactly four distinct rows up to sign and they form a Hadamard matrix, when $\epsilon(T,a)=4$ (a Hadamard atom).

*Proof.* The ratios $\tau_l/\tau_{l_1}$ lie in $\eta_l\{\pm1\}$ on $A_{T,a}$: the parities $\lambda_l-\lambda_{l_1}$ are constant there, so $i^{\lambda_l-\lambda_{l_1}}$ is $\pm$ a constant. On the atom $t_{\mathrm{deep}}=\sum_{l\in T}c_l\tau_l$, so the system is solvable. Up to diagonal unit matrices its matrix is $N$. Write the Smith form $N=PDQ$ with $P,Q$ invertible over $R$. The transformed right side $u=P^{-1}t$ has entries in $\varpi^{-e_{\mathrm{sh}}}R$ by S2240(1) and vanishes past the rank. Dividing by the invariant factors, of valuation $\le\epsilon(T,a)$, and applying $Q^{-1}$ gives $f$.

For the bounds, multiply rows and columns of $N$ by signs so that the first row and column are $+1$; rows become $(1,(-1)^u)$, $u$ in a set $Q\ni0$ of $\mathbb F_2^{m-1}$. Subtracting the first row gives $N\sim1\oplus2B$, with $B$ the $0/1$ matrix of $Q$. Two-by-two minors of a $0/1$ matrix are $0,\pm1$, so for $m=3$ the invariants of $B$ are units. For $m=4$ the last invariant of $B$ is $2$ only if every non-zero $3\times3$ minor is $\pm2$. The only $3\times3$ $0/1$ matrix of determinant $\pm2$ has rows $011,101,110$, and adding a further non-zero row (weight $1$ or $3$) gives a minor $\pm1$. So $Q=\{000,011,101,110\}$, which is the Hadamard case. $\square$

**The web.** Fix $\mu_0\ge3$ and, for every active atom, a solution $f$ as in Lemma 3.1. Choose subsets $\mathcal H_m$ of active $m$-atoms, $3\le m\le\mu_0$, in increasing order of $m$; the choice at level $m$ may depend on the levels below. Define recursively, for every active $m$-atom $(T,a)$ and $l\in T$,
$$g_{l,T,a}:=f_{l,T,a}-\tilde c_l-\sum_{\substack{S\subsetneq T,\ |S|\ge3,\ l\in S\\(S,a|_S)\in\mathcal H_{|S|}}}g_{l,S,a|_S},$$
and $e(T,a):=\max_{l\in T}\max(0,-v(g_{l,T,a}))$. Put
$$\widetilde G:=\sum_{l\in H_{\mathrm{sh}}}c_l\tau_l\mathbf 1_{A_l}+\sum_{l\in H_{\mathrm{deep}}}\tilde c_l\tau_l\mathbf 1_{A_l}+\sum_{m=3}^{\mu_0}\ \sum_{(T,a)\in\mathcal H_m}\ \sum_{l\in T}g_{l,T,a}\,\tau_l\mathbf 1_{A_{T,a}},$$
$$\mathrm{Res}_m:=\bigcup\{\Omega_{T,a}^\circ:\ (T,a)\text{ active},\ |T|=m,\ (T,a)\notin\mathcal H_m\},\qquad E:=U\cup\bigcup_{m=3}^{\mu_0}\mathrm{Res}_m\cup\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}}).$$

**Theorem 3.2 (S3623).** For every choice of the $\mathcal H_m$: (1) $\widetilde G=\mathbf 1_{\Lambda_k}$ on all of $\mathbb F_2^n\setminus E$; (2) $e(T,a)\le e_{\mathrm{sh}}+\max\big(2,\ \max\{\epsilon(S,a|_S):S\subseteq T,\ |S|\ge3,\ (S,a|_S)\text{ active}\}\big)$. In particular $e(S,b)\le e_{\mathrm{sh}}+2$ for $|S|=3$, and for $|T|=4$, $e(T,a)\le e_{\mathrm{sh}}+2$ unless $(T,a)$ is a Hadamard atom, when $e(T,a)\le e_{\mathrm{sh}}+4$.

*Proof.* (2) is the ultrametric inequality, by induction on $m$, with S2343(2) and Lemma 3.1.

(1) Let $x\notin E$, $J=T_{\mathrm{deep}}(x)$, $m_0=|J|\le\mu_0$. A correction flat $A_{T,a}$ contains $x$ only if $T\subseteq J$, since $A_{T,a}\subseteq A_T$.
- $m_0\le2$: no correction flat contains $x$, and $\widetilde G(x)=t^H_{\mathrm{sh}}(x)+t_{\mathrm{deep}}(x)=\mathbf 1_{\Lambda_k}(x)$ by S2343(1) and $x\notin U$.
- $m_0\ge3$: let $a_0$ be the parity of $x$ on $J$. Then $(J,a_0)$ is active, and in $\mathcal H_{m_0}$ because $x\notin\mathrm{Res}_{m_0}$. For $S\subseteq J$, $x\in A_{S,b}$ iff $b=a_0|_S$. So the coefficient of $\tau_l(x)$ in $\widetilde G(x)$, for $l\in J$, is
$$\tilde c_l+\sum_{S\subseteq J,\ |S|\ge3,\ l\in S,\ (S,a_0|_S)\in\mathcal H_{|S|}}g_{l,S,a_0|_S}=f_{l,J,a_0}$$
by the definition of $g_{l,J,a_0}$. Hence $\widetilde G(x)=t^H_{\mathrm{sh}}(x)+\sum_{l\in J}f_{l,J,a_0}\tau_l(x)=t^H_{\mathrm{sh}}(x)+t_{\mathrm{deep}}(x)=\mathbf 1_{\Lambda_k}(x)$. $\square$

This is the proof of S2942(2) with the selection freed from hull dimensions and the top level put on $A_{T,a}$. At $m=3$ it is S3000(3). Nothing here sees the layer: the identity holds at off-layer points because $f$ solves the system on the whole atom. Route 01's $D\,\mathbf 1_{A_{T,a}}$ is what this replaces.

Reduced-equation flats (S3260(2)) can be used at the top level $m=\mu_0$ when a lock holds on the whole atom set of $T$: a point of $\widetilde A_{T,a}\setminus A_{T,a}$ lies in $U\cup\mathrm{Ov}_{\mu_0+1}$, so (1) survives. That lowers a dimension cap by $r_{\mathrm{lock}}$. It is not carded: no exponent depends on it.

## 4. Ambient slicing and caps (S3624, S3626) {#sec-4}

Let $a_\#=\min(k,\lceil\log_2\binom nk\rceil)$ and $T_*(e)=a_\#-1+\lceil\frac k2(e+3)\rceil$. Take the cutoff of Section 3 to be $T_{\mathrm b}=T_*(e_{\mathrm{sh}}+2)$, and fix shifts $\Delta_m\ge0$. Select level by level:
$$(T,a)\in\mathcal H_m\iff\dim A_{T,a}>T_*(e(T,a))+\Delta_m,$$
where $e(T,a)$ depends only on lower levels, so the rule is well defined.

**Theorem 4.1 (S3624).** With this selection, $\Lambda_k\setminus E\subseteq\mathrm{cl}_k(E)$ and
$$\binom nk\le h_E(k)\le|L|\,D_k\big(T_*(e_{\mathrm{sh}}+2)\big)+\sum_{m=3}^{\mu_0}h_{\mathrm{Res}_m}(k)+h_{\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})\setminus U}(k).$$
*Proof.* Apply Corollary 2.1 with $a=a_\#$ to $\widetilde G$. Hypothesis (ii) is Theorem 3.2(1). Hypothesis (i): a piece of $H_{\mathrm{sh}}$ has depth $\le e_{\mathrm{sh}}$, a piece of $H_{\mathrm{deep}}$ has depth $\le e_{\mathrm{sh}}+2$ (S2343), both have dimension $>T_{\mathrm b}$; a piece $g_{l,T,a}\tau_l\mathbf 1_{A_{T,a}}$ has dimension $>T_*(e(T,a))$ by the selection, and $T_*$ is non-decreasing. The second inequality is subadditivity of $h$ and $h_{A}(k)=D_k(\dim A)$ on flats. $\square$

All Hilbert functions here are of subsets of $\mathbb F_2^n$. Replacing $h_{\mathrm{Ov}_{\mu_0+1}\setminus U}(k)$ by $|(\mathrm{Ov}_{\mu_0+1}\setminus U)\cap\Lambda_k|$ is not allowed; see Section 6.

**Caps (S3626).** Non-empty atoms of a cell have equal dimension, at least $\dim A_T-(|T|-1)$. Take $\mu_0=4$, and write $T_3=T_*(e_{\mathrm{sh}}+2)+\Delta_3$, $T_4=T_*(e_{\mathrm{sh}}+4)+\Delta_4$. A cell with an unselected active atom has $\dim A_S\le T_3+2$ if $|S|=3$. If $|T|=4$, it has $\dim A_T\le T_4+3$, and $\dim A_T\le T_*(e_{\mathrm{sh}}+2)+\Delta_4+3$ if the unselected atom is not a Hadamard atom. These replace the caps of S3266 and S3272. The depth $e_{\mathrm{sh}}+3$ claimed for $H_4$ cells in route 01 is unproved, and linear algebra on the atom cannot give it: on a Hadamard atom $f$ is unique, and $f=\frac14(1,1,1,1)$ with $N$ Hadamard gives $Nf=(1,0,0,0)$, an integral target at depth $4$. Since $\tilde c_l$ and the 3-cell terms have depth $\le e_{\mathrm{sh}}+2$, $g$ keeps that depth.

## 5. Low-triple residual inequality (S3625) {#sec-5}

Keep $\mu_0=4$. Fix an integer $d\ge\max(T_3+2,T_4+3)$. Put $V_d=\bigcup\{A_S:S\in\binom{H_{\mathrm{deep}}}3,\ \dim A_S\le d\}$, and let $\mathcal J$ be the union of the atoms $\Omega_{T,a}^\circ$, $(T,a)$ active and unselected, $|T|=4$, such that $\dim A_S>d$ for all four $S\in\binom T3$.

**Theorem 5.1 (S3625).** $\mathrm{Res}_3\cup\mathrm{Res}_4\subseteq V_d\cup\mathcal J$, hence, with $M_{\mathrm{deep}}=|H_{\mathrm{deep}}|$,
$$\binom nk\le|L|\,D_k\big(T_*(e_{\mathrm{sh}}+2)\big)+\binom{M_{\mathrm{deep}}}3D_k(d)+h_{\mathcal J}(k)+h_{\mathrm{Ov}_5(H_{\mathrm{deep}})\setminus U}(k).$$
*Proof.* A point of $\mathrm{Res}_3$ lies in $A_S$ with $\dim A_S\le T_3+2\le d$. A point of $\mathrm{Res}_4$ on an atom of $T$ lies in $A_T\subseteq A_S$ for each $S\subset T$; if some $\dim A_S\le d$ it is in $V_d$, otherwise in $\mathcal J$. Now use Theorem 4.1. $\square$

Each cell contributing to $\mathcal J$ has $\dim A_T\le T_4+3$, so $h_{\mathcal J}(k)\le J\cdot D_k(T_4+3)$ with $J$ the number of such cells. At $k=7$, $H_{\mathrm{deep}}=H_{\ge3}$ means $e_{\mathrm{sh}}=2$ in the convention of S2240. Then, for $\binom n7>2^6$, $T_*(4)=31$, $T_*(6)=38$, and $d=41$ is allowed. With the old parameter these read $a_N+24$, $a_N+31$. Route 01's "$e_{\mathrm{sh}}=0$, $H_{\mathrm{deep}}=H_{\ge3}$, $a_N+17$" mixes the two conventions, the same mismatch R15 found in S3101: at depth $2$ the exception locus is in $\mathrm{Ov}_3(H_{\ge1})$.

For $M=o(n^{7/3})$ the first two terms are $o(\binom n7)$ at fixed $d$, so $h_{\mathcal J}(7)+h_{\mathrm{Ov}_5(H_{\ge3})\setminus U}(7)\ge(1-o(1))\binom n7$. This is the forcing statement that replaces S3271. It is unconditional and it says where a cheap decomposition must live. It is not a lower bound on $M$.

## 6. The bridge to S0622 (S3627, S3628) {#sec-6}

**Why S3273 does not feed the closure.** S3273 asks for one point $x_*\in\Lambda_7\setminus E$. Corollary 2.1 then says $x_*\in\mathrm{cl}_7(E)$, which contradicts nothing: closure is not containment. Example at full size: $\mathbf 1_{\Lambda_k}=\mathbf 1_{\mathbb F_2^n}-\sum_{x\notin\Lambda_k}\mathbf 1_{\{x\}}$ has $E=U$ with $U\cap\Lambda_k=\emptyset$, depth $0$, one high piece, every hypothesis of S3621, and $\Lambda_k\subseteq\mathrm{cl}_k(U)$. Small-$M$ version of the mechanism: a punctured flat $F\setminus\{x_*\}$, $\dim F>k$, closes $x_*$ (R16 gives the same point for S3104). Overlap loci of high flats are mostly off-layer, so the gap between $|E\cap\Lambda_7|$ and the closure is the generic case. The route's use of S3261 at this step was the invalid "Consequently" clause. No repair of the lemma can bridge the gap: the example satisfies every hypothesis with $E\cap\Lambda_k=\emptyset$, so no true lemma under these hypotheses concludes containment in $E$.

**The right hypothesis.** The in-layer count has to become a Hilbert function, as R16 says for S3103.

**Conjecture (S3627).** There are $\epsilon,\delta>0$ and integers $e_{\mathrm{sh}},\Delta_3,\Delta_4,d\ge0$ such that for all large $n$, every exact decomposition of $\mathbf 1_{\Lambda_7}$ with coefficients in $\mathbb Q(i)$ and rank $M\le n^{2+\epsilon}$ satisfies, for some choice of the solutions $f$ in Theorem 5.1, $h_{\mathcal J}(7)+h_{\mathrm{Ov}_5(H_{\mathrm{deep}})\setminus U}(7)\le(1-\delta)\binom n7$.

**Theorem (S3628).** S3627 implies $\chi(D^n_7)>n^{2+\epsilon'}$ for all large $n$, with $\epsilon'=\min(\epsilon,\frac14)$.

*Proof.* Suppose $\chi(D^n_7)\le n^{2+\epsilon'}$ for some large $n$. An optimal decomposition may be taken over $\mathbb Q(i)$ (remark before Lemma 4.1 of `04-slack.md`). Theorem 5.1 and S3627 give $\binom n7\le|L|D_7(T_{\mathrm b})+\binom M3D_7(d)+(1-\delta)\binom n7$. For fixed parameters $T_{\mathrm b}$ and $d$ are bounded, and $M\le n^{9/4}$, so the first two terms are $O(n^{27/4})=o(\binom n7)$. Contradiction. $\square$

A weaker hypothesis suffices: a point $y\in\Lambda_7\setminus E$ with $y\notin\mathrm{cl}_7(E\cap W_y)$ contradicts the last clause of Corollary 2.1 directly, for instance a flat through $y$ inside $W_y$, of codimension $\le7$ in $W_y$, disjoint from $E$.

**This is a reformulation.** Conversely, if $\chi(D^n_7)>n^{2+\epsilon}$ for all large $n$ then S3627 holds vacuously, there being no decomposition to test. So S3627 is equivalent to S0622 at $k=7$, up to the value of $\epsilon$. The card records the exact form the residual problem takes. It does not make S0622 easier. The same remark applies to any statement of the shape "every decomposition of rank $\le M$ has small residual", S3103 included: the content can only come from a proof of the residual bound that does not already contain the rank bound.

**What S3569 adds.** Take the subcube family of S3569: $O(n^2\log n)$ flats of dimension about $3n/4$, with jump cells whose cores exhaust $\Lambda_7$. That range lies below the $M\le n^{7/3}$ of S3273. So the jump residual cannot be bounded from the supports. The same holds for $\mathrm{Ov}_5$ in Hilbert terms: one 5-overlap flat of dimension $\alpha n$ has $h\approx\alpha^7\binom n7$, and with two or more partitions the family of S3569 has such overlaps. A proof of S3627 must use coefficients and the web condition, which is to say the decomposition itself. S3569 is not a counterexample: its family is not known to carry an exact decomposition.

**Why not S3103 or S0023.** S3103 speaks of modifying a minimum-rank decomposition by $O(n^2)$ pieces and of an in-layer count; S3627 gives neither, and R16 records that S3104's own hypothesis has the same in-layer defect. S0023 follows from S0622 only through S0623, which is a separate card. So S3628 has `concludes: [S0622]` and nothing else.

## 7. Kraft at multiplicity above two (S3629, S3630) {#sec-7}

Setting of S3270: $|S|=m-1$, $F_0=A_{S,b}$, $T_j=S\cup\{l^{(j)}\}$ distinct, $a^{(j)}$ restricting to $b$, $c_j=\mathrm{codim}_{F_0}(F_0\cap A_{l^{(j)}})$, $G_j=A_{T_j,a^{(j)}}\cap F_0$.

**S3629.** $G_j$ is empty or a subflat of $F_0$ of codimension $\le c_j+1$: $F_0\cap A_{l^{(j)}}$ is cut out of $F_0$ by $c_j$ affine equations and $\lambda_{l^{(j)}}-\lambda_{l_1}$ is affine there. So $\mathbf 1_{G_j}$ has degree $\le c_j+1$ on $F_0$. If the $G_j$ are non-empty and pairwise disjoint they are independent in $\mathrm{RM}(c_{\max}+1,d_0)$, so $r\le\sum_{i\le c_{\max}+1}\binom{d_0}i$.

**S3630.** For $x\in F_0$ put $\mathrm{mult}(x)=|\{j:x\in G_j\}|$. Double counting gives $\sum_j2^{-\mathrm{codim}_{F_0}G_j}=2^{-d_0}\sum_{x\in F_0}\mathrm{mult}(x)\le1+2^{-d_0}\sum_{x\in F_0}(\mathrm{mult}(x)-1)_+$. If $\mathrm{mult}(x)\ge2$ then $x\in\mathrm{Ov}_{m+1}(H_{\mathrm{deep}})$, and $\mathrm{mult}(x)\le|T_{\mathrm{deep}}(x)|-(m-1)$. Hence
$$\sum_{j=1}^r2^{-\mathrm{codim}_{F_0}G_j}\le1+\frac1{2^{d_0}}\sum_{x\in F_0\cap\mathrm{Ov}_{m+1}(H_{\mathrm{deep}})}\big(|T_{\mathrm{deep}}(x)|-m\big).$$
The review's example (three hyperplanes through one codimension-2 core, core of density $\frac14$, multiplicity $3$ there) is equality: $\frac32=1+\frac14\cdot2$. The sealed form of S3270(2) drops the multiplicity, so it holds only when $\mathrm{mult}\le2$. S2944(2) is the same identity with the full sum over $H_{\mathrm{deep}}\setminus S$ and flats $F_0\cap A_l$.
