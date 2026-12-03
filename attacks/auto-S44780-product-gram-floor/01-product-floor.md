# A singly exponential Gram floor for block-product stabilizer lists

## Notation

- $V_1,\dots,V_N$ are finite-dimensional complex inner product spaces, the *factors*.
- For $B\subseteq[N]$, put $V_B=\bigotimes_{j\in B}V_j$, with $V_\emptyset=\mathbb C$. Then $V_{[N]}=V_B\otimes V_{[N]\setminus B}$ canonically.
- A *product list* is $\phi_i=\bigotimes_{j=1}^Na_{ij}$ for $i=1,\dots,k$, with every $a_{ij}\in V_j$ nonzero.
- Its *restriction* to $B$ is $a_i^B=\bigotimes_{j\in B}a_{ij}\in V_B$, with $a_i^\emptyset=1$.
- $A_B:\mathbb C^k\to V_B$ is the map $c\mapsto\sum_ic_ia_i^B$, with kernel $R(B)$ and rank $r(B)=k-\dim R(B)$, the dimension of $\mathrm{span}\{a_i^B\}$.
- For $j\in[N]$ and a linear functional $w$ on $V_j$, put $D^{(j)}_w=\mathrm{diag}\big(w(a_{1j}),\dots,w(a_{kj})\big)$.

Nothing is assumed about the letters $a_{ij}$ of one factor. They may be linearly dependent, as the six stabilizer rays of a qubit are.

## Lemma 1 (restriction)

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

## Lemma 2 (dropping factors)

Let $\phi_i=\bigotimes_ja_{ij}$ be a product list of unit vectors, so that every $\|a_{ij}\|=1$, with Gram matrix $G$. For every $B\subseteq[N]$, $\lambda_{\min}(G)\ge\lambda_{\min}(G_B)$, where $G_B=(\langle a_i^B|a_l^B\rangle)_{il}$.

**Proof.**
- Overlaps of product vectors factor, so $G=G_B\circ G_{B^c}$, an entrywise product. Both factors are Gram matrices and hence positive semidefinite.
- $G_{B^c}$ has unit diagonal, since every $a_i^{B^c}$ is a unit vector.
- Put $\lambda=\lambda_{\min}(G_B)$. Then $G_B-\lambda I\succeq0$, so Schur's product theorem gives $(G_B-\lambda I)\circ G_{B^c}\succeq0$.
- Hence $G\succeq\lambda\,(I\circ G_{B^c})=\lambda I$. $\square$

This is [[S4561]](2) for unit vectors in place of unimodular functions. The proof is the same.

## Theorem 3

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

## Remarks

1. **Where it sits.**
   - From above, product lists reach $1/(2^k-1)$ ([[S44580]]) and about $9^{-k/4}$ ([[S41668]]). So the true exponent for product lists lies between linear and quadratic in $k$.
   - From below, the general floor of [[S44621]] is doubly exponential.
2. **What is new.**
   - The integrality floor [[S44782]](1) depends on $n$ through $\sum_iD(L_0,L_i)$. Lemma 1 removes $n$ for block-product lists: only $k-1$ blocks ever matter.
   - [[S4561]] and [[S4564]] already drop coordinates on which a list of words stays *injective*. That is enough for alphabets of independent letters, but not for stabilizer letters, which are dependent: $|0\rangle,|1\rangle,|{+}\rangle$ are three distinct letters with a relation. Lemma 1 asks for linear independence instead, and still needs only $k-1$ factors.
3. **What it does not reach.** Entangled lists have no tensor factors to drop. For them, the code conjecture [[S44781]] is the analogue of Lemma 1: a code projection that keeps independence on a few logical qubits.
