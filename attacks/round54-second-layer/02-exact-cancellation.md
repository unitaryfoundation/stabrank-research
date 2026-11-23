# Round 54, line 02: exact cancellation among high-dimensional terms

Status: DONE. **R2 proved (pending referee): $\chi(D^n_2)\ge\frac34n-O(\sqrt{n\log n})$ and $\chi(W_m\otimes W_m)\ge\frac32m-O(\sqrt{m\log m})$** (Theorem 6; NORM-BASED through [[S2303]]). Mechanism: a term with no partner sharing a signed Pauli of $X$-weight $\ge3$ ("R5 partner") has dimension $O(\sqrt{K\log K})$, because exact vanishing on a face, divided by the term, becomes a vanishing sum of pieces that are Fourier-spread (Theorem 4); the R5 move then kills two terms per two coordinates. Superlinearity reduced to an open bounded-multiplicity statement BM$_r$ (S35824, reduction S35825). Ids S35820-S35825 used, cards in `cards-02/`. Pure reasoning, nothing 2-adic.

## 0 Inputs read

- `00-brief.md` (round 54).
- Round 53: `12-uncertainty-giant-webs.md` (Lemma 1.1, Lemma 2.2, Sections 2.4-3), `13-giant-web-adversary.md` (Sections 1.1-2); cards S35660, S35661, S35502, S35500.
- Ledger cards: [[S34253]], [[S34552]], [[S34550]], [[S34250]], [[S1125]], [[S32865]], [[S33801]], [[S34101]], [[S0316]], [[S2303]]; INDEX rows S34250-S34256; `ledger/TEMPLATE.md`.
- Memory notes on round 21 (R5 move, CZ-linked Bell pairs, Kerdock obstruction to pairwise data) and round 52.

## 1 Claims

### 1.0 Conventions

A *stabilizer function* on a flat is a nonzero multiple of $\mathbf 1_A(x)\,i^{L(x)}(-1)^{q(x)}$ ($A$ affine, $L$ linear read in $\{0,1\}$, $q$ quadratic); stabilizer states are exactly these. For a term $t$: $A_t$ its support, $V_t$ its direction space, $d_t=\dim A_t$. For two terms $t,u$ with $F_{tu}=A_t\cap A_u\ne\emptyset$: $\psi_{tu}=u/t$ on $F_{tu}$, a phase function; $\mathrm{Inv}\,\psi=\{v\in V_F:\psi(y+v)=\psi(y)\ \forall y\in F\}$ ([[S34250]]). For a phase function $\psi$ on a flat $F=y_0+V$, $D_v\psi(y_0+w)=\psi(y_0+w+v)/\psi(y_0+w)=\kappa_v(-1)^{\beta(v,w)}$ with $\beta$ symmetric bilinear on $V$ (for $\psi=\kappa i^{L}(-1)^q$: $\beta(v,w)=B_q(v,w)+L(v)L(w)$, $\kappa_v=i^{L(v)}(-1)^{q(v)}$; [[S34250]] Description). $\mathrm{rad}\,\psi=\mathrm{rad}\,\beta$.

**R5 partner.** $u\ne t$ is an *R5 partner* of $t$ if some Hermitian (signed) Pauli operator $Q$ with $X$-part of weight $\ge3$ satisfies $Qt=t$, $Qu=u$. By [[S34250]](a) the $X$-parts of common signed stabilizers of $t,u$ are exactly $\mathrm{Inv}\,\psi_{tu}$.

$\gamma(a,b)=\chi(W_a\otimes W_b)$ with blocks $B_1$ ($|B_1|=a$), $B_2$ ($|B_2|=b$); $W_0=0$. A *decomposition* of $\phi$ is a finite set $T$ of pairwise non-proportional stabilizer states and coefficients $c_t\ne0$ with $\sum_tc_tt=\phi$; $K=|T|$. $\mathcal B(s)=2^{12\sqrt{s\log_2(2s)}}$.

### 1.1 Lemma 1 (subspaces of dimension 3 contain weight 3; PROVED)

Every linear subspace $U\subseteq\mathbb F_2^n$ with $\dim U\ge3$ contains a vector of weight $\ge3$. Hence if $\dim\mathrm{Inv}\,\psi_{tu}\ge3$ then $u$ is an R5 partner of $t$; equivalently, **if $u$ is not an R5 partner of $t$ then $\dim\mathrm{Inv}\,\psi_{tu}\le2$.**

Proof. Take a 3-dimensional $U'\subseteq U$ and let $m$ be the number of coordinates on which some vector of $U'$ is nonzero. Each such coordinate is $1$ on exactly half of $U'$, so $\sum_{v\in U'}|v|=4m$. If all nonzero $v\in U'$ had weight $\le2$, then $4m\le14$, $m\le3$; but a 3-dimensional subspace supported on $\le3$ coordinates is $\mathbb F_2^3$ on them and contains $111$. Second sentence: [[S34250]](a). $\square$

### 1.2 Lemma 2 (the R5 move; PROVED, the $\delta_{n,2}$ case is [[S33801]]; card S35821 with Lemma 1)

Let $Q$ be a Hermitian Pauli operator with $X$-part $v$, $\lambda\in\{\pm1\}$, $T_{Q,\lambda}=\{t\in T:Qt=\lambda t\}$.
(a) If $T$ spans $\delta_{n,2}$ and $|v|\ge3$, then $|T|\ge|T_{Q,\lambda}|+\chi(D^{n-3}_2)$.
(b) If $T$ spans $W_a\otimes W_b$ and $|v\cap B_2|\ge2$, then $|T|\ge|T_{Q,\lambda}|+\gamma(a,b-2)$ (symmetrically for $B_1$). If $|v|\ge3$ then $|v\cap B_j|\ge2$ for some $j$.
So an R5 pair in a decomposition of $W_a\otimes W_b$ gives $|T|\ge2+\min(\gamma(a-2,b),\gamma(a,b-2))$ (only the block with $|v\cap B_j|\ge2$ shrinks).

Proof. $\Pi=\frac12(I-\lambda Q)$ kills $T_{Q,\lambda}$ and maps every other term to a stabilizer state or $0$. (b) Pick $S'\subseteq v\cap B_2$, $|S'|=2$. $Q(W_a\otimes W_b)$ is supported on $\{e_i+e_j+v\}$ ($i\in B_1$, $j\in B_2$), whose restriction to $S'$ is $(e_j)_{S'}+\mathbf 1_{S'}\ne0$. So $\langle0_{S'}|\Pi(W_a\otimes W_b)=\frac12W_a\otimes W_{b-2}$, and $\langle0_{S'}|$ maps stabilizer states to stabilizer states or $0$: the images of $T\setminus T_{Q,\lambda}$ span $W_a\otimes W_{b-2}$. (a) is the same with $|S'|=3$, $S'\subseteq v$: $(y+v)_{S'}=y_{S'}+\mathbf 1_{S'}\ne0$ for $|y|=2$, and $\langle0_{S'}|\delta_{n,2}=\delta_{n-3,2}$. The last clause: $|v|\ge3$ over two blocks. For an R5 pair take $Q$ the common signed stabilizer, $\lambda=1$. $\square$

### 1.3 Lemma 3 (restriction, radical, Fourier support; PROVED; card S35820)

Let $\psi$ be a phase function on a flat $F=y_0+V$.
(a) If $W\subseteq F$ is a subflat of codimension $c$ (in $F$), then $\dim\mathrm{Inv}(\psi|_W)\le\dim\mathrm{Inv}\,\psi+c$.
(b) $v\mapsto\kappa_v$ is a homomorphism $\mathrm{rad}\,\psi\to\{\pm1\}$ with kernel $\mathrm{Inv}\,\psi$; so $\dim\mathrm{rad}\,\psi\le\dim\mathrm{Inv}\,\psi+1$.
(c) Let $W\cong\mathbb F_2^{D}$ by an affine bijection, $P\subseteq W$ a subflat and $g=\psi\mathbf 1_P$ with $\psi$ a phase function on $P$. Its Walsh transform $\hat g(\xi)=\sum_zg(z)(-1)^{\xi\cdot z}$ is a stabilizer function supported on a coset of $(\mathrm{rad}\,\psi)^\perp$, i.e. on a flat of codimension $\dim\mathrm{rad}\,\psi$ in $\mathbb F_2^D$.
(d) ([[S35611]] route file, Lemma 1.1(c)) A stabilizer function on $\mathbb F_2^D$ whose support has codimension $c$ is a linear combination of $2^c$ full-support $\mathbb Z_4$-quadratic phases $i^{m\cdot z+2q(z)}$.

Proof. (a) Choose $y_0\in W$, $W=y_0+V_W$. For $v\in\mathrm{Inv}(\psi|_W)$: $D_v\psi(y_0+w)=1$ for $w\in V_W$, so $\kappa_v=1$ and $\beta(v,\cdot)$ vanishes on $V_W$. The linear map $\mathrm{Inv}(\psi|_W)\to(V/V_W)^*$, $v\mapsto\beta(v,\cdot)$, has a kernel of codimension $\le c$; on the kernel $D_v\psi\equiv\kappa_v=1$ on all of $F$, so the kernel lies in $\mathrm{Inv}\,\psi$. (b) For $u,v\in\mathrm{rad}$, $D_{u+v}\psi(y)=D_u\psi(y+v)D_v\psi(y)=\kappa_u\kappa_v$; a homomorphism from an elementary abelian 2-group has values $\pm1$; $v\in\mathrm{Inv}$ iff $v\in\mathrm{rad}$ and $\kappa_v=1$ (if $D_v\psi\equiv1$ then $\beta(v,\cdot)\equiv0$). (c) $H^{\otimes D}$ is Clifford, so $\hat g=2^{D/2}H^{\otimes D}g$ is a stabilizer function. With $P=p+V_P$ and $\psi'(w)=\psi(p+w)(-1)^{\xi\cdot w}$ (same $\beta$, $\kappa'_v=\kappa_v(-1)^{\xi\cdot v}$):
$|\hat g(\xi)|^2=\sum_{v,w\in V_P}D_v\psi'(w)=\sum_v\kappa'_v\sum_w(-1)^{\beta(v,w)}=2^{\dim P}\sum_{v\in\mathrm{rad}}\kappa_v(-1)^{\xi\cdot v}$, which is $2^{\dim P}|\mathrm{rad}|$ if $(-1)^{\xi\cdot v}=\kappa_v$ on $\mathrm{rad}$ and $0$ otherwise. By (b) some $\xi_0$ satisfies the condition, and the set of solutions is $\xi_0+(\mathrm{rad})^\perp$. (d) In affine coordinates $z=(u,w)$ with support $\{w=0\}$ ($w\in\mathbb F_2^c$), the function is $\kappa i^{a\cdot u+2q(u)}\mathbf 1_{w=0}=\kappa2^{-c}\sum_{b\in\mathbb F_2^c}i^{a\cdot u+2q(u)+2b\cdot w}$; affine coordinate changes preserve the class of $\mathbb Z_4$-quadratic phases. $\square$

Reading. A piece that is *not aligned* with the reference phase (small $\mathrm{Inv}$, hence small radical) has a Walsh transform of almost full support. The aligned pieces of round 53 (staircase steps, padding halves: $\psi$ constant on the piece, $\mathrm{rad}=V_P$) are exactly the ones whose transform is concentrated. Uncertainty ([[S2303]]) was blocked on faces by sparse aligned traces; after the transform, non-aligned traces are dense and the obstruction disappears.

### 1.4 Theorem 4 (no lonely high-dimensional terms; PROVED, NORM-BASED via [[S2303]]; card S35822)

Let $T$ be a decomposition of a vector $\phi$ with $K$ terms, $t\in T$, and $W\subseteq A_t$ a nonempty subflat of codimension $c$ in $A_t$ with $\phi|_W\equiv0$. If $t$ has no R5 partner in $T$, then
$$\dim W\ \le\ 12\sqrt{s\log_2(2s)},\qquad s=2^{c+3}(K-1).$$
In particular:
(a) for $\phi=\delta_{n,2}$, every term with $d_t\ge3$ and no R5 partner has $d_t\le D_2(K):=3+12\sqrt{64K\log_2(128K)}$;
(b) for $\phi=W_a\otimes W_b$, every term with $d_t\ge3$ and no R5 partner has $d_t\le D_W(K):=2+12\sqrt{32K\log_2(64K)}$.

Proof. Write $t=\kappa_t\,i^{L_t}(-1)^{q_t}$ on $A_t$; it vanishes nowhere on $W$. For $x\in W$, $0=\phi(x)=\sum_uc_uu(x)$; dividing by $t(x)$,
$$c_t+\sum_{u\ne t}c_u\,g_u(x)=0\quad(x\in W),\qquad g_u=\psi_{tu}\mathbf 1_{P_u},\ \ P_u=A_u\cap W=F_{tu}\cap W .$$
(Terms with $P_u=\emptyset$ contribute $0$; $K\ge2$ since $c_t\ne0$.) $W$ is cut out of $A_t$ by $c$ affine equations, so $P_u$ has codimension $\le c$ in $F_{tu}$. As $u$ is not an R5 partner, $\dim\mathrm{Inv}\,\psi_{tu}\le2$ (Lemma 1); by Lemma 3(a) $\dim\mathrm{Inv}(\psi_{tu}|_{P_u})\le2+c$, and by Lemma 3(b) $\dim\mathrm{rad}(\psi_{tu}|_{P_u})\le3+c$.
Identify $W\cong\mathbb F_2^D$, $D=\dim W$, affinely, and take Walsh transforms: the constant $c_t$ becomes $c_t2^D\delta_0$, and by Lemma 3(c) each $\hat g_u$ is a stabilizer function supported on a flat of codimension $\le3+c$. By Lemma 3(d) each $\hat g_u$ is a combination of $\le2^{3+c}$ full-support $\mathbb Z_4$-quadratic phases. Hence
$$\delta_0=-\frac1{c_t2^D}\sum_{u\ne t}c_u\hat g_u$$
is a nonzero combination of at most $s=2^{c+3}(K-1)$ full-support $\mathbb Z_4$-quadratic phases on $\mathbb F_2^D$, and [[S2303]](2) gives $1=|\mathrm{supp}\,\delta_0|\ge2^D/\mathcal B(s)$, i.e. $D\le12\sqrt{s\log_2(2s)}$.
(a) An information set $I$ of $A_t$ ($|I|=d_t$, projection $A_t\to\mathbb F_2^I$ bijective) contains a 3-set $\tau$; $W=A_t\cap\{x_\tau=\mathbf 1\}$ has codimension $3$ in $A_t$, and its points have weight $\ge3$, so $\delta_{n,2}|_W=0$. Then $d_t-3\le12\sqrt{64(K-1)\log_2(128(K-1))}$, and the right side increases in $K$. (b) Since $d_t\ge3$, some block holds two coordinates $\{c_1,c_2\}\subseteq I$; on $W=A_t\cap\{x_{c_1}=x_{c_2}=1\}$ (codimension $2$) every point has weight $\ge2$ in that block, so $(W_a\otimes W_b)|_W=0$. $\square$

**Corollary 4.1 (PROVED).** In every decomposition of $\delta_{n,2}$ (resp. $W_a\otimes W_b$) with $K$ terms, every term of dimension $>D_2(K)$ (resp. $>D_W(K)$) has an R5 partner.

Remarks. (i) Only exact vanishing on one face of $t$ and pairwise invariance data of the pairs $(t,u)$ are used; the uncertainty principle supplies the non-pairwise part, as round 21 said a proof must. (ii) Nothing in the proof uses the junk on $E^{(2)}$ beyond its vanishing on the face, so the sieve and the factor 2 of the brief are avoided; the S-twisted (sieve) alternative of [[S34552]](b) does not arise because a genuine decomposition vanishes on all of the face, not only on its mod-4 class. (iii) The same proof gives, for any bound $r$ on $\dim\mathrm{Inv}\,\psi_{tu}$ over the partners $u$ of $t$, $\dim W\le12\sqrt{s\log_2 2s}$ with $s=2^{c+r+1}(K-1)$.

### 1.5 Lemma 5 (block reach, the $k=2$ case of S35500; PROVED)

If $T$ spans $W_a\otimes W_b$ with $a,b\ge1$, then $\sum_{t\in T}(d_t+1)\ge\max(a\lceil b/2\rceil,\,b\lceil a/2\rceil)$; if $T$ spans $\delta_{n,2}$, then $\sum_t(d_t+1)\ge\lfloor n/2\rfloor\lceil\frac12\lceil n/2\rceil\rceil$. Also $\gamma(a,b)\ge\lceil\max(a,b)/2\rceil$.

Proof. For $i\in B_1$, $\langle e_i|_{B_1}(W_a\otimes W_b)=W_b$, and the nonzero $\langle e_i|_{B_1}t$ are stabilizer states, so at least $\chi(W_b)=\lceil b/2\rceil$ terms ([[S0030]]) have a point $x\in A_t$ with $x_{B_1}=e_i$. The projection of $A_t$ to $\mathbb F_2^{B_1}$ is a flat of dimension $\le d_t$, and the points $e_i$ are affinely independent, so each $t$ serves at most $d_t+1$ indices $i$. Summing over $i$ gives $a\lceil b/2\rceil$; symmetrically. For $\delta_{n,2}$ split $[n]=B_1\sqcup B_2$ with $|B_1|=\lfloor n/2\rfloor$: $\langle e_i|_{B_1}\delta_{n,2}=W_{|B_2|}$ (exactly one $1$ in $B_1$, so the other lies in $B_2$), and the same count applies. The last claim: restrict $B_2$ to $e_1$. $\square$

### 1.6 Theorem 6 (R2: the second layer is above slope one half; PROVED, NORM-BASED; card S35823)

Let $E(m)=9+36\sqrt{48\,m\log_2(96m)}$. For all integers $1\le a,b\le m$,
$$\gamma(a,b)\ \ge\ \tfrac12\max(a,b)+\min(a,b)-E(m).$$
Consequently $\gamma(m,m)\ge\frac32m-E(m)$, and since $\frac12(I-Z_{B_1})\delta_{n,2}=W_{\lfloor n/2\rfloor}\otimes W_{\lceil n/2\rceil}$,
$$\chi(D^n_2)\ \ge\ \gamma(\lfloor n/2\rfloor,\lceil n/2\rceil)\ \ge\ \tfrac12\lceil n/2\rceil+\lfloor n/2\rfloor-E(n)\ =\ \tfrac34n-O(\sqrt{n\log n}).$$
So $\liminf_n\chi(D^n_2)/n\ge\frac34$ (R2 with $\epsilon=\frac14$) and $\liminf_m\gamma(m,m)/m\ge\frac32$.

Proof. Put $\Phi(a,b)=\frac12\max+\min-E$ ($E=E(m)$ fixed) and induct on $a+b$. If $\min(a,b)\le E$ then $\Phi\le\frac12\max\le\gamma(a,b)$ by Lemma 5. Let $\min(a,b)>E$ (so $\min\ge4$) and let $T$ be an optimal decomposition, $K=\gamma(a,b)$; suppose $K<\Phi(a,b)\le\frac32\max(a,b)$.
*An R5 pair exists.* Write $M=\max(a,b)$, $\mu=\min(a,b)$. If every term had $d_t\le D_W(K)$, Lemma 5 would give $M\lceil\mu/2\rceil\le K(D_W(K)+1)$. But $K<\frac32M$ and $D_W$ is increasing, so $K(D_W(K)+1)<\frac32M\big(3+12\sqrt{48M\log_2(96M)}\big)\le\frac12M\mu$ because $\mu>E(m)\ge9+36\sqrt{48M\log_2(96M)}$. So some term has $d_t>D_W(K)\ge3$, and by Corollary 4.1 it has an R5 partner.
*The move.* By Lemma 2(b), $K\ge2+\gamma(a',b')$ with $(a',b')\in\{(a-2,b),(a,b-2)\}$, both entries $\ge\mu-2\ge1$. By induction $\gamma(a',b')\ge\Phi(a',b')$. Say $a\ge b$. Then $\Phi(a,b-2)=\Phi(a,b)-2$; $\Phi(a-2,b)=\Phi(a,b)-1$ if $a-2\ge b$; and if $a-2<b\le a$, $\Phi(a-2,b)=\frac b2+a-2-E\ge\Phi(a,b)-2$. In all cases $K\ge\Phi(a,b)$, a contradiction. $\square$

**Corollary 6.1 (direct form at layer 2; PROVED).** Let $g(m)=\min\{K\ge1:K(D_2(K)+1)\ge\frac{m^2-1}8\}$ ($g(m)=\Omega(m^{4/3}/\log^{1/3}m)$) and $m_0$ with $g(m)\ge\frac23m$ for $m\ge m_0$. Every decomposition of $\delta_{n,2}$ has $\ge\frac23(n-m_0)$ terms. Proof: let $T_0=T$. While $|T_j|<g(n-3j)$ and $n-3j\ge3$, Lemma 5 gives a term of $T_j$ of dimension $>D_2(|T_j|)$, Corollary 4.1(a) an R5 pair, and Lemma 2(a) (its proof) a spanning set $T_{j+1}$ of $\delta_{n-3j-3,2}$ with $|T_{j+1}|\le|T_j|-2$. At the stop, $|T|\ge2j+|T_j|$, which is $\ge2j+g(n-3j)\ge\frac23n$ if $n-3j\ge m_0$, and $\ge2j\ge\frac23(n-m_0)$ otherwise. No optimality is used. Theorem 6 is stronger.

Sizes. $E(m)<m$ needs $m\gtrsim2\cdot10^6$, so Theorem 6 says nothing at small $n$ (consistent with $\gamma(4,4)=4$, $\gamma(3,6)\le5$ of round 21); it is an asymptotic slope statement. The previous best was $\chi(D^n_2)\ge\lfloor n/2\rfloor+1$ (S32860).

### 1.7 Tests against the known adversaries (PROVED)

1. **Staircase** ([[S35655]], lift $s=\tilde s-\sum_{j\le r}\tilde s\mathbf 1_{F'_j}$). The ratio $\tilde s\mathbf 1_{F'_j}/\tilde s$ is constant on $F'_j$, so $\mathrm{Inv}=V_{F'_j}$, of dimension $d+j-1$: every piece with $d+j-1\ge3$ is an R5 partner of $\tilde s$, and a signed stabilizer of $\tilde s$ with $X$-part $v\in V_{F'_j}$ also stabilizes every piece $j'\ge j$ (translation by $v$ preserves $\mathbf 1_{F'_{j'}}$). So staircases are exactly the R5-loaded case: Theorem 4 does not apply to them and Lemma 2 kills a whole tail of the staircase at once. In Fourier terms the pieces have radical $V_{F'_j}$ and transform to cosets of codimension $d+j-1$, the opposite of Lemma 3's spread case. This is why the face lever of round 53 stopped at sparse traces: they are aligned traces.
2. **Padding** ($\phi_\ell-\phi_\ell\mathbf 1_{x_1=0}-\phi_\ell\mathbf 1_{x_1=1}$, [[S35650]]): both halves are proportional to $\phi_\ell$ on their supports, hence R5 partners of it ($\dim\mathrm{Inv}=n-2$). Theorem 6 works with optimal decompositions, Corollary 6.1 with arbitrary ones; padding is absorbed by the move in both.
3. **CZ-linked Bell pairs** (round 21's tight configuration for the weighted relaxations). For a perfect matching $\{a_ib_i\}$ and a graph $G$ on the pairs, $t_G$ is supported on $A=\{x_{a_i}=x_{b_i}\ \forall i\}$ ($\dim n/2$) with phase $(-1)^{\sum_{ij\in G}y_iy_j}$, $y_i=x_{a_i}$. For $t_G,t_{G'}$ on the same matching, $\beta$ is the adjacency form of $G+G'$ and $\mathrm{Inv}\subseteq\ker(G+G')$. A Kerdock family (pairwise sums nonsingular, $n/2$ even) is therefore pairwise R5-free, all of dimension $n/2$. Theorem 4 says such a term can occur in a decomposition of $\delta_{n,2}$ with $K$ terms only if $n/2\le D_2(K)$, i.e. $K=\Omega(n^2/\log n)$, or if it has an R5 partner elsewhere in the decomposition. The weighted relaxations are pairwise and cannot see this; the face identity divided by $t_G$ is a non-pairwise statement that [[S2303]] decides.
4. **Round-53 caps** ([[S35662]]: phases on Odd plus the halves $\mathrm{Odd}\cap\{x_i=1\}$; [[S35613]]: copies of Odd plus random staircases). Each half is aligned with each phase along $\ker\ell\cap V$ ($\dim\ge n-3$), so these configurations are R5-loaded throughout; they pass every support inequality, but the move (Lemma 2) does not care about supports.
5. **$W_m$ itself** (sanity). For an optimal decomposition of $W_m$, [[S33801]] at $k=1$ forbids two terms sharing a signed Pauli of $X$-weight $\ge2$; Theorem 4 (face $\{x_a=x_b=1\}$, codimension 2) then bounds all dimensions by $O(\sqrt{m\log m})$, consistent with the pairings and $W_4$-blocks (dimensions $1$ and $3$). The W law is the base case of Theorem 6, not a consequence of it.

### 1.8 Higher layers (SKETCH; not carded)

For $k\ge2$ and blocks of sizes $a_1\ge\dots\ge a_k\ge1$, $\gamma_k(a)=\chi(W_{a_1}\otimes\cdots\otimes W_{a_k})$, the same scheme should give $\gamma_k(a)\ge\frac12a_1+\sum_{j\ge2}a_j-O(\sqrt{m\log m})$, hence $\chi(D^n_k)\ge\gamma_k(\lfloor n/k\rfloor,\dots)\ge(1-\frac1{2k})n-o(n)$ (the projection $\prod_{j<k}\frac12(I-Z_{B_j})$ sends $\delta_{n,k}$ to the block product). Changes to the proofs: (i) Lemma 2: if $|v|\ge3$ and every block weight is $\le1$, some block weight is odd, and $\frac12(I-Z_{B_j})\frac12(I-\lambda Q)$ gives $|T|\ge|T_{Q,\lambda}|+\gamma_k(a)$, impossible in an optimal decomposition; otherwise restrict two coordinates of a block with $|v\cap B_j|\ge2$. (ii) Theorem 4: for $d_t\ge k+1$ an information set has two coordinates in one block (face of codimension 2). (iii) Lemma 5: S35500(b) with $P_{k-1}(A)\le(\frac{d+k-1}{k-1})^{k-1}$, so the R5-free threshold is $K^{(k+1)/2}\gtrsim\prod_ja_j/\mathrm{polylog}$, superlinear once the two smallest blocks exceed $C\sqrt{m\log m}$. (iv) Induction: when the smallest block is below the threshold, restrict it to $e_1$ and use the $(k-1)$-block bound. At $k=3$: $\chi(D^n_3)\ge\frac56n-o(n)$, against $\lceil n/2\rceil$ known ([[S33280]]). I have not written the $k\ge3$ induction in full; label SKETCH.

### 1.9 Toward $\chi/n\to\infty$: bounded-multiplicity alignment (OPEN statement, PROVED reduction; cards S35824, S35825)

The slope $\frac34$ is the ceiling of the mechanism "one guaranteed pair per move": Lemma 2 kills only the terms stabilized by **one** Pauli, and Corollary 4.1 guarantees two. A Pauli stabilizing $r+2$ terms would give $r+2$ per two coordinates.

**BM (OPEN, S35824).** There are $\delta>0$ and constants $C_r$ ($r\ge0$) such that: if $T$ is a finite set of $K\ge2$ stabilizer states, $t\in T$, $\phi=\sum_{u\in T}c_uu$ with $c_t\ne0$, $W\subseteq A_t$ a subflat of codimension $\le3$ in $A_t$ with $\phi|_W\equiv0$, and every Hermitian Pauli $Q$ with $X$-part of weight $\ge3$ and $Qt=t$ satisfies $|\{u\in T:Qu=u\}|\le r+1$, then $\dim W\le C_rK^{1-\delta}$.

$r=0$ holds with exponent $\frac12+o(1)$ (Theorem 4). **Reduction (S35825; PROVED).** (a) If BM holds, then for every $r$, $\gamma(a,b)\ge\frac12\max+\frac{r+2}2\min-E_r(m)$ with $E_r(m)=O_r(m^{1-\delta})$, so $\gamma(m,m)/m\to\infty$ and $\chi(D^n_2)/n\to\infty$. (b) If moreover $C_r\le C(r+1)^A$, then $\chi(D^n_2)\ge n^{1+\epsilon}$ for large $n$ and every $\epsilon<\delta/(A+3)$, which is [[S1125]].

Proof. (a) As in Theorem 6 with $\Phi_r=\frac12\max+\frac{r+2}2\min-E_r$. If $K=\gamma(a,b)<\Phi_r\le\frac{r+3}2M$ and every term had $d_t\le C_rK^{1-\delta}+2$, Lemma 5 would give $\frac12M\mu\le K(C_rK^{1-\delta}+3)\le C'_rM^{2-\delta}$, false when $\mu>E_r:=2C'_rm^{1-\delta}+4$. So a term has $d_t>C_rK^{1-\delta}+2$; on its face $W$ (codimension 2, Theorem 4(b)) BM's conclusion fails, so some $Q$ with $Qt=t$ stabilizes $r+2$ terms, and Lemma 2(b) gives $K\ge r+2+\gamma(a',b')$. The step check: shrinking the smaller block lowers $\Phi_r$ by $r+2$; shrinking the larger by $1$ if it stays larger, and if $b\le a<b+2$ by $(r+2)-\frac{r+1}2(a-b)\le r+2$. Base $\mu\le E_r$: $\Phi_r\le\frac12M$. (b) With $C_r\le C(r+1)^A$, $C'_r=O((r+3)^{A+2})$ and $E_r=O(r^{A+2}m^{1-\delta})$; take $r=\lfloor m^{\delta/(A+3)}\rfloor$: $\frac{r+2}2m-E_r\ge\frac r4m$ for large $m$, so $\gamma(m,m)\ge\frac14m^{1+\delta/(A+3)}$. $\square$

Not a restatement of the target: BM is a statement about arbitrary vanishing combinations on a flat inside one support, with no Dicke target and no global size; the target does not imply it. Calibration: staircases of length $L$ violate its hypothesis for $L\ge r+4$ (a signed stabilizer of $\tilde s$ whose $X$-part is a weight-$\ge3$ vector of $\mathrm{span}(w_1,w_2,w_3)$, Lemma 1, stabilizes $\tilde s$ and the $L-3$ steps after the third) and satisfy its conclusion for shorter $L$ (cut form, [[S35660]](ii), $\dim W\le L+O(1)$); spreads $\mathbf 1_{\mathbb F_2^d}=\sum_j\mathbf 1_{U_j}-2^{d/2}\delta_0$ have multiplicity $1$ and $K\approx2^{d/2}$, far inside BM. A counterexample needs polynomially many pieces, each aligned with $t$ along a subspace of dimension $\gtrsim\log K$ (by Theorem 4 remark (iii), pieces with $\dim\mathrm{Inv}=O(1)$ are harmless) but no Pauli shared by more than $r+2$ terms.

## 2 Obstruction

**Answer to the task.** Exact cancellation does force the structure the brief asked for, and it converts into a counting gain. On the face $W=A_t\cap\{x_\tau=\mathbf 1\}$ of any term the decomposition vanishes exactly; dividing by $t$, the other terms become pieces $\psi_{tu}\mathbf 1_{A_u\cap W}$. A piece not aligned with $t$ (no common signed Pauli of $X$-weight $\ge3$) has radical of dimension $\le6$ (Lemmas 1, 3), so its Walsh transform has support of codimension $\le6$; the transformed identity writes $\delta_0$ through $\le64K$ full-support phases, and [[S2303]] caps $\dim W$ by $O(\sqrt{K\log K})$ (Theorem 4). Linear-size decompositions must contain terms of dimension $\Omega(n)$ (Lemma 5), so they contain R5 pairs, and the projection $\frac12(I-Q)$ plus a two-coordinate restriction kills both terms of the pair while removing two coordinates of one block of $W_a\otimes W_b$ (Lemma 2). The induction gives $\gamma(a,b)\ge\frac12\max+\min-O(\sqrt{m\log m})$ and **$\chi(D^n_2)\ge\frac34n-O(\sqrt{n\log n})$** (Theorem 6). Aligned partners do share non-diagonal Paulis ([[S34250]](a) plus Lemma 1); the shared symmetry is used through the Pauli projection rather than an eigenspace restriction.

**Where it stops.** Each move kills only the terms stabilized by one Pauli, and only two are guaranteed. So the mechanism caps at slope $\frac34$ for $D^n_2$ ($\frac32$ for $\gamma(m,m)$): one term per coordinate removed from the smaller block, and the larger block is paid only by the W law.

**Smallest precise open statement found: BM (S35824).** A term $t$ of a vanishing combination whose signed $X$-weight-$\ge3$ stabilizers are each shared with at most $r$ other terms has faces of dimension $\le C_rK^{1-\delta}$. It gives $\chi(D^n_2)/n\to\infty$ (fixed $r$), and $\chi(D^n_2)\ge n^{1+\epsilon}$ ([[S1125]]) if $C_r$ is polynomial in $r$ (S35825). It is not a restatement: it is local (one support, one flat, any vanishing combination), has no Dicke target, and the target does not imply it. Its $r=0$ case is Theorem 4; what is missing is the treatment of pieces aligned with $t$ along subspaces of dimension $\gtrsim\log K$ in general position (each Pauli in few of them), which are invisible to both frames: concentrated in the Fourier frame, partial in the computational frame.

**What a referee should check first.** Lemma 3(c) (the Walsh transform of a phase on a subflat lives on a coset of $(\mathrm{rad})^\perp$) and its use with [[S2303]](2) in Theorem 4; Lemma 2(b) (the restriction kills $Q(W_a\otimes W_b)$); the threshold chain for $E(m)$ and the step check in Theorem 6. Inputs: [[S2303]], [[S34250]](a), [[S0030]] (all refereed); [[S33801]], S35500 at $k=2$ and the round-53 Lemma 1.1(c) are reproved here.

Labels. PROVED: Lemmas 1, 2, 3, 5; Theorem 4 and Corollary 4.1 (NORM-BASED); Theorem 6 and Corollary 6.1 (NORM-BASED through Theorem 4); 1.7; reduction S35825. SKETCH: 1.8 (higher layers). OPEN: BM. Nothing 2-adic; no numerics.

## Hand-back

Line 02, `attacks/round54-second-layer/02-exact-cancellation.md`; cards in `cards-02/`, ids S35820-S35825 used, S35826-S35859 free. Pure reasoning, nothing 2-adic.
1. PROVED, NORM-BASED (S35822): a term with no R5 partner (no other term sharing a signed Pauli of $X$-weight $\ge3$) has $d_t\le3+12\sqrt{64K\log_2(128K)}$ in any decomposition of $\delta_{n,2}$, and $d_t\le2+12\sqrt{32K\log_2(64K)}$ for $W_a\otimes W_b$. Proof: divide the exact vanishing on a codimension-3 face by $t$; non-aligned pieces have radical $\le6$, so their Walsh transforms have codimension $\le6$ (S35820); the transformed identity is $\delta_0$ in $\le64K$ full-support phases; [[S2303]](2).
2. PROVED (S35821): R5 move on $W_a\otimes W_b$: a common signed Pauli of $X$-weight $\ge3$ on two terms gives $\gamma(a,b)\ge2+\gamma(a,b-2)$ or $2+\gamma(a-2,b)$ (the $\delta_{n,2}$ form is [[S33801]], losing 3 coordinates).
3. **PROVED, NORM-BASED (S35823): R2.** $\gamma(a,b)\ge\frac12\max+\min-E(m)$, $E(m)=9+36\sqrt{48m\log_2(96m)}$; so $\gamma(m,m)\ge\frac32m-O(\sqrt{m\log m})$ and $\chi(D^n_2)\ge\frac34n-O(\sqrt{n\log n})$: $\liminf\chi(D^n_2)/n\ge\frac34$ (was $\frac12$). Direct form, no blocks, any decomposition: $\ge\frac23n-O(1)$. Asymptotic only ($E(m)<m$ from $m\approx2\cdot10^6$).
4. PROVED (1.7): tests. Staircases, padding and the round-53 caps are R5-loaded (pieces proportional to the big term on their supports), so the move absorbs them. Kerdock families of CZ-linked Bell pairs are pairwise R5-free, and Theorem 4 forces $K=\Omega(n^2/\log n)$ for them, which the pairwise weighted relaxations cannot see.
5. SKETCH (1.8, not carded): the same scheme on block products should give $\chi(D^n_k)\ge(1-\frac1{2k})n-o(n)$, e.g. $\chi(D^n_3)\ge\frac56n-o(n)$; the induction for $k\ge3$ is not written out.
6. OPEN (S35824, BM): bounded-multiplicity alignment: faces of a term whose $X$-weight-$\ge3$ stabilizers are each shared by $\le r$ other terms have dimension $\le C_rK^{1-\delta}$. PROVED reduction (S35825): BM gives $\chi(D^n_2)/n\to\infty$, and with $C_r$ polynomial in $r$ gives [[S1125]]. Checked not a restatement (local, no target).
7. Duplicate checks: Lemma 5 is S35500 at $k=2$; Lemma 3(a) is the lift step in the proof of [[S34253]]; Lemma 2(a) is [[S33801]]. Round 21 reduced slope $\frac23$ to R5-free staircases; Theorem 4 handles the R5-free case through S2303, which postdates round 21. Referee priority: Lemma 3(c) with Theorem 4, then the induction of Theorem 6.
Cards: `cards-02/S35820-non-aligned-pieces-are-fourier-spread.md`, `cards-02/S35821-R5-move-on-W-products.md`, `cards-02/S35822-no-lonely-high-dimensional-terms.md`, `cards-02/S35823-second-layer-slope-three-quarters.md`, `cards-02/S35824-Conj-bounded-multiplicity-alignment.md`, `cards-02/S35825-BM-implies-second-layer-superlinear.md`.

