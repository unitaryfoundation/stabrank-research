# Line 12 (round 57, wave 2): SH$_{\rm abs}$ for $W_a\otimes D^b_2$

Status: DONE. SH$_{\rm abs}$ ([[S37911]]) is NOT proved, and nothing here reaches $n^{2+\epsilon}$ at layer 3. PROVED results:
- (i) Lemma K, the exact kill anatomy of pair maps. The plain map $\langle00|_p$ kills only terms serving slices inside $p$. A Pauli pair map kills a term serving a slice outside $p$ only if $X(Q)$ is a support direction of that term. For every optimal $T$ and pair map, kills $=$ increment $-$ excess of the image.
- (ii) Prop L: SH$_{\rm abs}$ holds at $(a,b)$ as soon as some optimal decomposition is slice-light ($u_t\le2$ for all $t$, $a$ even), or is a product decomposition with linearly independent $A$-parts.
- (iii) Prop R, cap on the slice idea: a slice decomposition sees only Paulis that are diagonal on $A$. So the second-layer structure of the slices yields $R$-side moves. These pay $\lceil a/2\rceil$ junk per stage and need a layer-2 absolute sharing law even on product decompositions.
- (iv) Prop A, cap on averaging over pairs: it forces at most about $\kappa^2/K$ candidate terms at any pair, enough only if $\chi(D^b_2)\ge b^{3/2+\epsilon}$. Any kill law of the form $\chi(\Phi)^\theta$, uniform in the second factor, that yields SH$_{\rm abs}$ is a second layer of exponent $>\frac{11}6$.

OPEN, carded: the absolute increment law IL$_{\rm abs}$. It is weaker than SH$_{\rm abs}$ and still gives S0622; both reductions are carded. No Bash, no numerics, nothing 2-adic. Ids S38050–S38056 used, S38057–S38089 free.

## 0 Inputs read

- `00-brief.md`, `00-brief-wave2.md`; `01-product-law.md` and `08-referee-01.md` in full.
- Cards in full: S37911, S37912 (`cards-08/`), [[S37385]], [[S33560]], [[S33590]].
- INDEX rows S33090–S33095, S33284–S33343, S33426–S33591 (in particular [[S33092]] $\chi(D^n_2)\le(n+1)^2/8$, [[S0321]] $\gamma(3,3)=3$, [[S33313]], [[S33532]], [[S33533]], [[S33561]]).
- Not read: other wave-2 lines (10, 11, 13); S0373 card file (used as quoted in S33560: slices of a stabilizer state are Pauli-related).

## 1 Claims

### 1.0 Notation

$\Phi\ne0$ on a register $R$ of $b$ qubits; $\kappa=\chi(\Phi)$; $\phi=W_a\otimes\Phi$ on $A\cup R$; $K_j=\chi(W_j\otimes\Phi)$; $g=c_0b^{1+\epsilon}$. For a stabilizer state $t$ on $A\cup R$:
- support $A_t=a_t+V_t$, and $A$-flat $F_t=\pi_A(A_t)$ of dimension $\pi_t$;
- unit set $U_t=\{k:e_k\in F_t\}$, $u_t=|U_t|\le\pi_t+1$ (distinct units are affinely independent);
- slice rows $r_{t,x}=\langle x|_At$, and $T_k=\{t\in T:k\in U_t\}$;
- $t$ is *heavy* if $u_t\ge3$; then $F_t$ contains the weight-3 point $e_k+e_l+e_m$ for any three of its units, where $\phi=0$.

A pair map at $p=\{k,l\}\subseteq A$ is $\langle00|_p$ (*plain*) or $M_{Q,\lambda}=\langle00|_p\frac12(I-\lambda Q)$ with $\lambda=\pm1$ and $Q$ a Hermitian Pauli with $v=X(Q)\ni k,l$. Its kill set is $T_M=\{t:Mt=0\}$. By [[S37661]](a), $|T|\ge|T_M|+K_{a-2}$.

### 1.1 Lemma K: the kill anatomy of pair maps (PROVED; card S38050)

**Lemma K.** Let $\phi$ vanish on $Y_A=\{|x_A|\ge2\}$, $t$ a stabilizer state on $A\cup R$, $p=\{k,l\}\subseteq A$.
(a) $\langle00|_pt=0$ iff the image of $F_t$ under $x\mapsto(x_k,x_l)$ misses $00$. Then $U_t\subseteq p$, and if $U_t=p$ then $x_k+x_l\equiv1$ on $F_t$.
(b) Let $M=M_{Q,\lambda}$ and $v=X(Q)$.
- If $v\notin V_t$: $Mt=0$ iff the image of $F_t$ lies in $\{01,10\}$, so $t$ is also killed by the plain map.
- If $v\in V_t$: $Qt=\gamma(-1)^{\ell}t$ on $A_t$, with $\gamma\in\{\pm1,\pm i\}$ and $\ell$ affine on $A_t$. Then $Mt=0$ iff the set $H=\{x\in A_t:\lambda\gamma(-1)^{\ell(x)}\ne1\}$ misses $\{x_p=00\}$. Here $H$ is empty (exactly when $\lambda Q\in\mathrm{stab}(t)$), an affine hyperplane of $A_t$, or all of $A_t$.
(c) A term with a unit $e_m\in F_t$, $m\notin p$, is killed by a pair map only if $v\in V_t$; then $F_t=F_t+v_A\ni e_m+v_A$. For every $v\in V_t$ the elements of $\mathrm{stab}(t)$ with $X$-part $v$ form one coset of the diagonal subgroup $\{h\in\mathrm{stab}(t):X(h)=0\}$. In particular every $t$ with $k,l\in U_t$ is killed by $M_{Q,+1}$ for some $Q\in\mathrm{stab}(t)$ with $X_A(Q)=e_k+e_l$.
(d) For $\phi=W_a\otimes\Phi$, every optimal $T$ and every pair map $M$ at $p$:
$$|T_M|=(K_a-K_{a-2})-e(M,T),\qquad e(M,T):=|T\setminus T_M|-K_{a-2}\ge0,$$
where $e(M,T)$ is the excess of the image decomposition $\{Mt:t\notin T_M\}$ of $c\,W_{a-2}\otimes\Phi$.

*Proof.* (a) $\langle00|_pt$ is $t$ restricted to $\{x_p=00\}$ and $t\ne0$ exactly on $A_t$. A unit $e_m$, $m\notin p$, has $x_p=00$. The affine flats of $\mathbb F_2^2$ that contain $10,01$ and miss $00$ reduce to $\{10,01\}$.

(b) $Qt$ is supported on $A_t+v$. If $v\notin V_t$, then $A_t$ and $A_t+v$ are disjoint and $t-\lambda Qt$ is nonzero on their union. As $v_p=11$, $A_t+v$ meets $\{x_p=00\}$ iff $A_t$ meets $\{x_p=11\}$. If $v\in V_t$, write $Q=i^{c}X^vZ^w$; then $(Qt)(x)=i^c(-1)^{w\cdot x}t(x+v)$. For a stabilizer state, $t(x+v)/t(x)$ is a constant times $(-1)^{\text{affine}}$ on $A_t$: its phase is $i^{l\cdot y}(-1)^{q(y)}$ in affine coordinates, and both factors have affine discrete derivatives up to constants. $Q^2=I$ gives $\gamma^2=\pm1$. So $t-\lambda Qt=t\,(1-\lambda\gamma(-1)^{\ell})$ is supported on $H$. If $\gamma=\pm i$, then $H=A_t$; since $A_t$ is $v$-invariant, this case reduces to the first.

(c) If $e_m\in F_t$ with $m\notin p$, then $A_t$ meets $\{x_p=00\}$, so the first case of (b) is excluded. The $X$-parts of $\mathrm{stab}(t)$ are exactly $V_t$, and the fibres are cosets of the diagonal subgroup. If $k,l\in U_t$ then $e_k+e_l\in\mathrm{dir}F_t=\pi_A(V_t)$; take $v\in V_t$ over it and $Q$ in its fibre.

(d) $K_a=|T|=|T_M|+|T\setminus T_M|$, and the survivors' images span $c\,W_{a-2}\otimes\Phi$ ([[S37661]](a)). $\square$

*Reading.*
- **Plain kills are pair-local.** A term killed by $\langle00|_p$ serves only slices in $p$; for $U_t=p$ it is a twisted pair term on the line $x_k+x_l=1$.
- **Every other kill is a sharing kill along a support direction.** The term contains the translation $v$ in $V_t$. For $v_A=e_k+e_l$ and a fixed $\lambda$, the terms killed in the main case ($H=\emptyset$) share the stabilizer element $\lambda Q$.
- Call the fibre $C_t(p)=\{Q\in\mathrm{stab}(t):X_A(Q)=e_k+e_l\}$ the *twist class* of $t$ at $p$. Its $R$-part is the Pauli relating the slice rows $r_{t,e_k}$ and $r_{t,e_l}$.
- **What a counterexample to SH$_{\rm abs}$ looks like.** At every pair, fewer than $g$ terms are pair-local. The terms with $k,l\in U_t$ split into more than $w(p)/g$ twist classes (plus half-kills), where $w(p)=\#\{t:p\subseteq U_t\}$.
- **(d) restates SH$_{\rm abs}$ exactly.** It holds at $(a,b)$ iff some optimal $T$ has a pair-map image whose excess is at most $(K_a-K_{a-2})-g$. Equivalently, when SH$_{\rm abs}$ fails while the increment is at least $2g$, every pair-map image of every optimal decomposition is at least half the increment above optimal.

### 1.2 Proposition L: two classes where SH$_{\rm abs}$ holds outright (PROVED; card S38051)

**Proposition L.** Let $\phi=W_a\otimes\Phi$, $a\ge2$, $\kappa=\chi(\Phi)$.
(a) Every decomposition $T$ of $\phi$ with $u_t\le2$ for all $t$ has $|T|\ge a\kappa/2$. Suppose some *optimal* decomposition has $u_t\le2$ for all $t$.
- If $a$ is even, then $K_a=\frac a2\kappa$. The pair-product decomposition $\{(|e_{2j-1}\rangle+|e_{2j}\rangle)\otimes s_i\}$ is then optimal, and $\langle00|_{\{1,2\}}$ kills $\kappa$ of its terms.
- If $a$ is odd, then $K_a-K_{a-2}\ge\kappa/2$.

(b) Suppose an optimal $T$ consists of products $f_t\otimes s_t$ of stabilizer states on $A$ and on $R$, whose distinct $A$-parts $f_1,\dots,f_r$ are linearly independent. Then some pair map kills at least $\kappa$ terms of $T$; it kills every term with one fixed $A$-part $f_j$, and there are at least $\kappa$ of these.

*Proof.* (a) The proof of [[S37661]](b) counts units: the nonzero $\langle e_i|_At$ span $\langle e_i|_A\phi=\Phi$, so $\sum_tu_t\ge a\kappa$, and $2|T|\ge a\kappa$.
- $a$ even: $K_a\le\frac a2\kappa$ by the product of optimal decompositions ([[S0030]]), so equality holds. The terms $(|e_1\rangle+|e_2\rangle)\otimes s_i$ have $F=\{e_1,e_2\}$, whose image at $p=\{1,2\}$ is $\{10,01\}$; Lemma K(a) kills them.
- $a$ odd: $K_{a-2}\le\frac{a-1}2\kappa$.

(b) Group the terms by $A$-part: $\sum_jf_j\otimes h_j=\phi$ with $h_j=\sum_{f_t=f_j}c_ts_t$.
- *Each group is a full copy of $\Phi$.* Functionals $\lambda_j$ dual to the independent $f_j$ give $h_j=\lambda_j(W_a)\Phi$. If $h_j=0$, the terms with $A$-part $f_j$ form a zero-sum subset, which an optimal decomposition does not have. So $h_j=\alpha_j\Phi$ with $\alpha_j\ne0$, and $n_j=\#\{t:f_t=f_j\}\ge\chi(h_j)=\kappa$.
- *The $A$-parts decompose $W_a$.* A functional $\mu$ with $\mu(\Phi)=1$ gives $\sum_j\alpha_jf_j=W_a$.
- *Some group is killed whole.* If some $f_j$ has two units $e_k,e_l$ in its support flat, then $\mathrm{stab}(f_j)$ has an element $Q_A$ with $X(Q_A)=e_k+e_l$. The map $M_{Q_A\otimes I_R,+1}$ at $\{k,l\}$ kills every $f_j\otimes s$, so it kills $n_j\ge\kappa$ terms.
- *Otherwise optimality fails.* Each $f_j$ meets at most one unit, so $r\ge a$ and $|T|\ge a\kappa>\lceil a/2\rceil\kappa\ge K_a$. $\square$

*Reading.*
- At even $a$, a counterexample to SH$_{\rm abs}$ needs a heavy term ($u_t\ge3$, carrying weight-3 junk where $\phi=0$) in every optimal decomposition, and no optimal decomposition may be an independent-part product.
- Neither class is all optimal decompositions, already one layer down: $\gamma(3,3)=3<\chi(W_3)^2$ ([[S0321]]). Product decompositions with dependent parts beat the pair count: $\lambda_0(3)\le\frac56<1$ ([[S33590]](3)).
- So the restrictions in (a) and (b) are real, and the remaining case is exactly line 01's cluster forest: heavy terms with twisted, dependent parts.

### 1.3 Proposition R: slices are blind to twists; $R$-side moves (PROVED; card S38052)

Idea 1 of the brief asks to run the second-layer toolkit inside each slice decomposition $\{r_{t,e_k}\}_{t\in T_k}$ of $\Phi$. Part (a) says what that can find.

**Proposition R.** (a) Let $t$ be a stabilizer state on $A\cup R$ and $x\in F_t$. Then
$$\mathrm{stab}(r_{t,x})=\{(-1)^{w\cdot x}\sigma P_R:\ \sigma Z^w_A\otimes P_R\in\mathrm{stab}(t)\}.$$
So a Pauli fixing slice rows, e.g. one produced by [[S37382]]–[[S37384]] inside a slice decomposition, lifts only to stabilizer elements of the terms that are diagonal on $A$. It is never the $Q$ of an $A$-side pair map, whose $X$-part contains two qubits of $A$.

(b) *$R$-side moves.* Let $r,s\in R$ and $M=\langle00|_{rs}\frac12(I-\lambda Q)$, where $X(Q)\ni r,s$ and $Q$ may act on $A$. For every decomposition $T$ of $W_a\otimes D^b_2$,
$$|T|\ \ge\ |T_M|+\chi(W_a\otimes D^{b-2}_2)-\lceil a/2\rceil .$$
For the plain map $\langle00|_{rs}$ the term $-\lceil a/2\rceil$ is absent. For $W_a\otimes W_b$ the same maps give no junk, and kills $\le\gamma(a,b)-\gamma(a,b-2)\le\lceil a/2\rceil$.

(c) Let $a$ be even and take the pair-product decomposition $\{\pi_j\otimes s_i\}$, with $\pi_j$ the $a/2$ pair states and $\sum_id_is_i=D^b_2$ optimal. A map in (b) with $Q=I_A\otimes Q_R$ kills exactly $\frac a2g_2$ terms, where $g_2=\#\{i:M_Rs_i=0\}$, and $g_2\le\chi(D^b_2)-\chi(D^{b-2}_2)+1$.

*Proof.* (a) Let $G=\{h\in\mathrm{stab}(t):X_A(h)=0\}$. For $h=\sigma Z^w_A\otimes P_R\in G$, applying $\langle x|_A$ to $ht=t$ gives $\sigma(-1)^{w\cdot x}P_Rr_{t,x}=r_{t,x}$. This defines a homomorphism $G\to\mathrm{stab}(r_{t,x})$, where $r_{t,x}\ne0$ because $x\in F_t$.
- *Size of $G$.* The $X$-parts of $G$ form $V_t\cap(0\times\mathbb F_2^R)$, of dimension $\dim V_t-\pi_t$, and each fibre has $2^{a+b-\dim V_t}$ elements. So $|G|=2^{a+b-\pi_t}$.
- *Kernel.* It is the diagonal elements $\sigma Z^w_A\otimes I$ of $\mathrm{stab}(t)$, those with $(w,0)\perp V_t$, i.e. $w\perp\pi_A(V_t)$. There are $2^{a-\pi_t}$ of them.
- *Image.* It has $2^b=|\mathrm{stab}(r_{t,x})|$ elements, so the map is onto.

(b) $\langle00|_{rs}(W_a\otimes D^b_2)=W_a\otimes D^{b-2}_2$. Write $Q=i^cX^vZ^w$. At $y_{rs}=00$, $(Q\phi)(x,y)$ is a phase times $\phi(x+v_A,y+v_R)$. Since $(y+v_R)_{rs}=11$ and $D^b_2$ has weight 2, this vanishes unless $y=v_R+e_r+e_s$. Hence
$$\langle00|_{rs}Q\phi=(P_AW_a)\otimes|y_0\rangle$$
for a Pauli $P_A$ and a fixed string $y_0$. This piece has rank $\chi(W_a)=\lceil a/2\rceil$. Then $W_a\otimes D^{b-2}_2=2M\phi+\lambda(P_AW_a)\otimes|y_0\rangle$, and $M\phi$ is spanned by the $|T|-|T_M|$ surviving images. For $W_b$, weight 1 never has $11$ on $\{r,s\}$, and $W_b=|00\rangle W_{b-2}+(|01\rangle+|10\rangle)|0\rangle$.

(c) $M(\pi_j\otimes s_i)=\pi_j\otimes M_Rs_i$. The bound on $g_2$ is (b) with the $A$ block removed: $\chi(D^{b-2}_2)\le\kappa-g_2+1$. $\square$

*Reading.*
- **The slice idea yields only $R$-side moves.** By (a), the second-layer structure of a slice decomposition gives Paulis with diagonal $A$-part. On the pair map's side, the $R$-part of an $A$-side kill is a *twist*: the Pauli between two slice rows of one term (Lemma K(c)). No single slice decomposition sees it.
- **An $R$-side descent needs a layer-2 sharing law, even on products.** By (b), a descent in $b$ gains $|T_M|-\lceil a/2\rceil$ per stage. An $R$-side absolute law needs kills $\ge\lceil a/2\rceil+c\,a\,b^\epsilon$; its $W_b$-analogue is false by (b), so it is non-uniform like S37911. By (c), on product decompositions it requires $g_2\ge1+2cb^\epsilon$: some optimal decomposition of $D^b_2$ with an $R$-pair map killing $b^\epsilon$ terms, the layer-2 analogue of S37911, which is open.
- **So the $R$-side is the harder side.** The $A$-side law holds outright on products (Prop L), the $R$-side law does not.

### 1.4 Proposition A: what averaging over pairs and size-only laws can give (PROVED; card S38053)

**Proposition A.** Let $T$ decompose $W_a\otimes\Phi$, $|T|=K\le a\kappa$, $a\ge2$, and $w(p)=\#\{t:p\subseteq U_t\}$.

(a) *Averaging.* $\sum_pw(p)=\sum_t\binom{u_t}2$ and
$$\max_pw(p)\ \ge\ \kappa\,\frac{a\kappa/K-1}{a-1}.$$
This is all that slice and pair counting give. The numbers $u_t\equiv u=a\kappa/K$, with every slice in exactly $\kappa$ unit sets and every pair in exactly $\kappa(u-1)/(a-1)$, satisfy every slice and pair identity and have $\max_pw=\kappa(u-1)/(a-1)<\kappa^2/K$.

(b) *Hybrid.* S0622 at $k=3$ follows if, for all $b\ge b_0$ and $\lceil b/2\rceil\le a\le b$, either $K_a\ge c_1ab^{1+\epsilon}$, or some optimal $T$ has a pair map with $\ge g$ kills. So one may assume $K_a<c_1ab^{1+\epsilon}$. Even then (a) yields $\ge g$ candidate terms at some pair only if
$$\kappa\ \ge\ (c_0c_1)^{1/2}a^{1/2}b^{1+\epsilon}(1+o(1)),$$
i.e. a second layer $\chi(D^b_2)\gtrsim b^{3/2+\epsilon}$. With S37385 the guaranteed count is only $b^{2/5-\epsilon+o(1)}$. And candidates still split into twist classes (Lemma K(c)).

(c) *Size-only kill laws.* Suppose that for some $\theta\in(0,1]$ and $c>0$: for every $b$, every $\lceil b/2\rceil\le a\le b$, and every $\Phi$ in a class containing all $W_b$, some optimal decomposition of $W_a\otimes\Phi$ has a pair map killing $\ge c\,\chi(\Phi)^\theta$ terms. Then $\gamma(m,m)\ge\frac c{16}m^{1+\theta}$ for $m\ge6$. Such a law yields SH$_{\rm abs}$ from $\chi(D^b_2)\ge b^{6/5-o(1)}$ only if $\theta>\frac56$, i.e. only by containing a second layer of exponent $>\frac{11}6$.

*Proof.* (a) $\sum_tu_t\ge a\kappa$ (Prop L(a)). The function $u\mapsto\binom u2$ is convex, so $\sum_t\binom{u_t}2\ge K\binom{S/K}2$ with $S=a\kappa$. Divide by $\binom a2$. The numbers are consistent: $Ku=a\kappa$ and $K\binom u2=\binom a2\kappa(u-1)/(a-1)$.

(b) *The hybrid.* At $n$, $a=\lfloor n/2\rfloor$, $b=\lceil n/2\rceil$, take the stages $a_i$ of [[S37912]]. If some stage has $K_{a_i}\ge c_1a_ib^{1+\epsilon}$, then $K_a\ge K_{a_i}\ge\frac{c_1}2ab^{1+\epsilon}$, since $K_j$ is non-decreasing in $j$. Otherwise every stage has $g$ kills and S37912's telescoping applies. In both cases finish with [[S33285]](1).
*The threshold.* Insert $K<c_1ab^{1+\epsilon}$ into (a).

(c) Apply the law at $\Phi=W_b$, where $\chi(W_b)=\lceil b/2\rceil\ge b/2$. Lemma K(d), i.e. [[S37661]](a), gives $\gamma(a,b)-\gamma(a-2,b)\ge c(b/2)^\theta$ for $a\in[\lceil b/2\rceil,b]$. Telescope over $\lfloor b/4\rfloor\ge b/8$ stages from $a=b$ (every stage $>b/2$) and use $2^\theta\le2$. For the threshold: $c\,\chi(D^b_2)^\theta\ge c_0b^{1+\epsilon}$ for all large $b$, using only $\chi(D^b_2)\ge b^{6/5-o(1)}$, needs $\frac65\theta>1$. $\square$

*Reading.*
- **Averaging needs a $\frac32$ second layer.** Averaging over pairs (idea 2) cannot give SH$_{\rm abs}$ below second-layer exponent $\frac32$, even if every candidate at the best pair shared one twist. A proof must force *concentration*: some pair carrying far more than its average share, as products do.
- **Size-only laws must exclude $W_b$.** (c) sharpens the warning of S37911's restatement check (3). The $W_b$-analogue of the *statement* SH$_{\rm abs}$ is false. But any *argument* that sees $\Phi$ only through $\chi(\Phi)$, uniformly over a class containing $W_b$, proves a second layer above $\frac{11}6$ on the way.
- **Remaining escapes:** laws restricted to $\chi(\Phi)\ge q^{1+\eta}$ ($q$ the qubit count of $\Phi$; they exclude $W_b$, and the first test case is $W_b\otimes W_c$, the third layer itself), or arguments using the structure of $D^b_2$.

### 1.5 Idea 3, the dichotomy, and junk (SKETCH)

Assume SH$_{\rm abs}$ fails at an even $a$ in range, in the regime $K_a<c_1ab^{1+\epsilon}$ that Prop A(b) allows. Then every optimal $T$ satisfies:
- $\sum_{u_t\ge3}u_t\ge a\kappa-2K_a$, so heavy terms carry almost all slice incidences once $\kappa\gg b^{1+\epsilon}$;
- the mean of $u_t$ is at least $\kappa/(c_1b^{1+\epsilon})$;
- each heavy term has $\binom{u_t}3$ weight-3 points of $F_t$, where $\phi=0$, so other terms must cancel its rows there.

*Coverage of junk points.* Suppose the heavy unit sets are spread like random $u$-sets. A weight-$w$ point then lies in about $K(u/a)^w=K(\kappa/K)^w$ unit spans.
- At $w=3$ this is $\kappa^3/K^2$. That is $\le b^{2-2\epsilon}/(512c_1^2)$ at $a\approx b$ by [[S33092]] ($\kappa\le(b+1)^2/8$), and about $b^{-2/5-2\epsilon}$ if $\kappa\approx b^{6/5}$.
- It tends to $0$ once $w\gg\log K/\log(K/\kappa)$.

So most junk of a heavy term is *lonely*. It is cancelled only by terms whose flats contain the junk point but not its units. By the twist structure ([[S33560]], [[S0373]]), the rows of one canceller $t'$ on its flat are Pauli twists of a single state $s_{t'}$. So a canceller serving the junk of many heavy terms forces their junk rows, and hence through the affine twist maps their slice rows, into few Lagrangian classes. That is twist alignment.

This is the only mechanism I found that could make "spread twists" cost terms, i.e. the dichotomy of idea 3. Two things would turn it into a count:
- a junk-canceller bound for $W_a\otimes\Phi$, analogous to the $W$-gadget bounds ([[S33533]]: a gadget of dimension $D\ge7$ needs more than $2^{D/2}$ qubits; [[S33532]]);
- a reason why lonely junk at high weight cannot be cancelled by a few high-dimensional terms. Optimal $W_m$ decompositions do use such terms: [[S33313]], and [[S33317]] is refuted.

Neither is done. Nothing in this section is used elsewhere.

## 2 Obstruction

**The configuration that survives (exact, in kill-set terms).** Take $b\ge b_0$, $a$ even in $[\lceil b/2\rceil,b]$. Suppose SH$_{\rm abs}$ fails at $(a,b)$ while the increment $\Delta=K_a-K_{a-2}$ is $\ge2g$, as IL$_{\rm abs}$ (below) demands, and $K_a<c_1ab^{1+\epsilon}$ (Prop A(b)). Then every optimal $T$ has the following five properties:
- (S1) every pair-map image has excess $>\Delta-g\ge\Delta/2$ (Lemma K(d)): projections of optimal decompositions are far from optimal;
- (S2) at every pair, fewer than $g$ pair-local terms (K(a)), and fewer than $g$ terms in any one twist class, plus half-kills (K(b),(c));
- (S3) heavy terms carry at least $a\kappa-2K_a$ slice incidences, and $T$ is neither slice-light nor an independent-part product (Prop L);
- (S4) the twist classes, which carry all non-local kills, are invisible to every single slice decomposition (Prop R(a));
- (S5) pair weights may be spread: counting forces only $\kappa(a\kappa/K_a-1)/(a-1)$ at the best pair (Prop A(a)).

This is line 01's cluster forest, made exact. Whether it can be realised for $\Phi=D^b_2$ is line 04's and line 13's question. Realising it once does not refute S0622; realising it at all large $(a,b)$ refutes S37911.

**Smallest open statement that would finish (cards S38054–S38056).** *Absolute increment law IL$_{\rm abs}$:* there are $\epsilon\in(0,1)$, $c_0>0$ and $b_0$ such that for all $b\ge b_0$ and $\lceil b/2\rceil\le a\le b$,
$$\chi(W_a\otimes D^b_2)\ \ge\ \chi(W_{a-2}\otimes D^b_2)+c_0b^{1+\epsilon}.$$
- S37911 ⇒ IL$_{\rm abs}$ (S38056: optimal kills are at most the increment, [[S37661]](a)).
- IL$_{\rm abs}$ ⇒ $\chi(D^n_3)\ge\frac{c_0}{192}n^{2+\epsilon}$ for $n\ge\max(2b_0,16)$ (S38055: S37912's telescoping uses only the increments).

*Restatement check.*
1. IL$_{\rm abs}$ is **exactly S37911 without optimality**: the non-optimal form "$|T|-|T_M|\le K_a-g$" is equivalent to it (S37911 restatement (1), split construction). So it is formally weaker than S37911, and no converse is known.
2. The split gives increments $\le\chi(D^b_2)$. So it forces $\chi(D^b_2)\ge c_0b^{1+\epsilon}$, consistent with S37385 for $\epsilon<\frac15$. Not vacuous.
3. Its $W_b$-analogue is false, since increments are $\le\lceil b/2\rceil$. By Prop A(c), size-only arguments over classes containing $W_b$ cannot prove it below a $\frac{11}6$ second layer.
4. It holds wherever pair products are optimal at both $a$ and $a-2$ (increment $\chi(D^b_2)\ge b^{6/5-o(1)}$).
5. It is not a restatement of S0622. Pascal on two blocks gives $\chi(D^{2m}_3)\le2\chi(D^m_3)+2\chi(W_m\otimes D^m_2)$, so S0622 implies only the *averaged* form $\chi(W_m\otimes D^m_2)\ge m^{2+\epsilon'}$, and only for infinitely many $m$. That averaged form is the only weaker statement in this family, and it is a near-restatement of the goal. IL$_{\rm abs}$ demands every stage.

*Structural content still missing.* What separates IL$_{\rm abs}$ from a proof is **forced concentration**: some pair $p$ must carry $\ge g$ terms that are pair-local or share one twist class. Concentration means a pair far above its average weight $\approx\kappa^2/K$ (Prop A); one twist class means one $R$-Pauli between the two slice rows, invisible to slices (Prop R). The one candidate mechanism found is junk cancellation (1.5, SKETCH). It needs a junk-canceller bound for $W_a\otimes\Phi$ that uses the structure of $D^b_2$, not only $\chi(D^b_2)$ (Prop A(c)).

**Exponent status.** Third layer unchanged at $\frac{32}{25}$ (S37820). Nothing here is superquadratic.

## Hand-back

- SH$_{\rm abs}$ (S37911) is NOT proved. Nothing reaches $n^{2+\epsilon}$ at layer 3; the third layer stays at $\frac{32}{25}$.
- PROVED, Lemma K (S38050): exact kill sets of pair maps. Plain kills are pair-local, i.e. the terms serve only slices in $p$. Any other kill needs $X(Q)\in V_t$, i.e. sharing along a support direction; the $R$-part of $Q$ is the twist between two slice rows. For optimal $T$, kills $=$ increment $-$ excess of the pair-map image.
- PROVED, Prop L (S38051): SH$_{\rm abs}$ holds with $\chi(D^b_2)$ kills whenever some optimal decomposition is slice-light ($u_t\le2$, $a$ even) or an independent-part product. So counterexamples need heavy terms (with weight-3 junk) and dependent or twisted parts.
- PROVED, Prop R (S38052): slice rows see only Paulis diagonal on the $W$ block. The brief's slice idea therefore yields $R$-side moves, which pay $\lceil a/2\rceil$ junk per stage and need a layer-2 absolute sharing law even on products: harder than SH$_{\rm abs}$.
- PROVED, Prop A (S38053): averaging over pairs forces only $\kappa(a\kappa/K-1)/(a-1)\approx\kappa^2/K$ candidates at a pair. That reaches $b^{1+\epsilon}$ only with a second layer $\ge b^{3/2+\epsilon}$; with S37385 it is $b^{2/5}$. A kill law $c\,\chi(\Phi)^\theta$ uniform over the $W_b$ gives $\gamma(m,m)\ge\frac c{16}m^{1+\theta}$, so getting SH$_{\rm abs}$ that way needs a second layer above $\frac{11}6$.
- SKETCH (1.5): the only mechanism found that could force twist alignment is cancellation of lonely high-weight junk of heavy terms. It needs a junk-canceller bound for $W_a\otimes\Phi$, analogous to the $W$-gadget bounds S33532/S33533.
- OPEN, carded and restatement-checked:
  - IL$_{\rm abs}$ (S38054): $\chi(W_a\otimes D^b_2)\ge\chi(W_{a-2}\otimes D^b_2)+c_0b^{1+\epsilon}$. It is S37911 without optimality; not vacuous; false for $W_b$; not a restatement of S0622, which gives only the averaged form infinitely often.
  - Reductions: S37911 ⇒ IL$_{\rm abs}$ (S38056); IL$_{\rm abs}$ ⇒ $\chi(D^n_3)\ge\frac{c_0}{192}n^{2+\epsilon}$, i.e. S0622 (S38055).
- Obstruction (§2): the configuration that survives is exact, (S1)–(S5), i.e. line 01's cluster forest in kill-set terms. The missing step is forced *concentration*: one pair carrying $b^{1+\epsilon}$ terms that are pair-local or lie in one twist class, beyond the average $\kappa^2/K$.
- Cards, all in `attacks/round57-layer-three/cards-12/`:
  - `S38050-pair-map-kill-anatomy-local-kills-and-support-direction-kills.md`
  - `S38051-SH-abs-holds-on-slice-light-and-independent-product-optimal-decompositions.md`
  - `S38052-slice-rows-see-only-A-diagonal-Paulis-and-R-side-moves.md`
  - `S38053-pair-averaging-ceiling-and-size-only-kill-laws-imply-strong-second-layer.md`
  - `S38054-Conj-IL-abs-absolute-increment-law-W-tensor-D2.md`
  - `S38055-IL-abs-implies-S0622.md`
  - `S38056-SH-abs-implies-IL-abs.md`

  Ids S38057–S38089 unused.
