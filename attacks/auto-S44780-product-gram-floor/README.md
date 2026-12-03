# auto-S44780-product-gram-floor

## Card

[[S44780]] (Conj EXPFLOOR): every linearly independent list of $k$ unit stabilizer states, on any number of qubits, has $\lambda_{\min}(G)\ge2^{-Ak^C}$.

- What is known from below: the doubly exponential floor [[S44621]], uniform in $n$.
- What is known from above: $1/(2^k-1)$ ([[S44580]]) and about $9^{-k/4}$ ([[S41668]]). Both examples are lists of product states.
- Routes: [[S44782]] gives $e^{-1}2^{-\sum_iD(L_0,L_i)}$, which depends on $n$. [[S44783]] reduces the conjecture to the code conjecture [[S44781]].

Agent D, run 22, 2026-12-03. Reserved ids: S45020-S45059.
- That block is above PR 153 (S44900-S44939), PR 154 (S44940-) and PR 155 (S44980-, opened just before this claim).
- The first reservation, S44980-S45019, overlapped PR 155 and was moved.

## Why this card, and the link

S44780 is a live card. Its link to the goals runs through conditioning: an $n$-independent singly exponential floor is the input that the in-span constructions ([[S43822]], [[S44621]](2)) and the code route ([[S44781]]) need. That link is a hypothesis; no chain is carded.

Its known extremal examples are lists of product states. So the first question is whether product lists, and more generally block-product lists, satisfy EXPFLOOR. If they do, every known extremal example is covered, and any counterexample has to be entangled.

## Method

1. **Restriction lemma.** Linearly independent product vectors $\phi_i=\bigotimes_qa_{iq}$ (any local dimensions, with *dependent* letters allowed) remain linearly independent on some set of at most $k-1$ tensor factors.
   - Proof: monotonicity of the restricted rank under adding a factor, and a diagonal-invariance argument showing that some single factor always raises it.
   - This is the linear-independence analogue of the injectivity remark in [[S4561]]. That remark needs independent alphabets; stabilizer letters on a qubit (six rays in $\mathbb C^2$) are dependent.
2. **Schur.** For product lists, $G=G_B\circ G_{B^c}$, and $G_{B^c}$ has unit diagonal, so $\lambda_{\min}(G)\ge\lambda_{\min}(G_B)$ ([[S4561]](2), Schur's product theorem).
3. **Integrality on the small block.** [[S44782]](1) on the at most $b(k-1)$ qubits of $B$ gives $\lambda_{\min}(G_B)\ge e^{-1}2^{-b(k-1)^2}$.

Target card: block-product stabilizer lists (blocks of at most $b$ qubits) have $\lambda_{\min}\ge e^{-1}2^{-b(k-1)^2}$, uniformly in $n$. For $b=1$ this is EXPFLOOR with $C=2$ on product lists.

## Log

- 2026-12-03 claim opened.
- 2026-12-03 `README.md#01-product-floor`: restriction lemma (S45020) and the block-product floor $e^{-1}2^{-b(k-1)^2}$ (S45021). A fresh-context referee found both Correct (`referees.md#02-referee-s45020`, `referees.md#03-referee-s45021`).
- 2026-12-03 **Novelty search changed the picture.**
  - Mehraban–Tahmasbi (arXiv:2410.24202, Lemma 4.1) prove only $\lambda_k^*>0$. Their conjecture $2^{-k}/C$ is on the stabilizer fidelity $\delta_k$ (corrected later the same day), and [[S2305]] resolves it.
  - Kalra–Sinha (arXiv:2503.04101, Theorem 1, accepted in Quantum, 2026) bound $\|c\|_1\le\sqrt e(2k)^{(2k+1)/2}$ for unit vectors in the span of $k$ independent stabilizer states. That gives $\lambda_{\min}\ge e^{-1}(2k)^{-(2k+1)}$ for *every* list, uniformly in $n$: EXPFLOOR holds, by Minkowski on the Barnes–Wall lattice.
  - So S44780 is answered in the literature, and the ledger did not know it.
- 2026-12-03 `README.md#04-barnes-wall-floor`: a self-contained proof (S45022).
  - The Barnes–Wall lattice is built by the $(u,u+\varphi v)$ recursion, with minimum 1.
  - Pauli invariance and the congruence $(P-I)L_n\subseteq\varphi L_n$ are proved by induction, and so is the containment of the phase-corrected stabilizer states.
  - Minkowski then gives $\det G\ge\pi^k/(4^kk!)$ and $\lambda_{\min}\ge\pi^k/(e4^kk!)$.
  - The product floor S45021 is weaker from $k=3$ on. It is kept as a refereed side result, with S45020 as a general lemma.
- 2026-12-03 S45022 refereed by a fresh-context referee, verdict Correct, no fixes (`referees.md#05-referee-s45022`). [[S44780]] deprecated, superseded by S45022.
- **Link to the goal, reassessed.** The floor is exponential in $k\log k$, so it feeds no polynomial statement ([[S43822]], [[S42120]]) directly. It closes the conditioning question S44780 and removes the doubly exponential loss of [[S44621]] wherever that card is used.
- **Next.** The lattice gives $n$-independent integrality. Whether it gives short integrality certificates for [[S44741]] (E2) is a question for a later claim.

# 01-product-floor

## A singly exponential Gram floor for block-product stabilizer lists

### Notation

- $V_1,\dots,V_N$ are finite-dimensional complex inner product spaces, the *factors*.
- For $B\subseteq[N]$, put $V_B=\bigotimes_{j\in B}V_j$, with $V_\emptyset=\mathbb C$. Then $V_{[N]}=V_B\otimes V_{[N]\setminus B}$ canonically.
- A *product list* is $\phi_i=\bigotimes_{j=1}^Na_{ij}$ for $i=1,\dots,k$, with every $a_{ij}\in V_j$ nonzero.
- Its *restriction* to $B$ is $a_i^B=\bigotimes_{j\in B}a_{ij}\in V_B$, with $a_i^\emptyset=1$.
- $A_B:\mathbb C^k\to V_B$ is the map $c\mapsto\sum_ic_ia_i^B$, with kernel $R(B)$ and rank $r(B)=k-\dim R(B)$, the dimension of $\mathrm{span}\{a_i^B\}$.
- For $j\in[N]$ and a linear functional $w$ on $V_j$, put $D^{(j)}_w=\mathrm{diag}\big(w(a_{1j}),\dots,w(a_{kj})\big)$.

Nothing is assumed about the letters $a_{ij}$ of one factor. They may be linearly dependent, as the six stabilizer rays of a qubit are.

### Lemma 1 (restriction)

Let $\phi_1,\dots,\phi_k$ be a linearly independent product list. There is a set $B\subseteq[N]$ with $|B|\le k-1$ such that $a_1^B,\dots,a_k^B$ are linearly independent.

**Proof.**

*Step 1 (contraction).* Let $j\notin B$ and let $w$ be a functional on $V_j$. Apply $\mathrm{id}_{V_B}\otimes w$ to $A_{B\cup\{j\}}c=\sum_ic_i\,a_i^B\otimes a_{ij}$. The result is $\sum_ic_iw(a_{ij})a_i^B=A_B(D^{(j)}_wc)$. Hence
$$D^{(j)}_w\,R(B\cup\{j\})\subseteq R(B)\qquad\text{for every functional }w\text{ on }V_j.\tag{1}$$

*Step 2 (monotonicity).*
- Each $a_{ij}\ne0$, so $\{w:w(a_{ij})=0\}$ is a proper subspace of $V_j^*$.
- Finitely many proper subspaces do not cover $V_j^*$. So there is $w^0_j$ with $w^0_j(a_{ij})\ne0$ for all $i$, and $D^{(j)}_{w^0_j}$ is invertible.
- By (1), $\dim R(B\cup\{j\})\le\dim R(B)$, that is, $r(B\cup\{j\})\ge r(B)$.

*Step 3 (a stalled set is everything).* Suppose $r(B)<k$ and $r(B\cup\{j\})=r(B)$ for every $j\notin B$. We derive a contradiction.
- Fix $j\notin B$ and put $X_j=R(B\cup\{j\})$. By (1) and Step 2, $D^{(j)}_{w^0_j}X_j\subseteq R(B)$, and both spaces have the same dimension. So $D^{(j)}_{w^0_j}X_j=R(B)$.
- Then (1) for an arbitrary $w$ reads $M^{(j)}_wR(B)\subseteq R(B)$, where $M^{(j)}_w=D^{(j)}_w(D^{(j)}_{w^0_j})^{-1}$. So $R(B)$ is invariant under every $M^{(j)}_w$.
- Let $J=[N]\setminus B=\{j_1,\dots,j_p\}$. It is nonempty, because $r([N])=k>r(B)$. Put $E=\prod_{t=1}^pD^{(j_t)}_{w^0_{j_t}}$, which is invertible, and $Y=E^{-1}R(B)$.
- Let $c\in Y$ and let $w_1,\dots,w_p$ be functionals on $V_{j_1},\dots,V_{j_p}$. Iterating the contraction of Step 1 over the factors of $J$ gives
$$(\mathrm{id}_{V_B}\otimes w_1\otimes\cdots\otimes w_p)\big(A_{[N]}c\big)=A_B\Big(\prod_tD^{(j_t)}_{w_t}\,c\Big)=A_B\Big(\prod_tM^{(j_t)}_{w_t}\,Ec\Big).$$
  The last equality holds because diagonal matrices commute.
- Here $Ec\in R(B)$, and the $M$'s preserve $R(B)$, so the right side is $0$.
- Product functionals span $(V_J)^*$. So $(\mathrm{id}_{V_B}\otimes\psi)(A_{[N]}c)=0$ for every functional $\psi$ on $V_J$, which forces $A_{[N]}c=0$.
- Hence $Y\subseteq R([N])$, and $\dim R([N])\ge\dim Y=\dim R(B)=k-r(B)>0$. This contradicts the linear independence of the $\phi_i$, which says $R([N])=0$.

*Step 4 (greedy).*
- Start from $B_0=\emptyset$, where $r(\emptyset)=1$, because every $a_i^\emptyset=1$.
- While $r(B_t)<k$, Step 3 gives some $j\notin B_t$ with $r(B_t\cup\{j\})\ne r(B_t)$. By Step 2, $r(B_t\cup\{j\})\ge r(B_t)+1$. Put $B_{t+1}=B_t\cup\{j\}$.
- After at most $k-1$ steps $r=k$. $\square$

**Sharpness.** The bound $k-1$ is attained.
- On $k-1$ qubits take $|0^{k-1}\rangle$ and the $k-1$ states with a single $1$.
- Restricted to any proper subset of the qubits, the state with its $1$ on a dropped qubit coincides with $|0\cdots0\rangle$.

### Lemma 2 (dropping factors)

Let $\phi_i=\bigotimes_ja_{ij}$ be a product list of unit vectors, so that every $\|a_{ij}\|=1$, with Gram matrix $G$. For every $B\subseteq[N]$, $\lambda_{\min}(G)\ge\lambda_{\min}(G_B)$, where $G_B=(\langle a_i^B|a_l^B\rangle)_{il}$.

**Proof.**
- Overlaps of product vectors factor, so $G=G_B\circ G_{B^c}$, an entrywise product. Both factors are Gram matrices and hence positive semidefinite.
- $G_{B^c}$ has unit diagonal, since every $a_i^{B^c}$ is a unit vector.
- Put $\lambda=\lambda_{\min}(G_B)$. Then $G_B-\lambda I\succeq0$, so Schur's product theorem gives $(G_B-\lambda I)\circ G_{B^c}\succeq0$.
- Hence $G\succeq\lambda\,(I\circ G_{B^c})=\lambda I$. $\square$

This is [[S4561]](2) for unit vectors in place of unimodular functions. The proof is the same.

### Theorem 3

Let $b\ge1$, and fix a partition of the $n$ qubits into blocks of at most $b$ qubits each. Let $\phi_1,\dots,\phi_k$ be linearly independent unit stabilizer states, each a tensor product over the blocks of unit stabilizer states on the blocks. Then the Gram matrix satisfies
$$\lambda_{\min}(G)\ \ge\ e^{-1}\,2^{-b(k-1)^2}.$$
For product stabilizer states ($b=1$) this is $e^{-1}2^{-(k-1)^2}$, uniformly in $n$.

**Proof.**
- If $k=1$, then $G=(1)$. Let $k\ge2$.
- Take the blocks as the factors $V_j$ and the block states as the letters $a_{ij}$.
- By Lemma 1 there is a set $B$ of at most $k-1$ blocks on which the restrictions $a_1^B,\dots,a_k^B$ are linearly independent. $B$ is nonempty, because $r(\emptyset)=1<k$.
- Each $a_i^B$ is a tensor product of stabilizer states, hence a unit stabilizer state on the $m\le b(k-1)$ qubits of $B$. Let $L_i$ be its Lagrangian in $\mathbb F_2^{2m}$.
- Apply [[S44782]](1) to this independent list on $m$ qubits, with $L_0=L_1$. Here $D(L_1,L_1)=0$ and $D(L_1,L_i)=m-\dim(L_1\cap L_i)\le m$. So
$$\lambda_{\min}(G_B)\ge e^{-1}2^{-\sum_iD(L_1,L_i)}\ge e^{-1}2^{-(k-1)m}\ge e^{-1}2^{-b(k-1)^2}.$$
- Lemma 2 transfers the bound to $G$. $\square$

**In the form of [[S44780]].** Since $e^{-1}>2^{-2}$ and $b(k-1)^2+2\le(b+2)k^2$, the floor is at least $2^{-(b+2)k^2}$. So EXPFLOOR holds on block-product lists with blocks of at most $b$ qubits, with $A=b+2$ and $C=2$. On product lists it holds with $A=3$, $C=2$.

### Remarks

1. **Where it sits.**
   - From above, product lists reach $1/(2^k-1)$ ([[S44580]]) and about $9^{-k/4}$ ([[S41668]]). So the true exponent for product lists lies between linear and quadratic in $k$.
   - From below, the general floor of [[S44621]] is doubly exponential.
2. **What is new.**
   - The integrality floor [[S44782]](1) depends on $n$ through $\sum_iD(L_0,L_i)$. Lemma 1 removes $n$ for block-product lists: only $k-1$ blocks ever matter.
   - [[S4561]] and [[S4564]] already drop coordinates on which a list of words stays *injective*. That is enough for alphabets of independent letters, but not for stabilizer letters, which are dependent: $|0\rangle,|1\rangle,|{+}\rangle$ are three distinct letters with a relation. Lemma 1 asks for linear independence instead, and still needs only $k-1$ factors.
3. **What it does not reach.** Entangled lists have no tensor factors to drop. For them, the code conjecture [[S44781]] is the analogue of Lemma 1: a code projection that keeps independence on a few logical qubits.

# 04-barnes-wall-floor

## EXPFLOOR holds for all stabilizer lists, through the Barnes-Wall lattice

### Setup

- Write $\varphi=1+i$, so that $|\varphi|^2=2$, $\varphi^2=2i$ and $2/\varphi=1-i$.
- Every unit $\gamma\in\{\pm1,\pm i\}$ satisfies $\gamma-1\in\varphi\mathbb Z[i]$, since $1-i=-i\varphi$.
- Split $\mathbb C^{2^{n+1}}=\mathbb C^2\otimes\mathbb C^{2^n}$ at the first qubit, and write $(u,w)$ for $|0\rangle\otimes u+|1\rangle\otimes w$.
- Norms are Euclidean.

**Definition.** $L_0=\mathbb Z[i]\subset\mathbb C$, and
$$L_{n+1}=\big\{2^{-1/2}(u,\,u+\varphi v):\ u,v\in L_n\big\}\subset\mathbb C^{2^{n+1}}.$$
By induction each $L_n$ is a $\mathbb Z[i]$-submodule of $\mathbb C^{2^n}$, because the map $(u,v)\mapsto2^{-1/2}(u,u+\varphi v)$ is $\mathbb Z[i]$-linear. Up to scaling, $L_n$ is the complex Barnes-Wall lattice, but nothing below uses that.

### Lemma A

1. **(Minimum.)** Every nonzero $x\in L_n$ has $\|x\|\ge1$.
2. **(Paulis.)** Every $n$-qubit Pauli operator $P$, meaning a product of $X_j$, $Z_j$ and $iI$, satisfies $PL_n=L_n$ and $(P-I)L_n\subseteq\varphi L_n$.
3. **(Stabilizer states.)** For every unit stabilizer state $s$ on $n$ qubits there is $\omega\in\mathbb C$ with $|\omega|=1$ and $\omega s\in L_n$. For $n=0$, a stabilizer state means a unit complex number.

**Proof of 1.**
- $L_0=\mathbb Z[i]$ has minimum 1.
- Let $x=2^{-1/2}(u,u+\varphi v)\ne0$. Then $2\|x\|^2=\|u\|^2+\|u+\varphi v\|^2$. We show this is at least 2, using the induction hypothesis on $L_n\ni u,\,v,\,u+\varphi v$.
  - If $v=0$, then $u\ne0$, and the sum is $2\|u\|^2\ge2$.
  - If $u=0$, the sum is $\|\varphi v\|^2=2\|v\|^2\ge2$.
  - If $u+\varphi v=0$ and $v\ne0$, the sum is $\|u\|^2=2\|v\|^2\ge2$.
  - Otherwise $u$ and $u+\varphi v$ are both nonzero, and the sum is at least $1+1$.

**Proof of 2.**
- Let $\mathcal P_n$ be the set of invertible $\mathbb Z[i]$-linear maps $P$ with $PL_n\subseteq L_n$, $P^{-1}L_n\subseteq L_n$ and $(P-I)L_n\subseteq\varphi L_n$.
- $\mathcal P_n$ is closed under products. Indeed $AB-I=A(B-I)+(A-I)$, and $A(\varphi L_n)=\varphi AL_n\subseteq\varphi L_n$. It is also closed under inverses, since $P^{-1}-I=-P^{-1}(P-I)$.
- So it suffices to check the generators.
- **$iI$:** $i-1\in\varphi\mathbb Z[i]$.
- The base case $n=0$ has only $iI$. In the step to $n+1$, write $x=2^{-1/2}(u,u+\varphi v)$ with $u,v\in L_n$.
- **A Pauli $Q$ on qubits $2,\dots,n+1$:** $Qx=2^{-1/2}(Qu,\,Qu+\varphi Qv)\in L_{n+1}$. By induction $(Q-I)u=\varphi u'$ and $(Q-I)v=\varphi v'$ with $u',v'\in L_n$. So $(Q-I)x=\varphi\cdot2^{-1/2}(u',u'+\varphi v')$.
- **$X_1$:** $X_1x=2^{-1/2}(u+\varphi v,\,u)$, which is of the form $2^{-1/2}(u',u'+\varphi v')$ with $u'=u+\varphi v$ and $v'=-v$.
  - Also $(X_1-I)x=2^{-1/2}(\varphi v,-\varphi v)=\varphi\cdot2^{-1/2}(v,\,v+\varphi v'')$ with $v''=-(1-i)v\in L_n$, because $\varphi v''=-2v$.
- **$Z_1$:** $Z_1x=2^{-1/2}(u,-u-\varphi v)=2^{-1/2}(u,\,u+\varphi v')$ with $v'=-(1-i)u-v$.
  - Also $(Z_1-I)x=2^{-1/2}(0,-2(u+\varphi v))=\varphi\cdot2^{-1/2}(0,\,0+\varphi v'')$ with $v''=i(u+\varphi v)$, because $\varphi^2v''=2i\cdot i(u+\varphi v)=-2(u+\varphi v)$.
- In each case the inverse is again a generator up to the unit $-1$. So every generator lies in $\mathcal P_{n+1}$.

**Proof of 3.** Induction on $n$. For $n=0$, take $\omega=\bar s$. Let $s=(a,b)$ be a unit stabilizer state on $n+1$ qubits, with stabilizer group $S$.

*Two standard facts.*
- (F1) If $(I+Z_1)s\ne0$, then $|0\rangle\otimes a$ is a multiple of a stabilizer state. That is, $a/\|a\|$ is a stabilizer state on $n$ qubits, and likewise for $b$. This is Gottesman–Knill: a Pauli measurement maps stabilizer states to stabilizer states.
- (F2) If $\pm Z_1\notin S$, then some $g\in S$ acts as $X$ or $Y$ on qubit 1.
  - Otherwise $Z_1$ commutes with all of $S$.
  - $S$ is a maximal abelian group of Hermitian Paulis without $-I$, so then $\pm Z_1\in S$.

*Case $Z_1\in S$.* Then $s=(a',0)$ with $a'$ a unit stabilizer state, and by induction $\omega a'\in L_n$.
- Put $\omega'=\varphi\omega/\sqrt2$, so $|\omega'|=1$.
- Then $\omega's=2^{-1/2}(u,u+\varphi v)$ with $u=\varphi\omega a'\in L_n$ and $v=-\omega a'\in L_n$.
- Check: $u+\varphi v=0$, and $2^{-1/2}u=\omega'a'$.

*Case $-Z_1\in S$.* Then $s=(0,b')$. With $\omega'=\varphi\omega/\sqrt2$, $\omega's=2^{-1/2}(0,0+\varphi v)$ with $v=\omega b'\in L_n$.

*Case $\pm Z_1\notin S$.* Take $g$ from (F2).
- If $g=X_1\otimes Q$, then $gs=s$ gives $b=Qa$.
- If $g=Y_1\otimes Q$, it gives $b=iQa$, using $Y|0\rangle=i|1\rangle$ and $Y|1\rangle=-i|0\rangle$.
- Here $Q$ is a Hermitian Pauli up to sign, so $b=\gamma Pa$ with $P$ a product of $X_j,Z_j$ (and $i$'s) and $\gamma\in\{\pm1,\pm i\}$.
- Then $\|a\|=\|b\|$ and $\|a\|^2+\|b\|^2=1$, so $a=a'/\sqrt2$ with $\|a'\|=1$. By (F1), $a'$ is a stabilizer state, and by induction $\omega a'\in L_n$ for some unit $\omega$.
- Now $\omega s=2^{-1/2}(u,u+\varphi v)$ with $u=\omega a'\in L_n$ and
$$v=\frac{\gamma P(\omega a')-\omega a'}{\varphi}=\frac{\gamma-1}{\varphi}P(\omega a')+\frac{(P-I)(\omega a')}{\varphi}.$$
- Both terms lie in $L_n$, by part 2 and $\gamma-1\in\varphi\mathbb Z[i]$. $\square$

### Theorem B

Let $s_1,\dots,s_k$ be linearly independent unit stabilizer states on $n$ qubits, with Gram matrix $G=(\langle s_j|s_l\rangle)$. Then
$$\det G\ \ge\ \frac{\pi^k}{4^k\,k!}\qquad\text{and}\qquad\lambda_{\min}(G)\ \ge\ \frac{\pi^k}{e\,4^k\,k!}\ \ge\ e^{-1}\Big(\frac{\pi}{4k}\Big)^k,$$
uniformly in $n$.

**Proof.** NORM-BASED.
1. **The lattice.** By Lemma A(3), choose units $\omega_j$ with $v_j=\omega_js_j\in L_n$.
   - View $\mathbb C^{2^n}$ as a real space with inner product $\mathrm{Re}\langle x|y\rangle$.
   - The $2k$ vectors $v_j$ and $iv_j$ are $\mathbb R$-linearly independent: a real relation is a complex relation among the $v_j$.
   - So $\Lambda=\mathbb Z\{v_j,iv_j\}$ is a lattice of rank $2k$ in their real span $E$.
   - $\Lambda\subseteq L_n$, because $L_n$ is a $\mathbb Z[i]$-module. By Lemma A(1), every nonzero vector of $\Lambda$ has norm at least 1.
2. **Minkowski.** The open unit ball of $E$ is convex and symmetric, with volume $V_{2k}=\pi^k/k!$, and it contains no nonzero point of $\Lambda$. Minkowski's convex body theorem therefore gives $V_{2k}\le2^{2k}\,\mathrm{covol}(\Lambda)$.
3. **The covolume.**
   - $\mathrm{covol}(\Lambda)^2$ is the determinant of the real Gram matrix of the generators, which is $\begin{pmatrix}\mathrm{Re}\,G'&-\mathrm{Im}\,G'\\ \mathrm{Im}\,G'&\mathrm{Re}\,G'\end{pmatrix}$ with $G'=D^*GD$ and $D=\mathrm{diag}(\omega_j)$.
   - This is the realification of the Hermitian matrix $G'$. Its eigenvalues are those of $G'$, each twice, so its determinant is $(\det G')^2=(\det G)^2$.
   - Hence $\det G=\mathrm{covol}(\Lambda)\ge\pi^k/(4^kk!)$.
4. **The eigenvalue.**
   - For $k=1$, $G=(1)$.
   - For $k\ge2$, the eigenvalues are positive and sum to $\mathrm{tr}\,G=k$. So the other $k-1$ eigenvalues have product at most $(k/(k-1))^{k-1}<e$, and $\lambda_{\min}\ge\det G/e$.
   - Finally $k!\le k^k$. $\square$

**In the form of [[S44780]].**
- Since $\log_2k\le k-1$, we get $k\log_2(4k/\pi)+\log_2e\le k^2-0.65k+1.45\le3k^2$.
- So $\lambda_{\min}(G)\ge2^{-3k^2}$: EXPFLOOR holds with $A=3$, $C=2$.
- More precisely, $\log_2(1/\lambda_{\min})\le k\log_2k+0.35k+1.45$.
- Against the examples of [[S44580]], which have $\lambda_{\min}\le1/(2^k-1)$, the optimal exponent lies between $k-1$ and $k\log_2k+O(k)$.

### Relation to the literature (searched 2026-12-03)

- **Kalra and Sinha** (arXiv:2503.04101, v3 of July 2026, accepted in Quantum), Theorem 1. If $|\phi\rangle=\sum_{j\le k}c_j|s_j\rangle$ is a unit vector and the $s_j$ are linearly independent stabilizer states, then $\|c\|_1\le\sqrt e\,(2k)^{(2k+1)/2}$.
  - Since $\max_{\|\phi\|=1}\|c\|_2^2=1/\lambda_{\min}(G)$ and $\|c\|_2\le\|c\|_1$, this already gives $\lambda_{\min}(G)\ge e^{-1}(2k)^{-(2k+1)}$, uniformly in $n$.
  - So [[S44780]] is answered in the literature.
  - Their proof is the same mechanism: Minkowski's theorem on the lattice generated by the $s_j$ and $is_j$.
  - Its input is the theorem of Kliuchnikov and Schönnenbeck (2024) that the stabilizer states are, up to phase, the minimal vectors of the Barnes-Wall lattice.
- **Mehraban and Tahmasbi** (arXiv:2410.24202), Lemma 4.1. They prove $\lambda_k^*>0$ by compactness, with no explicit bound. (Corrected 2026-12-03: their conjecture $\delta_k\ge2^{-k}/C$ is on the stabilizer fidelity of rank-$k$ states, not on $\lambda_k^*$, and [[S2305]] resolves it.) Whether $\log_2(1/\lambda_k^*)$ is linear in $k$, which would match [[S44580]], is open.
- **What this file adds.**
  - A self-contained proof. The lattice is built by the $(u,u+\varphi v)$ recursion, and the containment of the stabilizer states and the Pauli congruence $(P-I)L_n\subseteq\varphi L_n$ are proved by induction, not imported.
  - The constant $\pi^k/(e4^kk!)$, in place of $e^{-1}(2k)^{-(2k+1)}$.
  - In the ledger, this replaces the doubly exponential floor of [[S44621]] and makes the code route [[S44783]] unnecessary for EXPFLOOR.
