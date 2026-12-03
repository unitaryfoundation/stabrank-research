# Referee report on S45021 (Lemma 2 and Theorem 3 of 01-product-floor.md)

Fresh-context referee, 2026-12-03. Every step re-derived. Cited as true: S45020 (refereed Correct in `02-referee-s45020.md`), S44782(1) (refereed), S0001 (definitions).

## Statement checked

Blocks of at most $b\ge1$ qubits partition the $n$ qubits; $\phi_1,\dots,\phi_k$ ($k\ge1$) are linearly independent unit stabilizer states, each a tensor product over the blocks of unit stabilizer states on the blocks. Claim: $\lambda_{\min}(G)\ge e^{-1}2^{-b(k-1)^2}\ge2^{-(b+2)k^2}$, and for product stabilizer states $\lambda_{\min}(G)\ge e^{-1}2^{-(k-1)^2}$ on any number of qubits.

## Lemma 2 (dropping factors)

- **Factorisation.** For product vectors over a fixed factor decomposition, $\langle\phi_i|\phi_l\rangle=\prod_j\langle a_{ij}|a_{lj}\rangle=\langle a_i^B|a_l^B\rangle\cdot\langle a_i^{B^c}|a_l^{B^c}\rangle$. So $G=G_B\circ G_{B^c}$ entrywise. Both are Gram matrices, hence positive semidefinite. Checked.
- **Unit diagonal.** $\|a_i^{B^c}\|=\prod_{j\notin B}\|a_{ij}\|=1$, so $(G_{B^c})_{ii}=1$. For $B^c=\emptyset$, $G_\emptyset$ is the all-ones matrix, still unit diagonal. Checked.
- **Schur step.** $\lambda=\lambda_{\min}(G_B)\ge0$ and $G_B-\lambda I\succeq0$. Schur's product theorem: $(G_B-\lambda I)\circ G_{B^c}\succeq0$. Expanding, $(G_B-\lambda I)\circ G_{B^c}=G-\lambda\,(I\circ G_{B^c})=G-\lambda I$. So $G\succeq\lambda I$. Correct.

## Theorem 3

- **$k=1$.** $G=(1)$, and $1\ge e^{-1}=e^{-1}2^{0}$ and $1\ge2^{-(b+2)}$. Checked.
- **Setting up Lemma 1 ($k\ge2$).** Factors $V_j=(\mathbb C^2)^{\otimes(\text{block }j)}$, letters $a_{ij}$ the block states, all nonzero (unit). $\phi_i=\bigotimes_ja_{ij}$ up to the canonical reordering of qubits, which is a fixed unitary and changes no Gram matrix or linear dependence. The $\phi_i$ are independent, so S45020 gives $B$ with $|B|\le k-1$ and $a_1^B,\dots,a_k^B$ independent. $B\ne\emptyset$ since $r(\emptyset)=1<k$. Checked.
- **Restrictions are unit stabilizer states.** A tensor product of stabilizer states on disjoint qubit sets is a stabilizer state on the union (its stabilizer group is the product of the groups; equivalently it is the Clifford image $C_1\otimes\cdots\otimes C_p|0^m\rangle$ of $|0^m\rangle$). Its norm is the product of norms, $1$. So each $a_i^B$ is a unit stabilizer state on $m=\sum_{j\in B}|\text{block }j|$ qubits, with $1\le m\le b|B|\le b(k-1)$. Checked.
- **Hypotheses of S44782(1) on $m$ qubits.** Linearly independent: by Lemma 1. Unit stabilizer states: just shown. $L_i\subset\mathbb F_2^{2m}$ their Lagrangians; $L_0=L_1$ is Lagrangian. $D(L_1,L_1)=m-m=0$ and $D(L_1,L_i)=m-\dim(L_1\cap L_i)\le m$. So $\sum_iD(L_1,L_i)\le(k-1)m$, and
$$\lambda_{\min}(G_B)\ge e^{-1}2^{-(k-1)m}\ge e^{-1}2^{-(k-1)\,b(k-1)}=e^{-1}2^{-b(k-1)^2}.$$
  The monotonicity in the exponent is in the right direction ($m\le b(k-1)$, so $2^{-(k-1)m}\ge2^{-b(k-1)^2}$). Checked.
- **Transfer.** Lemma 2 with the block factorisation (unit letters) gives $\lambda_{\min}(G)\ge\lambda_{\min}(G_B)$, where $G_B$ is exactly the Gram matrix of the restricted list used in S44782. Checked.
- **Second inequality.** $e^{-1}\approx0.3679>1/4$, so $e^{-1}2^{-b(k-1)^2}>2^{-2-b(k-1)^2}$. And $2+b(k-1)^2\le2k^2+bk^2=(b+2)k^2$ for $k\ge1$, since $2\le2k^2$ and $(k-1)^2\le k^2$. Hence $\ge2^{-(b+2)k^2}$. Checked (also at $k=1$: $e^{-1}\ge2^{-(b+2)}$).
- **Product case.** With $b=1$ every block is a single qubit, the bound reads $e^{-1}2^{-(k-1)^2}$, and nothing depends on $n$. Checked.

## Attempts to break it

- **$k=2$, $(|0\rangle,|{+}\rangle)$.** $\lambda_{\min}=1-2^{-1/2}\approx0.293\ge e^{-1}/2\approx0.184$. In general for $k=2$ the overlap of distinct stabilizer rays is at most $2^{-1/2}$, so $\lambda_{\min}\ge0.293$, consistent.
- **$k=3$, $(|00\rangle,|0{+}\rangle,|{+}{+}\rangle)$.** With $s=2^{-1/2}$, $G$ has off-diagonals $s,\tfrac12,s$. The antisymmetric vector $(1,0,-1)$ gives eigenvalue $\tfrac12$; the symmetric block is $\begin{pmatrix}3/2&1\\1&1\end{pmatrix}$ with least eigenvalue $(5/2-\sqrt{17/4})/2\approx0.219$. Bound: $e^{-1}2^{-4}\approx0.023$. Consistent.
- **Known extremal product lists.** $1/(2^k-1)$ (S44580) and about $9^{-k/4}$ (S41668) are far above $e^{-1}2^{-(k-1)^2}$ for every $k\ge2$ (e.g. $k=3$: $1/7$ against $0.023$). No contradiction possible from these.
- **Phases.** Block states are unit stabilizer states only up to the phase of the tensor product; $\phi_i\mapsto e^{i\theta_i}\phi_i$ conjugates $G$ by a diagonal unitary and leaves $\lambda_{\min}$ unchanged, so the phase convention of S0001 does not matter.
- **Hidden hypotheses.** None found. The block partition is common to all $k$ states, which the Statement says ("a tensor product over the blocks", one fixed partition). $n$ is arbitrary, blocks may have different sizes $\le b$, and $B$ may contain blocks of mixed sizes; the count $m\le b|B|$ covers this.

## Remarks (optional)

1. "Product stabilizer states" in the last sentence of the Statement should be read as tensor products of single-qubit stabilizer states, which is the $b=1$ instance. The other reading (a stabilizer state that is a product state) gives the same class: the reduced state of a stabilizer state on a set of qubits is proportional to the projector onto a stabilizer code, so a pure single-qubit marginal is a stabilizer state. Either way the claim is proved.
2. Lemma 2 needs $\|a_{ij}\|=1$ only through $\|a_i^{B^c}\|=1$; in Theorem 3 the block states are unit, so this holds.
3. The Description's sentence that the class "contains every known extremal example" and the exponent bracketing were not checked; they are not part of the Statement.

Verdict: Correct
