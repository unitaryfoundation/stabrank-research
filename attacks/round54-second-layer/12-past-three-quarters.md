# Line 12: past slope 3/4 at the second layer (round 54, wave 2)

Status: DONE. **Slope 3/4 improved to slope 1: $\chi(D^n_2)\ge n-O(\sqrt{n\log n})$, $\gamma(a,b)\ge a+b-O(\sqrt{m\log m})$, so $\gamma(m,m)\ge2m-o(m)$** (Theorem 2, NORM-BASED through [[S2303]]). The worst case of line 02 (every move hits the smaller block) cannot occur: a term with large projection on a block always has a partner whose shared Pauli has two ones in *that* block (Theorem 1: put the face in the block and restrict the Walsh-transformed face identity to the characters that ignore the other block). Corollary: $\chi(D^n_k)\ge n-k+2-O(\sqrt{n\log n})$ at every layer. Slope 1 is the limit of moves of rate 1, and no single-face argument can force rate above 1 (Proposition 4, from [[S35970]]). Ids S36170-S36173 used. Pure reasoning, nothing 2-adic.

## 0 Inputs read

- `00-brief.md`, `00-brief-wave2.md`; `02-exact-cancellation.md` in full; referees `06-referee-02.md` (incl. the BM counterexample, `cards-06/S35970`) and `07-referee-02b.md`; card `cards-02/S35823`.
- Round 52: `01-lambda3-entangled.md` (Theorem A, Prop B, S32800-S32803); ledger cards [[S2303]], [[S33190]], [[S33193]], `ledger/TEMPLATE.md`; INDEX rows S0314-S0352, S33090-S33283 (incl. [[S0316]], [[S0317]], [[S0318]], [[S0350]], [[S0326]], [[S33095]], [[S33096]], [[S33191]], [[S33280]]).
- Not read separately: S33801 (its content is Lemma 2(a) of line 02, refereed there), S32860 (cited for the old bound only).

## 1 Claims

### 1.0 Conventions

As in `02-exact-cancellation.md` Section 1.0: terms $t$ with support $A_t$, direction $V_t$; $F_{tu}=A_t\cap A_u$, $\psi_{tu}=u/t$ on $F_{tu}$, $\mathrm{Inv}$, $\mathrm{rad}$, $\kappa_v$, $\beta$; $\gamma(a,b)=\chi(W_a\otimes W_b)$ on blocks $B_1,B_2$; $\mathcal B(s)=2^{12\sqrt{s\log_22s}}$. For a coordinate set $J$ let $\pi_J$ be the projection to $\mathbb F_2^J$ and $d^J_t=\dim\pi_J(A_t)$.

**$J$-partner.** $u\ne t$ is a *$J$-partner* of $t$ if some Hermitian Pauli $Q$ with $Qt=t$, $Qu=u$ has $X$-part $v$ with $|v\cap J|\ge2$. By [[S34250]](a) (re-derived by both referees of line 02) the $X$-parts of the common signed Hermitian stabilizers of $t,u$ are exactly $\mathrm{Inv}\,\psi_{tu}$; so $u$ is a $J$-partner iff some $v\in\mathrm{Inv}\,\psi_{tu}$ has $|v\cap J|\ge2$. A $B_j$-partner feeds the move of line 02's Lemma 2(b) ([[S35821]]) on the block $B_j$; that lemma needs only $|v\cap B_j|\ge2$, not $X$-weight $3$.

### 1.1 Lemma 0 (PROVED)

A linear subspace $U\subseteq\mathbb F_2^J$ all of whose vectors have weight $\le1$ has $\dim U\le1$. Hence if $u$ is not a $J$-partner of $t$, then $\mathrm{Inv}\,\psi_{tu}\cap\ker\pi_J$ has codimension $\le1$ in $\mathrm{Inv}\,\psi_{tu}$.

Proof. Two distinct nonzero vectors of weight $1$ sum to a vector of weight $2$. Apply this to $U=\pi_J(\mathrm{Inv}\,\psi_{tu})$. $\square$

(Not needed below: for $J=B_1$ and terms with $Z_{B_1}t=-t$, as in optimal decompositions by [[S0316]], every $v\in V_t$ has even weight on $B_1$ and the codimension is $0$.)

### 1.2 Theorem 1 (block-directed partners; PROVED, NORM-BASED via [[S2303]]; card S36170)

Let $T$ be a decomposition of a vector $\phi$ with $K$ terms, $t\in T$, $J$ a set of coordinates, and $W\subseteq A_t$ a nonempty subflat of codimension $c$ in $A_t$ with $\phi|_W\equiv0$. Put $N=V_W\cap\ker\pi_J$ and $D_J=\dim\pi_J(W)=\dim W-\dim N$. If $t$ has no $J$-partner in $T$, then
$$D_J\ \le\ 12\sqrt{s\log_2(2s)},\qquad s=2^{c+2}(K-1).$$
In particular, for $\phi=W_a\otimes W_b$ and $J$ contained in one block: **every term with $d^J_t>D_1(K):=2+12\sqrt{16K\log_2(32K)}$ has a $J$-partner.**

Proof. *Face identity.* As in line 02, Theorem 4: for $x\in W$, $c_t+\sum_{u\ne t}c_ug_u(x)=0$ with $g_u=\psi_{tu}\mathbf 1_{P_u}$, $P_u=A_u\cap W$ (pieces with $P_u=\emptyset$ vanish; $K\ge2$ as $c_t\ne0$). $P_u$ has codimension $c_u\le c$ in $F_{tu}$, because $W$ is cut out of $A_t$ by $c$ affine equations and $P_u$ is cut out of $F_{tu}$ by the same equations.

*Transform and restriction.* Identify $W$ with $V_W$ by a base point, take Walsh transforms on $V_W$ (characters $\xi\in V_W^*$): $c_t2^{\dim W}\delta_0+\sum_uc_u\hat g_u=0$ on $V_W^*$. Restrict this identity to the subspace $N^\perp=\mathrm{Ann}(N)\subseteq V_W^*$, of dimension $\dim W-\dim N=D_J$. By Lemma 3(c) of line 02 ([[S35820]], refereed), $\hat g_u$ is a stabilizer function on $V_W^*$ supported on a coset $\xi_u+\mathrm{rad}_u^\perp$, $\mathrm{rad}_u=\mathrm{rad}(\psi_{tu}|_{P_u})\subseteq V_{P_u}\subseteq V_W$. Its restriction to the linear subspace $N^\perp$ is a stabilizer function on $N^\perp\cong\mathbb F_2^{D_J}$ or zero (a linear change of coordinates makes $N^\perp$ a coordinate subspace; then restrict coordinates, [[S0373]]). Its support $(\xi_u+\mathrm{rad}_u^\perp)\cap N^\perp$, when nonempty, is a coset of $\mathrm{rad}_u^\perp\cap N^\perp=(\mathrm{rad}_u+N)^\perp$, whose codimension in $N^\perp$ is
$$\dim(\mathrm{rad}_u+N)-\dim N\ =\ \dim\mathrm{rad}_u-\dim(\mathrm{rad}_u\cap N).$$

*The key estimate: if $u$ is not a $J$-partner, $\dim\mathrm{rad}_u-\dim(\mathrm{rad}_u\cap N)\le c_u+2$.* Write $\psi=\psi_{tu}$ on $F=F_{tu}$, $P=P_u$, $I_P=\mathrm{Inv}(\psi|_P)$. From the proof of Lemma 3(a) (line 02; re-proved by both referees): with base point in $P$, every $v\in I_P$ has $\kappa_v=1$ and $\beta(v,\cdot)|_{V_P}=0$, and the kernel $K_0$ of $I_P\to(V_F/V_P)^*$, $v\mapsto\beta(v,\cdot)$, has codimension $\le c_u$ in $I_P$ and lies in $\mathrm{Inv}\,\psi\cap V_P$. By Lemma 0, $K_0\cap\ker\pi_J$ has codimension $\le1$ in $K_0$, and $K_0\cap\ker\pi_J\subseteq V_P\cap\ker\pi_J\subseteq V_W\cap\ker\pi_J=N$. So $\dim(I_P\cap N)\ge\dim I_P-c_u-1$. Since $I_P\subseteq\mathrm{rad}_u$ and $\dim\mathrm{rad}_u\le\dim I_P+1$ (Lemma 3(b)),
$$\dim\mathrm{rad}_u-\dim(\mathrm{rad}_u\cap N)\ \le\ (\dim I_P+1)-\dim(I_P\cap N)\ \le\ c_u+2\ \le\ c+2 .$$

*Uncertainty.* So on $N^\perp\cong\mathbb F_2^{D_J}$ each $\hat g_u|_{N^\perp}$ is zero or a stabilizer function whose support has codimension $\le c+2$, hence (Lemma 3(d)) a combination of $\le2^{c+2}$ full-support $\mathbb Z_4$-quadratic phases. The restricted identity writes the nonzero function $-c_t2^{\dim W}\delta_0|_{N^\perp}$, supported on one point, as a combination of at most $s=2^{c+2}(K-1)$ such phases. [[S2303]](2) gives $1\ge2^{D_J}/\mathcal B(s)$.

*Application.* If $J\subseteq B_1$ and $d^J_t\ge2$, let $c_1,c_2\in J$ lie in an information set of the flat $\pi_J(A_t)$; then $W=A_t\cap\{x_{c_1}=x_{c_2}=1\}$ is nonempty of codimension $2$ in $A_t$, every point of $W$ has $B_1$-weight $\ge2$, so $(W_a\otimes W_b)|_W=0$; and $\pi_J(W)=\pi_J(A_t)\cap\{x_{c_1}=x_{c_2}=1\}$ (a point of $\pi_J(A_t)$ with those two coordinates equal to $1$ lifts to a point of $A_t$, which lies in $W$), so $D_J=d^J_t-2$. With $c=2$, $s=16(K-1)$ and monotonicity, $d^J_t\le2+12\sqrt{16K\log_2(32K)}$ unless $t$ has a $J$-partner. $\square$

Remarks. (i) Restricting the transformed identity to $N^\perp$ is the same as pushing the face identity forward along the fibres of $\pi_J$ (summing over cosets of $N$): pieces aligned with $t$ only along directions invisible to $J$ (for $J=B_1$: along $B_2$) become spread, exactly as non-aligned pieces do in line 02. (ii) For $J=[n]$ ($N=0$) the hypothesis forbids shared Paulis of $X$-weight $\ge2$, stronger than line 02's "no R5 partner" ($X$-weight $\ge3$); line 02's Theorem 4 is the weight-3 version, with $s=2^{c+3}(K-1)$. (iii) $J$ may be any subset of a block, so the partner can be steered into any region where $t$ has large projection rank; only $J$ equal to the larger block is used below.

### 1.3 Theorem 2 (slope one at the second layer; PROVED, NORM-BASED; card S36171)

Let $E_1(m)=12+48\sqrt{32\,m\log_2(64m)}$. For all integers $1\le a,b\le m$ with $\min(a,b)>E_1(m)$,
$$\gamma(a,b)\ \ge\ a+b-2E_1(m)-4 .$$
Consequently $\gamma(m,m)\ge2m-2E_1(m)-4$, and for every $n$ with $\lfloor n/2\rfloor>E_1(\lceil n/2\rceil)$,
$$\chi(D^n_2)\ \ge\ \gamma(\lfloor n/2\rfloor,\lceil n/2\rceil)\ \ge\ n-2E_1(\lceil n/2\rceil)-4\ =\ n-O(\sqrt{n\log n}).$$
So $\liminf\chi(D^n_2)/n\ge1$ (was $\frac34$, [[S35823]]) and $\liminf\gamma(m,m)/m\ge2$ (was $\frac32$).

*Block reach, projected form (PROVED; the proof of line 02's Lemma 5).* If $T$ spans $W_a\otimes W_b$, then $\sum_{t\in T}(d^{B_1}_t+1)\ge a\lceil b/2\rceil$. Proof: for $i\in B_1$, $\langle e_i|_{B_1}(W_a\otimes W_b)=W_b$ needs $\ge\lceil b/2\rceil$ terms with $e_i\in\pi_{B_1}(A_t)$ ([[S0030]]); a flat of dimension $d^{B_1}_t$ contains at most $d^{B_1}_t+1$ of the affinely independent points $e_i$. $\square$

Proof of Theorem 2. Fix $m$, $E=E_1(m)$, $\Phi(a,b)=a+b-2E-4$, and induct on $a+b$ over the pairs with $1\le a,b\le m$, $\min(a,b)>E$. By symmetry let $a\ge b>E$ (so $b\ge13$); let $T$ be an optimal decomposition, $K=\gamma(a,b)$, and suppose $K<\Phi(a,b)$. Then $K<a+b\le2a$.
*A partner in the larger block.* If every $t\in T$ had $d^{B_1}_t\le D_1(K)$, block reach would give $\frac12ab\le a\lceil b/2\rceil\le K(D_1(K)+1)<2a(D_1(2a)+1)$ ($D_1$ is increasing), i.e. $b<4(D_1(2a)+1)=12+48\sqrt{32a\log_2(64a)}\le E$; false. So some $t$ has $d^{B_1}_t>D_1(K)\ge2$, and Theorem 1 with $J=B_1$ gives $u\ne t$ and a Hermitian Pauli $Q$ with $Qt=t$, $Qu=u$ and $|X(Q)\cap B_1|\ge2$.
*The move.* Lemma 2(b) of line 02 ([[S35821]], refereed Correct by both referees) applied with the block $B_1$: $K\ge|T_{Q,1}|+\gamma(a-2,b)\ge2+\gamma(a-2,b)$.
*Step check.* If $\min(a-2,b)>E$, the induction hypothesis gives $\gamma(a-2,b)\ge\Phi(a-2,b)=\Phi(a,b)-2$, so $K\ge\Phi(a,b)$. If $\min(a-2,b)\le E$, then $a-2\le E$ (as $b>E$), so $b\le a\le E+2$ and $\Phi(a,b)\le0\le K$. Both contradict $K<\Phi(a,b)$.
*Consequences.* $\frac12(I-Z_{B_1})\delta_{n,2}=W_{|B_1|}\otimes W_{|B_2|}$ and Pauli projectors keep stabilizer states or kill them ([[S0320]]); take $|B_1|=\lfloor n/2\rfloor$ and $m=\lceil n/2\rceil$. $\square$

What changed against line 02. Line 02's existence step used block reach for the larger block but Theorem 4 placed no constraint on where the shared Pauli lives, so the adversary could make every move hit the smaller block; that is the worst case behind $\frac34$. Theorem 1 puts the face *and* the alignment in the larger block. Then every move removes two terms and two coordinates of the larger block, the blocks shrink together, the induction runs down to $(E,E)$, and the potential is $a+b$ instead of $\frac12\max+\min$. **So the worst case of line 02 cannot occur in any decomposition of $W_a\otimes W_b$** (PROVED: any term with $d^{B_1}_t>D_1(K)$, $B_1$ the larger block, has a $B_1$-partner).

Sizes. $n-2E_1(n/2)-4>\lfloor n/2\rfloor+1$ needs $n/2\gtrsim2.95\cdot10^5\log_2(32n)$, about $n\ge1.7\cdot10^7$, the same range as line 02. Asymptotic only.

**Corollary 2.1 (every layer; PROVED).** For $2\le k\le n$ with $\lfloor(n-k+2)/2\rfloor>E_1(n)$: $\chi(D^n_k)\ge n-k-2E_1(n)-2$. Proof: $\langle1|_j\delta_{n,k}=\delta_{n-1,k-1}$ and $\langle1|_j$ keeps stabilizer states or kills them ([[S0314]]); apply it $k-2$ times and use Theorem 2 with $m=n$. For fixed $k$ this is $n-O(\sqrt{n\log n})$, above the sketch $(1-\frac1{2k})n$ of line 02 Section 1.8 (the task of line 11) at every $k$; e.g. $\chi(D^n_3)\ge n-o(n)$ against $\lceil n/2\rceil$ of [[S33280]].

**Corollary 2.2 (unbalanced cells; PROVED).** $\gamma(a,b)\ge\max\big(\lceil\max(a,b)/2\rceil,\ a+b-2E_1(\max(a,b))-4\big)$ whenever $\min(a,b)>E_1(\max(a,b))$; so for $b\ge a\ge C\sqrt{b\log b}$ the bound is $a+b-O(\sqrt{b\log b})$, against $\frac12b+a-O(\sqrt{b\log b})$ in line 02.

### 1.4 Proposition 3 (group moves on W products; PROVED; card S36172)

Let $T$ span $W_a\otimes W_b$, let $H$ be an abelian group of Hermitian Pauli operators with $-I\notin H$, $\chi:H\to\{\pm1\}$ a homomorphism, and $P\subseteq B_1$ such that every $Q\in H\setminus\{I\}$ has $|X(Q)\cap P|\ge2$. Put $T_{H,\chi}=\{s\in T:\ Qs=-\chi(Q)s\text{ for some }Q\in H\}$. Then
$$|T|\ \ge\ |T_{H,\chi}|+\gamma(a-|P|,b),\qquad\text{and}\qquad \mathrm{rank}\,H\le|P|-1 .$$

Proof. Elements of $H$ are commuting involutions, so $\Pi_\chi=|H|^{-1}\sum_{Q\in H}\chi(Q)Q=\prod_i\frac12(I+\chi(g_i)g_i)$ (generators $g_i$) is the projector onto $\{\phi:Q\phi=\chi(Q)\phi\ \forall Q\}$, and $\Pi_\chi Q=\chi(Q)\Pi_\chi$. If $Qs=\mu s$ with $\mu=-\chi(Q)$, then $\Pi_\chi s=\mu^{-1}\Pi_\chi Qs=-\Pi_\chi s$, so $\Pi_\chi s=0$. Every other term goes to a stabilizer state or $0$ under $\Pi_\chi$ and then under $\langle0_P|$. For $Q\ne I$, $Q(W_a\otimes W_b)$ lives on $\{e_i+e_j+X(Q)\}$ ($i\in B_1$, $j\in B_2$), whose $P$-part $(e_i)_P+X(Q)_P$ is nonzero (weight $\le1$ plus weight $\ge2$); so $\langle0_P|\Pi_\chi(W_a\otimes W_b)=|H|^{-1}W_{a-|P|}\otimes W_b$, spanned by the images of $T\setminus T_{H,\chi}$. Rank: two elements with the same $X$-part on $P$ multiply to an element with $X(Q)_P=0$, hence to $I$; so $Q\mapsto X(Q)_P$ is an injective homomorphism onto a binary code of minimum distance $\ge2$, of dimension $\le|P|-1$. $\square$

This is [[S33193]](i) in group form: there each generator contributes one named term; here every term that is a wrong-sign eigenvector of *any* element of $H$ dies. $H=\{I,Q\}$ with an R5 pair is [[S35821]].

**Rate.** Call $|T_{H,\chi}|/|P|$ the rate of the move. An R5 pair on two coordinates has rate $1$. Theorem 2 is the statement that rate-$1$ moves on the larger block are always available below $a+b$ terms. Rate above $1$ needs $|T_{H,\chi}|>|P|\ge\mathrm{rank}\,H+1$: more killed terms than independent Paulis.

### 1.5 Proposition 4 (where the method stops; PROVED; card S36173)

(a) *Rate-one moves cap at $a+b$.* Let $L$ be any function on pairs with $L(a,b)\le\lceil\max(a,b)/2\rceil$ when $\min(a,b)\le E$, and $L(a,b)\le\max_\mu\big(r_\mu+L(a_\mu,b_\mu)\big)$ otherwise, the max over a set of moves $\mu$ each removing $p_\mu\ge\max(r_\mu,1)$ coordinates from one block and gaining $r_\mu$ (rate $\le1$). Then $L(a,b)\le a+b+1$. So no induction built from moves of rate $\le1$ and the W law, with any potential, proves more than slope $1$ for $\chi(D^n_2)$ (slope $2$ for $\gamma(m,m)$).
Proof. By induction, $L(a,b)\le(a+b)-(a_0+b_0)+\lceil\max(a_0,b_0)/2\rceil$ for the end point $(a_0,b_0)$ of some chain of moves, and the last term is $\le a_0+b_0+1$. $\square$

(b) *No single face forces rate above $1$.* Let $D\ge3$ and $t=\mathbf 1_{y=0}$, $u_1=\mathbf 1_{x_1=0}$, $u_2=\mathbf 1_{x_1=1}(-1)^{x\cdot y}$ on $\mathbb F_2^D\times\mathbb F_2^D$ ([[S35970]]); $t-u_1-u_2$ vanishes on all of $A_t$, of dimension $D$, with $K=3$. For every abelian group $H$ of Hermitian Paulis with $-I\notin H$, every $\chi$, and every coordinate set $P$ such that each $Q\in H\setminus\{I\}$ has $|X(Q)\cap P|\ge2$, at most $|P|$ of $t,u_1,u_2$ lie in $T_{H,\chi}$.
Proof. If $\mathrm{rank}\,H\ge2$ then $|P|\ge3$ (Proposition 3's rank bound). If $H=\{I\}$ nothing dies. If $H=\{I,Q\}$ then $|P|\ge2$, and the dying terms are eigenvectors of $Q$ with one common eigenvalue. If $t$ is one of them, $Q=\pm Q_{a,b}$, $Q_{a,b}=X^{(a,0)}Z^{(0,b)}$; by the computation of [[S35970]], $Q_{a,b}u_1\propto u_1$ iff $a_1=0,b=0$ and $Q_{a,b}u_2\propto u_2$ iff $a_1=0,b=a$ (eigenvalue $+1$ in both cases), so all three would force $a=b=0$, i.e. $X(Q)=0$, excluded. So at most $2\le|P|$ die. $\square$

Reading. Every local statement used so far (line 02's Theorem 4, Theorem 1 here, BM) looks at one vanishing face and the terms meeting it. (b) shows that such a statement can at best certify a move of rate $1$, whatever the dimension of the face; with (a), slope $1$ for $\chi(D^n_2)$ is the limit of "one face, one Pauli group, one restriction" arguments. The plain padding $t=\mathbf 1_{x_1=0}+\mathbf 1_{x_1=1}$ has rate $\frac32$ (one Pauli fixes all three), which is why the lifted triple is needed.

### 1.6 The other ideas of the brief, tested

1. *Several disjoint R5 pairs per move* (SKETCH/OPEN). Pairs $(t_i,u_i)$ with Paulis $Q_i$ can be removed together only if the $Q_i$ commute and their $X$-parts form a distance-2 code on one $P$ (Proposition 3); then two commuting pairs with $X(Q_1)_P=110$, $X(Q_2)_P=101$ kill $4$ terms on $3$ coordinates (rate $\frac43$), and $k$ pairs through one common coordinate kill $2k$ on $k+1$ (rate $\to2$). Nothing forces commutation across different pairs: block reach and Theorem 1 produce each pair from its own face, and Proposition 4(b) shows a face cannot produce more. Sequential moves inside one decomposition (without re-optimising) keep later pairs alive when their Paulis commute with earlier ones, but each move still costs two coordinates for two terms: rate $1$.
2. *Several partners of one term* (PROVED remark). All Paulis fixing $t$ commute, so the alignment Paulis $Q_1,\dots,Q_r$ of $t$ with partners $u_1,\dots,u_r$ always generate an abelian $H\le\mathrm{Stab}(t)$; by Theorem 1(iii) they can even be steered into disjoint regions $J_1,\dots,J_r$ of the larger block. But the terms certified to die are only $t,u_1,\dots,u_r$, at most $1+r$, while $|P|\ge\mathrm{rank}\,H+1=r+1$: rate $\le1$, unless some term is a wrong-sign eigenvector of a *product* of the $Q_i$ (dependent alignment). Trees of alignments (stars, chains) have rate exactly $1$.
3. *Partners with more structure* (PROVED remark). A larger common group of one pair ($\dim\mathrm{Inv}\,\psi_{tu}$ large) or a shared Pauli of higher $X$-weight does not change the rate: the pair is still two terms and the restriction still needs two coordinates (one coordinate leaves $\langle0_c|Q(W_a\otimes W_b)\ne0$). What did help is *where* the alignment lives (Theorem 1), which removes the adversary's choice of block, not the rate.
4. *Sharper potential* (PROVED, Proposition 4(a)). With rate-$1$ moves no potential beats $a+b$; the potential of Theorem 2 is already $a+b-O(E)$.
5. *Theorem A of round 52* ([[S32800]]; PROVED remark). It charges Schmidt-rank-$\le2$ terms of $W_3\otimes\phi$ across a block of size $3$. In Theorem 2 the induction stops at $\min(a,b)\approx E_1(m)=\Theta(\sqrt{m\log m})$, where only the W law is used; any improvement of the fixed-$a$ slopes $\lambda(a)$ ([[S0350]]) changes the bound by $O(E_1(m))$, so Theorem A cannot change the slope. It would matter only in the unbalanced range $a=O(1)$, which Theorem 2 does not reach.

## 2 Obstruction

**Answer to the task.** The constant $\frac34$ was not the limit of the method: it came from the adversary's freedom to put every shared Pauli in the smaller block, and Theorem 1 removes that freedom (face and alignment both in the larger block, the transformed face identity restricted to characters that ignore the other block). The R5 move then runs on the larger block throughout and gives $\chi(D^n_2)\ge n-O(\sqrt{n\log n})$, $\gamma(m,m)\ge2m-o(m)$, and $\chi(D^n_k)\ge n-o(n)$ at every fixed layer.

**Where it stops now.** Slope $1$ for $\chi(D^n_2)$ is the limit of moves of rate $1$ (Proposition 4(a)), and every argument that certifies a move from one vanishing face can certify at most rate $1$ (Proposition 4(b), the lifted triple of [[S35970]]). Rate above $1$ needs *dependent alignment*: more dying terms than independent Paulis in a group move (Proposition 3), e.g. commuting pairs whose $X$-parts overlap on a common coordinate set, or a term that is a wrong-sign eigenvector of a product of other terms' alignment Paulis. Any such statement must use several faces, the target, or optimality.

**Smallest precise open statement found (OPEN, Q12; not carded).** There is $\delta\in(0,\frac12)$ such that: if $T$ is a decomposition of $W_a\otimes W_b$, $a\ge b\ge|T|^{1/2+\delta}$, and some term $t$ has $d^{B_1}_t\ge|T|^{1/2+\delta}$, then $T$ admits a group move $(H,\chi,P)$ with $P\subseteq B_1$, $|P|\le a/2$ and $|T_{H,\chi}|\ge(1+\delta)|P|$.

Reduction (SKETCH): Q12 gives $\gamma(a,b)\ge(1+\delta)(a+b-4E')$ with $E'=O(m^{1/2+\delta})$, hence $\liminf\chi(D^n_2)/n\ge1+\delta$. Same induction as Theorem 2 with $\Phi=(1+\delta)(a+b-4E')$: if $K<\Phi$ then $K<4a$, block reach gives a term with $d^{B_1}\ge K^{1/2+\delta}$ once $b>E'$, Q12 gives $K\ge(1+\delta)|P|+\gamma(a-|P|,b)$; if $\min(a-|P|,b)\le E'$ then $a\le2E'$ (as $|P|\le a/2$) and $\Phi\le0$.

Restatement check. Q12 is not implied by "slope $>1$": it speaks about every decomposition containing a high-dimensional term, of any size up to $m^{2/(1+2\delta)}$, not only about decompositions below the conjectured rank. Its one-face analogue is false (Proposition 4(b)), so it must be global; it is vacuous if $\gamma(a,b)$ is close to quadratic on the cells concerned. The hypothesis $b\ge|T|^{1/2+\delta}$ keeps it away from the unbalanced cells $b=O(1)$, where $\lambda(3)\le\frac56$ ([[S0350]]) would make a rate-$(1+\delta)$ statement suspicious.

**What a referee should check first.** In Theorem 1: the codimension formula $\dim\mathrm{rad}_u-\dim(\mathrm{rad}_u\cap N)$ for the support of $\hat g_u$ restricted to $N^\perp$, and the estimate $\le c_u+2$ (it uses $K_0\subseteq\mathrm{Inv}\,\psi_{tu}\cap V_P$ from the proof of line 02's Lemma 3(a), and Lemma 0). In Theorem 2: that the existence step uses block reach for the *same* block $B_1$ in which Theorem 1 places the face and the alignment, and the step check when $a-2\le E$. Inputs: [[S2303]](2), [[S34250]](a), [[S35820]], [[S35821]], [[S0030]], [[S0320]] (all refereed or confirmed by two referees in round 54).

Labels. PROVED: Lemma 0; Theorem 1 and Theorem 2 (NORM-BASED via [[S2303]]); block reach (projected form); Corollaries 2.1, 2.2; Propositions 3, 4; remarks 1.6.2-1.6.5. SKETCH: 1.6.1 (multi-pair rates), the reduction from Q12. OPEN: Q12. Nothing 2-adic, no numerics.

## Hand-back

Line 12, `attacks/round54-second-layer/12-past-three-quarters.md`; cards in `cards-12/`, ids S36170-S36173 used, S36174-S36209 free. Pure reasoning, no Bash, nothing 2-adic.
1. **PROVED, NORM-BASED (S36170), block-directed partners.** If $\phi|_W=0$ on a face $W\subseteq A_t$ of codimension $c$ and no other term shares with $t$ a signed Pauli whose $X$-part has two ones in $J$, then $\dim\pi_J(W)\le12\sqrt{s\log_2 2s}$, $s=2^{c+2}(K-1)$. For $W_a\otimes W_b$ and $J$ inside one block: a term with $\dim\pi_J(A_t)>2+12\sqrt{16K\log_2(32K)}$ has a partner aligned in $J$. Proof: line 02's face identity, Walsh transform, then restrict to the characters vanishing on $N=V_W\cap\ker\pi_J$; a piece not aligned in $J$ has transform support of codimension $\le c+2$ there; [[S2303]](2).
2. **PROVED, NORM-BASED (S36171): slope one.** $\gamma(a,b)\ge a+b-2E_1(m)-4$ for $\min(a,b)>E_1(m)=12+48\sqrt{32m\log_2(64m)}$; so $\gamma(m,m)\ge2m-o(m)$ and $\chi(D^n_2)\ge n-O(\sqrt{n\log n})$ (was $\frac34n$, S35823). Proof: block reach on the larger block gives a high-projection term, item 1 gives a partner aligned in the larger block, and the R5 move (S35821) shrinks the larger block; potential $a+b$. Corollary: $\chi(D^n_k)\ge n-k-O(\sqrt{n\log n})$ at every layer (restrict $k-2$ qubits to $1$), above the $(1-\frac1{2k})n$ sketch of line 02 / task of line 11. Asymptotic (beats $\lfloor n/2\rfloor+1$ from $n\approx1.7\cdot10^7$).
3. **Answer on the worst case:** line 02's worst case (every move in the smaller block) cannot occur in any decomposition of $W_a\otimes W_b$ (item 1 with $J$ the larger block).
4. PROVED (S36172): group moves. Abelian Pauli group $H$, character $\chi$, $P$ in one block with every nonidentity $X$-part having two ones in $P$: $|T|\ge|T_{H,\chi}|+\gamma(a-|P|,b)$ and $\mathrm{rank}\,H\le|P|-1$; group form of S33193(i).
5. PROVED (S36173), limit of the method. (a) Moves of rate $\le1$ (terms killed per coordinate) plus the W law prove at most $a+b+1$, with any potential: slope 1 is the limit for one-pair moves. (b) In the lifted triple of S35970 (exact cancellation on a face of any dimension, $K=3$) every group move kills at most $|P|$ terms, so no single-face argument can certify rate above 1.
6. Ideas tested (1.6): disjoint pairs need commuting Paulis with overlapping $X$-parts (rate $\frac43$, $\to2$), nothing forces that (SKETCH); several partners of one term commute automatically but give rate $\le1$ unless alignment is dependent; higher $X$-weight or larger shared groups do not change the rate; no potential beats $a+b$; Theorem A (S32800) acts at blocks of size 3 and changes only $O(\sqrt{m\log m})$ terms.
7. OPEN (Q12, not carded): rate-$(1+\delta)$ group moves in every decomposition with a term of block-projection dimension $\ge|T|^{1/2+\delta}$ ($b\ge|T|^{1/2+\delta}$); SKETCH reduction to $\liminf\chi(D^n_2)/n\ge1+\delta$; global by Proposition 4(b), checked not a restatement.
Referee priority: Theorem 1's codimension estimate, then the block bookkeeping in Theorem 2.
Cards: `cards-12/S36170-block-directed-R5-partners.md`, `cards-12/S36171-second-layer-slope-one.md`, `cards-12/S36172-group-moves-on-W-products.md`, `cards-12/S36173-rate-one-moves-cap-and-single-face-barrier.md`.
