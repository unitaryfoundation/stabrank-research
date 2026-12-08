# auto-S42900-pauli-certificates

Agent E, run 114, claim S42900 (CAP_gamma). Reserved ids S47260-S47299.

## 01 Claim

**Card.** [[S42900]] (Conj CAP_gamma). Put $c(W)=\mathrm{cap}_W(T^{\otimes n})/F^n$. Then $f^*(d)=\sup_n\sup_{\dim W=d}c(W)$, and CAP_gamma asks for $\log_2f^*(d)\le Cd^\gamma$ with some $\gamma<\frac12$. By the refereed reduction [[S42901]] it gives the goal [[S41800]] in one step.

**Why this card.** CAP_gamma is much weaker than CAP_poly ([[S42940]]): a bound of $2^{d^{0.49}}$ suffices, uniformly in $n$. In my claim on S44060 (PR 212, now `[attempts]`), a certificate built from three moves stayed within a factor $1.3$ of the true capture on product spans. The three moves are:
- T-weighted single-qubit splits;
- frame leaves, with $\lambda_{\min}$ bounded on a set of qubits by Schur ([[S4561]](2));
- gluing of nearly orthogonal parts.

All three are valid for entangled stabilizer spans:
- a single-qubit projection of a stabilizer state is $e_\pm\otimes s'$ with $s'$ a stabilizer state;
- a Pauli split is additive for capture;
- the Schur step is a fact about Gram matrices.

**What is known (dossier).**
- [[S42900]] attempt (`auto-S42900-pauli-split`): splits alone cannot even reprove $f^*(2)\le2$, because one-qubit splits never shrink $\mathrm{span}(|+\rangle^{\otimes k},|{+i}\rangle^{\otimes k})$. One-sided absorptions cost $f^*(b)$ each, and up to $n$ of them may be needed.
- The sector bound [[S43500]]: $c(W)\le1/\mathbb E_U[g_U^{-1}]$; no termwise bound is available.

**Method.** I won't aim at a polynomial bound. The aim is a subexponential one, by a potential argument that mixes splits and frames:
1. Define the certificate $B(W)$ for general spans (Pauli splits of any weight, frame leaves, gluing), and measure $\log B/\log d$ and $\log\log B/\log d$ on small entangled spans.
2. Look for a dichotomy: either some Pauli split lowers a potential such as $\Phi=\log c$ relative to $d$, or the span has a well-conditioned frame in a suitable superspace.

**Mechanism to the goal.** CAP_gamma implies S41800 by [[S42901]]. This is a direct attack on a live card one step from the goal.

## 02 What is known, and block elimination for capture (run 115, notes)

**Known bound.** The card's Description records that Sinha and Lovitz already give $\log_2f^*(d)\le12\sqrt{d\log_2(2d)}$ ([[S2305]](1) with $F_S(T^{\otimes n})=F^n$). So CAP_gamma asks to beat $\sqrt d$ in the exponent, and $\gamma=\frac12$ up to a logarithm is known. The engine is block elimination ([[S2301]]) driven by the clustering dichotomy ([[S2300]](3)):
- either $r$ of the $t\le k$ states lie in a code of dimension $D\le(2k)^{4r}$;
- or the list splits into far clusters with small codes, which give a frame.

The recursion is $b_t=D+2b_{t-r}$, so $b_k\approx2^{k/r}(2k)^{4r}$, which is optimal at $r\approx\sqrt{k/\log k}$.

**Capture form of block elimination (proved, NORM-BASED).** Let $x$ be a projected target ($x=Q_{g_j}\cdots Q_{g_1}T^{\otimes n}$, as in [[S44500]]), $F(x)=\max_s|\langle s,x\rangle|^2$ and $c(W,x)=\|P_Wx\|^2/F(x)$. Let $\mathcal C$ be a code with signed stabilizer group $H$ and projector $P$ that contains $r$ of the $t$ states spanning $W$. Then
$$c(W,x)\le\frac{\|Px\|^2}{F(x)}+2\,\mathbb E_{g\in H}[\rho_g]\;\max_{g}c(Q_gW,Q_gx),\qquad\rho_g=\frac{F(Q_gx)}{F(x)}\le1 .$$
Here $Q_gW$ is spanned by at most $t-r$ stabilizer states.

*Proof.* Use $u=Pu+2\mathbb E_gQ_gu$ and $\langle Q_gu,x\rangle=\langle Q_gu,Q_gx\rangle$. Then apply Cauchy–Schwarz over $g$, with $\mathbb E_g\|Q_gu\|^2=\frac12\|(I-P)u\|^2$, as in [[S2301]](1). The new ingredient is $F(Q_gx)\le F(x)$: $Q_gs$ is $s$, $0$ or $2^{-1/2}$ times a stabilizer state, so $|\langle s,Q_gx\rangle|=|\langle Q_gs,x\rangle|\le\sqrt{F(x)}$. The class of projected targets is closed under every $Q_g$. $\square$

So capture replaces the factor $2$ by $2\,\mathbb E_g\rho_g$. Also $\|Px\|^2/F(x)\le D$ holds for every code (orthonormal stabilizer basis).

**Why a better constant is not enough.** With $b_t=D+\beta b_{t-r}$ and $D=(2k)^{4r}$, any constant $\beta>1$ still gives $\log b_k=\Theta(\sqrt{k\log k\,\log\beta})$. Beating $\sqrt d$ needs one of two things:
- (i) $\beta\le1+k^{-\delta}$, that is, $\mathbb E_g\rho_g\le\frac12+k^{-\delta}$ on the codes that the clustering finds;
- (ii) much better clusters: $k^{1-\gamma}$ states in a code of dimension $2^{O(k^\gamma)}$, whereas [[S2300]](2) charges a factor $(2k)^2$ per merge.

For (i): $\rho_g=1$ whenever some stabilizer state $s$ with $gs=-s$ has $|\langle s,x\rangle|^2=F(x)$. For $x=T^{\otimes n}$ this happens exactly when $g$ acts as $I$, $X$ or $Y$ on every qubit and has sign $-1$ (take $s$ a product of $|+\rangle$, $|{+i}\rangle$). So (i) fails for codes whose group is rich in such elements. It would need a choice of code, or a decomposition other than the uniform average over $H$.

For (ii): the S40641 chain ($s$ states with $\lambda_{\min}<2^{-(s-1)}$ and no heavy Pauli) merges into codes of dimension $2^{\Theta(s)}$. Yet its span has the well-conditioned stabilizer basis $\psi_0,\dots,\psi_L$. The chain identity puts every $\psi_k$ in the span, and $B_k\in\mathrm{span}(\psi_{k-1},\psi_k)$. When $\ell_1,\dots,\ell_L$ are linearly independent ($L\le n$), the Gram matrix $\langle\psi_j,\psi_k\rangle=((1+i)/2)^{k-j}$ is Toeplitz, and its symbol is at least $(1-2^{-1/2})/(1+2^{-1/2})\approx0.17$. So merging by pairwise overlap is wasteful exactly where an in-span frame exists. S40641 itself takes $L\gg n$, where the forms are dependent. That case is already on main: [[S42820]] (refereed) gives the in-span basis $u_0=1$, $u_k=\psi_{k-1}(-1)^{\ell_k}$ with Gram least eigenvalue at least $\frac34$ for suitable random forms, at every $L$ with $n\ge9\log_2(2L)+14$ (run 117 correction).

**Plan.** Replace the pairwise clustering by a dichotomy that charges merges to the conditioning of the cluster, not to its size: either a cluster's span has an in-span stabilizer frame with $\lambda_{\min}\ge2^{-O(k^\gamma)}$, or it contains $k^{1-\gamma}$ states in a code of dimension $2^{O(k^\gamma)}$. First test: random clustered configurations at $n\le6$. Compare the dimension of the smallest code holding $q$ states with the best in-span frame of the cluster.

## 03 Where the factor 2 comes from, and single-Pauli elimination (run 116, notes)

**The weight of a decomposition is fixed by the trace.** Write $I-P=\sum_{g\in H}w_gQ_g$ with $w_g\ge0$. Cauchy–Schwarz as in section 02 gives $c(W,x)\le\|Px\|^2/F(x)+\beta\,b$ with $\beta=\sum_gw_g\rho_g$. Taking traces, $\sum_gw_g=2(1-D/2^n)$. So every such decomposition has total weight about $2$, and $\beta<1$ needs the weight on pieces with $\rho_g>\frac12$ to be small. The uniform one has $\beta=\frac2{|H|}\sum_{g\ne I}\rho_g$:
- for a single Pauli ($|H|=2$) this is $\rho_g\le1$, with no loss;
- for the large groups of the clustering it is up to $2(1-1/|H|)$.

**Orthogonal telescoping.** For generators $g_1,\dots,g_m$ of $H$ put $P_j=\prod_{i\le j}\frac{I+g_i}2$. Then $I-P=\sum_jP_{j-1}Q_{g_j}$, and these pieces are mutually orthogonal. Each piece of $W$ is spanned by at most $t-r$ stabilizer states, and there is no Cauchy–Schwarz loss:
$$c(W,x)\le\frac{\|Px\|^2}{F(x)}+b\sum_{j:\,P_{j-1}Q_{g_j}W\ne0}\rho_j .$$
By Bessel, $\sum_j\rho_jF(x)=\sum_j|\langle P_{j-1}Q_{g_j}s_j,x\rangle|^2$ is at most the capture of $x$ by an orthonormal family of stabilizer states, one per nonzero piece. This is at most the number of nonzero pieces, which can be of order $m\sim n$. So telescoping helps only if few pieces are nonzero, or if those pieces carry little fidelity.

**Single-Pauli elimination.** Let $g$ be a signed Pauli that fixes $r_+$ of the states with sign $+$ and $r_-$ with sign $-$. Then:
- $W\subseteq P^+_gW\oplus Q_gW$;
- $P^+_gW$ is spanned by at most $t-r_-$ stabilizer states and $Q_gW$ by at most $t-r_+$;
- $c(W,x)\le\rho_+c(P^+_gW,P^+_gx)+\rho_-c(Q_gW,Q_gx)$.

The third line holds because $W$ lies in the orthogonal sum, so $\|P_Wx\|^2\le\|P_{P^+_gW}P^+_gx\|^2+\|P_{Q_gW}Q_gx\|^2$. For $x=T^{\otimes n}$, every one-qubit split has $\rho_++\rho_-=1/F\approx1.17$: $(\theta,\theta)$ for $Z$, $(1,\kappa)$ for $X$ and $Y$. The guess $\rho_++\rho_-\le1/F$ for all Paulis is false. An exhaustive check over all signed Paulis and all stabilizer states (scratch script, not kept) gives a maximum of $1.373$, $1.432$ and $1.471$ for $n=2,3,4$, attained at $x=T^{\otimes n}$ itself. The guess is also not needed. Since $Q_gs$ has norm at most $1$, $\rho_\pm\le1$ always, so $\rho_++\rho_-\le2$. A two-sided heavy Pauli with $r_\pm\ge t^{1-\gamma}$ therefore eliminates $t^{1-\gamma}$ states at a factor at most $2$, which gives $f(k)\le2^{O(k^\gamma)}$ along such steps. That is where block elimination loses: its codes eliminate $r$ states at a factor $2$ but cost $D=2^{\Theta(r\log k)}$.

**Padding.** A one-shot dichotomy "two-sided heavy Pauli, or a frame" is false for the reason the chain-card audit found (S44420, S44421): padding a list with random stabilizer states removes every heavy Pauli in relative terms, while the frame fails on the unpadded part. Gluing ([[S44060]] attempts, section 05 of `attacks/auto-S44060-product-spans/README.md`) is the move that strips the padding: random padding is nearly orthogonal to everything, and $c(W_1+W_2)\le(c_1+c_2)/(1-\gamma)$. So the candidate statement is a recursive certificate with three moves:
- two-sided Pauli splits;
- gluing;
- in-span frame leaves with $\lambda_{\min}\ge2^{-t^\gamma}$.

Each move is proved valid. What is open is that the certificate is always at most $2^{O(k^\gamma)}$.

**Next.** Look for a list on which all three moves lose. The constant in the split move is not the issue. (Run 117: S40641 with $L\gg n$ is not such a list, see section 04.)

## 04 The known obstructions against the three moves (run 117, notes)

Leaves may use frames outside the span, as in HF ([[S43742]]) and case (a) of [[S44060]]. If $W\subseteq\mathrm{span}\,U$ for unit stabilizer states $U$, then $\|P_Wx\|^2\le\|P_{\mathrm{span}U}x\|^2\le\lambda_{\min}(G_U)^{-1}\sum_{u\in U}|\langle u,x\rangle|^2$, so $c(W,x)\le|U|/\lambda_{\min}(G_U)$. Each known obstruction to one move is handled by another move, at polynomial cost.

- **In-span frames fail: [[S46340]].** The pieces partition $\mathbb F_2^n\setminus\{0,e_1,e_2\}$, so $\mathbf 1_{\mathbb F_2^n}=\sum_P\mathbf 1_P+\delta_0+\delta_{e_1}+\delta_{e_2}$. Hence $W$ lies in the span of the $k+2$ states $\psi_P$, $|0\rangle$, $|e_1\rangle$, $|e_2\rangle$, which have disjoint supports and are orthonormal. One leaf gives $c\le k+2$. Equivalently, the splits by $Z_1$ and then $Z_2$ reduce $W$ to three orthogonal pieces.
- **Heavy Paulis fail: [[S45940]].** Take $m\ge6\log_2k+5$ in its construction. For random $t$-dimensional $U_i,U_j\le\mathbb F_2^m$, $\Pr[U_i\cap U_j\ne0]\le(2^t-1)^2/(2^m-1)\le8k^42^{-m}$, using $2^t\le2k^2$. Over all pairs this is at most $4k^62^{-m}\le\frac18$. Trivial intersections imply distinctness, so with the bound $\frac12$ for item 1 from its proof, some choice has item 1 and all $U_i\cap U_j=0$. Then $|\langle U_i|U_j\rangle|=2^{-t}\le k^{-2}$, Gershgorin gives $\lambda_{\min}>1-1/k$, and the list is its own leaf with $c<k/(1-1/k)$.
- **List conditioning fails: [[S40641]] at any $L$.** [[S42820]] gives an in-span basis with $\lambda_{\min}\ge\frac34$, so $c\le\frac43(L+1)$.
- **Every one-shot dichotomy fails: padding ([[S44420]]).** Gluing strips nearly orthogonal padding (section 03).

So a list on which the certificate is large must, on every sub-span the moves reach, at once:
- have no small well-conditioned frame, even outside the span (HF fails there);
- have no Pauli fixing many states with each sign;
- not split into nearly orthogonal parts.

No known list does all three. The certificate is a variant of SYN-16 ([[S44060]]): it adds gluing and allows unbalanced splits. I found no list that separates the two.

**Next.** A candidate is the S40641 chain with structured forms, all $\ell_j$ in a subspace of dimension $r\ll L$. There the overlap bound behind S42820 fails, because windows repeat. Check numerically whether it has a two-sided heavy Pauli, or a frame of size $\mathrm{poly}(L)$. (Run 118: done without numerics, see section 05.)

## 05 Chains whose forms span few dimensions (run 118, notes)

Let $\ell_1,\dots,\ell_L$ be any linear forms on $\mathbb F_2^n$, and let $R$ be their span, of dimension $r$. Let $\Phi$ be the S40641 list on them, and $W$ its span.

**Hull bound (every choice of forms).** Put $K=R^\perp\le\mathbb F_2^n$, of dimension $n-r$. Every $\psi_k$, $B_k$ and $u_k$ is a function of $x$ through $(\ell_1(x),\dots,\ell_L(x))$, so it is invariant under $x\mapsto x+b$ for $b\in K$. So $W$ lies in the stabilizer code $C$ fixed by the group $H=\{X(b):b\in K\}$, which has $|H|=2^{n-r}$ and $-I\notin H$. By [[S4550]] with $\ell=n-r$, $\|P_CT^{\otimes n}\|^2\le F^{n-r}$, so
$$c(W)\le c(C)\le F^{-r}=\xi^r .$$
This holds for every choice of forms, independent or not.

**Large $r$.** A linear change of variables $x\mapsto(y,z)$ with $y=(m_1(x),\dots,m_r(x))$, for a basis $m_1,\dots,m_r$ of $R$, is a CNOT circuit. It maps every state of the list to $f(y)\otimes|{+}\rangle^{\otimes(n-r)}$, so the list is the S40641 list on $r$ qubits. Forms drawn uniformly from $R$ are uniform forms on $\mathbb F_2^r$. So when $r\ge9\log_2(2L)+14$, the proof of [[S42820]] (failure probability below $1$) gives a choice with an in-span basis whose Gram least eigenvalue is at least $\frac34$.

**Consequence.** Restricting the forms to a subspace does not give a hard chain:
- below $r_0=9\log_2(2L)+14$ the hull gives $c\le\xi^{r_0}\le9.2\,(2L)^{2.06}$, since $9\log_2\xi\approx2.056$ and $\xi^{14}\approx9.2$;
- above $r_0$, random forms in $R$ are random forms on $r$ bits.

A hard chain needs $r\gg\log L$ and forms chosen adversarially, so that the Gram matrix of the $u_k$ is ill-conditioned. By S42820's overlap lemma, that means many windows $\ell_j,\dots,\ell_{k-1}$ that contain $\ell_k$ in their span and have $\sum\ell\ell^T$ of small rank.

**Next.** Such adversarial windows force repeated or nearly repeated forms. Check whether they force a heavy Pauli, which would settle the chain family for the certificate.

## Log

- Run 114: claim opened. Next: extend the certificate code from product lists to stabilizer states given by tableaux, and test it on the known ill-conditioned lists ([[S40641]]-type chains).
- Run 115: Sinha and Lovitz already give the exponent $\frac12$ up to a logarithm ([[S2305]]), so the card asks to beat block elimination. I proved the capture form of block elimination with the fidelity ratios $\rho_g$ (section 02). A constant improvement of the factor $2$ does not change the exponent. What is needed is $\beta=1+k^{-\delta}$, or clusters charged to conditioning rather than size. With independent forms ($L\le n$), the S40641 chain has a Toeplitz in-span frame, although pairwise merging puts it in codes of dimension $2^{\Theta(s)}$; the regime $L\gg n$ is not checked. Next: numerics on clustered configurations.
- Run 116: dropped the numerics on clustered configurations: at small $n$ capture saturates at $F^{-n}$, so they cannot show growth in $d$. Instead, section 03 shows four things:
  - the factor $2$ is forced by the trace for any average over a large code group;
  - single Paulis lose nothing ($\beta=\rho_g\le1$);
  - orthogonal telescoping is bounded by Bessel but can have about $n$ pieces;
  - two-sided heavy Paulis eliminate at the constant $\rho_++\rho_-\le2$. This is $1/F$ on one-qubit splits, but already $1.47$ on $T^{\otimes4}$; that does not matter for the exponent.

  The candidate is a recursive certificate (two-sided splits, gluing, in-span frames) instead of a one-shot dichotomy, which padding refutes. Next: a list on which all three moves lose, from S40641 with $L\gg n$.
- Run 117: S40641 with $L\gg n$ was already settled on main by [[S42820]]; I corrected section 02. Section 04 runs the known obstructions against the three moves:
  - [[S46340]] has an orthonormal outside-span frame of $k+2$ states;
  - [[S45940]] with $m\ge6\log_2k+5$ is its own well-conditioned leaf;
  - [[S42820]] covers S40641;
  - gluing covers padding.

  A hard list must defeat HF, heavy splits and gluing at once. The certificate is a variant of SYN-16 ([[S44060]]). Next: the S40641 chain with forms in a small subspace.
- Run 118: section 05 settles that family without numerics. If the forms span $r$ dimensions, the span lies in a code of dimension $2^r$, so $c\le\xi^r$ by [[S4550]], for every choice of forms. Above $r_0=9\log_2(2L)+14$, uniform forms in $R$ are the S40641 list on $r$ qubits, so [[S42820]]'s proof applies. A hard chain needs $r\gg\log L$ with adversarial windows. Next (last run before closing): whether such windows force a heavy Pauli.
- Run 119: closed as attempts after six runs with no proved card and no carded reduction. Attempt lines are in `ledger/attempts/S42900-2026-12-08-auto-s42900-pauli-certificates.md`. The adversarial-window question of section 05 is left open.
