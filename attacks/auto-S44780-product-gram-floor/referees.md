# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s45020

## Referee report on S45020 (Lemma 1 of README.md#01-product-floor)

Fresh-context referee, 2026-12-03. Every step re-derived; no claim of the proof file taken on trust.

### Statement checked

For nonzero letters $a_{ij}\in V_j$ (finite-dimensional complex spaces, no condition on the letters within a factor), if $\phi_i=\bigotimes_ja_{ij}$, $i=1,\dots,k$, are linearly independent, some $B\subseteq[N]$ with $|B|\le k-1$ has $a_1^B,\dots,a_k^B$ linearly independent; and $k-1$ cannot be lowered. The proof uses no inner product, so the Statement's "vector spaces" (the proof file's Notation says inner product spaces) is harmless.

### Step-by-step check

**Step 1, identity (1).** Under $V_{B\cup\{j\}}=V_B\otimes V_j$, $A_{B\cup\{j\}}c=\sum_ic_i\,a_i^B\otimes a_{ij}$. Applying $\mathrm{id}_{V_B}\otimes w$ gives $\sum_ic_iw(a_{ij})a_i^B=A_B(D^{(j)}_wc)$. So $c\in R(B\cup\{j\})$ implies $D^{(j)}_wc\in R(B)$. Correct for every $w\in V_j^*$, including $B=\emptyset$ (then $A_\emptyset c=\sum_ic_i$).

**Step 2, generic functional and monotonicity.** For $a_{ij}\ne0$ the annihilator $\{w:w(a_{ij})=0\}$ is a hyperplane of $V_j^*$. A vector space over an infinite field is not a finite union of proper subspaces, so $w^0_j$ with $w^0_j(a_{ij})\ne0$ for all $i$ exists and $D^{(j)}_{w^0_j}$ is invertible. Then (1) gives an injection $R(B\cup\{j\})\to R(B)$, so $r(B\cup\{j\})\ge r(B)$. Correct.

**Step 3, stalled set.** Assume $r(B)<k$ and $r(B\cup\{j\})=r(B)$ for every $j\notin B$.
- $X_j=R(B\cup\{j\})$ has $\dim X_j=k-r(B\cup\{j\})=\dim R(B)$. The invertible $D^{(j)}_{w^0_j}$ maps $X_j$ into $R(B)$ with the same dimension, so $D^{(j)}_{w^0_j}X_j=R(B)$. Checked.
- Hence $X_j=(D^{(j)}_{w^0_j})^{-1}R(B)$, and (1) for arbitrary $w$ reads $D^{(j)}_w(D^{(j)}_{w^0_j})^{-1}R(B)\subseteq R(B)$, i.e. $M^{(j)}_wR(B)\subseteq R(B)$. Checked; this uses the stall hypothesis separately for each $j\notin B$, which is what is assumed.
- $J=[N]\setminus B\ne\emptyset$ because $r([N])=k>r(B)$ (independence of the $\phi_i$). Checked.
- Iterated contraction: $(\mathrm{id}_{V_B}\otimes w_1\otimes\cdots\otimes w_p)(A_{[N]}c)=\sum_ic_i\prod_tw_t(a_{ij_t})\,a_i^B=A_B(\prod_tD^{(j_t)}_{w_t}c)$, by direct expansion. Since $D^{(j_t)}_{w_t}=M^{(j_t)}_{w_t}D^{(j_t)}_{w^0_{j_t}}$ and all these matrices are diagonal, hence commute, $\prod_tD^{(j_t)}_{w_t}=(\prod_tM^{(j_t)}_{w_t})E$. Checked.
- For $c\in Y=E^{-1}R(B)$, $Ec\in R(B)$, and each $M$ preserves $R(B)$, so $(\prod_tM)Ec\in R(B)$ and $A_B$ kills it. Checked.
- Pure tensors $w_1\otimes\cdots\otimes w_p$ span $(V_J)^*\cong\bigotimes_tV_{j_t}^*$ (finite dimensions). If $x\in V_B\otimes V_J$ satisfies $(\mathrm{id}\otimes\psi)x=0$ for all $\psi\in V_J^*$, write $x=\sum_\alpha e_\alpha\otimes y_\alpha$ over a basis $e_\alpha$ of $V_B$; then $\psi(y_\alpha)=0$ for all $\psi$, so every $y_\alpha=0$ and $x=0$. Checked.
- So $Y\subseteq R([N])$ with $\dim Y=\dim R(B)=k-r(B)>0$, contradicting $R([N])=0$. Correct.

**Step 4, greedy count.** $A_\emptyset c=\sum_ic_i$ is a nonzero functional on $\mathbb C^k$ ($k\ge1$), so $r(\emptyset)=1$. While $r(B_t)<k$, Step 3 provides $j\notin B_t$ with $r(B_t\cup\{j\})\ne r(B_t)$, hence $\ge r(B_t)+1$ by Step 2. Each step adds one factor and raises $r$ by at least one, so $r=k$ is reached after at most $k-1$ steps, giving $|B|\le k-1$. For $k=1$ the set $B=\emptyset$ works, since $a_1^\emptyset=1\ne0$. Correct.

**Sharpness.** On $N=k-1$ qubits take $|0^{k-1}\rangle$ and $e_t$ (a single $1$ at qubit $t$), $t=1,\dots,k-1$: $k$ distinct computational basis vectors, hence independent. If $B$ is a proper subset of the qubits, pick a dropped qubit $t$; then $e_t^B=|0\rangle^{\otimes B}=(0^{k-1})^B$, two equal vectors in the list, so the restriction is dependent. Hence the only good $B$ is $[k-1]$, of size $k-1$. This holds for every $k\ge2$ (and trivially for $k=1$, $N=0$). So "cannot be lowered" holds for every $k$. Correct.

### Attempts to break it

- **$k=2$.** Two independent product vectors cannot be parallel in every factor (else $\phi_1\parallel\phi_2$), and a factor where they are not parallel is a valid $B$ of size $1$. Agrees.
- **Dependent letters, $k=3$.** $|000\rangle,|111\rangle,|{+}{+}{+}\rangle$: every single factor has letters $|0\rangle,|1\rangle,|{+}\rangle$ of rank $2$; the pair $\{1,2\}$ gives $|00\rangle,|11\rangle,|{+}{+}\rangle$, rank $3$. $|B|=2=k-1$. Agrees.
- **Repeated letters (a factor that never helps).** $|000\rangle,|001\rangle,|01{+}\rangle$: factor 1 has one repeated letter (stall, $r=1$); factor 2 gives rank 2, factor 3 rank 2; $\{2,3\}$ gives $|00\rangle,|01\rangle,|1{+}\rangle$, rank 3. Agrees.
- **Dependent letters, $k=4$, $N=4$, tight case.** $|0000\rangle,|{+}{+}{+}{+}\rangle,|1111\rangle,|{-}{-}{-}{-}\rangle$ are independent. On any two factors $|{+}{+}\rangle+|{-}{-}\rangle=|00\rangle+|11\rangle$, so the rank is $3$; on any three factors the even and odd parts of $|{+}{+}{+}\rangle\pm|{-}{-}{-}\rangle$ separate and the rank is $4$. So $k-1=3$ factors are needed and suffice; Step 3 correctly predicts that a stalled pair $B$ cannot stall at every outside factor. Agrees.
- **Infinite field.** The only place the field matters is the generic functional of Step 2; over $\mathbb C$ it exists. (Over $\mathbb F_2$ the step could fail, but the Statement is over $\mathbb C$.)
- **Hidden hypotheses.** None found: no inner product, no normalisation, no independence of letters, no bound on $\dim V_j$, and $N$ arbitrary (for $N=0$ independence forces $k\le1$).

### Remarks (optional)

1. The proof file's Notation calls the $V_j$ inner product spaces; the Statement says vector spaces. The proof never uses an inner product, so the Statement as worded is the one proved.
2. The sharpness sentence in the proof file says "any proper subset"; this covers all sets of size $<k-1$, as the Statement needs.

Verdict: Correct

# 03-referee-s45021

## Referee report on S45021 (Lemma 2 and Theorem 3 of README.md#01-product-floor)

Fresh-context referee, 2026-12-03. Every step re-derived. Cited as true: S45020 (refereed Correct in `referees.md#02-referee-s45020`), S44782(1) (refereed), S0001 (definitions).

### Statement checked

Blocks of at most $b\ge1$ qubits partition the $n$ qubits; $\phi_1,\dots,\phi_k$ ($k\ge1$) are linearly independent unit stabilizer states, each a tensor product over the blocks of unit stabilizer states on the blocks. Claim: $\lambda_{\min}(G)\ge e^{-1}2^{-b(k-1)^2}\ge2^{-(b+2)k^2}$, and for product stabilizer states $\lambda_{\min}(G)\ge e^{-1}2^{-(k-1)^2}$ on any number of qubits.

### Lemma 2 (dropping factors)

- **Factorisation.** For product vectors over a fixed factor decomposition, $\langle\phi_i|\phi_l\rangle=\prod_j\langle a_{ij}|a_{lj}\rangle=\langle a_i^B|a_l^B\rangle\cdot\langle a_i^{B^c}|a_l^{B^c}\rangle$. So $G=G_B\circ G_{B^c}$ entrywise. Both are Gram matrices, hence positive semidefinite. Checked.
- **Unit diagonal.** $\|a_i^{B^c}\|=\prod_{j\notin B}\|a_{ij}\|=1$, so $(G_{B^c})_{ii}=1$. For $B^c=\emptyset$, $G_\emptyset$ is the all-ones matrix, still unit diagonal. Checked.
- **Schur step.** $\lambda=\lambda_{\min}(G_B)\ge0$ and $G_B-\lambda I\succeq0$. Schur's product theorem: $(G_B-\lambda I)\circ G_{B^c}\succeq0$. Expanding, $(G_B-\lambda I)\circ G_{B^c}=G-\lambda\,(I\circ G_{B^c})=G-\lambda I$. So $G\succeq\lambda I$. Correct.

### Theorem 3

- **$k=1$.** $G=(1)$, and $1\ge e^{-1}=e^{-1}2^{0}$ and $1\ge2^{-(b+2)}$. Checked.
- **Setting up Lemma 1 ($k\ge2$).** Factors $V_j=(\mathbb C^2)^{\otimes(\text{block }j)}$, letters $a_{ij}$ the block states, all nonzero (unit). $\phi_i=\bigotimes_ja_{ij}$ up to the canonical reordering of qubits, which is a fixed unitary and changes no Gram matrix or linear dependence. The $\phi_i$ are independent, so S45020 gives $B$ with $|B|\le k-1$ and $a_1^B,\dots,a_k^B$ independent. $B\ne\emptyset$ since $r(\emptyset)=1<k$. Checked.
- **Restrictions are unit stabilizer states.** A tensor product of stabilizer states on disjoint qubit sets is a stabilizer state on the union (its stabilizer group is the product of the groups; equivalently it is the Clifford image $C_1\otimes\cdots\otimes C_p|0^m\rangle$ of $|0^m\rangle$). Its norm is the product of norms, $1$. So each $a_i^B$ is a unit stabilizer state on $m=\sum_{j\in B}|\text{block }j|$ qubits, with $1\le m\le b|B|\le b(k-1)$. Checked.
- **Hypotheses of S44782(1) on $m$ qubits.** Linearly independent: by Lemma 1. Unit stabilizer states: just shown. $L_i\subset\mathbb F_2^{2m}$ their Lagrangians; $L_0=L_1$ is Lagrangian. $D(L_1,L_1)=m-m=0$ and $D(L_1,L_i)=m-\dim(L_1\cap L_i)\le m$. So $\sum_iD(L_1,L_i)\le(k-1)m$, and
$$\lambda_{\min}(G_B)\ge e^{-1}2^{-(k-1)m}\ge e^{-1}2^{-(k-1)\,b(k-1)}=e^{-1}2^{-b(k-1)^2}.$$
  The monotonicity in the exponent is in the right direction ($m\le b(k-1)$, so $2^{-(k-1)m}\ge2^{-b(k-1)^2}$). Checked.
- **Transfer.** Lemma 2 with the block factorisation (unit letters) gives $\lambda_{\min}(G)\ge\lambda_{\min}(G_B)$, where $G_B$ is exactly the Gram matrix of the restricted list used in S44782. Checked.
- **Second inequality.** $e^{-1}\approx0.3679>1/4$, so $e^{-1}2^{-b(k-1)^2}>2^{-2-b(k-1)^2}$. And $2+b(k-1)^2\le2k^2+bk^2=(b+2)k^2$ for $k\ge1$, since $2\le2k^2$ and $(k-1)^2\le k^2$. Hence $\ge2^{-(b+2)k^2}$. Checked (also at $k=1$: $e^{-1}\ge2^{-(b+2)}$).
- **Product case.** With $b=1$ every block is a single qubit, the bound reads $e^{-1}2^{-(k-1)^2}$, and nothing depends on $n$. Checked.

### Attempts to break it

- **$k=2$, $(|0\rangle,|{+}\rangle)$.** $\lambda_{\min}=1-2^{-1/2}\approx0.293\ge e^{-1}/2\approx0.184$. In general for $k=2$ the overlap of distinct stabilizer rays is at most $2^{-1/2}$, so $\lambda_{\min}\ge0.293$, consistent.
- **$k=3$, $(|00\rangle,|0{+}\rangle,|{+}{+}\rangle)$.** With $s=2^{-1/2}$, $G$ has off-diagonals $s,\tfrac12,s$. The antisymmetric vector $(1,0,-1)$ gives eigenvalue $\tfrac12$; the symmetric block is $\begin{pmatrix}3/2&1\\1&1\end{pmatrix}$ with least eigenvalue $(5/2-\sqrt{17/4})/2\approx0.219$. Bound: $e^{-1}2^{-4}\approx0.023$. Consistent.
- **Known extremal product lists.** $1/(2^k-1)$ (S44580) and about $9^{-k/4}$ (S41668) are far above $e^{-1}2^{-(k-1)^2}$ for every $k\ge2$ (e.g. $k=3$: $1/7$ against $0.023$). No contradiction possible from these.
- **Phases.** Block states are unit stabilizer states only up to the phase of the tensor product; $\phi_i\mapsto e^{i\theta_i}\phi_i$ conjugates $G$ by a diagonal unitary and leaves $\lambda_{\min}$ unchanged, so the phase convention of S0001 does not matter.
- **Hidden hypotheses.** None found. The block partition is common to all $k$ states, which the Statement says ("a tensor product over the blocks", one fixed partition). $n$ is arbitrary, blocks may have different sizes $\le b$, and $B$ may contain blocks of mixed sizes; the count $m\le b|B|$ covers this.

### Remarks (optional)

1. "Product stabilizer states" in the last sentence of the Statement should be read as tensor products of single-qubit stabilizer states, which is the $b=1$ instance. The other reading (a stabilizer state that is a product state) gives the same class: the reduced state of a stabilizer state on a set of qubits is proportional to the projector onto a stabilizer code, so a pure single-qubit marginal is a stabilizer state. Either way the claim is proved.
2. Lemma 2 needs $\|a_{ij}\|=1$ only through $\|a_i^{B^c}\|=1$; in Theorem 3 the block states are unit, so this holds.
3. The Description's sentence that the class "contains every known extremal example" and the exponent bracketing were not checked; they are not part of the Statement.

Verdict: Correct

# 05-referee-s45022

Verdict: Correct

## Referee report on S45022 (proof: README.md#04-barnes-wall-floor)

Referee: fresh-context agent, 2026-12-03. Read: the card S45022, the proof file `README.md#04-barnes-wall-floor` (Lemma A, Theorem B), the definition card S0001, and the statement of S44780 (from its dossier). Every step below was redone by hand.

### 1. Lattice recursion

- **Module.** $L_n\times L_n$ is a $\mathbb Z[i]$-module and $\Phi:(u,v)\mapsto2^{-1/2}(u,u+\varphi v)$ is $\mathbb C$-linear, hence $\mathbb Z[i]$-linear. So $L_{n+1}=\Phi(L_n\times L_n)$ is a $\mathbb Z[i]$-submodule. Correct.
- **Minimum.** For $x=\Phi(u,v)\ne0$, $2\|x\|^2=\|u\|^2+\|u+\varphi v\|^2$, and $u$, $v$, $u+\varphi v$ all lie in $L_n$ (module property). The four cases are exhaustive and each gives at least $2$:
  - $v=0$: then $u\ne0$ and the sum is $2\|u\|^2\ge2$.
  - $u=0$: then $v\ne0$ and the sum is $|\varphi|^2\|v\|^2=2\|v\|^2\ge2$.
  - $u+\varphi v=0$, $v\ne0$: $u=-\varphi v$, sum $2\|v\|^2\ge2$.
  - otherwise both $u$ and $u+\varphi v$ are nonzero: sum $\ge1+1$.
- **Exactly 1.** The minimum is attained: $\Phi(u,0)$ with $\|u\|=1$ has norm $1$, starting from $1\in L_0$. The proof only needs the lower bound.
- No gap.

### 2. Paulis as automorphisms

- **The class $\mathcal P_n$.** Closure under products: $AB-I=A(B-I)+(A-I)$ and $A(\varphi L_n)=\varphi AL_n\subseteq\varphi L_n$ because $A$ is $\mathbb C$-linear. Closure under inverses: $P^{-1}-I=-P^{-1}(P-I)$. Both correct.
- **$iI$.** $i-1=i\varphi$, so $(iI-I)L_n=i\varphi L_n\subseteq\varphi L_n$. Correct.
- **$I\otimes Q$, $Q\in\mathcal P_n$.** $Qx=\Phi(Qu,Qv)\in L_{n+1}$ and $(Q-I)x=\varphi\,\Phi(u',v')$ with $(Q-I)u=\varphi u'$, $(Q-I)v=\varphi v'$. Correct; the inverse $Q^{-1}\in\mathcal P_n$ by closure at level $n$.
- **$X_1$.** $X_1(u,w)=(w,u)$, so $X_1x=\Phi(u+\varphi v,-v)$: check $(u+\varphi v)+\varphi(-v)=u$. Then $(X_1-I)x=2^{-1/2}(\varphi v,-\varphi v)=\varphi\,\Phi(v,v'')$ with $\varphi v''=-2v$, i.e. $v''=-(1-i)v\in L_n$. Correct.
- **$Z_1$.** $Z_1x=2^{-1/2}(u,-u-\varphi v)=\Phi(u,v')$ with $\varphi v'=-2u-\varphi v$, i.e. $v'=-(1-i)u-v$. Then $(Z_1-I)x=2^{-1/2}(0,-2(u+\varphi v))=\varphi\,\Phi(0,v'')$ with $\varphi^2v''=-2(u+\varphi v)$; since $\varphi^2=2i$, $v''=i(u+\varphi v)$. Correct.
- $Y_j=iX_jZ_j$ is covered by "products of $X_j$, $Z_j$, $iI$". $PL_n=L_n$ follows from $PL_n\subseteq L_n$ and $P^{-1}L_n\subseteq L_n$. Paulis are unitary, so they are norm-preserving lattice automorphisms.
- The base case $n=0$ (only $iI$) and the step $n=0\to1$ (no later qubits) are consistent.
- No gap.

### 3. Stabilizer states lie in $L_n$

- **Base.** For $n=0$, $\omega=\bar s$ gives $\omega s=1\in\mathbb Z[i]$. The convention "a 0-qubit stabilizer state is a unit scalar" is exactly what (F1) produces when $n+1=1$.
- **(F1).** If $(I+Z_1)s\ne0$ then $|0\rangle\otimes a/\|a\|$ is a stabilizer state (Pauli measurement), and a stabilizer state $|0\rangle\otimes a''$ has $a''$ a stabilizer state (multiply generators by $Z_1$ where needed and restrict). Standard; cited rather than proved, which is acceptable.
- **(F2).** If no $g\in S$ anticommutes with $Z_1$, then $Z_1$ commutes with $S$, preserves the one-dimensional joint eigenspace $\mathbb Cs$, so $Z_1s=\pm s$ and $\pm Z_1\in S$ ($S$ is the full group of Hermitian Paulis fixing $s$). The file's one-line "maximal abelian" justification is terse but correct. An element anticommuting with $Z_1$ acts as $X$ or $Y$ on qubit 1.
- **Case $Z_1\in S$.** $s=(a',0)$. With $\omega'=\varphi\omega/\sqrt2$ (a unit), $\omega's=2^{-1/2}(\varphi\omega a',0)=\Phi(u,v)$ with $u=\varphi\omega a'\in L_n$, $v=-\omega a'$, $u+\varphi v=0$. Correct. The extra phase $\varphi/\sqrt2$ is needed: with $\omega$ alone one would need $u=\sqrt2\,\omega a'\notin L_n$ in general.
- **Case $-Z_1\in S$.** $s=(0,b')$ and $\omega's=2^{-1/2}(0,\varphi\omega b')=\Phi(0,\omega b')$. Correct.
- **Case $\pm Z_1\notin S$.** For $g=X\otimes Q$: $g(a,b)=(Qb,Qa)$, so $b=Qa$. For $g=Y\otimes Q$: $g(|0\rangle a+|1\rangle b)=i|1\rangle Qa-i|0\rangle Qb$, so $b=iQa$. Signs of $g$ go into $Q$. Hence $b=\gamma Pa$ with $\gamma\in\{\pm1,\pm i\}$ and $P$ an $n$-qubit Pauli. $P$ is unitary, so $\|a\|=\|b\|=2^{-1/2}$, $a\ne0$, and (F1) applies. With $u=\omega a'\in L_n$, $v=\frac{\gamma-1}{\varphi}Pu+\frac{(P-I)u}{\varphi}$. Here $\frac{\gamma-1}{\varphi}\in\{0,\,-1+i,\,i,\,-1\}$ for $\gamma=1,-1,i,-i$, all in $\mathbb Z[i]$, and the second term lies in $L_n$ by Lemma A(2) at level $n$. Correct.
- **Hand tests** (all pass; $\Phi_1$ denotes the level-1 map).
  - $|0\rangle$: $Z\in S$, $a'=1$, $\omega=1$: $\tfrac{\varphi}{\sqrt2}|0\rangle=2^{-1/2}(\varphi,0)=\Phi(\varphi,-1)$.
  - $|+\rangle$: $X\in S$, $\gamma=1$, $P=I$: $\Phi(1,0)=2^{-1/2}(1,1)$.
  - $|{+}i\rangle$: $Y\in S$, $\gamma=i$, $u=1$, $v=(i-1)/\varphi=i$, $u+\varphi v=1+(1+i)i=i$: $\Phi(1,i)=2^{-1/2}(1,i)$.
  - Graph state $\tfrac12(1,1,1,-1)$: $X_1Z_2\in S$, $a'=|+\rangle$, $u=2^{-1/2}(1,1)=\Phi_1(1,0)$, $\gamma=1$, $P=Z$. $v=(Z-I)u/\varphi=2^{-1/2}(0,-(1-i))=\Phi_1(0,i)$, since $\varphi i=-(1-i)$. Then $u+\varphi v=2^{-1/2}(1,1-\varphi(1-i))=2^{-1/2}(1,-1)$, so $\Phi(u,v)=\tfrac12(1,1,1,-1)$.
  - $(|00\rangle+i|11\rangle)/\sqrt2$: $Y_1X_2\in S$ ($Y\otimes X$: $|00\rangle\mapsto i|11\rangle$, $|11\rangle\mapsto-i|00\rangle$). $a'=|0\rangle$, $\omega=\varphi/\sqrt2$, $u=2^{-1/2}(\varphi,0)$, $\gamma=i$, $P=X$. $v=(iXu-u)/\varphi=2^{-1/2}(-1,i)=\Phi_1(-1,1)$. Then $\Phi(u,v)=\tfrac12(\varphi,0,0,i\varphi)=\omega s$, of norm $1$.
- No gap.

### 4. Minkowski step

- **Rank.** A real relation $\sum_j(a_jv_j+b_j\,iv_j)=0$ is the complex relation $\sum_j(a_j+ib_j)v_j=0$, so all $a_j=b_j=0$. Thus $\Lambda=\mathbb Z\{v_j,iv_j\}$ is a lattice of rank $2k$ in its real span $E$ (finitely many $\mathbb R$-independent generators; discreteness is automatic).
- **Minimum.** $\Lambda\subseteq L_n$ since $L_n$ is a $\mathbb Z[i]$-module containing each $v_j$; by Lemma A(1) every nonzero point has norm $\ge1$, so the open unit ball of $E$ meets $\Lambda$ only in $0$.
- **Volume.** The unit ball of $\mathbb R^{2k}$ has volume $\pi^{k}/\Gamma(k+1)=\pi^k/k!$, radius $1$ as used. Minkowski (contrapositive of "$\mathrm{vol}(K)>2^{d}\,\mathrm{covol}\Rightarrow K\cap\Lambda\ne\{0\}$", $d=2k$) gives $\pi^k/k!\le4^k\,\mathrm{covol}(\Lambda)$. Lebesgue measure on $E$ and the covolume are both taken for the Euclidean structure $\mathrm{Re}\langle x|y\rangle$, so they match.
- **Covolume.** With $\langle\cdot|\cdot\rangle$ antilinear in the first slot, $\mathrm{Re}\langle v_j|iv_l\rangle=-\mathrm{Im}\,G'_{jl}$ and $\mathrm{Re}\langle iv_j|v_l\rangle=\mathrm{Im}\,G'_{jl}$, so the real Gram is $\begin{pmatrix}\mathrm{Re}\,G'&-\mathrm{Im}\,G'\\\mathrm{Im}\,G'&\mathrm{Re}\,G'\end{pmatrix}$, the realification of $G'=D^*GD$. Its determinant is $|\det G'|^2=(\det G')^2$ (each eigenvalue of the Hermitian $G'$ appears twice). Hence $\mathrm{covol}(\Lambda)=\sqrt{(\det G')^2}=\det G'=|\det D|^2\det G=\det G$: the power is exactly one.
- **Conclusion.** $\det G\ge\pi^k/(4^kk!)$. Sanity check $k=1$: $1\ge\pi/4$. Correct.

### 5. From $\det G$ to $\lambda_{\min}$

- $k=1$: $G=(1)$, and $1\ge\pi/(4e)$.
- $k\ge2$: the eigenvalues are positive with sum $\mathrm{tr}\,G=k$. The other $k-1$ eigenvalues sum to $k-\lambda_{\min}\le k$, so by AM-GM their product is at most $(k/(k-1))^{k-1}=(1+\frac1{k-1})^{k-1}<e$. Hence $\det G<e\,\lambda_{\min}$, i.e. $\lambda_{\min}>\det G/e\ge\pi^k/(e4^kk!)$. Correct.
- $\pi^k/(e4^kk!)\ge e^{-1}(\pi/(4k))^k$ is $k!\le k^k$. Correct.
- $e^{-1}(\pi/(4k))^k\ge2^{-3k^2}$ is $k\log_2k+k\log_2(4/\pi)+\log_2e\le3k^2$, with $\log_2(4/\pi)\approx0.3485$ and $\log_2e\approx1.4427$. Using $\log_2k\le k-1$ for integers $k\ge1$, the left side is at most $k^2-0.65k+1.45$, and $3k^2-(k^2-0.65k+1.45)=2k^2+0.65k-1.45\ge1.2>0$ for $k\ge1$. Correct; at $k=1$ directly: $1.79\le3$.
- The refinement $\log_2(1/\lambda_{\min})\le k\log_2k+0.35k+1.45$ also follows from these numbers.

### 6. Statement versus proof

- The card's statement (any $n\ge1$, any $k\ge1$, linearly independent unit stabilizer states) is exactly Theorem B plus the closing chain to $2^{-3k^2}$. No hypothesis on $n$ or $k$ is hidden; for $k>2^n$ the hypothesis is empty.
- The stabilizer-group characterisation used in Lemma A(3) is equivalent to the Clifford-orbit definition in S0001.
- "EXPFLOOR holds with $A=3$, $C=2$": the statement of S44780 asks for $\lambda_{\min}\ge2^{-Ak^C}$ with $A,C\ge1$, and $2^{-3k^2}$ is that. Correct.
- Not part of the statement, but checked: the Kalra–Sinha conversion $\lambda_{\min}\ge e^{-1}(2k)^{-(2k+1)}$ (from $1/\lambda_{\min}=\max\|c\|_2^2\le\max\|c\|_1^2$) and the comparison with S45021 ($2^{-(k-1)^2}$ against $\pi^k/(4^kk!)$: larger for $k=1,2$, smaller from $k=3$, where $1/16<\pi^3/384\approx0.081$) are both right.

### Required fixes

None. Optional polish only:
- In (F2), replace "maximal abelian" by the one-line eigenspace argument of Section 3 above.
- State in Lemma A(1) that the minimum $1$ is attained (not used).
