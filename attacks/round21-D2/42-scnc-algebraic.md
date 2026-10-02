# Route 42: the Stabilizer Condition Number Conjecture, algebraic line

Pure reasoning, no computation. Labels: **Proved** / **Sketch** / **Conjecture** / **False**. Source: `23-hybrid.md` §12–14. `40-scnc-adversary.md` did not exist when I started.

**Notation.**
- $\hat s_k=2^{-d_k/2}\omega_k\mathbf 1_{A_k}$, with $A_k=v_k+L_k$, $d_k=\dim L_k$, and $\omega_k$ a stabilizer phase (unit amplitudes).
- $G$ is the Gram matrix, $s$ the family size, $\rho_k=\lvert\hat s_k\rangle\langle\hat s_k\rvert$, and $\mu_k=\mathbf 1_{A_k}/\lvert A_k\rvert$.
- **(H)**: every non-orthogonal pair is pure-$Z$, i.e. $\mathcal L_k\cap\mathcal L_l$ contains no element with nonzero $X$-part. **(H$^+$)**: the same for *all* pairs, up to sign.
- **SCNC**: an independent family with (H) has $\lambda_{\min}(G)\ge s^{-O(1)}$.

## Plan
1. Structure of pure-$Z$ Gram matrices (the "Hadamard-type" square-modulus identity).
2. General lower-bound tools: the AM–GM determinant bound, distance to span, and a Schur test.
3. Prove SCNC for dimension $\le1$ (points and lines) via magnetic Laplacians.
4. Test dimension 2 by hand: look for back-substitution growth.
5. Consequences for route 23's Theorem 13.4: what is actually needed.

## 1. Structure of pure-$Z$ Gram matrices

**Proposition 1.1. Proved.** Under (H):
- (a) $\lvert G_{kl}\rvert\in\{0,\,2^{-\dim(L_k+L_l)/2}\}$, and $G_{kl}\ne0$ iff $A_k\cap A_l\ne\emptyset$ (route 23 Lemma 9.2). Equivalently $\lvert G_{kl}\rvert^2=\lvert A_k\cap A_l\rvert/(\lvert A_k\rvert\lvert A_l\rvert)=\langle\mu_k,\mu_l\rangle$ for non-orthogonal pairs.
- (b) Write $\rho_k=\Delta(\rho_k)+O_k$, where $\Delta$ is dephasing in the computational basis ($\Delta(\rho_k)=\mathrm{diag}(\mu_k)$). Under (H$^+$) the off-diagonal parts are Hilbert–Schmidt orthogonal: $\mathrm{tr}(O_kO_l)=0$ for $k\ne l$. Hence
$$G\circ\bar G\;=\;\mathrm{diag}\big(1-2^{-d_k}\big)\;+\;\big[\langle\mu_k,\mu_l\rangle\big]_{k,l},$$
a positive diagonal plus the (PSD) Gram matrix of the uniform measures on the supports.

*Proof.*
- (a) If the supports meet at $x$, the signs of every common $Z^w$ agree (both equal $(-1)^{w\cdot x}$). The common group is $\{Z^w:w\in(L_k+L_l)^\perp\}$, so the overlap has modulus $2^{-(n-\dim\mathcal I)/2}=2^{-\dim(L_k+L_l)/2}$. Disjoint supports give $0$. Finally $\dim(L_k+L_l)=d_k+d_l-\dim(L_k\cap L_l)$ and $\lvert A_k\cap A_l\rvert=2^{\dim(L_k\cap L_l)}$.
- (b) $\rho_k=2^{-n}\sum_{P\in\mathcal S_k}\sigma_k(P)P$. $Z$-type Paulis are diagonal and $X$-type ones have zero diagonal, so $\Delta(\rho_k)$ is the $Z$-part and $O_k$ the $X$-part. Also $\mathrm{tr}(O_kO_l)=2^{-n}\sum_{P\in\mathcal S_k\cap\mathcal S_l,\ X(P)\ne0}\sigma_k\sigma_l=0$ under (H$^+$). Then $\lvert G_{kl}\rvert^2=\mathrm{tr}\rho_k\rho_l=\langle\mu_k,\mu_l\rangle+\mathrm{tr}O_kO_l$, and $\lVert O_k\rVert^2=1-2^{-d_k}$. $\square$

**Meaning.** The moduli of $G$ are "square roots" of a Gram matrix of measures, which is always well behaved: $G\circ\bar G\succeq\mathrm{diag}(1-2^{-d_k})$. So **any ill-conditioning of $G$ lives in the phases of the entries**, never in their moduli. This is route 23's remark ("moduli fixed, phases free") made quantitative. Schur's product theorem gives $\lambda_{\min}(G\circ\bar G)\ge\lambda_{\min}(G)$, which is the useless direction. §4 shows that no bound in the useful direction can hold.

## 2. General tools

**Lemma 2.1 (AM–GM determinant bound). Proved.** For any Gram matrix of $s$ unit vectors, $\lambda_{\min}(G)\ge\det G/e$. Hence for an independent family of stabilizer states, $\lambda_{\min}(G)\ge2^{-\sum_kd_k}/e$.
*Proof.* $\prod_{i\ge2}\lambda_i\le\big(\tfrac{s-\lambda_1}{s-1}\big)^{s-1}<(1+\tfrac1{s-1})^{s-1}<e$, since $\mathrm{tr}\,G=s$. Also $\det G=2^{-\sum d_k}\det K$, where $K$ (unnormalised inner products, entries in $\mathbb Z[i]$) is Hermitian positive definite, so $\det K\in\mathbb Z_{\ge1}$. $\square$

This replaces the $\lambda_{\max}^{s-1}\le s^{s-1}$ loss of route 23 Lemma 13.5, and of the coordinator's "$\det/m^{m-1}$", by the constant $e$. Upper bound for comparison: $\lambda_{\min}\le(\det G)^{1/s}$.

**Lemma 2.2 (localisation to strong components). Proved.** Fix $\epsilon>0$. Let $\Gamma_\epsilon$ be the graph $k\sim l\iff\lvert G_{kl}\rvert\ge\epsilon$, with components $C_1,C_2,\dots$. Then
$$\lambda_{\min}(G)\ \ge\ \min_i\lambda_{\min}(G_{C_i})-s\epsilon\ \ge\ \min\Big(1,\ \min_{\lvert C_i\rvert\ge2}\tfrac1e2^{-\sum_{k\in C_i}d_k}\Big)-s\epsilon .$$
Under (H) every term of a non-singleton component has $d_k\le2\log_2(1/\epsilon)$ (since $\epsilon\le2^{-\dim(L_k+L_l)/2}$).
*Proof.* $G=\bigoplus G_{C_i}+W$, where every entry of $W$ has modulus $<\epsilon$, so $\lVert W\rVert\le\max_k\sum_l\lvert W_{kl}\rvert<s\epsilon$. Then apply Weyl, and Lemma 2.1 to each block (subfamilies of independent families are independent). $\square$

This is the localisation the coordinator asked for. Hypothesis (W) holds for every family whose $\epsilon$-strong components ($\epsilon=4m\,2^{-0.86\sqrt m}$) carry total dimension $\sum_{k\in C}d_k\le0.86\sqrt m-O(\log m)$. So **the only obstruction is a long strongly-coupled chain**. §4 builds one.

**Lemma 2.3 (weighted Schur test). Proved.** Under (H),
$$\lambda_{\min}(G)\ \ge\ 1-\max_k\,2^{-d_k}\sum_{l\ne k}\lvert A_k\cap A_l\rvert^{1/2}.$$
*Proof.* The Schur test for $W=G-I$ with weights $h_k=2^{d_k/2}$ gives $\lVert W\rVert\le\max_k\sum_l\lvert W_{kl}\rvert h_l/h_k$. By Prop 1.1, $\lvert W_{kl}\rvert h_l/h_k=2^{-(d_k+d_l-m_{kl})/2}2^{(d_l-d_k)/2}=2^{m_{kl}/2-d_k}$, where $2^{m_{kl}}=\lvert A_k\cap A_l\rvert$. $\square$

**Reading.** A term can be "fat" (row ratio near $1$) only if the other supports meet it with $\sum_l\lvert A_k\cap A_l\rvert^{1/2}\approx2^{d_k}$. That needs $\ge2^{d_k/2}$ neighbours, since each term is at most $2^{d_k/2}$. If all terms have $d_k\ge2\log_2(2s)+2$, then $\lambda_{\min}\ge\tfrac12$.

## 3. SCNC holds in dimension $\le1$ (points and lines), with exponent 2

**Theorem 3.1. Proved.** Every independent family of $s$ stabilizer states of dimension $\le1$ has $\lambda_{\min}(G)\ge\dfrac1{4(s+1)^2}$. No sharing hypothesis is needed. The path of route 23 (Prop 12.1) shows that the exponent $2$ is sharp.

(Route 40 Entry 2 has this as a Sketch with $m^{-3}$, via a Cheeger inequality. The proof below is direct and gives $s^{-2}$.)

*Proof.* The states are points $\delta_p$ and lines $(\delta_p+\zeta\delta_q)/\sqrt2$ with $\zeta\in\{\pm1,\pm i\}$. Let $B$ be the (points $\times$ terms) matrix of amplitudes, so $G=B^*B$. Since $G$ is invertible, $\lambda_{\min}(G)$ is the smallest *nonzero* eigenvalue of
$$\mathcal L:=BB^*,\qquad y^*\mathcal Ly=\sum_{\text{points }p}\lvert y_p\rvert^2+\tfrac12\sum_{\text{lines }(p,q,\zeta)}\lvert y_p+\bar\zeta y_q\rvert^2 ,$$
a magnetic Laplacian with "grounded" vertices on a multigraph $\Gamma$ (vertices = points, edges = lines). $\mathcal L$ is block diagonal over the components $K$ of $\Gamma$. A component with $e_K$ line terms has $n_K\le e_K+1\le s+1$ vertices.

Fix $K$ and a unit $y$ supported on it that is orthogonal to $\ker\mathcal L_K$. Pick $v$ with $\lvert y_v\rvert^2\ge1/n_K$. For an edge $(p,q,\zeta)$ put $\delta_{pq}=\lvert y_p+\bar\zeta y_q\rvert$. Along an edge, $\lvert y_q\rvert\ge\lvert y_p\rvert-\delta_{pq}$, so moduli change by at most $\delta$ per edge.
- *(a) $K$ contains a grounded vertex $u$* (a point term). Take a path $v\to u$ of length $\ell<n_K$. Then $\lvert y_v\rvert\le\sum_{\rm path}\delta+\lvert y_u\rvert$. By Cauchy–Schwarz, $\tfrac1{n_K}\le n_K(\sum\delta^2+\lvert y_u\rvert^2)\le2n_K\,y^*\mathcal Ly$.
- *(b) No grounded vertex, but $\Gamma_K$ is unbalanced.* There is a cycle whose gain product $g$ (product of the $-\zeta$'s) is $\ne1$. Since $g\in\{\pm1,\pm i\}$, $\lvert1-g\rvert\ge\sqrt2$. Transport $y$ around the cycle from a vertex $w$ on it: $\lvert(1-g)y_w\rvert\le\sum_{\rm cycle}\delta$, so $\lvert y_w\rvert\le\sum_{\rm cycle}\delta/\sqrt2$. Then $\lvert y_v\rvert\le\sum_{\rm path}\delta+\lvert y_w\rvert$ uses at most $2n_K$ edges, and Cauchy–Schwarz gives $y^*\mathcal Ly\ge1/(4n_K^2)$.
- *(c) Balanced, no grounding.* A diagonal unitary gauge turns $\mathcal L_K$ into $\tfrac12\times$ the ordinary Laplacian of $\Gamma_K$. Balanced parallel edges would be duplicate states, excluded by independence. Its nonzero eigenvalues are $\ge\tfrac12\cdot4/(n_K\,\mathrm{diam})\ge2/n_K^2$ (Mohar).

So every nonzero eigenvalue is $\ge1/(4(s+1)^2)$. $\square$

**Why dimension 1 is special.** Each column of $B$ has only 2 entries, of equal modulus. The row side is then a Laplacian, and moduli propagate with no amplification. With 4 entries per column (planes), a row equation can be a genuine linear recurrence. That is route 40's Fibonacci chain (Entry 8/9), which I re-derived independently: planes $\{p_k,p_{k-1},p_{k-2},p_{k-c}\}$ along the LFSR $p_k=p_{k-1}+p_{k-2}+p_{k-c}$ with $h(x)=1+x+x^2+x^c$ of order $>2c$ for $c\ge5$, sign pattern $\tfrac12(1,-1,-1,\pm1)$, and back-substitution growing like $F_c$. So the dimension threshold for SCNC is exactly $\le1$ versus $\ge2$.

## 4. "Fattening costs $2^{w/2}$ per link": a coset decomposition theorem

Route 40 (Entry 11.2 and Conj. 15.1) asks for a proof that thickening a recurrence chain to dimension $d$ costs about $2^d$ extra terms per link. Here is an exact version for families thickened along a common subspace.

**Setting.** Let $W$ be a linear subspace of dimension $w$. Call the family **$W$-fat** if $W\subseteq L_k$ for every $k$, so every support is a union of $W$-cosets. For a coset $C=a+W$ let $T_C=\{k:A_k\supseteq C\}$, $q_C=\lvert T_C\rvert$, and let $\phi^C_k$ be the normalised restriction of $\hat s_k$ to $C$, a full-support stabilizer state on $C$. Let $\Phi^C$ be the Gram matrix of $\{\phi^C_k\}_{k\in T_C}$.

**Theorem 4.1 (coset localisation). Proved.** For a $W$-fat family, $\lambda_{\min}(G)\ge\min_C\lambda_{\min}(\Phi^C)$.
*Proof.* Put $v=\sum c_k\hat s_k$. Supports are unions of cosets, so $\lVert v\rVert^2=\sum_C\lVert v\vert_C\rVert^2$. Also $v\vert_C=\sum_{k\in T_C}c_k2^{-(d_k-w)/2}\phi^C_k$, hence $\lVert v\vert_C\rVert^2\ge\lambda_{\min}(\Phi^C)\sum_{k\in T_C}\lvert c_k\rvert^22^{-(d_k-w)}$. Summing over $C$, each $k$ gets $\sum_{C\subseteq A_k}2^{-(d_k-w)}=1$. $\square$

**Lemma 4.2 (restricted overlaps). Proved.** For $k,l\in T_C$ with $M=L_k\cap L_l\supseteq W$, the restricted relative phase on $C$ has Hessian $(\beta_k+\beta_l)\vert_W$. If the pair satisfies (H) and is non-orthogonal (so the Hessian is nondegenerate on $M$), the radical of the restriction to $W$ has dimension $r_{kl}\le\dim M-w$. Hence
$$\lvert\Phi^C_{kl}\rvert\in\{0,\ 2^{-(w-r_{kl})/2}\},\qquad r_{kl}\le\dim(L_k\cap L_l)-w .$$
*Proof.* For a nondegenerate form $b$ on $M$, $\mathrm{rad}(b\vert_W)=W\cap W^{\perp_b}$ has dimension $\le\dim W^{\perp_b}=\dim M-w$. The modulus is the Gauss-sum value for a form of rank $w-r$ on $W$. $\square$

Two further cases:
- Under the strong hypothesis (H$^+$) *every* intersecting pair has a Hessian that is nondegenerate on $M$ (route 40, Lemma 1.1), so the lemma covers all pairs sharing a coset.
- Under (W$_5$), orthogonal intersecting pairs may have a radical of dimension $\le1$ on $M$, which gives $r_{kl}\le\dim M-w+1$. For such pairs the restrictions to a single coset need not be orthogonal. The Gershgorin bound below still applies with $r$ replaced by $r+1$.

**Corollary 4.3 (fattening costs $2^{(w-r)/2}$ per coset). Proved.** Suppose the family is $W$-fat and every two terms sharing a coset satisfy $\dim(L_k\cap L_l)\le w+r$ and the bound of Lemma 4.2. Then, by Gershgorin on each $\Phi^C$,
$$\lambda_{\min}(G)\ \ge\ 1-\max_C\,(q_C-1)\,2^{-(w-r)/2}.$$
So **any ill-conditioning ($\lambda<\tfrac12$) needs some coset carrying more than $2^{(w-r)/2-1}$ terms**, and exponential ill-conditioning needs a coset whose local family $\Phi^C$ is itself exponentially ill-conditioned. That is an SCNC problem for full-support states on the single flat $C$, i.e. for subsets of Clifford MUB-type vectors.

**Application to fattened chains.** Thicken route 40's plane chain by replacing each point $p$ with the coset $p+W$ (fresh coordinates), and each plane by the $(w+2)$-flat $P_k+W$, with any phases subject to (H).
- Consecutive links share a line $\oplus W$, so $\dim M\le w+1$ and $r\le1$.
- Links two apart share one coset, so $M=W$ and $r=0$.
- Each coset lies in at most $3$ link-flats plus possibly one thickened point term, so $q_C\le4$.

Under (H$^+$), Corollary 4.3 gives $\lambda_{\min}\ge1-3\cdot2^{-(w-1)/2}\ge\tfrac12$ once $w\ge7$. Under (W$_5$) the same holds with $w-2$ in place of $w-1$, once $w\ge8$. **The fattened chain is well conditioned.** To restore a recurrence one must put about $2^{(w-1)/2}$ terms through every coset of the chain. That is $2^{\Omega(w)}$ extra terms per link, which is exactly the "fattening costs" heuristic. Route 40 Entry 11.2 (private parts) is the special case where the extra terms live inside one link.

## 5. The projection conjecture (PC): a gap theorem

(PC) (route 40, Entry 10): for an independent cluster $\mathcal C$ and far states $\hat s_k$ ($k\in F$), each with $\lvert\langle\hat s_j,\hat s_k\rangle\rvert<\theta$ for all $j\in\mathcal C$,
$$\sum_{k\in F}\lVert P_{\mathcal C}\hat s_k\rVert^2\ \le\ \mathrm{poly}(\lvert\mathcal C\rvert,\lvert F\rvert)\,\theta^2 .$$
Assumptions: (H$^+$) for the cross pairs $(j,k)\in\mathcal C\times F$ (intersecting cross pairs are pure-$Z$), and (H) inside $\mathcal C$.

**Lemma 5.1 (low clusters). Proved.** $\lVert P_{\mathcal C}\hat s_k\rVert^2\le\theta^2\sum_{j\in\mathcal C}2^{d_j}$.
*Proof.* $\mathrm{span}(\mathcal C)\subseteq\mathbb C^U$ with $U=\bigcup_{\mathcal C}A_j$, so $\lVert P\hat s_k\rVert^2\le\lvert A_k\cap U\rvert2^{-d_k}\le\sum_j\lvert A_k\cap A_j\rvert2^{-d_k}$. For an intersecting cross pair, Prop 1.1 gives $\lvert A_k\cap A_j\rvert2^{-d_k}=\lvert G_{jk}\rvert^22^{d_j}<\theta^22^{d_j}$. $\square$

**Theorem 5.2 (gap theorem for (PC)). Proved.** Suppose that for some $\delta\ge0$ **no member of $\mathcal C$ has dimension in $(\delta,\delta+g]$**, with $g=2\log_2(4\lvert\mathcal C\rvert)$. Then for every far $k$,
$$\lVert P_{\mathcal C}\hat s_k\rVert^2\ \le\ 9\,\lvert\mathcal C\rvert^2\,2^{\delta}\,\theta^2 .$$
(If all members have dimension $\le\delta$, Lemma 5.1 already gives $\lvert\mathcal C\rvert2^\delta\theta^2$.)

*Proof.* Split $\mathcal C=\mathcal L\sqcup\mathcal H$ into dimensions $\le\delta$ and $\ge\delta'=\delta+g$. Put $\rho_h=(I-P_{\mathcal L})\hat s_h$ and $S=\mathrm{Gram}(\rho_h)_{h\in\mathcal H}=G_{\mathcal H\mathcal H}-Q$, where $Q=\mathrm{Gram}(P_{\mathcal L}\hat s_h)\succeq0$. Then $\mathrm{span}\,\mathcal C=\mathrm{span}\,\mathcal L\oplus\mathrm{span}(\rho_h)$ orthogonally.
1. $\lVert P_{\mathcal L}\hat s_k\rVert^2\le\lvert\mathcal C\rvert2^\delta\theta^2$ by Lemma 5.1.
2. $\lambda_{\min}(G_{\mathcal H\mathcal H})\ge\tfrac34$. By (H) inside $\mathcal C$ and Lemma 2.3, the row ratio is $\le\lvert\mathcal H\rvert2^{-\delta'/2}\le\tfrac14$. This is the only place where (H) inside the cluster is used. It holds in route 23's setting, since there every non-orthogonal pair is pure-$Z$.
3. $\lVert Q\rVert\le\mathrm{tr}\,Q=\sum_h\lVert P_{\mathcal L}\hat s_h\rVert^2\le\sum_h\sum_{l\in\mathcal L}\lvert A_h\cap A_l\rvert2^{-d_h}\le\lvert\mathcal C\rvert^22^{\delta-\delta'}\le\tfrac1{16}$, using only $\lvert A_h\cap A_l\rvert\le2^{d_l}$. So $\lambda_{\min}(S)\ge\tfrac12$.
4. $\lvert\langle\rho_h,\hat s_k\rangle\rvert\le\lvert G_{hk}\rvert+\lVert P_{\mathcal L}\hat s_h\rVert\,\lVert P_{\mathcal L}\hat s_k\rVert\le\theta\big(1+\sqrt{\lvert\mathcal C\rvert2^\delta}\big)$. Hence $\lVert P_{\rho}\hat s_k\rVert^2\le\lambda_{\min}(S)^{-1}\sum_h\lvert\langle\rho_h,\hat s_k\rangle\rvert^2\le4\lvert\mathcal C\rvert\theta^2(1+\lvert\mathcal C\rvert2^\delta)$.
5. Add 1 and 4. $\square$

**Corollary 5.3 (shape of a (PC) counterexample). Proved.** Fix an exponent $K$. If (PC) fails with bound $\lvert\mathcal C\rvert^{K}\lvert F\rvert\theta^2$, then:
- the cluster occupies **every** dimension window $(\delta,\delta+2\log_2(4\lvert\mathcal C\rvert)]$ for $0\le\delta\le(K-2)\log_2\lvert\mathcal C\rvert-4$;
- so it contains terms at about $K/2$ distinct dimension scales between $O(1)$ and about $K\log_2\lvert\mathcal C\rvert$, each within $2\log_2(4\lvert\mathcal C\rvert)$ of the next: a **dimension-climbing staircase**.

A cluster confined to dimensions $\le O(\log\lvert\mathcal C\rvert)$, one confined to dimensions $\ge2\log_2(4\lvert\mathcal C\rvert)$, or any cluster with one empty window at logarithmic height satisfies (PC). Route 40's Fibonacci chain (dimensions $\le2$) and chain-plus-fresh-flat (Entry 10) are covered: all members there have dimension $\le2$ or are Gershgorin-isolated.

**Caveat (W$_5$ cross pairs).** Lemma 5.1 uses (H$^+$) across $\mathcal C\times F$. Under (W$_5$), an intersecting but *orthogonal* cross pair (relative radical of dimension $\le1$) gives no $\theta$-control of $\lvert A_k\cap A_j\rvert2^{-d_k}$. Such pairs must be handled separately, for example by R5 when the radical direction has equal signs. I have not done this.

## 6. What R5 buys algebraically: pairwise rank-metric structure

**Lemma 6.1 (R5 forces nondegenerate relative Hessians on disjoint pairs). Proved.** Write the Lagrangians as $\mathcal L_j=\{(u,\beta_ju+w):u\in L_j,\ w\in L_j^\perp\}$ (route 23 §4.1). Let $A_j\cap A_{j'}=\emptyset$ and $M=L_j\cap L_{j'}$. If $(\beta_j+\beta_{j'})\vert_M$ is degenerate, then some Pauli with nonzero $X$-part stabilizes both states *with the same sign*, so R5 applies.
*Proof.*
- A common element with $X$-part $u\in M$ exists iff $(\beta_j+\beta_{j'})u\in L_j^\perp+L_{j'}^\perp=M^\perp$, i.e. iff $u\in\mathrm{rad}\big((\beta_j+\beta_{j'})\vert_M\big)$. Take such a $u\ne0$, with Hermitian Pauli $P=\omega X^uZ^z$ stabilizing $\hat s_j$ with sign $\sigma$ and $\hat s_{j'}$ with sign $\sigma'$.
- For $v\in(L_j+L_{j'})^\perp$, $Z^vP$ is again a common element, and it changes the two signs by $(-1)^{v\cdot y_j}$ and $(-1)^{v\cdot y_{j'}}$ ($y$ = base points).
- Disjointness means $y_j+y_{j'}\notin L_j+L_{j'}$, so some such $v$ has $v\cdot(y_j+y_{j'})=1$. Choose it if $\sigma\ne\sigma'$. $\square$

So in an R5-free family satisfying (W$_5$), **every pair** $j,j'$ has $(\beta_j+\beta_{j'})\vert_{L_j\cap L_{j'}}$ nondegenerate, except intersecting orthogonal pairs, where the radical has dimension $\le1$. This is a rank-metric-code condition on the Hessians, relative to each pairwise common direction space. It does not depend on whether the supports meet.

**Corollary 6.2 (few parallel terms). Proved.** In an R5-free (W$_5$) family, at most $4^{\nu}$ terms share one direction space $N$ with $\dim N=\nu$ (at most $2^\nu$ if no two of them are intersecting orthogonal pairs).
*Proof.* The forms $\beta_j\vert_N$ have pairwise differences with radical of dimension $\le1$. If two forms agreed on the rows of two fixed basis vectors $e_1,e_2$, their difference would contain $\langle e_1,e_2\rangle$ in its radical. So $\beta\mapsto(\beta(e_1,\cdot),\beta(e_2,\cdot))$ is injective, which gives $\le4^\nu$. With nondegenerate differences, one row suffices. $\square$

**Relevance.** A (PC) counterexample must be a dimension staircase (Cor 5.3). Two such staircases are known: route 23's dyadic chain and route 40's ring chains (Entry 14). Both are ill-conditioned *because* lower terms re-use the direction spaces of higher ones, and in both R5 fires. Lemma 6.1 is the general form: R5-freeness turns every pair of a staircase into a rank-metric constraint, including pairs whose supports do not meet.

The missing step, which I could not prove, is a **staircase lemma** (Conjecture 6.3). In an R5-free (W$_5$) family of $s$ terms, take $\delta=2\log_2(4s)+O(1)$, the terms of dimension $\ge\delta$, and their residuals modulo the span of the terms of dimension $<\delta$. The Gram matrix $S_\delta$ of these residuals should satisfy $\lambda_{\min}(S_\delta)\ge s^{-O(1)}$.

Steps 1, 4 and 5 of Theorem 5.2 go through verbatim with any lower bound on $\lambda_{\min}(S_\delta)$ in place of $\tfrac12$. So Conjecture 6.3 implies (PC) with a polynomial bound, and **the gap hypothesis of Theorem 5.2 is exactly what replaces it**. The two known violating constructions (dyadic, ring) are R5-killed.

## Summary

**Status of the targets.** SCNC, (W) and (W$_5$) are false. The counterexample is route 40's Fibonacci plane chain, which I re-derived independently: an LFSR version with $h=1+x+x^2+x^c$, whose order exceeds $2c$ for $c\ge5$. The repaired target is (PC). I did not prove (PC) in general. I proved it in two regimes: families with a logarithmic dimension gap, and fattened chains. I also isolated the one remaining configuration type.

**Proved:**
1. *Structure (Prop 1.1).* Under (H), nonzero Gram moduli are $2^{-\dim(L_k+L_l)/2}$, and non-orthogonality is equivalent to the supports meeting. Under (H$^+$) the off-diagonal parts of the $\rho_k$ are Hilbert–Schmidt orthogonal, so $G\circ\bar G=\mathrm{diag}(1-2^{-d_k})+\mathrm{Gram}(\mu_k)$ with $\mu_k$ the uniform measures. Moduli are always benign; all ill-conditioning sits in the phases.
2. *Tools (§2).*
   - $\lambda_{\min}\ge\det G/e$ by AM–GM. This replaces the $\det/m^{m-1}$ and $s^{-(s-1)}$ losses, and gives $\lambda_{\min}\ge2^{-\sum d_k}/e$.
   - Localisation: $\lambda_{\min}\ge\min_{\text{strong components }C}2^{-\sum_Cd_k}/e-s\epsilon$. So the determinant floor is local, and (W)-type bounds fail only through long strongly coupled chains.
   - Weighted Schur test: $\lambda_{\min}\ge1-\max_k2^{-d_k}\sum_l\lvert A_k\cap A_l\rvert^{1/2}$.
3. *SCNC is true in dimension $\le1$ (Thm 3.1):* $\lambda_{\min}\ge1/(4(s+1)^2)$ for every independent family of points and lines, with no sharing hypothesis. The exponent 2 is sharp (path). The proof uses a magnetic Laplacian: grounded components, unbalanced components with $\lvert1-g\rvert\ge\sqrt2$, and Mohar's bound for balanced ones. Dimension 2 is where recurrences appear.
4. *"Fattening costs $2^{(w-r)/2}$ per coset" (Thm 4.1, Cor 4.3).*
   - For families thickened along a common $W$ ($W\subseteq$ every direction space), $\lambda_{\min}(G)\ge\min_C\lambda_{\min}(\Phi^C)$ over $W$-cosets. Restricted relative Hessians have radical $\le\dim(L_k\cap L_l)-w$ ($+1$ under (W$_5$)).
   - Hence $\lambda_{\min}\ge1-\max_C(q_C-1)2^{-(w-r)/2}$.
   - The Fibonacci chain thickened by $w\ge7$ fresh coordinates is well conditioned. Restoring the recurrence needs about $2^{(w-1)/2}$ terms through every coset of the chain.
5. *Gap theorem for (PC) (Thm 5.2, Cor 5.3).* Assume (H$^+$) across and (H) inside. If the cluster has no member with dimension in $(\delta,\delta+2\log_2(4\lvert\mathcal C\rvert)]$, then $\lVert P_{\mathcal C}\hat s_k\rVert^2\le9\lvert\mathcal C\rvert^22^\delta\theta^2$ for every far $k$.
   - So (PC) holds for clusters confined to dimension $O(\log\lvert\mathcal C\rvert)$, for clusters confined to dimension $\ge2\log_2(4\lvert\mathcal C\rvert)$, and for any cluster with one empty window at logarithmic height.
   - Any counterexample must be a **dimension staircase**: members in every window from $O(1)$ up to about $K\log\lvert\mathcal C\rvert$, in steps $\le2\log_2(4\lvert\mathcal C\rvert)$.
6. *R5 as rank-metric structure (Lemma 6.1, Cor 6.2).*
   - In an R5-free family, every *disjoint* pair has nondegenerate $(\beta_j+\beta_{j'})\vert_{L_j\cap L_{j'}}$, since otherwise a Pauli with nonzero $X$-part stabilizes both with equal signs after a $Z^v$ sign flip.
   - With (W$_5$), all pairs are rank-metric-separated up to radical 1.
   - Consequence: $\le4^\nu$ terms share a $\nu$-dimensional direction space.

**Open (the precise remaining gap).**
- Conjecture 6.3 (staircase lemma): in R5-free (W$_5$) families, the residuals of the terms of dimension $\ge2\log_2(4s)+O(1)$ modulo the span of the lower terms have $\lambda_{\min}\ge s^{-O(1)}$. It implies (PC) by the proof of Thm 5.2.
- Cross pairs that intersect but are orthogonal under (W$_5$) are not yet controlled in Lemma 5.1.

**Next steps.**
- Combine Lemma 6.1's rank-metric separation with the coset localisation (Thm 4.1), applied to the common directions of consecutive staircase levels, to prove Conjecture 6.3.
- The dyadic and ring chains are the test cases. Both violate Lemma 6.1's conclusion, which is how R5 kills them.

---

# Part 2: the staircase lemma via restriction, twisting and coset localisation

Inputs read: route 40 Entries 16–21 (gluing Lemma 16.1, depth lemma 19.1, Prop 20.1), and route 23 Parts VI–VII (Thm 22.1, Prop 24.1–24.2, Conj 24.4 "no capture", Thm 26.2). Route 23's reduction is: (PC) $\Leftarrow$ no capture, i.e. $\lVert P_{lo}\hat s_h\rVert^2\le\tfrac14$ for every high cluster term $h$ ($d_h\ge\ell+1$, $\ell=\lceil2\log_2s\rceil+1$), with the open part confined to the band $d_h\in(\ell,\ell+\log_2s+O(1)]$. So I attack capture directly. Assumptions throughout: R5-free and (W$_5$), i.e. route 23 Lemma 16.2.

## 7. Closing the Lemma 5.1 gap

**Lemma 7.1 (mass bound with one non-orthogonal witness). Proved.** Let $\mathcal L$ be any family of terms of dimension $\le\delta$ with union of supports $U$, and let $\hat s_k$ overlap every member of $\mathcal L$ by $<\theta$. Then
$$\lVert P_{\mathcal L}\hat s_k\rVert^2\ \le\ \lvert\mathcal L\rvert\,4^{\delta}\,\theta^2 .$$
*Proof.*
- If $\hat s_k$ is orthogonal to every member of $\mathcal L$, it is orthogonal to their span, and the projection is $0$. Intersecting-but-orthogonal pairs therefore cost nothing on their own.
- Otherwise some $j\in\mathcal L$ is non-orthogonal to $k$, hence pure-$Z$ (W$_5$). Then $2^{-(d_j+d_k)/2}\le2^{-\dim(L_j+L_k)/2}<\theta$, so $2^{-d_k}<2^{\delta}\theta^2$. Hence $\lVert P_{\mathcal L}\hat s_k\rVert^2\le\lvert A_k\cap U\rvert2^{-d_k}\le\lvert\mathcal L\rvert2^\delta\cdot2^\delta\theta^2$. $\square$

(This is the argument of route 23's Thm 22.1, step 2. The point is that one non-orthogonal witness bounds $d_k$ from below for all pairs.)

**Consequence.** Theorem 5.2 holds under (W$_5$) with $9\lvert\mathcal C\rvert^24^\delta\theta^2$ in place of $9\lvert\mathcal C\rvert^22^\delta\theta^2$. With $\delta=O(\log\lvert\mathcal C\rvert)$ this is still polynomial. **The gap noted after Lemma 5.1 is closed.**

## 8. Capture happens inside the high flat: restriction and twisting

**Lemma 8.1 (restriction). Proved.** For any family $\mathcal L$ and any term $h$, let $\pi_j:=\Pi_{A_h}\hat s_j$ be the restricted pieces, supported on the flats $A_j\cap A_h$. Then
$$\lVert P_{\mathcal L}\hat s_h\rVert\ \le\ \lVert P_{\mathrm{span}\{\pi_j\}}\hat s_h\rVert .$$
*Proof.* For $v\in\mathrm{span}\,\mathcal L$ with $\lVert v\rVert\le1$, $w=\Pi_{A_h}v$ lies in $\mathrm{span}\{\pi_j\}$, has $\lVert w\rVert\le1$, and $\langle\hat s_h|v\rangle=\langle\hat s_h|w\rangle$. $\square$

So low terms elsewhere, including arbitrarily ill-conditioned Fibonacci chains away from $A_h$, are irrelevant. Only the pieces inside $A_h$ matter. This removes the "interlacing obstruction" that forced route 23 to localise $\Sigma$ by components: here the localisation is to one flat.

**Lemma 8.2 (twisted Fourier picture). Proved.** Let $e_\xi=2^{-d/2}\omega_h\chi_\xi$ ($\xi\in\widehat{A_h}$) be the $\omega_h$-twisted character basis of $\mathbb C^{A_h}$, so $e_0=\hat s_h$. Every normalised piece $\phi_j$ with $\mu_j=\dim(A_j\cap A_h)$ satisfies:
- if $(j,h)$ is non-orthogonal (pure-$Z$): $\lvert\langle e_\xi|\phi_j\rangle\rvert=2^{-d/2}$ for **every** $\xi$ ($\phi_j$ is unbiased to the whole basis);
- if $(j,h)$ is orthogonal and intersecting (corank-1 twisted relative Hessian, route 23 Lemma 16.2): $\lvert\langle e_\xi|\phi_j\rangle\rvert\in\{0,2^{-(d-1)/2}\}$, and it vanishes for $\xi=0$.

*Proof.* $\langle e_\xi|\phi_j\rangle=2^{-(d+\mu_j)/2}\sum_{x\in A_j\cap A_h}\rho(x)(-1)^{\xi\cdot x}$, where $\rho$ is the relative phase. Adding a linear character does not change the Hessian. A nondegenerate Gauss sum has modulus $2^{\mu_j/2}$. A corank-1 form gives $0$ or $2^{(\mu_j+1)/2}$ depending on whether the character cancels the twist. $\square$

**Corollary 8.3 (what capture means). Proved.** $\hat s_h$ is captured ($\lVert P\hat s_h\rVert^2>\tfrac14$) only if there are coefficients $a$ with $\lVert\sum a_j\phi_j\rVert\le1$ and $\sum_j\lvert a_j\rvert\ge2^{d/2}/2$. Moreover $v=\sum a_j\phi_j$ must have $\ge2^d/4$ points of $A_h$ in its support: if $\lvert\langle e_0|v\rangle\rvert\ge\tfrac12$ then $\sum_x\lvert v(x)\rvert\ge2^{d/2}/2$, and by Cauchy–Schwarz $\lvert\mathrm{supp}\,v\rvert\ge2^d/4$. So the pieces must **cover a quarter of $A_h$** and be **ill-conditioned by a factor $\ge2^d/(4k)$** ($k$ pieces) **in a direction that is spread over $A_h$**. The spread requirement is what excludes Fibonacci-type local ill-conditioning (route 23 Cor 24.3(b)).

## 9. Coset localisation of capture (any $W$), and the aligned staircase

**Theorem 9.1 (capture localises to cosets). Proved.** Let $W\subseteq L_h$ be **any** subspace, of dimension $w$. For a $W$-coset $C\subseteq A_h$, let $e_0^C=2^{(d-w)/2}\hat s_h\vert_C$ (normalised) and $V_C=\mathrm{span}\{\pi_j\vert_C\}$. Then
$$\lVert P_{\mathcal L}\hat s_h\rVert\ \le\ \max_{C}\ \lVert P_{V_C}\,e_0^C\rVert .$$
No alignment of the pieces with $W$ is needed.
*Proof.* By Lemma 8.1 it suffices to take $v\in\mathrm{span}\{\pi_j\}$ with $\lVert v\rVert\le1$. Then $v\vert_C\in V_C$, $\sum_C\lVert v\vert_C\rVert^2=\lVert v\rVert^2$, and
$$\lvert\langle\hat s_h|v\rangle\rvert\le\sum_C2^{-(d-w)/2}\lvert\langle e_0^C|v\vert_C\rangle\rvert\le\max_C\kappa_C\sum_C2^{-(d-w)/2}\lVert v\vert_C\rVert\le\max_C\kappa_C\,\lVert v\rVert ,$$
with $\kappa_C=\lVert P_{V_C}e_0^C\rVert$, by Cauchy–Schwarz over the $2^{d-w}$ cosets. $\square$

So capture of a $d$-flat reduces to capture of a $w$-flat by **local** pieces on a single coset, for any $w$ we like. This is the level-by-level step: a staircase level at dimension $w$ inside $A_h$ is tested coset by coset.

**Corollary 9.2 (aligned staircases never capture). Proved.** Suppose all pieces $\pi_j$ meeting $A_h$ have direction spaces containing a common $W$ ($w=\dim W$), i.e. each $A_j\cap A_h$ is a union of $W$-cosets. Put
$$\rho:=1+\max\big\{\dim(L_j\cap L_{j'}\cap L_h)-w:\ j,j'\in\{h\}\cup\{\text{pieces}\},\ \text{sharing a coset}\big\}.$$
Then with $q_C$ the number of pieces containing $C$,
$$\lVert P_{\mathcal L}\hat s_h\rVert^2\ \le\ \max_C\,q_C\,2^{-(w-\rho)/2}\quad(\text{when this is}\le\tfrac12).$$
In particular **no capture if $w\ge\rho+2\log_2(4s)$**.
*Proof.* On $C$ all local pieces and $e_0^C$ have full support $C$. Any two of them come from an intersecting pair, so under (W$_5$) their relative Hessian on $L_j\cap L_{j'}$ has radical $\le1$ (nondegenerate if non-orthogonal, corank 1 if orthogonal; route 23 Lemma 16.2). Restricted to $W$, the radical has dimension $\le\dim(L_j\cap L_{j'})-w+1\le\rho$ (Lemma 4.2's argument). So all pairwise local overlaps are $\le2^{-(w-\rho)/2}$.
- Gershgorin on $\{e_0^C\}\cup\{\text{local pieces}\}$ gives $\lambda_{\min}\ge1-q_C2^{-(w-\rho)/2}$.
- $\kappa_C^2=1-\mathrm{dist}^2(e_0^C,V_C)\le1-\lambda_{\min}$.
- Apply Theorem 9.1. $\square$

**Where Lemma 6.1 and Prop 20.1 enter.**
- The excess $\rho$ measures how much two pieces through a coset share beyond $W$. For **disjoint** pieces, Lemma 6.1 (R5 $\Rightarrow$ nondegenerate relative Hessian on $L_j\cap L_{j'}$) gives the same unbiasedness on common directions. It is not needed in 9.2, since pieces through a common coset intersect.
- Route 40's Prop 20.1 (stabilizer sharing along at most one line per pair) is exactly the "+1" in $\rho$.

**Examples.**
- Fattened chains: pieces through a coset are the $\le4$ links sharing $W$, with $\rho\le2$. No capture once $w\ge2\log_2(4s)+2$.
- Route 23's dyadic chain is aligned (nested) but violates (W$_5$): nested orthogonal pairs share all of $L_i$, so $\rho$ is unbounded. That is how R5 kills it.
- Route 40's ring chains: pieces through a coset share the ring directions $x^ku_k$ (Lemma 14.1 there). Again $\rho$ is large, again killed by R5 (Thm 16.2 there).

## 10. What remains of the staircase lemma

Theorem 9.1 holds for every $W$. Corollary 9.2 needs a common direction $W$ of dimension $\ge2\log_2(4s)+\rho$ among the pieces inside $A_h$. Capture in the band ($d\le\ell+\log_2s+O(1)$) needs pieces of dimension $\le\ell$ covering $\ge2^d/4$ points of $A_h$ (Cor 8.3), i.e. an almost-tiling of $A_h$ by $\gtrsim2^{d-\ell}$ low flats. Two regimes:
- **(A) Aligned tilings:** the pieces' directions share a large $W$. Excluded by Corollary 9.2.
- **(D) Direction-diverse tilings:** $\bigcap_j(L_j\cap L_h)$ is small. Theorem 9.1 still applies with any $W$. But pieces not containing $W$ restrict to smaller flats on each coset, where the relative Hessian may acquire a radical of size up to $\dim(L_j\cap L_h)-\dim(L_j\cap L_h\cap W)$. Then the local unbiasedness degrades.

**Conjecture 10.1 (diverse tilings do not capture).** Under R5 and (W$_5$), if the pieces inside a $d$-flat $A_h$ ($d\ge\ell+1$) are direction-diverse, meaning every $W\subseteq L_h$ with $\dim W\ge2\log_2(4s)+2$ is contained in the directions of at most half of the pieces meeting a typical coset, then $\lVert P\hat s_h\rVert^2\le\tfrac14$.

Evidence:
- By Lemma 8.2, direction-diverse pieces are each unbiased to the twisted Fourier basis $\{e_\xi\}$, with $e_0=\hat s_h$.
- Capturing $e_0$ needs $\ell^1$-mass $2^{d/2}$ (Cor 8.3) concentrated on the single basis vector $e_0$, using pieces that are individually flat across the whole basis. This is a Fourier-uncertainty situation: a small span of basis-flat vectors should not nearly contain one basis vector unless it is ill-conditioned in a way that is visible on few coordinates.
- In the aligned case this uncertainty is exactly the per-coset Gershgorin bound of 9.2.
- In the diverse case, **Heuristic** (not a proof): each piece restricted to a random $W$-coset of dimension $w\approx\mu_j$ keeps a small radical with high probability, since the restriction of a nondegenerate form to a random subspace has radical dimension $r$ with probability about $2^{-r^2/2}$. That suggests choosing $W$ at random in Theorem 9.1.
  - The obstacle is that pieces then meet a coset in flats of very different dimensions (many in points).
  - Local point pieces carry no phase information, so the local Gershgorin fails.

  Making this work needs an averaged version of Theorem 9.1: an average of $\kappa_C$ over the cosets carrying $v$'s mass, instead of the max. That in turn needs control of how the capturing vector distributes over cosets. Cor 8.3 gives spread over points, not over cosets. I did not close this.

## Summary 2

**Proved:**
1. **Lemma 5.1 gap closed (Lemma 7.1).** One non-orthogonal (pure-$Z$) witness forces $2^{-d_k}<2^\delta\theta^2$. If there is none, the far state is orthogonal to the whole low span. So $\lVert P_{\mathcal L}\hat s_k\rVert^2\le\lvert\mathcal L\rvert4^\delta\theta^2$ under (W$_5$), and intersecting-orthogonal cross pairs are harmless. The gap theorem 5.2 holds under (W$_5$) with $4^\delta$.
2. **Capture localises to the high flat (Lemma 8.1).** $\lVert P_{lo}\hat s_h\rVert\le\lVert P_{\mathrm{span}(\Pi_{A_h}\hat s_j)}\hat s_h\rVert$. Low structure away from $A_h$, however ill-conditioned (Fibonacci chains), is irrelevant. This is an exact localisation to one flat, complementary to route 23's component localisation (Thm 26.2).
3. **Twisted Fourier picture (Lemma 8.2, Cor 8.3).**
   - Every non-orthogonal piece inside $A_h$ is exactly unbiased ($2^{-d/2}$) to the $\omega_h$-twisted character basis of $\mathbb C^{A_h}$, and $\hat s_h$ is one of its vectors.
   - Twisted-orthogonal pieces are unbiased up to $\sqrt2$ on half the basis, and orthogonal to $\hat s_h$.
   - So capture needs $\ell^1$-mass $\ge2^{d/2}/2$, local ill-conditioning by a factor $\ge2^d/4k$, and a capturing vector supported on $\ge2^d/4$ points of $A_h$.
4. **Coset localisation of capture, any $W$ (Thm 9.1).** $\lVert P\hat s_h\rVert\le\max_C\lVert P_{V_C}e_0^C\rVert$ over the cosets of any $W\subseteq L_h$. This is the level-by-level step.
5. **Aligned staircases never capture (Cor 9.2).** If the pieces inside $A_h$ share a common direction $W$ with $\dim W\ge\rho+2\log_2(4s)$, where $\rho-1$ is the pairwise excess intersection beyond $W$ (the "+1" is route 40's Prop 20.1 / route 23's corank-1 rule), then there is no capture: $\lVert P\hat s_h\rVert^2\le\max_Cq_C2^{-(w-\rho)/2}$.
   - This covers fattened chains.
   - It explains why the aligned ill-conditioned constructions (dyadic nested chain, ring chains) need large $\rho$, which is exactly what R5 forbids.

**Status of the staircase lemma (Conj 6.3) and (PC).** Reduced to one configuration: **Conjecture 10.1, direction-diverse near-tilings.** These are pieces of dimension $\le\ell$ that almost tile a band flat $A_h$ ($d\le\ell+\log_2s+O(1)$) with no common direction of dimension $\ge2\log_2(4s)+O(1)$, and whose span nearly contains $\hat s_h$.
- Every such piece is flat in the twisted Fourier basis, so capture is a Fourier-uncertainty statement.
- A random-$W$ version of Theorem 9.1 with averaging over cosets would likely settle it. The obstacle is pieces meeting random cosets only in points, which carry no phase information.

Not proved. If Conjecture 10.1 holds, then by Cor 9.2, Lemma 7.1 and route 23's Prop 24.1/Thm 23.1, (PC) and $\chi(D^n_2)\ge\tfrac23n-O(\log n)$ follow.

**Consistency check.** No known construction is a direction-diverse tiling:
- Fibonacci chains are local (Lemma 8.1 discards them);
- dyadic and ring chains are aligned with large $\rho$ (R5);
- fattened chains are aligned with small $\rho$ (Cor 9.2);
- Kerdock families are full-support, hence aligned with $W=L_h$, and well-conditioned.

**Next steps.**
- Prove an averaged Theorem 9.1: bound $\lvert\langle e_0|v\rangle\rvert$ by $\mathbb E_C\kappa_C$ weighted by $\lVert v\vert_C\rVert$.
- Then choose $W$ adapted to each piece's direction via a flag $W_1\subset W_2\subset\dots$, one level per staircase step, to handle diverse tilings.

---

# Part 3: averaged coset bound, random flats, and the $3\log$ wall

Read first: route 23 Parts VIII–IX (§28–32, Conj 32.2).

## 11. Conj 10.1 versus route 23's Conj 32.2

- Route 23's §31–32 and my §8–9 do the same reductions: restriction to the band flat (their Prop 31.1 = my Lemma 8.1) and the Fourier/flat-spectrum picture (their Prop 32.1 = my Lemma 8.2).
- **32.2 $\Rightarrow$ 10.1.** Conj 32.2 asserts no capture for *all* post-R5 flat-spectrum families of $\le r$ vectors in $\mathbb F_2^d$, $2\log_2r+2\le d\le3\log_2r+4$. Conj 10.1 is the special case where the pieces are direction-diverse.
- **10.1 + Cor 9.2 $\Rightarrow$ 32.2 only up to an intermediate regime.** Cor 9.2 handles fully aligned families (a common $W$ of dimension $\ge\rho+2\log_2(4s)$), and 10.1 handles families where no such $W$ serves half the pieces through a typical coset. Families in between (a large common $W$ for a constant fraction of pieces) are covered by neither as stated.
- **Verdict:** they are the same finite problem up to that bookkeeping. 32.2 is the cleaner formulation, and I adopt it below as the target.
- Also note route 23's caveat after Prop 31.1: restricted relative Hessians may acquire a radical of dimension up to $\dim M_i-m_i$. That is my Lemma 4.2. In their clean form they assume it away. §12 below handles it on average.

## 12. The averaged coset bound, and random flats

**Theorem 12.1 (averaged coset bound). Proved.** In the setting of Theorem 9.1, for every $W\subseteq L_h$,
$$\lVert P_{\mathcal L}\hat s_h\rVert^2\ \le\ \mathbb E_{C}\big[\kappa_C^2\big],$$
where $C$ is uniform among the $2^{d-w}$ cosets of $W$ in $A_h$. Consequently, averaging over $W$,
$$\lVert P_{\mathcal L}\hat s_h\rVert^2\ \le\ \mathbb E_{C\sim\text{uniform }w\text{-flat of }A_h}\big[\kappa_C^2\big]\qquad\text{for every }w .$$
*Proof.* In the proof of 9.1, apply Cauchy–Schwarz to the pairing $\sum_C\big(2^{-(d-w)/2}\kappa_C\big)\lVert v\vert_C\rVert$ instead of pulling out the max. This gives $\lvert\langle\hat s_h|v\rangle\rvert\le\big(2^{-(d-w)}\sum_C\kappa_C^2\big)^{1/2}\lVert v\rVert$. Averaging over uniform $W$ turns "uniform coset of a uniform $W$" into "uniform $w$-flat". $\square$

So the max in 9.1 was never needed. The averaged form is free, and in particular it is insensitive to how $v$ distributes over cosets.

**Lemma 12.2 (restricted radicals are small on average). Proved.** Let $b$ be a nondegenerate symmetric bilinear form on $\mathbb F_2^\mu$ ($\mu\ge2$) and $S$ a uniform random $\sigma$-dimensional subspace. Then $\mathbb E\,\lvert\mathrm{rad}(b\vert_S)\rvert\le1+\dfrac{(2^\sigma-1)(2^{\mu-\sigma}-1)}{2^{\mu-1}-1}\le4$.
*Proof.* A nonzero $x$ is in the radical iff $x\in S$ and $S\subseteq x^{\perp_b}$, a hyperplane containing $x$ only if $b(x,x)=0$. $\Pr[x\in S]=\frac{2^\sigma-1}{2^\mu-1}$, and $\Pr[S\subseteq H\mid x\in S]=\frac{2^{\mu-\sigma}-1}{2^{\mu-1}-1}$ for a hyperplane $H\ni x$. Sum over at most $2^\mu-1$ vectors $x$. $\square$

Applied to a piece with direction $M_j$ and a uniform $W$: $M_j\cap W$ is uniform in $M_j$ given its dimension. So the restricted relative Hessian has $\mathbb E[2^{r}]\le4$ (for non-orthogonal pieces; twisted pieces add $\le1$).

## 13. Running the flag argument: it stops exactly at the band

**Setup.** Pieces $\pi_j$ inside the band flat $A_h$ have $\mu_j\le\ell=\lceil2\log_2s\rceil+1$ (they are restrictions of low terms), and $d\le\ell+\log_2s+O(1)$. Apply Theorem 12.1 with a uniform $w$-flat $C$. On $C$ the local pieces have dimension $\mu_j'=\mu_j-(d-w)$ (generic position), and local relative radicals $r$ with $\mathbb E2^r\le4$ (Lemma 12.2). The natural local certificate is a pairwise one: Gershgorin, or its averaged Frobenius form.

**Proposition 13.1 (what the pairwise local certificate gives). Proved.** Suppose all pieces have $\mu_j\ge\mu^\ast$. Split off the pieces of dimension $<\mu^\ast$ as "small", with total coverage $\sum_{\rm small}2^{\mu_j-d}\le\epsilon_1$. Suppose the small supports cover at most $\epsilon_2$ of each large piece. If $w=d-\mu^\ast+t$ with $t\ge2\log_2s+\log_2(1/\epsilon)+6$, then
$$\lVert P\hat s_h\rVert^2\ \le\ O(\epsilon_1+\epsilon_2+\epsilon)+O(s\,2^{-t}) .$$
*Proof sketch of the steps.*
- Triangle-split each local capture into the small-support part (averaging to $\le\epsilon_1$, since $\mathbb E\lvert U_S\cap C\rvert2^{-w}=\lvert U_S\rvert2^{-d}$) and the large-piece part off the small supports.
- By Lemma 12.2 and Markov, the local off-diagonal Frobenius norm of $\{e_0^C\}\cup\{\text{local large pieces}\}$ has $\mathbb E\le4s^22^{-t}$. So the local Gram is $\succeq\tfrac12$ except on an event of probability $\le\epsilon$.
- On the good event the local capture is $\le2\sum_j\lvert\langle e_0^C|\psi_j\rangle\rvert^2\le8s2^{-(w-r)}$. The holes cost $\epsilon_2$. $\square$

**Why this cannot reach the band (the "$2\log$ wall"). Proved.**
- The certificate needs local piece dimension $\mu_j'\ge t\ge2\log_2s$. Local dimension is at most the global one, $\mu_j'\le\mu_j\le\ell=2\log_2s+1$.
- So the hypothesis forces $\mu^\ast\ge2\log_2s$ with $\mu^\ast\le\ell$, i.e. all pieces within $O(1)$ of the top dimension $\ell$.
- It also needs a gap below $\mu^\ast$ to make $\epsilon_2$ small: small supports must not cover big pieces. That is the staircase gap again.
- Even in the best case (all pieces of dimension exactly $\ell$, no small ones), $w=d-\ell+t$ with $t\approx2\log_2s+10$ exceeds $d$ unless $\ell\ge2\log_2s+10$.

So **no argument that certifies non-capture from pairwise overlaps (Gershgorin, Frobenius, Schur test), at any localisation scale, can work in the band.** The pieces have dimension $\le2\log_2s+O(1)$, so their pairwise unbiasedness $2^{-\mu/2}\ge1/(s\cdot O(1))$ never beats their number $s$. This is the same threshold as route 40's Entry 1 remark, now shown to survive every coset or flag localisation (Theorem 12.1 is exact, so nothing is lost there).

**Consequence for Conj 10.1 / 32.2.** The flag argument proves Conj 32.2 only in the degenerate case where all pieces have dimension $\ell-O(1)$ and no small piece covers part of a big one. In the full band, 32.2 is **genuinely a small-dimension problem**: $s$ states of dimension $\le2\log_2s+1$ inside $\mathbb F_2^d$ with $d\le3\log_2s+O(1)$, where pairwise data are provably insufficient.
- Route 40's Fibonacci chain shows pairwise data cannot bound $\lambda_{\min}$ at dimension 2. What must be used instead are the **spread** requirement (Cor 8.3: the capturing vector covers $\ge2^d/4$ points) and the **flat spectrum** (Lemma 8.2).
- Route 23's uncertainty-principle attack is therefore the right tool, and my coset method cannot replace it. It can only localise: by Theorem 12.1 it suffices to prove 32.2 on *random* $w$-flats for any convenient $w$, with local pieces of generic dimension $\mu_j-(d-w)$ and $\mathbb E2^r\le4$.

**A concrete finite test** (for a computer route; not done here): $s=8$ pieces, $d=8$, piece dimensions $3$–$7$, post-R5, flat spectrum relative to $\hat{\mathbf 1}_{\mathbb F_2^8}$.
- Capture needs coverage $\ge64$ points and $\lambda_{\min}\le\tfrac18$.
- Deciding whether any such configuration captures $\ge\tfrac12$ would test 32.2 at the smallest nontrivial size.

## Summary 3

**Equivalence (§11).** My Conj 10.1 is route 23's Conj 32.2 restricted to direction-diverse families. Together with my Cor 9.2 (aligned families), it covers 32.2 except an intermediate, partially aligned regime. So they are the same finite Fourier-uncertainty problem up to bookkeeping. 32.2 is the cleaner statement and should be the common target.

**Proved:**
1. **Averaged coset bound (Thm 12.1).** $\lVert P\hat s_h\rVert^2\le\mathbb E_C[\kappa_C^2]$ over the cosets of any $W$, hence over a uniform random $w$-flat of $A_h$, for every $w$. The max in Thm 9.1 was unnecessary: Cauchy–Schwarz with the other grouping gives the average for every $v$, with no assumption on how $v$ spreads over cosets.
2. **Random restrictions keep radicals small (Lemma 12.2).** A nondegenerate symmetric form restricted to a uniform random subspace has $\mathbb E\lvert\mathrm{rad}\rvert\le4$. So on random flats the local relative Hessians are nondegenerate up to $O(1)$ on average, which disposes of route 23's caveat after Prop 31.1 in expectation.
3. **The flag argument and its wall (Prop 13.1).** Random-flat localisation plus a pairwise (Frobenius/Gershgorin) local certificate proves non-capture only when the pieces have dimension $\ge2\log_2s+O(1)$, with a gap below them. Band pieces have dimension $\le\ell=2\log_2s+1$. **So no pairwise-overlap certificate, at any localisation scale, can prove Conj 10.1/32.2.** The obstruction is intrinsic: $s$ pieces of dimension $\le2\log_2s$ have pairwise overlaps $\ge1/O(s)$.

**Not proved:** Conj 10.1 / 32.2. My flag approach reduces it, exactly and via Thm 12.1, to the same problem on random $w$-flats. It does not solve it.

**Recommendation.** Only route 23's uncertainty-principle attack, which uses the spread requirement and the flat spectrum (not pairwise overlaps), can close the band. My Thm 12.1 lets them work on a random flat of any convenient dimension, with local radicals $O(1)$ on average. A small computer test ($s=8$, $d=8$) would probe 32.2 at the smallest nontrivial size.

---

# Part 4: the $s\le8$, $d=8$ capture test, by hand, as an adversary

Read: route 23 Part X (§33–35: cover Lemma 33.1, Warning bound 33.2, Kerdock capture 34.1, necessary shape §35).

**Setting.** Position picture on $A_h=\mathbb F_2^8$, after twisting by $\bar\omega_h$. The target is $e_0=2^{-4}\mathbf 1$. There are $s\le8$ pieces $\phi_j$ on subflats $B_j$ ($3\le m_j\le7$) whose relative phase is nondegenerate on $L_{B_j}$ (flat spectrum) or corank-1 twisted. Pairs are post-R5. Goal: $\kappa^2:=\lVert P_{\mathrm{span}\,\phi}e_0\rVert^2\ge\tfrac12$.

## 14. Sharpened necessary conditions at $d=8$, $s\le8$

**Lemma 14.1. Proved.** Capture needs all of:
- (a) *cover:* $\sum_j2^{m_j}\ge128$ (Lemma 33.1). Some piece has $m_j\ge5$: if all $m_j\le4$, cover forces eight pairwise disjoint 4-flats, which are pairwise orthogonal, so $G=I$ and $\kappa^2=8\cdot2^{-8}$;
- (b) *ill-conditioning:* $\lambda_{\min}(G)\le\tfrac1{16}$. Indeed $\kappa^2\le\sum_j\lvert\langle e_0|\phi_j\rangle\rvert^2/\lambda_{\min}\le8\cdot2^{-8}/\lambda_{\min}$, since each overlap is exactly $2^{-4}$ or $0$ (Lemma 8.2);
- (c) *generation:* the relative forms generate $\ge3$ $\mathbb Z_4$-directions, or $\ge4$ if all phases are real (Lemma 33.2 with $d=8$).

## 15. Structured attempts, and the condition each violates

**15.1 Group averages (Kerdock subfamilies). Excluded.** Take the pieces to be $\{i^{G}:G\in\Gamma\setminus0\}$ in the Fourier picture, for a subgroup $\Gamma$ of relative forms with $\lvert\Gamma\rvert\le9$. Let $\Phi$ be the fibre map of generators of $\Gamma$ and $N_z=\lvert\Phi^{-1}(z)\rvert$. Then **Proved (exact):**
$$\kappa^2\ =\ \frac1{N_0+1/H},\qquad H=\sum_{z\ne0}N_z^{-1} .$$
- *Proof.* Characters of $\Gamma$ span the fibre functions. Removing the trivial one leaves $\{g:\sum_zg(z)=0\}$. Maximise $\lvert g(0)\rvert^2/\sum N_z\lvert g(z)\rvert^2$ under that constraint by Lagrange: $g(z)\propto-1/N_z$ for $z\ne0$. $\square$
- Real $\Gamma\cong\mathbb F_2^3$ (7 pieces): $N_0\ge2^{8-6}=4$ (Warning), so $\kappa^2<\tfrac14$.
- $\Gamma\cong\mathbb Z_4\times\mathbb Z_2$ (7 pieces): the fibre map has degree $1+2+2$, so $N_0\ge8$ and $\kappa^2<\tfrac18$.
- Exact capture ($N_0=1$) needs $\lvert\Gamma\rvert\ge16$ (Kerdock, route 23 Prop 34.1).

Such families also have full support ($m=8$), which violates $m\le7$. **Violates (c) at size $\le8$**, and the piece-dimension bound.

**15.2 Kerdock restricted to hyperplanes. Excluded.** Put the pieces on two complementary 7-flats $H,H^c$ (cover exactly 128), with restricted Kerdock phases.
- Restrictions of pairwise-nondegenerate 8-dim forms to a 7-flat have radical $\le1$. So all pairwise overlaps and target overlaps are $\le2^{-3}$.
- With $\le4$ pieces per half, Gershgorin gives $\lambda\ge1-3\cdot2^{-3}$, and each half contributes $\le\tfrac12\cdot4\cdot2^{-6}/(5/8)$. Total $\kappa^2\le0.1$.

With 7-flats in *different* directions (pairwise $\dim(L+L')=8$), all overlaps are $2^{-4}$ and $\kappa^2\le\tfrac1{32}/(1-\tfrac7{16})<0.06$. **Violates (b)**: large pieces are pairwise nearly orthogonal.

**15.3 Plane-chain recurrence inside the flat (fattened Fibonacci). Excluded; explicit.**
- *Construction.* Quotient $\mathbb F_2^8/W$ with $w=4$, and a Fibonacci plane chain in the 4-dimensional quotient with $N=3$ links and $N+2=5$ point terms (route 40 Entry 8). So $s=8$ and $2N+2=8$ distinct quotient points.
- Fatten every plane to $P_k+W$ (dimension 6) and every point to its coset (dimension 4). Use $W$-phases $(-1)^{Q_j}$ with the $Q_j$ taken from a Kerdock set on $W=\mathbb F_2^4$, distinct among the pieces through any coset. Use plane sign pattern $(1,-1,-1,-1)$, which is nondegenerate, so the flat spectrum holds.
- *Checks.* Cover: $8$ cosets $\times16=128$, just enough. Post-R5 holds: relative forms are block-diagonal, quotient part as in route 40 plus a nondegenerate Kerdock difference on $W$.
- *Bound, Proved.* Use Thm 12.1 with this $W$. On a covered coset the local pieces are $\le3$ pairwise unbiased full-support states ($\lvert\text{overlap}\rvert=\tfrac14$), and $e_0^C$ overlaps each by $\tfrac14$. So the local Gram is $\succeq\tfrac12$ and $\kappa_C^2\le\tfrac3{16}/\tfrac12=\tfrac38$. Uncovered cosets have $\kappa_C=0$. Hence
$$\kappa^2\le\tfrac8{16}\cdot\tfrac38=\tfrac3{16}.$$
- **Violates the spread form of (b).** The chain *is* globally ill-conditioned (Fibonacci), but its near-null direction sits on one coset ($z_0+W$). Locally, on each coset, the family is well conditioned. This is the "local span" phenomenon, now in a fattened version.
- If instead the adversary lets the $W$-phases of two pieces through a coset differ by a *degenerate* form, then (W$_5$) forces that pair to be orthogonal on the coset with twisted radical $\le1$, and the local overlap stays $\le2^{-3/2}$. With $\le3$ pieces per coset, the local bound becomes $\kappa_C^2\le\tfrac38/(1-2\cdot2^{-3/2})\approx1.28$, which is useless. So this variant is **not excluded by my bounds**. It is the one structured candidate left open (see 15.5).

**15.4 Coset-tiled families. Excluded.**
- One piece per coset of a common $W$: $\kappa^2=\mathbb E_C\lvert\langle e_0^C|\phi\rangle\rvert^2=2^{-w}\le\tfrac18$.
- $q$ layers of pairwise-unbiased tilings: $\kappa_C^2\le q2^{-w}/(1-(q-1)2^{-w/2})$. Capture needs $q\gtrsim2^{w/2}$, hence $s\ge2^{8-w}\cdot2^{w/2}\ge16$.

**Violates (b)**, or $s\le8$.

**15.5 The surviving candidate.** Fattened chains whose $W$-phases along shared cosets are *orthogonal-twisted* (corank-1) rather than unbiased.
- *Assessment (not a proof).* Twisted-orthogonal restrictions to a coset have overlap $0$ or $2^{-3/2}$ with $e_0^C$ and with each other.
- With 3 pieces per coset at pairwise overlap $2^{-3/2}$, the local Gram can have $\lambda\approx1-2\cdot0.354=0.29$. So $\kappa_C^2\le(3\cdot2^{-3})/0.29\approx1.3$ is not decisive, and a direct $4\times4$ computation would be needed.
- But the coset count gives $\kappa^2\le\tfrac8{16}\max_C\kappa_C^2$, and $\kappa_C^2\le$ (local cover of $C$) $=1$. So $\kappa^2\le\tfrac12$ always, with **equality only if every covered coset is perfectly captured locally**. Perfect local capture means $e_0^C$ lies in the span of $\le3$ stabilizer states on a 4-flat whose relative phases to it are nondegenerate or twisted. By Lemma 8.2 each overlaps $e_0^C$ by $\le2^{-3/2}$, so $\ell^1$-mass $\ge2^{3/2}\approx2.8$ is needed from 3 coefficients with $\lVert v\rVert\le1$.
- That forces the local Gram to have $\lambda\le3/8$ and $e_0^C$ inside a 3-dimensional span of stabilizer states on $\mathbb F_2^4$. That is a finite check I could not finish by hand. A single strict inequality on one coset gives $\kappa^2<\tfrac12$.

**Hence this whole class captures $\le\tfrac12$ (Proved), with equality requiring exact local capture on all 8 covered cosets.** The threshold in 32.2 is "$>\tfrac12$" or "$\ge\tfrac12$" depending on the statement. Route 23's Lemma 30.1 needs $\lVert R\rVert\le\tfrac14$, i.e. capture $\le\tfrac14$. So this candidate is **not excluded at the level route 23 needs**: $\tfrac14<\kappa^2\le\tfrac12$ is not ruled out for it.

## Summary 4

**Adversarial search at $s\le8$, $d=8$ (by hand).** No capture $\ge\tfrac12$ found.

**Sharpened necessary conditions (Lemma 14.1, Proved):**
- cover $\sum2^{m_j}\ge128$, with some piece of dimension $\ge5$;
- $\lambda_{\min}\le\tfrac1{16}$;
- $\ge3$ generating directions ($\ge4$ if real).

**Each structured candidate and what it violates:**
1. **Group averages / Kerdock subfamilies.** Exact formula $\kappa^2=1/(N_0+1/H)$. With $\le8$ members, Warning gives $N_0\ge4$ (real) or $\ge8$ ($\mathbb Z_4\times\mathbb Z_2$), so $\kappa^2<\tfrac14$. Exact capture needs $\ge16$ members and full support. Violates **generation at size $\le8$** and $m\le7$.
2. **Kerdock restricted to 7-flats, or diverse 7-flats.** All overlaps $\le2^{-3}$ or $2^{-4}$, so $\kappa^2\le0.1$. Violates **ill-conditioning**: big pieces are nearly orthogonal.
3. **Fattened Fibonacci chain** ($w=4$, Kerdock $W$-phases). It meets the cover exactly, but $\kappa^2\le\tfrac3{16}$ by the averaged coset bound. Violates **spread ill-conditioning**: the global ill-conditioning is local to one coset, and each coset is locally well conditioned.
4. **Coset tilings.** $\kappa^2\le2^{-w}$ per layer, and capture needs $\ge2^{w/2}$ layers, i.e. $s\ge16$. Violates **ill-conditioning**, or $s\le8$.
5. **Twisted fattened chains (open).** Proved $\kappa^2\le\tfrac12$ (coverage $\times$ local capture $\le1$), with equality only under exact local capture on all 8 covered cosets. **The range $(\tfrac14,\tfrac12]$ is not excluded.** This is the configuration route 23's proof must handle: fattened chains with corank-1-twisted $W$-phases, three pieces per coset.

**Guide for route 23.**
- Every excluded class fails either by *generation* at small size (group averages need $2^{d/2}$ members), or by *local well-conditioning on cosets of a common direction* (Thm 12.1 + Gershgorin).
- The one open class has twisted local overlaps $2^{-3/2}$ at $w=4$. There the pairwise bound is too weak by a constant factor. An exact $4\times4$ local capture computation, or a local uncertainty bound for $\le3$ stabilizer states on $\mathbb F_2^4$ relative to the uniform state, would settle it.
- At larger $d$ the same class has $w\approx d-4$, local overlaps $2^{-(w-1)/2}$, and Cor 9.2 applies once $w\ge2\log_2(4s)+2$. The danger is therefore confined to $d\le2\log_2s+O(1)$, i.e. the bottom of the band, consistent with Prop 13.1's wall.

---

# Part 5: the local $\mathbb F_2^4$ question, and a counterexample to Conj 32.2\*

Read: `58-referee-chain2.md` (the corrected target Conj 32.2\*, with the summable bound $\le Kr2^{-d}$, twisted pieces allowed, $\ell<d\le\ell+2\log_2r+3$, $\ell\ge2\log_2r+\log_2(8K)$).

## 16. The local question on $\mathbb F_2^4$

**Setting.** Let $u=\tfrac14\mathbf 1$ on $\mathbb F_2^4$. Take $\le3$ stabilizer states $\phi_j$ whose relative phase to $u$ has radical $r_j\le1$, or is corank-1 twisted. Then $\lvert\langle u|\phi_j\rangle\rvert=2^{-(4-r_j)/2}\in\{\tfrac14,2^{-3/2}\}$, or $0$ if twisted.

**Proposition 16.1 (capture above $\tfrac14$ is possible). Proved.** Identify $\mathbb F_2^4=K^2$ with $K=\mathbb F_4$, let $f$ be an anisotropic (norm) form on $K^2$, and take the three position states $\phi_a:=\widehat{(-1)^{\mathrm{Tr}(af)}}$, $a\in K^\ast$ (Fourier transforms). Then:
- each $\phi_a$ is a full-support state with nondegenerate relative phase to $u$ ($\lvert\langle u|\phi_a\rangle\rvert=\tfrac14$);
- pairs are pure-$Z$ with overlap $\tfrac14$ (relative forms $\mathrm{Tr}((a-a')f)$ are nondegenerate), so the family is post-R5;
- the capture is exactly
$$\lVert P_{\mathrm{span}\,\phi}u\rVert^2=\frac1{N_0+1/H}=\frac1{1+5/3}=\frac38 .$$

*Proof.* Work in the Fourier picture, where $u\mapsto\delta_0$ and the pieces become $(-1)^{\mathrm{Tr}(af)}$. Their span consists of the functions of $\Phi(x)=f(x)\in K$ that sum to zero over the nontrivial characters (§15.1 formula). The fibres are $N_0=\lvert f^{-1}(0)\rvert=1$ (anisotropic) and $N_c=\lvert f^{-1}(c)\rvert=5$ for $c\ne0$ (the norm is 5-to-1 onto $K^\ast$). So $H=3/5$. $\square$

So **capture $>\tfrac14$ by three local pieces is possible**, with the most innocent (untwisted, Kerdock) phases. The twisted variant is not needed.

**Proposition 16.2 (exact capture is impossible for three rank-4 pieces). Proved.** If all $r_j=0$, then $u\notin\mathrm{span}\{\phi_1,\phi_2,\phi_3\}$.
*Proof.* Suppose it were. In the Fourier picture $\sum_ja_j\hat\phi_j=\delta_0$, and each $\hat\phi_j$ has full support with modulus $\tfrac14$.
- At each $\xi\ne0$ three vectors of moduli $\rho_j=\lvert a_j\rvert/4$ sum to $0$. Their directions differ by 8th roots of unity, since ratios of transformed stabilizer phases are $\kappa i^{\lambda}(-1)^q$.
- So at every $\xi\ne0$ the ratio $R_{12}=\hat\phi_2/\hat\phi_1$ takes one of the $\le2$ values allowed by the two orientations of the fixed triangle (one value if the triangle is degenerate).
- **Two-value lemma.** A function $\kappa i^{\lambda}(-1)^q$ on $\mathbb F_2^4$ taking $\le2$ values on $\mathbb F_2^4\setminus0$ equals, at $0$, its value on a nonempty set $E$ of nonzero points. The proof checks the ratio of the two values:
  - Ratio $-1$: $\lambda\equiv0$, so the function is $\pm(-1)^q$, and $q$ takes the value $q(0)$ at some nonzero point (a quadratic cannot be $\delta_0$, which has degree 4).
  - Ratio $\pm i$: $q\equiv0$ on $\mathbb F_2^4\setminus0$, hence $q\equiv0$, so the function is $\kappa i^\lambda$ and $E=\ker\lambda\setminus0\ne\emptyset$.
- The orientation must be consistent at each $\xi$: the two ratios $R_{12},R_{13}$ determine each other up to orientation. So $R_{13}$ is fixed by $R_{12}$, via a function of the same two-valued type. In the ratio $-1$ case this reads $q_{12}+q_{13}\equiv\mathrm{const}$ on the nonzero points, hence everywhere. In the ratio $\pm i$ case it reads $\lambda_{12}\equiv\lambda_{13}+\mathrm{const}$.
- Hence the pattern $(R_{12},R_{13})$ at $0$ equals the pattern at the points of $E\ne\emptyset$, where the three vectors cancel. So $\sum_ja_j\hat\phi_j(0)=0\ne1$. Contradiction. $\square$

(For pieces with $r_j=1$ or twisted, the transforms are supported on 8-point cosets. At points covered by exactly two pieces those two must cancel, which forces equal moduli and ratio $-1$, and the same two-value lemma applies to each pair. I checked the main subcases but did not write out every coverage pattern: **Sketch**.)

**Consequences for Part 4.**
- The twisted fattened chain (15.5) cannot reach capture $\tfrac12$: exact local capture fails, at least for rank-4 local pieces (proved) and in general (Sketch).
- But local capture $\tfrac38$ is possible, so the chain's global capture can be as large as $\tfrac8{16}\cdot\tfrac38=\tfrac3{16}$ (the Kerdock-phase chain of 15.3 attains this bound structure). Against the summable target at $r=8,d=8$: $Kr2^{-d}=K/32$, so $\tfrac3{16}$ needs only $K\ge6$. **A single instance cannot refute a constant $K$.** The next section scales it.

## 17. Conj 32.2\* is false: the Kerdock-subspace family

**Theorem 17.1. Proved.** For every $t\ge2$ and $k\ge1$ there is a configuration with the following properties. There is a band flat $F$ of dimension $d=2t+k$, and $2^t-1$ post-R5 low pieces of dimension $m=2t$, each with nondegenerate relative phase to $\omega_F$ (flat spectrum). Their span captures
$$\lVert P\hat{\mathbf 1}_F\rVert^2=2^{-k-1}\big(1-2^{-t}\big).$$
With $r=2^t$ this exceeds $Kr2^{-d}=K2^{-t-k}$ by the factor $\approx2^{t-1}/K\to\infty$.

*Construction.* Put $F=\mathbb F_2^{d}=V\oplus V'$ with $V=K^2$, $K=\mathbb F_{2^t}$, $\dim V'=k$, and $\omega_F\equiv1$. In the Fourier picture the pieces are $(-1)^{\mathrm{Tr}(a f(v))}$ for $a\in K^\ast$, with $f$ an anisotropic $K$-quadratic form on $V$, constant in $v'\in V'$.
- *Capture.* The span is the zero-sum fibre functions of $\Phi(v,v')=f(v)$, with $N_0=\lvert V'\rvert=2^k$ and $N_c=2^k(2^t+1)$. So $\kappa^2=1/(N_0+1/H)$ with $H=(2^t-1)/(2^k(2^t+1))$, which gives the value above.
- *Position picture.* Each piece is $\widehat{(-1)^{\mathrm{Tr}(af)}}\otimes\delta_0^{V'}$. It is supported on the $2t$-dimensional subspace $S=V^\ast\oplus0\subset F$, with a nondegenerate quadratic phase there. So $m=2t$.
- *Flat spectrum:* the relative phase to $\omega_F=1$ on $S$ is nondegenerate.
- *Pairwise post-R5:* in the Fourier picture the common stabilizers of two pieces have $X$-part in $\mathrm{rad}(\mathrm{Tr}((a+a')f))=V'$ and $Z$-part $0$ (since $V'\subseteq\mathrm{rad}$ of each). In position these are pure-$Z$, with overlap $2^{-t}\ne0$.

*The hypotheses of Conj 32.2\* hold.*
- With $r=2^t$ (the pieces plus $F$), $\ell=\lceil2\log_2r\rceil+\lceil\log_2(8K)\rceil\ge2t=m$, so the pieces are low.
- $d=2t+k>\ell$ once $k>\log_2(8K)+1$, and $d\le\ell+2\log_2r+3$ once $k\le2t+3$.
- All pieces are restrictions of low terms (themselves, since $S\subset F$).

$\square$

**What this means for the chain (route 58).**
- The summable single-flat form (b) of route 58's fix is **false**. The per-flat capture can be $\approx2^{-(d-m)}$, which is the Bessel scale of *one* $m$-flat, not of $r$ scattered pieces. The pieces here are a common-support Kerdock cluster: $2^t-1$ pairwise-unbiased phases on one flat $S$, which nearly span the uniform state on $S$ (Prop 34.1 of route 23, minus its constant term).
- It does **not** refute (H$_{23}$) (multi-flat no-capture, $\lVert P_{lo}S_{hi}\rVert^2\le\tfrac14$). With one high flat the capture is $\le2^{-k-1}\le\tfrac14$.
  - To break (H$_{23}$), many high flats $F_b\supseteq S$ would all have to be captured by the *same* cluster.
  - Post-R5 between the high flats forces their restrictions to $S$ to be pairwise unbiased.
  - A flat whose phase on $S$ coincides with a piece's phase is R5-killed against that piece.
  - So each additional high flat must use an $S$-phase outside the cluster's Kerdock set, while still being captured by the cluster. For the linear Kerdock set $\{\mathrm{Tr}(af)\}$ only the trivial phase is captured. Whether a larger (nonlinear Kerdock or Delsarte–Goethals) configuration can serve many high flats at once is **open**.
- **Repair suggestion.** Replace 32.2\* by a statement that charges capture to the *number of pieces sharing a common support*. For example: capture of $\hat s_F$ $\le K\sum_{\text{clusters }S}2^{\dim S-d}\cdot\mathrm{poly}$, which sums correctly because each Kerdock cluster on $S$ costs $\approx2^{\dim S/2}$ terms. Alternatively use (H$_{23}$) directly.

## Summary 5

1. **Local $\mathbb F_2^4$ question (answered).**
   - **Capture $>\tfrac14$ is possible** (Prop 16.1). The three Kerdock states $\widehat{(-1)^{\mathrm{Tr}(af)}}$, $a\in\mathbb F_4^\ast$, are post-R5 and pure-$Z$ with overlap $\tfrac14$ to the uniform state, and they capture exactly $\tfrac38$, by the fibre formula $1/(N_0+1/H)$ with $N_0=1$, $N_c=5$.
   - **Exact capture is impossible** for three rank-4 pieces (Prop 16.2, Proved; the twisted/radical-1 cases are a Sketch). A two-value lemma for stabilizer ratio functions shows that the pattern at $0$ always recurs at a nonzero point, where the three vectors must cancel.
2. **Consequence for Part 4.** The twisted fattened chain cannot capture $\tfrac12$. The $s\le8$, $d=8$ search closes at the $\tfrac12$ level. The best capture found is $\tfrac3{16}$ (the Kerdock-phase fattened chain), which is consistent with a summable bound with $K\ge6$.
3. **Conj 32.2\* is FALSE (Thm 17.1, Proved).** The Kerdock-subspace family ($2^t-1$ pure-$Z$ pieces of dimension $2t$ on $S\subset F$, $d=2t+k$) captures $2^{-k-1}(1-2^{-t})$, against the allowed $Kr2^{-d}\approx K2^{-t-k}$. All hypotheses hold, including the ranges $\ell<d\le\ell+2\log_2r+3$ and $m\le\ell$.
   - So route 58's fix (b) fails.
   - (H$_{23}$), the multi-flat form, is **not** refuted: one high flat is captured $\le\tfrac14$, and serving many high flats with one cluster runs into R5 (open).
   - Suggested repairs: use (H$_{23}$) directly, or a single-flat bound charged per common-support cluster ($2^{\dim S-d}$ per cluster), which is what the counterexample saturates.

---

# Part 6: one cluster cannot capture many flats; the per-cluster charge

Question: can one common-support cluster (possibly a nonlinear Kerdock or Delsarte–Goethals set) capture many high flats at once and break (H$_{23}$)? **Answer: no.** Below I prove a per-cluster charge $\propto p^2$ (not $\propto p$), valid for any single-support cluster and any number of high flats, and extend it to families of clusters on disjoint supports. The general overlapping case reduces to a corrected conjecture with $r^2$ in place of $r$. (Route 40's Part 11 / Conj 38.3 was not yet readable when I wrote this; the statement below is phrased so that it can be compared directly.)

## 18. Single-support clusters

**Setting.** A *cluster* is a set of $p$ low pieces $\phi_1,\dots,\phi_p$ with a common support flat $S$ ($\dim S=\sigma$). The high flats $F_b$ ($d_b\ge\ell+1$) are arbitrary, and all pairs are post-R5 (route 23 Lemma 16.2).

**Lemma 18.1 (the cluster Gram and the flats' restrictions). Proved.**
- (a) Two cluster pieces are either unbiased ($\lvert\langle\phi_i|\phi_j\rangle\rvert=2^{-\sigma/2}$, nondegenerate relative Hessian on $L_S$) or orthogonal (corank-1 twisted). A radical of dimension $\ge2$ is excluded by R5.
- (b) For any high flat $F_b$ meeting $S$ in $T_b=S\cap A_b$ ($\dim\tau_b$), the normalised restriction $e_b=\Pi_{T_b}\hat s_b/\lVert\cdot\rVert$ satisfies $\lvert\langle\phi_j|e_b\rangle\rvert\in\{0,2^{-\sigma/2}\}$ for every $j$.
- (c) $\lVert\Pi_S\hat s_b\rVert^2=2^{\tau_b-d_b}$.

*Proof.*
- (a): same-support pure-$Z$ pairs have overlap $2^{-\dim(L+L)/2}$; orthogonal overlapping pairs are corank-1 twisted.
- (b): $\lvert\langle\phi_j|\hat s_b\rangle\rvert=2^{-\dim(L_S+L_b)/2}=2^{-(\sigma+d_b-\tau_b)/2}$ or $0$. Dividing by $\lVert\Pi_{T_b}\hat s_b\rVert=2^{(\tau_b-d_b)/2}$ gives $2^{-\sigma/2}$.
- (c): count points. $\square$

**Theorem 18.2 (per-cluster charge). Proved.** For a single cluster $\mathcal C$ of $p$ pieces on $S$, and every set of high flats $\{F_b\}$,
$$\lVert P_{\mathcal C}\hat s_b\rVert^2\ \le\ 4p^2\,2^{-d_b}\quad\text{for each }b,\qquad\text{hence}\qquad \big\lVert P_{\mathcal C}S_{hi}\big\rVert^2\le\sum_b4p^2\,2^{-d_b}.$$
*Proof.* $P_{\mathcal C}\hat s_b=P_{\mathcal C}\Pi_S\hat s_b$, so $\lVert P_{\mathcal C}\hat s_b\rVert^2=2^{\tau_b-d_b}\,c_b$ with $c_b=\lVert P_{\mathcal C}e_b\rVert^2$.
- If $p\le2^{\sigma/2}/2$: by Lemma 18.1(a) and Gershgorin, $G_{\mathcal C}\succeq\tfrac12I$. With 18.1(b), $c_b\le\sum_j\lvert\langle\phi_j|e_b\rangle\rvert^2/\tfrac12\le2p2^{-\sigma}$.
- Otherwise $4p^22^{-\sigma}\ge1\ge c_b$.

In both cases $c_b\le4p^22^{-\sigma}$, and $\tau_b\le\sigma$. The operator norm is at most the Frobenius norm. $\square$

**Tightness.** The Kerdock cluster of Thm 17.1 has $p=2^t-1$ and $\sigma=2t$, and captures $2^{-k-1}(1-2^{-t})\approx\tfrac18p^22^{-d}$. So the charge $p^2$ is sharp up to the constant $32$. Route 58's $p\cdot2^{-d}$ (hence Kr2^{-d}) was too optimistic by exactly the factor $p$ that a Kerdock cluster gains.

**Answer to the question.** Nothing in Theorem 18.2 uses linearity of the cluster.
- **Nonlinear Kerdock sets** (all pairwise differences nondegenerate) are covered verbatim. The bound holds for any number of high flats: the flats do not need to be unbiased on $S$ among themselves, because the proof charges each flat separately and sums.
- **Delsarte–Goethals sets** contain pairs whose difference has corank $\ge2$. Such pairs share a 2-dimensional $X$-part with equal signs after a sign choice (Lemma 6.1 / route 23 Lemma 16.2), so R5 applies and they are not admissible. Their post-R5 sub-families are Kerdock-type or twisted, and Theorem 18.2 covers them.

So **one cluster can capture at most $4p^2\sum_b2^{-d_b}\le4np^22^{-\ell-1}$ in total over $n$ high flats.** This is the per-cluster charge $2^{\sigma-d}\cdot(p^22^{-\sigma})$, and it is harmless when $\ell\ge3\log_2r+O(1)$.

## 19. Many clusters

**Corollary 19.1 (disjoint-support clusters). Proved.** Suppose the low family is a union of clusters $\mathcal C_1,\dots,\mathcal C_q$ with **pairwise disjoint** supports $S_1,\dots,S_q$, with $p_i$ pieces each and $\sum p_i\le r$. Then the spans are mutually orthogonal, $P_{lo}=\sum_iP_{\mathcal C_i}$, and
$$\lVert P_{lo}S_{hi}\rVert^2\ \le\ \sum_b\sum_i4p_i^2\,2^{-d_b}\ \le\ 4n\,r^2\,2^{-\ell-1}\ \le\ 2r^32^{-\ell}.$$
So **(H$_{23}$) holds for such families as soon as $\ell\ge3\log_2r+3$.** $\square$

**General low families.** For pieces with overlapping supports of different dimensions (the general post-R5 case), the natural form of the per-cluster charge is:

> **Conjecture 19.2 (Conj 32.2\*\*, corrected).** For every band flat $F$ ($d>\ell$) and every post-R5 family of $\le r$ low pieces (nondegenerate or corank-1 twisted relative to $\omega_F$), $\lVert P\hat{\mathbf 1}_F\rVert^2\le K\,r^2\,2^{-d}$.

- With $\ell\ge3\log_2r+\log_2(8K)$, summing over $\le r$ high flats gives $\lVert P_{lo}S_{hi}\rVert^2\le Kr^32^{-\ell}\le\tfrac18$. So 32.2\*\* implies (H$_{23}$), hence (PC) with a larger polynomial exponent $\kappa$, hence $\tfrac23n-O(\log n)$. The chain only needs $\ell=O(\log r)$.
- Equivalently, the capture is at most $K\big(\sum_j\lvert\langle\phi_j|\hat s_F\rangle\rvert\big)^2$, the squared $\ell^1$-norm of the overlaps (each is $2^{-d/2}$ or $0$).

**Evidence for 32.2\*\*.**
- It is proved for single clusters (Thm 18.2) and disjoint unions of clusters (Cor 19.1).
- It is tight on Kerdock clusters (factor $\le32$).
- It is consistent with every Part 4 example: at $r=8$, $d=8$ it allows $\tfrac14K$, and the best found is $\tfrac3{16}$.
- It is consistent with Fibonacci pieces inside $F$: local span, capture $\le4d2^{-d}$.

**Why the general case is not a corollary.** The $\ell^1$-overlap form fails for general (non-flat) targets: route 23's path gadget captures a far vector completely with overlaps $\approx N^{-3/2}$ each, via $\ell^1$-large coefficients. For flat targets, capture also needs spread over $\ge2^d/4$ points (Cor 8.3). The open question is whether overlapping clusters of different supports can combine *coherently*, so that their captures add in amplitude rather than in squared norm. In Cor 19.1 disjointness makes the spans orthogonal. For overlapping supports, the cross terms $\langle P_{\mathcal C_i}\hat s_F|P_{\mathcal C_j}\hat s_F\rangle$ are the obstruction.

A natural next test is two Kerdock clusters on intersecting $2t$-flats $S,S'$ inside $F$ (with $\dim(S\cap S')=2t-1$, forced to satisfy post-R5 on $S\cap S'$). Cauchy–Schwarz gives capture $\le(\sqrt{c_S}+\sqrt{c_{S'}})^2\le2(c_S+c_{S'})$, which still obeys 32.2\*\* with $K$ doubled. More generally, $q$ clusters give at most $q\sum$ by Cauchy–Schwarz, i.e. $\le q\sum_i4p_i^22^{-d}\le4qr^22^{-d}$. This breaks 32.2\*\* only if $q\to\infty$ clusters combine coherently.

**Proposition 19.3 (bounded number of clusters). Proved.** If the low pieces meeting $F$ form $q$ clusters (each of common support), then
$$\lVert P_{lo}\hat s_F\rVert^2\le4q\Big(\sum_ip_i^2\Big)2^{-d}\le4q\,r^2\,2^{-d}.$$
*Proof.* $\lVert P_{\sum V_i}x\rVert\le\sum_i\lVert P_{V_i}x\rVert$ is **false** in general (projection onto a sum of subspaces), so I use the dual form. $\lVert P_Vx\rVert=\sup_{v\in V,\lVert v\rVert=1}\lvert\langle v|x\rangle\rvert$ with $v=\sum_iv_i$, $v_i\in V_i$.
- *Correction:* bounding $\lvert\langle v|x\rangle\rvert\le\sum_i\lvert\langle v_i|x\rangle\rvert\le\sum_i\lVert v_i\rVert\lVert P_{V_i}x\rVert$ requires $\sum\lVert v_i\rVert^2\lesssim\lVert v\rVert^2$, i.e. the $V_i$ must be quantitatively independent (angles bounded away from $0$).
- So the proposition holds **under the extra hypothesis** that the cluster spans have pairwise small cosines. Then $\sum\lVert v_i\rVert^2\le2\lVert v\rVert^2$, and Cauchy–Schwarz gives the bound with $4q\to8q$.
- Without it, the claim is again the coherence question.

**Honest status:** Proposition 19.3 is Proved only under the angle hypothesis, so it is really a Sketch of the general case. $\square$

## Summary 6

1. **One cluster cannot capture many flats (Thm 18.2, Proved).** A common-support cluster of $p$ post-R5 pieces on a $\sigma$-flat captures at most $4p^22^{-d_b}$ of each high flat $F_b$, for any number of flats and any cluster, linear or nonlinear Kerdock.
   - Proof: the flats' restrictions to $S$ are unbiased to every piece (Lemma 18.1). Then use Gershgorin when $p\le2^{\sigma/2}/2$, and the trivial bound otherwise.
   - Delsarte–Goethals sets are not admissible: differences of corank $\ge2$ trigger R5.
   - The charge $p^2$ is sharp: the Kerdock cluster of Thm 17.1 attains $\approx\tfrac18p^22^{-d}$. Route 58's charge $p$ was too optimistic by exactly the Kerdock gain.
2. **Disjoint-support clusters (Cor 19.1, Proved).** $\lVert P_{lo}S_{hi}\rVert^2\le4nr^22^{-\ell-1}$. So (H$_{23}$) holds for these families once $\ell\ge3\log_2r+3$. The chain to $\tfrac23n-O(\log n)$ tolerates $\ell=O(\log r)$.
3. **Corrected target: Conj 32.2\*\*.** $\lVert P\hat{\mathbf 1}_F\rVert^2\le Kr^22^{-d}$, i.e. squared $\ell^1$ of overlaps. It implies (H$_{23}$) with $\ell\ge3\log_2r+\log_2(8K)$, hence (PC) and $\tfrac23n-O(\log n)$. It is proved for single clusters and disjoint unions, tight on Kerdock, and consistent with all Part 4 examples.
4. **Open.** Coherent combination of *overlapping* clusters with different supports. For $q$ clusters with quantitatively independent spans the bound is $8qr^22^{-d}$ (Prop 19.3, under the angle hypothesis). The general case needs a bound on cross terms $\langle P_{\mathcal C_i}\hat s_F|P_{\mathcal C_j}\hat s_F\rangle$ between clusters sharing points. I believe this is exactly route 40's multi-coset Conj 38.3 in cluster language.

---

# Part 7: route 40's Conj 40.2 (dense webs localise)

Read: route 40 Part 11 (Thm 39.1, the coset-class theorem; Lemma 40.1; Conj 40.2).

**Conj 40.2 as stated.** A Gram-connected family of heavy pieces, each with $\ge2^{(\mu-\rho)/2}/2$ near-parallel partners (joint span $\le\mu+\tau$), lies up to $O(\log r)$ codimension in a single coset (or shares a common fat direction).

## 20. As a subspace statement, Conj 40.2 is false for $\tau\ge2$

**Proposition 20.1 (drifting chain of dense clusters). Proved (subspace level).** Fix $\tau\ge2$, $m=2\tau^2$ and $L\ge1$. In $\mathbb F_2^{L+m+\tau}$ with basis $e_1,e_2,\dots$ put
$$V_i=\mathrm{span}(e_i,\dots,e_{i+m+\tau-1}),\qquad U_i=\mathrm{span}(e_{i+\tau},\dots,e_{i+m-1})\qquad(1\le i\le L),$$
of dimensions $m+\tau$ and $m-\tau$. Let $\mathcal K_i$ be all $m$-spaces $A$ with $U_i\subseteq A\subseteq V_i$, and $\mathcal K=\bigcup_i\mathcal K_i$. Then:
- (a) $\lvert\mathcal K_i\rvert=\big[{2\tau\atop\tau}\big]_2\ge2^{\tau^2}=2^{m/2}$. Any two members of $\mathcal K_i$ have joint span $\subseteq V_i$, of dimension $m+\tau$. So **every piece has $\ge2^{m/2}-1$ near-parallel partners**.
- (b) $U_i\subseteq V_i\cap V_{i+1}$, which has dimension $m+\tau-1$. So some $A\in\mathcal K_i$ and $A'\in\mathcal K_{i+1}$ both lie in $V_i\cap V_{i+1}$ and are near-parallel. The family is connected through consecutive clusters.
- (c) $\mathrm{span}(\mathcal K)=\mathbb F_2^{L+m+\tau-1}$, so no flat of dimension $m+O(\log r)$ contains the family once $L\gg\log r$.
- (d) $\bigcap_{A\in\mathcal K}A\subseteq\bigcap_iV_i=\mathrm{span}(e_L,\dots,e_{m+\tau})$, which is $0$ once $L>m+\tau$. **So there is no common fat direction.**

The size is $\lvert\mathcal K\rvert\approx L\,2^{\tau^2}$, which is $\le r$ with $\tau^2\approx\log_2r-\log_2L$ and $m=2\tau^2\approx2\log_2r$ (band scale). So the subspace dichotomy fails: dense near-parallel families can **drift**. (For $\tau=1$ the clusters have 3 members, and density $\ge2^{m/2}/2$ forces $m\le2$. This is consistent with route 40's remark that the dichotomy holds for $\tau=1$.)

I did not assign phases, so this is a counterexample to the *combinatorial* Conj 40.2, not yet to 32.2\*\*. The next section shows it is **harmless for 32.2\*\***, and that this is the general mechanism.

## 21. Big classes need no transversality

Re-examining the proof of route 40's Thm 39.1, transversality is used in exactly three places:
- (i) the cross-class Gram between two **small** classes;
- (ii) $\lVert P_{\rm big}\tau_j\rVert$ for a **small** piece $j$ against a **big** coset;
- (iii) the resulting overlap bound.

The mass bound for big classes, $\lvert U_{\rm big}\rvert\le\sum_{\rm big}2^{s_c}\le4\big(\sum N_c^2\big)2^{a+\rho}$, uses **no** transversality.

**Theorem 21.1 (refined coset-class theorem). Proved.** Suppose the pieces in a band flat admit classes $(C_c,a,\rho)$ as in route 40's definition. Transversality ($\dim(B_j\cap C_c)\le m_j-\tau$ with $\tau\ge\rho+2\log_2(8n)$) is required only for pairs (small piece $j$, class $c\ne c(j)$). Big–big pairs may be arbitrary. Then capture $\le30n^22^{a+\rho}2^{-d}$.
*Proof.* Route 40's proof verbatim. The big part is bounded by mass alone, and the small part's Schur argument only involves small pieces against all classes. $\square$

**Corollary 21.2.** Route 40's own absorption step is automatic. Suppose a small piece $j$ is non-transverse to a class $c$, i.e. $\dim(B_j\cap C_c)>m_j-\tau$. Replace $C_c$ by the coset $\mathrm{aff}(C_c\cup B_j)$, of dimension $\le s_c+\tau$, and put $j$ into $c$. The codimension parameter becomes $a+\tau$. Iterate. Each absorption raises some class's $a$ by $\le\tau$. **Proved** as a procedure. Termination with $a=O(\log r)$ is not automatic, since a drifting chain of *small* classes would absorb without bound.

**Proposition 20.1 is harmless.** Every $\mathcal K_i$ is **big**: $N_i\ge2^{m/2}>2^{(s_i-a-\rho)/2}/2$ with $s_i=m+\tau$ and $a=\tau$. So by Theorem 21.1 it is paid by mass, $2^{s_i}\le4N_i^22^{a+\rho}$, and cluster–cluster drift is irrelevant.

## 22. Drifting webs of small classes

What remains are **small** classes (each Gershgorin-conditioned internally) that are non-transverse to other classes.

**Proposition 22.1 (bounded class degree). Proved.** Suppose each small class is non-transverse to at most $\Delta$ other classes. Declare a class small if $N_c\le2^{(s_c-a-\rho)/2}/(4(\Delta+1))$, and big otherwise. Then capture $\le30(\Delta+1)^2n^22^{a+2\tau+\rho}2^{-d}$.
*Proof.*
- The big part is paid by mass with the factor $(4(\Delta+1))^2$ in place of $4$.
- For a small piece $i$, the in-class row sum is $\le\tfrac14(\Delta+1)^{-1}$. Each of the $\le\Delta$ non-transverse neighbouring classes $c'$ contributes $\le N_{c'}\max\lvert G_{ij}\rvert$. Here $\lvert G_{ij}\rvert\le2^{-(\dim(L_i+L_j)-\rho)/2}\le2^{-(\mu_{c'}-\rho)/2}$, where $\mu_{c'}\ge s_{c'}-a-\tau$ after absorption, which gives $\le\tfrac14(\Delta+1)^{-1}2^{\tau/2}$. Transverse classes contribute $\le\tfrac18$ in total, as in route 40.
- Rescaling the threshold by $2^{-\tau}$ absorbs the $2^{\tau/2}$. The row sum is then $\le\tfrac12$, and the Schur step goes through. $\square$

So a counterexample to 32.2\*\* must contain **small classes of unbounded class degree**: hub cosets meeting $\Delta\to\infty$ other classes non-transversally, with each class too small to be paid by mass.

## 23. Energy anchoring: where such hubs must sit

**Lemma 23.1 (energy concentrates on few points). Proved.** Let $\mu(x)=\sum_{j\ni x}2^{-m_j}$ (so $\sum_x\mu(x)=n$), and $H_\lambda=\{x:\mu(x)\ge\lambda\}$. Then $\lvert H_\lambda\rvert\le n/\lambda$. The off-diagonal Gram energy that route 40's identity (Lemma 38.1) attributes to $F\setminus H_\lambda$ is at most $2^\rho\lambda n$. With $\lambda=2^{-\rho-4}/n$, all but $\tfrac1{16}$ of the energy sits on $\le n^22^{\rho+4}$ points.
*Proof.* Markov for $\lvert H_\lambda\rvert$. The energy identity writes $\lVert G-I\rVert_F^2\le2^\rho\sum_x(\mu(x)^2-\cdots)$, and $\sum_{x\notin H}\mu(x)^2\le\lambda\sum_x\mu(x)$. $\square$

**Reading.** Ill-conditioning (Frobenius energy $\ge\tfrac1{16}$) is anchored at $\mathrm{poly}(n)$ heavy points. These are exactly where hub classes meet. A heavy point $x$ carries pieces with $\sum_{j\ni x}2^{-m_j}\ge2^{-\rho-4}/n$, i.e. about $2^{m}/n$ pieces through $x$. Pieces through a common point form a **star of subspaces** at $x$.
- Route 23's star/Kraft analysis applies there.
- A weighted Schur test (hub weight 1, spoke weight $\propto$ overlap) shows star-type ill-conditioning needs the **squared** row sum $\sum_j\lvert G_{ij}\rvert^2\ge\tfrac14$ (Kraft level $2^{m}$ spokes), not the $\ell^1$ row sum ($2^{m/2}$ spokes) that Gershgorin charges.

That is the precise sense in which Lemma 40.1's density threshold $2^{(\mu-\rho)/2}$ is too pessimistic for hubs.

**What I could not do.** The mass trick cannot simply discard heavy points: removing points destroys the flat structure and the Gauss-sum cancellation, so the overlap bound falls back to cover. The correct final lemma must handle the stars at heavy points while keeping the pieces whole.

**Conjecture 23.2 (hub lemma).** In a post-R5 family, a small class of class degree $\Delta$ contributes at most $O(\Delta\,2^{-(\mu-\rho)})$ (squared, Kraft-type) to the operator norm of $G-I$, rather than $O(\Delta2^{-(\mu-\rho)/2})$ (Gershgorin). Together with Prop 22.1 and Theorem 21.1 this would give 32.2\*\*, hence (H$_{23}$), (PC) and $\tfrac23n-O(\log n)$.

The evidence is that the three hub-type examples all satisfy it: pure stars (route 23 Thm 20.1), flat-plus-points, and the Kerdock–Fourier dual (whose hub is the single point $\delta_0$).

## Summary 7

1. **Conj 40.2 is false as a subspace statement (Prop 20.1, Proved).** Take a drifting chain of dense clusters: all $m$-spaces between $U_i$ and $V_i$, with windows sliding along a basis.
   - Every piece has $\ge2^{m/2}$ near-parallel partners, and the family is connected.
   - It spans $L+m+\tau-1$ dimensions and has no common direction.
   - The dichotomy holds only for $\tau=1$, where density forces $m\le2$.
2. **It is harmless (Thm 21.1, Proved).** In route 40's Thm 39.1, transversality is needed only for **small** pieces. Big (Kerdock-scale) classes are paid by coset mass, with no transversality. Every cluster of the drifting chain is big, so capture $\le30n^22^{a+\rho}2^{-d}$ still holds. Absorption of non-transverse small pieces into classes (Cor 21.2) raises $a$ by $\tau$ per step.
3. **Small classes of bounded class degree (Prop 22.1, Proved).** Capture $\le30(\Delta+1)^2n^22^{a+2\tau+\rho}2^{-d}$. So 32.2\*\* holds unless small classes form **hubs of unbounded class degree**.
4. **Energy anchoring (Lemma 23.1, Proved).** All but $\tfrac1{16}$ of the Gram energy sits on $\le n^22^{\rho+4}$ heavy points, which are stars of subspaces. There, Kraft-type (squared) charging replaces Gershgorin: a star needs about $2^{m}$ spokes, not $2^{m/2}$.
5. **Remaining input (Conj 23.2, hub lemma).** A small class of class degree $\Delta$ costs $O(\Delta2^{-(\mu-\rho)})$ in operator norm. With it, 32.2\*\*, (H$_{23}$), (PC) and $\chi(D^n_2)\ge\tfrac23n-O(\log n)$ follow. It holds on stars, flat-plus-points, and Kerdock–Fourier duals. The obstacle is keeping the Gauss-sum cancellation while localising to heavy points.

---

# Part 8: hubs versus staircases; two lemmas that remove the $N$-dependence

Read: route 40 Parts 12–13 (Thm 42.1 heavy-only; Thm 43.1 gap version; Conj 44.1; the recursion of Entry 45; reduction to (B) bottom conditioning; Entry 46 and its failed fixed point).

## 24. Are my hubs route 40's staircases?

- **Same object, different coordinates.** A hub in my Part 7 is a small class that is non-transverse to many other classes. Non-transversality ($\dim(B_j\cap C_c)>m_j-\tau$) means a piece lies nearly inside another class's coset. With classes indexed by codimension windows, that is exactly a piece in one window heavily covered by the window above or below. So a staircase in which every window is occupied and consecutive windows overlap heavily is a chain of hubs. Conversely, a hub of unbounded degree is a point of the staircase where the recursion of route 40's Entry 45 runs away.
- **The statements are not literally equivalent.**
  - Conj 23.2 bounds an operator-norm cost per hub.
  - Conj 44.1 bounds the capture of a band flat by a staircase.
  - Both imply 32.2\*\*, and both follow from route 40's cleaner reduction **(B)** plus a hand-off lemma.
- **So I attack (B) and the hand-off.** These are the two places where route 40's argument loses $\mathrm{poly}(N)$ or fails outright.

## 25. Bounded-size families are conditioned, independently of dimension (closes Entry 46.5)

**Lemma 25.1 (dimension-free SCNC for bounded size). Proved.** Let $s\ge2$ independent stabilizer states have every non-orthogonal pair pure-$Z$. Then
$$\lambda_{\min}(G)\ \ge\ f(s):=\frac1{4e}\,2^{-sT_s},\qquad T_0=0,\quad T_{i+1}=sT_i+2\log_2(2s)+4 ,$$
so $f(s)\ge2^{-(2\log_2(2s)+4)\,s^{s+1}}/(4e)$. This is a constant depending only on $s$: no dimension and no $N$.

*Proof.*
- The $s+1$ windows $[T_i,T_{i+1})$, $0\le i\le s$, are disjoint, so some window contains no dimension. Fix such an $i$. Put $\mathcal T=\{d_k<T_i\}$ ("tiny") and $\mathcal R=\{d_k\ge T_{i+1}\}$.
- *Tiny block:* $\lambda_{\min}(G_{\mathcal T})\ge2^{-\sum_{\mathcal T}d_k}/e\ge2^{-sT_i}/e=:\mu$ (Lemma 2.1, integrality).
- *Rest block:* non-orthogonal pairs have $\lvert G_{kl}\rvert=2^{-\dim(L_k+L_l)/2}\le2^{-T_{i+1}/2}$, so Gershgorin gives $\lambda_{\min}(G_{\mathcal R})\ge1-s2^{-T_{i+1}/2}\ge\tfrac12$.
- *Coupling:* entries $\le2^{-T_{i+1}/2}$ (the pair's larger dimension is $\ge T_{i+1}$), so $\lVert G_{\mathcal T\mathcal R}\rVert\le s2^{-T_{i+1}/2}$ and $\lVert G_{\mathcal T\mathcal R}\rVert^2\le s^22^{-T_{i+1}}\le\mu/4$ by the choice of $T_{i+1}$.
- *Block bound:* for $(x,y)$, $x^\ast G_{\mathcal T}x+y^\ast G_{\mathcal R}y+2\mathrm{Re}\,x^\ast G_{\mathcal T\mathcal R}y\ge\mu\lvert x\rvert^2+\tfrac12\lvert y\rvert^2-2\lVert G_{\mathcal T\mathcal R}\rVert\lvert x\rvert\lvert y\rvert$. The $2\times2$ matrix $\begin{pmatrix}\mu&-c\\-c&\frac12\end{pmatrix}$ with $c^2\le\mu/4$ has determinant $\ge\mu/4$ and trace $\le1$, so its smallest eigenvalue is $\ge\mu/4$. $\square$

**Checks.**
- Route 40's Fibonacci chain ($\lambda\approx\varphi^{-s}$) and route 23's dyadic chain ($\approx2^{-s}$) are both far above $f(s)$, so there is no contradiction.
- The bound is doubly exponential in $s$, but for $s=O(1)$ it is a constant.

**Consequence for route 40, Entry 46.5 (the failed fixed point). Proved.** A bottom staircase with $O(1)$ pieces has $\lambda\ge f(O(1))$, a constant independent of $N$ and of the bottom's dimensions. So (B) holds for it with *every* $\kappa>0$ once $N$ is large. The threshold $M_0=(\kappa+2)\log_2N+O(A)$ can be taken with $\kappa$ arbitrarily small, and the quadratic growth $\kappa'=O(\kappa^2)$ disappears. **Route 40's fixed-point failure is closed for bounded-size bottoms.**

## 26. A local hand-off: $\log(qΔ)$ instead of $\log N$

Route 40's runaway (Entry 45) comes from bounding $\Xi=\sum_{j\in T}\mathrm{cap}_{B_j}(B)$ by a **sum over all upper pieces**, which costs a factor $N$. What the Schur step really needs is the operator norm $\lVert P_BS_T\rVert^2$ ($S_T$ = matrix of upper pieces), and that is local.

**Lemma 26.1 (local hand-off). Proved.** Let $B$ be a lower family with union of supports $U_B$, and $T$ an upper family of flat states $\tau_j$ on $B_j$ (dims $m_j$). Put $\mathrm{cov}_j=\lvert B_j\cap U_B\rvert2^{-m_j}$ and $q_T(x)=\#\{j\in T:x\in B_j\}$. Then
$$\lVert P_BS_T\rVert^2\ \le\ \max_{x\in U_B}\sum_{j\in T,\ x\in B_j}\mathrm{cov}_j\ \le\ \max_xq_T(x)\cdot\max_j\mathrm{cov}_j .$$
If moreover each upper piece meets at most $\Delta$ lower supports, of dimension $\le D_B$, then $\mathrm{cov}_j\le\Delta2^{D_B-m_j}$.

*Proof.* $P_B\preceq\Pi_{U_B}$ gives $S_T^\ast P_BS_T\preceq R^\ast R$, with $R=\Pi_{U_B}S_T$. Then $\lVert R^\ast R\rVert=\lVert RR^\ast\rVert\le\max_x\sum_y\lvert(RR^\ast)_{xy}\rvert\le\max_x\sum_{j\ni x}\lvert\tau_j(x)\rvert\sum_{y\in B_j\cap U_B}\lvert\tau_j(y)\rvert=\max_x\sum_{j\ni x}2^{-m_j}\lvert B_j\cap U_B\rvert$. $\square$

**Effect on route 40's recursion.** Entry 45's condition $\Xi\le\tfrac1{16}$ can be replaced by $\lVert P_BS_T\rVert^2\le\tfrac18$. The Schur step (Gram of $P_B^\perp\tau_T$ $\succeq G_T-S_T^\ast P_BS_T$) needs exactly this. It holds as soon as
$$\min_{j\in T}m_j\ \ge\ D_B+\log_2(8\,q_{\max}\,\Delta) ,$$
where $q_{\max}$ is the upper multiplicity at lower points and $\Delta$ the upper-to-lower meeting degree. **The required gap is $\log(q\Delta)$, not $2\log N$.** For staircases with bounded local multiplicity and bounded cross-degree, the gap is a constant.

**What this does and does not close.**
- **Does.** Staircases in which some window of width $\log_2(8q\Delta)$ is empty close by route 40's Thm 43.1 argument with this local gap. When $q,\Delta=O(1)$ that is a constant width. The general version: the runaway of Entry 45 advances only through windows of width $\log(8q\Delta)$, not $2\log N$.
- **Does not.** A staircase can still occupy every constant-width window at cost $O(\log N)$ pieces, which is cheap. So the runaway itself is not excluded by counting.
- The residual therefore splits into two cases:
  - (a) **high local multiplicity or cross-degree** ($q\Delta$ unbounded at some levels), which is my hub regime;
  - (b) **bounded $q\Delta$ but every window occupied**, a thin staircase, whose lower levels must heavily cover the upper ones ($\mathrm{cov}_j\ge1/(8q)$), or the local hand-off applies level by level.

**Proposition 26.2 (thin staircases need full covering at every level). Proved.** In case (b), run the level step at every window boundary. It fails at a boundary only if some upper piece $j$ just above it has $\mathrm{cov}_j>1/(8q_{\max})$, i.e. is covered to a constant fraction by at most $\Delta$ lower pieces within one window below. By route 23's Lemma 29.1 (pigeonhole over $\le\Delta$ partners), such a piece has a **heavy partner** $l$ one window below with $\dim(B_j\cap B_l)\ge m_j-\log_2(8q\Delta)$. So a thin staircase that defeats the local hand-off is a **chain of heavy near-duplicates**: each level nearly contains the next, up to $O(1)$ codimension. $\square$

**Chains of heavy near-duplicates.** By route 23 Lemma 29.2 / Prop 16.3, a heavy partner pair is either:
- non-orthogonal, with nondegenerate relative Hessian on a subflat of codimension $O(1)$ in the smaller piece; or
- orthogonal and corank-1 twisted.

Three consecutive nested orthogonal heavy partners through a common point are excluded (route 23 Prop 16.3: no three-step orthogonal chain). So in a thin staircase the heavy partners must be mostly **non-orthogonal**. Their overlaps are then $2^{-\dim(L_j+L_l)/2}\approx2^{-(m_l+O(1))/2}$: small, and decreasing geometrically down the chain. A chain of such pairs with overlaps $\epsilon_1,\epsilon_2,\dots$ (with $\epsilon_{i+1}\le\epsilon_i\cdot2^{-w/2}$, $w$ the window width) is a path whose Gram is $I+$ (tridiagonal with geometrically decreasing entries). This is well-conditioned, $\lambda\ge1-2\max\epsilon_i\ge\tfrac12$, as soon as the top overlap is $\le\tfrac14$.

**Conjecture 27.1 (thin staircases are harmless).** In case (b), the chain structure forced by Prop 26.2 (heavy non-orthogonal near-duplicates, geometric overlaps) implies $\lambda_{\min}$ of the staircase $\ge\tfrac14$ modulo its bottom, and hence the band-flat capture is $\le\mathrm{poly}(q\Delta)N2^{-d}$.
- Proof sketch: along a single chain this is the tridiagonal bound above.
- The gap is branching. Several chains may share levels, which turns the tridiagonal into a tree or DAG with bounded degree $\le q\Delta$. A tree with geometrically decreasing edge weights $\le\epsilon2^{-kw/2}$ at depth $k$ and branching $\le q\Delta$ is Gershgorin-conditioned when $q\Delta\,2^{-w/2}<\tfrac12$, i.e. $w\ge2\log_2(2q\Delta)$.
- So Conj 27.1 is **Proved when the window width is $\ge2\log_2(2q\Delta)$ and the heavy-partner graph is a tree or DAG with those weights**. The general DAG case with unbounded in-degree reduces again to case (a).

## Summary 8

1. **Relation of the residuals (§24).** My hub classes (Part 7) are route 40's codimension staircases in class coordinates. A hub of unbounded degree is where the staircase recursion runs away. Conj 23.2 and Conj 44.1 are not literally the same statement, but both imply 32.2\*\*, and both reduce to route 40's (B) plus a hand-off lemma. I attacked those.
2. **Bounded-size SCNC, dimension-free (Lemma 25.1, Proved).** Every independent family of $s$ states with pure-$Z$ non-orthogonal pairs has $\lambda_{\min}\ge f(s)=2^{-O(s^{s+1}\log s)}$, independent of dimensions and $N$. The proof uses a pigeonhole window split, the determinant floor below it, Gershgorin above it, and a $2\times2$ block bound. **This closes route 40's Entry 46.5 fixed-point failure for bounded-size bottoms**: (B) then holds with every $\kappa>0$.
3. **Local hand-off (Lemma 26.1, Proved).** $\lVert P_BS_T\rVert^2\le\max_{x}\sum_{j\ni x}\mathrm{cov}_j\le q_{\max}\Delta2^{D_B-m_{\min}}$. The runaway gap in route 40's recursion drops from $2\log N$ to $\log_2(8q\Delta)$ (local multiplicity times cross-degree).
4. **Residual (Prop 26.2, Proved).**
   - A staircase that defeats the local hand-off with bounded $q\Delta$ is a chain of heavy near-duplicates: each level nearly contains the next, mostly non-orthogonal, since route 23 Prop 16.3 forbids three nested orthogonal steps.
   - Such chains have geometrically decreasing overlaps, and are conditioned when the windows are $\ge2\log_2(2q\Delta)$ wide and the heavy-partner graph has bounded branching (Conj 27.1, proved in that case).
5. **What remains.** Staircases with unbounded local multiplicity or cross-degree ($q\Delta\to\infty$). This is exactly my hub regime (Conj 23.2) and route 40's dense case. The two residual formulations now coincide at this single point. Every other configuration is closed by Lemma 25.1, Lemma 26.1, Prop 26.2 and route 40's Theorems 42.1/43.1.

---

# Part 9: high multiplicity; hub sets force point-concentrated near-null outputs

Read: route 40 Parts 14–15 (hybrid capture Lemma 47.1; invariant (L); Conj 49.4, near-null outputs have $\mathrm{poly}(N)$ support; Prop 50.1; the coset induction and its multiplicative loss; the common core "non-parallel coset meetings are Kraft-bounded").

The coordinator's question: can high local multiplicity ($q$ pieces through one point) force a point-concentrated near-null output, which then feeds Lemma 47.1 with $V=$ those points? **Yes, in the geometry that high multiplicity actually produces.** The key is that the obstruction route 40 identified ("coordinate restriction destroys Gauss-sum cancellation") disappears when the deleted set contains all *pairwise intersections*, because the restricted family then has disjoint supports.

## 28. The hub-set lemma

**Lemma 28.1 (hub-set lemma). Proved.** Let $\tau_1,\dots,\tau_N$ be flat states (any phases), and let $Q$ be a point set containing every pairwise intersection $B_j\cap B_k$ ($j\ne k$). Put $\mathrm{cov}_j=\lvert B_j\cap Q\rvert2^{-m_j}$. Then:
- (a) $G=\mathrm{Gram}(\Pi_Q\tau)+\mathrm{diag}(1-\mathrm{cov}_j)\ \succeq\ \mathrm{diag}(1-\mathrm{cov}_j)$;
- (b) every output $u=\sum c_j\tau_j$ satisfies $\lVert\Pi_{Q^c}u\rVert^2=\sum_j\lvert c_j\rvert^2(1-\mathrm{cov}_j)\le\lVert u\rVert^2$.

So near-null outputs are $\ell^2$-concentrated on $Q$, and near-null coefficient vectors live on the pieces with $\mathrm{cov}_j\approx1$ (nearly inside $Q$).

*Proof.* Off $Q$ the supports are pairwise disjoint, so $\mathrm{Gram}(\Pi_{Q^c}\tau)$ is diagonal with entries $\lVert\Pi_{Q^c}\tau_j\rVert^2=1-\mathrm{cov}_j$. Moreover $G=\mathrm{Gram}(\Pi_Q\tau)+\mathrm{Gram}(\Pi_{Q^c}\tau)$. For (b), $\lVert\Pi_{Q^c}u\rVert^2=c^\ast\mathrm{Gram}(\Pi_{Q^c}\tau)c$. $\square$

**Meaning.** Arbitrarily high multiplicity at hub points costs nothing in conditioning, as long as the pieces are not nearly contained in the hub set.
- A **point hub** ($Q=\{x\}$, $q$ pieces pairwise meeting only at $x$) has $G\succeq(1-2^{-m_{\min}})I$. The single-point overlaps form a rank-one matrix: $G=D+vv^\ast$ with $v_j=\overline{\tau_j(x)}$. This is why stars through a point are harmless.
- **(b) is exactly route 40's (L) mechanism, proved** in this geometry. Any near-null output has all but $\lVert u\rVert^2$ of its mass on $Q$.

## 29. Capture bound for hub-set families

**Theorem 29.1 (hub-set capture). Proved.** Let $X=\hat s_F$ be a flat state of dimension $d$ with $\lvert\langle\tau_k|X\rangle\rvert\le2^{-d/2}$ for all $k$. (This holds for pure-$Z$ or twisted pieces, route 58.) If all pairwise intersections of the $\tau_k$ lie in $Q$, then
$$\mathrm{cap}_F\ \le\ (4N+1)(1+\lvert Q\rvert)\,2^{-d}.$$
*Proof.* Use route 40's Lemma 47.1 with $V=\ell^2(Q)$.
- $\lVert P_VX\rVert^2=\lvert Q\cap F\rvert2^{-d}\le\lvert Q\rvert2^{-d}$.
- The residual family $\Pi_{Q^c}\tau_k$ has disjoint supports, so it is orthogonal and its projection is exact: $\sum_k\lvert h_k\rvert^2/(1-\mathrm{cov}_k)$ with $h_k=\langle\Pi_{Q^c}\tau_k|X\rangle$. **No Gauss sum is destroyed, since the residual Gram is diagonal.**
- If $\mathrm{cov}_k\le\tfrac12$: $\lvert h_k\rvert\le\lvert\langle\tau_k|X\rangle\rvert+\lvert\langle\Pi_Q\tau_k|X\rangle\rvert\le2^{-d/2}\big(1+\lvert B_k\cap Q\rvert2^{-m_k/2}\big)\le2^{-d/2}(1+\lvert Q\rvert^{1/2})$. So the term is $\le4(1+\lvert Q\rvert)2^{-d}$.
- If $\mathrm{cov}_k>\tfrac12$: by Cauchy–Schwarz $\lvert h_k\rvert^2\le(1-\mathrm{cov}_k)\lvert B_k\setminus Q\rvert2^{-d}$, so the term is $\le\lvert B_k\rvert2^{-d}<2\lvert Q\rvert2^{-d}$, since $\lvert B_k\rvert<2\lvert B_k\cap Q\rvert\le2\lvert Q\rvert$.
- Sum over $k$. $\square$

**Consequence.** In the regime $q\Delta\to\infty$ produced by hubs, i.e. many pieces through few points whose pairwise intersections lie in a hub set of size $\mathrm{poly}(N)$, **32.2\*\* holds with $\mathrm{poly}(N)$ constant, regardless of multiplicity, dimensions or phases.** It feeds route 40's Theorem 48.1 with $V=\ell^2(Q)$ and $\lambda^+$ replaced by the exact diagonal structure, so (L) is not even needed in its conditioning form.

## 30. Combining with clusters: the last configuration

Pairwise intersections of pieces are flats. Split the pairs by intersection dimension at a threshold $s_0=C\log_2N$:
- *small intersections* (dimension $\le s_0$) have total size $\le N^22^{s_0}=\mathrm{poly}(N)$. Put them into a hub set $Q$;
- *large intersections* (dimension $>s_0$) form the **heavy-overlap graph** $\mathcal H$.

**Proposition 30.1 (Proved in the two pure cases).**
- If $\mathcal H$ is empty, Theorem 29.1 applies with $\lvert Q\rvert\le N^22^{s_0}$. Capture $\le\mathrm{poly}(N)2^{-d}$.
- If every piece's heavy partners have the **same** support as it (i.e. $\mathcal H$'s components are common-support clusters, and clusters meet each other only in $Q$), then the family off $Q$ splits into clusters with pairwise disjoint supports. Theorem 18.2 applied cluster by cluster **on $S_c\setminus Q$** would give $4p_c^2$ charges. The caveat is that $S_c\setminus Q$ is not a flat. Handle it by Lemma 26.1: $\lVert\mathrm{Gram}(\Pi_Q\,\text{cluster})\rVert\le\max_x\sum_{j\ni x}\mathrm{cov}_j(Q)\le p_c\lvert Q\cap S_c\rvert2^{-\sigma_c}$, which is small when $\sigma_c\ge s_0\ge\log_2(8p_c\lvert Q\rvert)$ — true once $C$ is large, since $\sigma_c>s_0$. So the restricted cluster Gram is $\succeq G_c-\tfrac18$, and the per-cluster argument goes through with constants doubled. Capture $\le\mathrm{poly}(N)2^{-d}$. $\square$ (Sketch-level for the constants.)

**What remains (sharpest form).** Components of $\mathcal H$ that are **not** common-support clusters: pieces that pairwise share large ($>C\log N$) subflats with *different* supports, i.e. heavy near-duplicates with distinct supports, chaining through large intersections. This is:
- the drifting-web/staircase core of route 40 (Entries 40, 44), now with the extra information that all small intersections are harmless (Thm 29.1) and pure clusters are harmless (Thm 18.2);
- the non-parallel coset meetings of route 40 Prop 52.1, restricted to intersections of dimension $>C\log N$;
- my Prop 26.2 chains of heavy near-duplicates, which are conditioned when branching is bounded (Conj 27.1, proved case).

So **the entire remaining residual is: components of the large-intersection graph with unbounded branching and distinct supports.**

## Summary 9

1. **Answer to the coordinator: high multiplicity at hubs does force point-concentrated near-null outputs (Lemma 28.1, Proved).** If all pairwise intersections of a family lie in a set $Q$, then:
   - $G\succeq\mathrm{diag}(1-\mathrm{cov}_j(Q))$;
   - every output satisfies $\lVert\Pi_{Q^c}u\rVert^2\le\lVert u\rVert^2$.

   So near-null outputs are concentrated on $Q$, independently of the multiplicity $q$. A point hub gives $G=D+vv^\ast\succeq(1-2^{-m_{\min}})I$: arbitrarily many pieces through one point are harmless.
2. **Route 40's Gauss-sum objection disappears when $Q\supseteq$ all pairwise intersections.** The restricted family has disjoint supports, so its Gram is diagonal. Hence **Theorem 29.1 (Proved): capture $\le(4N+1)(1+\lvert Q\rvert)2^{-d}$** for any such family. This feeds route 40's Lemma 47.1 with $V=\ell^2(Q)$ and gives 32.2\*\* for hub-set families outright.
3. **Combination (Prop 30.1).**
   - Intersections of dimension $\le C\log N$ go into a $\mathrm{poly}(N)$ hub set (Thm 29.1).
   - Common-support heavy components are Kerdock-type clusters (Thm 18.2, with the hub-set restriction controlled by Lemma 26.1). Constants are at Sketch level.
4. **Single remaining configuration.** Components of the large-intersection ($>C\log N$) graph made of pieces with **distinct** supports and **unbounded branching**. This is route 40's staircase/non-parallel core, restricted to heavy intersections. Bounded branching is conditioned (Conj 27.1, proved case). With route 40's Theorem 48.1, closing this configuration would complete 32.2\*\*, (H$_{23}$), (PC) and $\chi(D^n_2)\ge\tfrac23n-O(\log n)$.

---

# Part 10: branching is not the obstruction; the residual is one fixed-scale interface

Coordinator's ideas: (a) recursive hub-set decomposition along trees; (b) random-subspace scale reduction; (c) chain argument plus Kraft. All three aim at **unbounded branching** in the large-intersection graph. The first observation below shows that branching is harmless in itself. That relocates the whole residual.

## 31. Pieces above $2\log_2(4N)$ never cause ill-conditioning, whatever the branching

**Proposition 31.1. Proved.** Put $t_0=\lceil2\log_2(4N)\rceil$. In any post-R5 family of $N$ pieces, the pieces of dimension $\ge t_0$ satisfy $G_{\ge t_0}\succeq\tfrac34I$. Consequently, if *all* pieces inside a band flat $F$ have dimension $\ge t_0$, then
$$\mathrm{cap}_F\le\tfrac43N\,2^{-d}.$$
*Proof.*
- Every non-orthogonal pair is pure-$Z$, so $\lvert G_{jk}\rvert=2^{-\dim(L_j+L_k)/2}\le2^{-\max(m_j,m_k)/2}\le2^{-t_0/2}\le\tfrac1{4N}$; orthogonal pairs contribute $0$.
- Gershgorin gives $\lambda_{\min}\ge1-N\cdot\tfrac1{4N}$.
- Target overlaps are $\le2^{-d/2}$ (route 58), so $\mathrm{cap}\le\sum\lvert g\rvert^2/\lambda_{\min}$. $\square$

**This makes the remaining configuration of Part 9 harmless outright.** Every piece in a large-intersection component has dimension $>s_0=C\log_2N\ge t_0$ (for $C\ge3$). The number of partners, the distinct supports and the branching all play no role: the whole large-intersection graph is Gershgorin-conditioned.

**Corollary 31.2 (Kerdock clusters are tiny; Prop 30.1 made rigorous). Proved.** A common-support cluster that captures more than $\tfrac43N2^{-d}$ must have $p>2^{\sigma/2}/(4)$, i.e. $\sigma<2\log_2(4p)\le t_0$. So every capture-relevant cluster lies below $t_0$. The cluster half of Prop 30.1 is subsumed by Prop 31.1: clusters above $t_0$ are Gershgorin-conditioned, and clusters below $t_0$ are tiny. The small-intersection half is Thm 29.1. **Prop 30.1 thus holds with explicit constants, and its "Sketch" caveat about restricting clusters off $Q$ is no longer needed.**

## 32. The only remaining interface, at a fixed scale

By Prop 31.1, capture beyond $O(N2^{-d})$ requires **tiny** pieces, of dimension $<t_0=2\log_2(4N)+O(1)$. Their union $U$ has
$$\lvert U\rvert\ \le\ N\,2^{t_0}\ \le\ 16N^3+O(N^2)\qquad(\text{a fixed polynomial, exponent }3).$$
So route 40's invariant (L) is needed only with the **fixed** support exponent $\sigma=3$. The circularity of route 40's Entries 46.5/49.1, where $\sigma$ grew with the band constant, disappears.

**Theorem 32.1 (fixed-scale gap theorem, explicit). Proved.** Suppose no piece has dimension in $[t_0,t_1)$ with $t_1=2t_0+2\log_2N+2$. Then
$$\mathrm{cap}_F\ \le\ \big(N2^{t_0}+8N\big)\,2^{-d}\ =\ O(N^3)\,2^{-d}.$$
*Proof.* Use route 40's Lemma 47.1 with $V=\ell^2(U)$, where $U$ is the union of the tiny supports. The rest $R$ consists of the pieces of dimension $\ge t_1$.
- $\lVert P_VX\rVert^2\le\lvert U\rvert2^{-d}\le N2^{t_0-d}$.
- $\mathrm{Gram}(\Pi_{U^c}\tau_R)=G_R-\mathrm{Gram}(\Pi_U\tau_R)$. The first term is $\succeq\tfrac34I$ (Prop 31.1). By Lemma 26.1, the second has norm $\le\max_x\sum_{j\ni x}\mathrm{cov}_j\le N\cdot N2^{t_0-t_1}\le\tfrac14$. So the residual Gram is $\succeq\tfrac12I$.
- $\lvert h_j\rvert\le\lvert\langle\tau_j|X\rangle\rvert+\lVert\Pi_U\tau_j\rVert\,\lVert\Pi_UX\rVert\le2^{-d/2}+\sqrt{N2^{t_0-t_1}}\sqrt{N2^{t_0-d}}\le2\cdot2^{-d/2}$, since $t_1\ge2t_0+2\log_2N$.
- So the residual projection is $\le2\cdot N\cdot4\cdot2^{-d}$. Add the two parts. $\square$

**The residual, exactly.** 32.2\*\* can fail only if some pieces have dimension in the fixed window $[t_0,t_1)$, i.e. $[2\log_2(4N),\,6\log_2N+O(1))$, **and** are substantially covered by the tiny supports. That is the whole of route 40's staircase/(B) problem, now pinned to one window at a fixed scale:
- **window pieces** are Gershgorin-conditioned among themselves (Prop 31.1);
- **tiny pieces** may be arbitrarily ill-conditioned (Fibonacci), but have total support $\le16N^3$;
- the difficulty is the interface. Removing $U$ from window pieces destroys their Gauss-sum cancellation, and spectral removal needs the tiny family's conditioning, which fails.

Absorbing window pieces into the tiny class (their supports are $\le N2^{t_1}=\mathrm{poly}(N)$) moves the window up to $[t_1,2t_1+2\log N+2)$. The runaway is geometric, $t_{k+1}\approx2t_k$, so it reaches the band after $O(\log\log N)$ steps. The support exponent then grows to $O(\log N)$, which is the same wall as route 40's.

**Why ideas (a)–(c) do not help here.**
- (a) Recursive hub-sets: branching nodes are already Gershgorin-conditioned. Hub sets help only when the shared region is small; at the tiny/window interface the shared region is the tiny support itself.
- (b) Random subspaces through the target point: Thm 12.1 shows averaging is exact, but the local problem is the same interface at smaller scale (Prop 13.1's $2\log$ wall).
- (c) Chains with Kraft charging: chains of window pieces are Gershgorin-conditioned (geometric overlaps). The chain's first link, covered by tiny supports, is the interface.

**Conjecture 32.2 (tiny interface).** Let $\mathcal T$ be a post-R5 family of pieces of dimension $<t_0$ (support $U$, $\lvert U\rvert\le16N^3$), and $R$ a post-R5 family of pieces of dimension in $[t_0,t_1)$, with all cross pairs post-R5. Then for every flat target $X$ of dimension $d>t_1$ with overlaps $\le2^{-d/2}$, $\lVert P_{\mathrm{span}(\mathcal T\cup R)}X\rVert^2\le\mathrm{poly}(N)\,2^{-d}$.

**Evidence and a partial case (Proved).** If each window piece meets the tiny supports only in sets on which its restriction is Gauss-cancelling, i.e. $B_j\cap U$ is a union of cosets of a subspace of $L_j$ on which the relative forms stay nondegenerate, then the partial Gauss sums in $\mathrm{Gram}(\Pi_U\tau_R)$ keep modulus $\le2^{-(\cdot)/2}$. Lemma 26.1 then improves to the Gauss-aware bound $\max_x\sum_{j\ni x}\mathrm{cov}_j\cdot2^{-(\text{coset dim})/2}$, and the gap $t_1$ can be replaced by $t_0+O(\log N)$ with no runaway. This covers:
- window pieces meeting tiny pieces in single cosets (hubs, Part 9);
- aligned (coset-fat) window pieces (Cor 9.2).

The remaining sub-case is window pieces meeting the tiny support in non-coset sets. This is the "non-parallel meeting" core that route 40 Entry 52 isolates, now at a fixed scale with fixed polynomial support.

## Summary 10

1. **Branching is not the obstruction (Prop 31.1, Proved).** In any post-R5 family, the pieces of dimension $\ge t_0=2\log_2(4N)$ have Gram $\succeq\tfrac34I$, since every non-orthogonal overlap is $\le2^{-t_0/2}\le\tfrac1{4N}$. So the configuration left open in Part 9 (large-intersection components with distinct supports and unbounded branching) is **harmless**: capture $\le\tfrac43N2^{-d}$. Ideas (a)–(c) all target branching and are therefore unnecessary.
2. **Prop 30.1 made rigorous (Cor 31.2).** Kerdock-type clusters that capture must have dimension $<t_0$, and everything above $t_0$ is Gershgorin-conditioned. So Prop 30.1 holds with explicit constants, and its Sketch caveat disappears.
3. **Fixed-scale gap theorem (Thm 32.1, Proved).** If no piece has dimension in $[2\log_2(4N),\,4\log_2(4N)+2\log_2N+2)$, then capture $\le(N2^{t_0}+8N)2^{-d}=O(N^3)2^{-d}$. The support exponent of the relevant (L) is **fixed at 3**, which removes route 40's circularity.
4. **The entire residual is one fixed-scale interface (Conj 32.2).** It consists of tiny pieces (dimension $<t_0$, support $\le16N^3$, possibly ill-conditioned) together with window pieces (dimension in $[t_0,t_1)$, conditioned) that are substantially covered by the tiny supports. Proved sub-cases: coset-shaped meetings (hubs, aligned pieces), via a Gauss-aware version of Lemma 26.1. The open sub-case is window pieces meeting the tiny support in non-coset sets. That is route 40's "non-parallel meeting" core, now localised to one window and a support of size $O(N^3)$.
