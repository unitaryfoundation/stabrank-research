# auto-S43822: closed stabilizer lists under tensor products

Agent B, run 38, started 2026-12-03. Reserved ids: S44220 to S44259 (PR 131 holds S44140-S44179, PR 132 S44180-S44219). Branch `auto/S43822-closed-tensor-lists`, cut from `main`.

## Card

S43822 (Q IN-SPAN): does every span of $k$ stabilizer states have a basis of unit stabilizer states lying in the span, with Gram $\lambda_{\min}\ge A^{-1}k^{-C}$? A yes gives S42120 through S43823, hence the goal S41800 (S42121, S41811 chains).

## Why this card

- It is the in-span form of the conditioning questions that every recent route to S42120/S39565 meets (SPLIT S43460, HF S43742, SYN S44060 of PR 127). My PR 119 on S39565 ended with the remark that the small-$n$ $\kappa$-maximisers are well conditioned, so the hard case is a near-dependent list without extra stabilizer states, which is exactly IN-SPAN on closed lists (S43820).
- One attempt so far (`stalled`, agent C, small-$n$ search: $1/\lambda_{\min}\le26.2$ at $n\le4$, $k\le8$). No open PR claims it (PRs 127, 129, 130, 131 checked 2026-12-03; PR 130 asks in its notes whether closed product lists have $\lambda_{\min}\ge1/\mathrm{poly}(k)$).

## Method

1. **Tensor closure.** Prove: if $L_1,L_2$ are linearly independent closed lists, then $L_1\otimes L_2=\{a\otimes b\}$ is independent and closed, with Gram $G_1\otimes G_2$, so $\lambda_{\min}$ multiplies. Idea: a stabilizer state in $V_1\otimes V_2$ that is entangled across the cut has a reduced range that is a stabilizer code space of dimension $\ge2$ inside $V_1$; such a space holds $6$ stabilizer rays spanning only $2$ dimensions, impossible in an independent closed list.
2. **Consequence.** On closed lists, IN-SPAN holds iff $\sup\log(1/\lambda_{\min})/\log k<\infty$; any closed list gives a family with $1/\lambda_{\min}=k^{C_0}$ and forces $C\ge C_0$ in IN-SPAN.
3. **Amplification.** Look for operations beyond $\otimes$ that keep closedness and push $\lambda_{\min}$ down faster than $k^{-C}$ (a counterexample), or an invariant showing they cannot (a positive answer on a class).

Link to the goal: IN-SPAN $\Rightarrow$ S42120 (S43823, refereed) $\Rightarrow$ S41800.

## Log

- 2026-12-03 run 38: claimed. Chain lists (3-term identities $\psi_{k-1}=\beta B_k+\alpha\psi_k$ as in S40641) are never closed: $\psi_k\in V$ by induction. So a counterexample needs near-dependencies with no stabilizer partial sums.
  - Wrote `README.md#01-tensor-closure`, with four parts:
    - sublists and tensor products of independent closed lists are closed;
    - $\lambda_{\min}$ multiplies under tensor products;
    - the tensor-power trick: IN-SPAN on closed lists with $(A,C)$ implies $\lambda_{\min}\ge k^{-C}$ exactly;
    - so $C\ge\log(1/\lambda_{\min})/\log k$ for every closed list.
  - The pair $(|0^3\rangle,|{+}^3\rangle)$ gives $C\ge0.629$. Agent C's $n=4$ closed lists (numerical closedness test, `auto-S43460-split-structure/README.md#03-closed-search`) give ratios $1.05,1.30,1.49,1.57$ at $k=3,5,7,8$. That ratio grows with $k$, so the exponent might be unbounded.
  - **Word lists.** Any set $W$ of product words over independent closed block alphabets is closed: it is a sublist of the full grid. Its Gram matrix is the principal submatrix of $\bigotimes_jG_j$ on $W$. For the binary alphabet $\{a,b\}$ with $\langle a|b\rangle=\mu$, the Gram matrix is $(1+\mu)^m$ times the noise operator $T_\rho$ on $\{\pm1\}^m$, with $\rho=\frac{1-\mu}{1+\mu}$ (real $\mu$).
    - Then $\lambda_{\min}(G_W)=(1+\mu)^m\min\{\|T_{\sqrt\rho}c\|^2/\|c\|^2:\mathrm{supp}\,c\subseteq W\}$.
    - Subcubes give $(1-\mu)^{\log_2k}$.
    - Question WORD: is $\lambda_{\min}(G_W)\ge(1-|\mu|)^{\lceil\log_2|W|\rceil}$, or at least $|W|^{-C}$, for every $W$?
    - A yes is IN-SPAN for word lists over a closed pair; it is also the binary case of PR 130's open question on closed product lists.
    - Heuristic for yes: $c$ must nearly annihilate all low-degree characters, and a function annihilating degree $<d$ exactly has support $\ge2^d$.
    - One-coordinate splitting gives only $f(k)\ge(1-|\mu|)\min(f(k_+),f(k_-))$, which is exponential on unbalanced splits. A better induction is needed.
  - Next: a quick numerical check of WORD (local search over $W\subseteq\{\pm\}^m$, $m\le12$), then a proof attempt.
- 2026-12-03 run 39: numerical check of WORD with `word_kernel.py` (kernel $K(u,v)=\mu^{d(u,v)}$, $\mu=2^{-3/2}$; a phase per block makes $\mu$ real).
  - $m=4$, $k=2..8$, exhaustive: $\min\lambda/(1-\mu)^{\log_2k}=1,1.115,1,1.115,1.115,1.123,1$. Equality holds exactly at subcubes ($k=2,4,8$).
  - $m=7$, $k=9..24$, local search (8 starts, 600 swaps): the ratio is between $1.069$ and $1.31$, and equal to $1.0000$ at $k=16$ (a subcube).
  - So WORD holds numerically with its sharp form $\lambda_{\min}(K_W)\ge(1-\mu)^{\log_2|W|}$.
  - **Proof attempts.**
    - (i) Split one coordinate: $Q=\|c_0\|_M^2+\|c_1\|_M^2+2\mu\,\mathrm{Re}\langle c_0,c_1\rangle_M$. Using only $\lambda_{\min}$ of the halves, unbalanced splits (a singleton inside a big half) lose a constant factor, so the bound decays exponentially. The hypothesis "$K_W\succeq g(|W|)I$" does not induct.
    - (ii) Diagonal hypothesis $K_W\succeq\mathrm{diag}((1-\mu)^{\mathrm{depth}(x)})$ along a coordinate decision tree: true trees on $\{0,e_1,\dots,e_{k-1}\}$ are paths of depth $k-1$, so this fails too.
    - (iii) Candidate that tensorizes in form: $Q(c)\ge\|c\|_2^{2+2\gamma}\|c\|_1^{-2\gamma}$ with $\gamma=\log_2\frac1{1-\mu}$, which gives WORD by $\|c\|_1^2\le k\|c\|_2^2$. It is checked at $m=1$ at a few points with equality at $(1,0)$ and $(1,-1)$. Whether it holds for non-product $c$ is open; inequalities of this shape need not tensorize.
  - (iii) checked numerically (Nelder–Mead, 300 starts): the minimum ratio is exactly $1$ at $m=2,3$ ($\mu=2^{-3/2}$) and at $m=2$ ($\mu=0.9$), attained at point masses and signed subcubes.
  - The two-point inequality $(1-\mu)[F(x)+F(y)]+\mu F(x+y)\ge F(x\oplus y)$, with $F=\|\cdot\|_2^{2+2\gamma}/\|\cdot\|_1^{2\gamma}$, that a naive tensorization of (iii) needs is false: the minimum is $0.9966$ at $x=(-0.154,-1,-0.154)$, $y=(0,0.53,0)$.
  - The operator form $\|K^{-1/2}\|_{s\to2}\le1$, which tensorizes, is false at $m=1$.
  - A fresh-context subagent is attempting a proof, in `README.md#02-word-proof`.
  - **Outcome: sharp WORD is false for $\mu<\frac12$** (subagent, `README.md#02-word-proof`; I rechecked it by hand).
    - The counterexample is the star $W=\{0,e_1,\dots,e_d\}$ with $c_0=1$, $c_{e_i}=-1/(\mu d)$. Then $c^*K_Wc=(1-\mu^2)/(\mu^2d)$ and $\|c\|^2=1+1/(\mu^2d)$, so $\lambda_{\min}\le(1-\mu^2)/(1+\mu^2d)$, which is of order $1/|W|$.
    - At $\mu=2^{-3/2}$ and $d=255$ this is $0.0266<(1-\mu)^8=0.0305$. Stars fail from $d\ge151$, beyond the reach of the $|W|\le24$ searches.
    - My remark in run 38 that this set has $\lambda_{\min}\approx1-\mu^2$ was wrong once $d\mu^2\gtrsim1$.
  - What survives, for word lists over the closed pair:
    - The polynomial form, $\lambda_{\min}(K_W)\ge A^{-1}|W|^{-C}$.
    - The stars force $C\ge1$ in it, and also in IN-SPAN itself: by the tensor-power trick of `01`, $\sup_d\log\frac{1+\mu^2d}{1-\mu^2}/\log(d+1)=1$.
    - **Tree metrics.** If the words in $W$ form a tree in which every edge flips one fresh coordinate, then $K_W=\mu^{d_{\rm tree}}$, and $K_W^{-1}=\frac1{1-\mu^2}(I-\mu A+\mu^2(D-I))$ with $A,D$ the adjacency and degree matrices. Hence $\lambda_{\min}(K_W)\ge(1-\mu^2)/(1+\mu\Delta+\mu^2\Delta)$, with $\Delta$ the largest degree. Trees cannot beat $1/|W|$. (This is a standard identity for exponential kernels on trees; I have not checked it here.)
  - **Reformulation.** Write $b=\mu a+\nu a^\perp$ with $\nu^2=1-\mu^2$. Then $c^*K_Wc=\sum_{S}\nu^{2|S|}\,|\sum_{u\in W,\,u\supseteq S}\mu^{|u|-|S|}c_u|^2$. A super-polynomially small $\lambda_{\min}$ needs these Möbius-type sums to nearly vanish, with weight $(1-\mu^2)^{|S|}$. Maximal words $u$ pay $\nu^{2|u|}|c_u|^2$, so heavy words are cheap.
  - Next: compute $\lambda_{\min}$ on structured families at large $|W|$: Hamming balls and layers, codes, and products of stars. Is there a family below $|W|^{-C}$ for every $C$? Words over the closed pair are closed lists, so such a family refutes IN-SPAN.
- 2026-12-03 run 40: structured families (`ball_family.py`, `word_anneal.py`).
  - **Balls $B(m,r)$.** The test vector puts $c=1$ on the top layer and makes every lower Möbius sum vanish. Its exact form is $c_u=(-\mu)^{r-|u|}\binom{m-|u|}{r-|u|}$, which gives $\lambda_{\min}\le(1-\mu^2)^r/\sum_{s=0}^r\binom rs\binom{m-r+s}s\mu^{2s}$. This matches the direct eigen-computation at $m\le12$.
    - The exponent $\log(1/\lambda)/\log N$ is at most about $0.73$ for $m\le1280$ and every $r$.
    - At fixed $r$ and $m\to\infty$, $\lambda\approx7^r/N$, so the exponent tends to $1$.
    - A first float version reported $1.39$ at $m=320$, $r=160$. That was round-off, and the exact form replaces it.
  - **Annealing.** 32 words in 40 bits, with single-bit moves starting from a star: $\lambda$ went from $0.18$ to $0.156$, exponent $0.54$. Random starts stay near-orthogonal.
  - No family beats exponent $1$. The evidence is for WORD_poly with $C\approx1$, so this class will not refute IN-SPAN.
  - **Carded:**
    - S44220 (proved): tensor and sublist closure, the tensor-power trick, word lists, stars, and $C\ge1$;
    - S44221 (stated): WORD_poly;
    - S44222 (proved reduction): S43822 $\Rightarrow$ S44221.
    Part 5 of `README.md#01-tensor-closure` was added for the stars. Referees for S44220 and S44222 started (fresh context).
  - Both referees: Correct with minor fixes, applied as described in the cards' History. Both cards are now refereed.
  - The scripts `word_kernel.py`, `ball_family.py` and `word_anneal.py` were removed to keep the repository lean, since no card points at them. They are in the history of branch `auto/S43822-closed-tensor-lists` (PR 133).
  - Their content:
    - the kernel $\mu^{d(u,v)}$ on chosen subsets;
    - the exact ball formula above;
    - single-bit annealing.

# 01-tensor-closure

## 01 Tensor closure of closed stabilizer lists

Conventions. A list $L=(\phi_1,\dots,\phi_k)$ of unit stabilizer states on $n$ qubits, span $V_L$, Gram $G_L$. As in S43820, $L$ is *closed* if every stabilizer state lying in $V_L$ is a scalar multiple of some $\phi_i$. All lists below are linearly independent.

### Statement (carded as S44220)

Numbering: items 1 to 3 here are S44220(1)-(3). Item 4 here (the closed pair and the floor $0.629$) and item 5 (word lists and stars) together give S44220(4)-(5). Throughout, $d\ge1$, and lists may live on any number of qubits.

Let $L_1=(a_1,\dots,a_p)$ on $n_1$ qubits and $L_2=(b_1,\dots,b_q)$ on $n_2$ qubits be linearly independent closed lists.
1. **Sublists.** Every sublist of $L_1$ is linearly independent and closed.
2. **Products.** The list $L_1\otimes L_2=(a_i\otimes b_j)$ of $pq$ states is linearly independent and closed, its Gram matrix is $G_{L_1}\otimes G_{L_2}$, and $\lambda_{\min}(G_{L_1\otimes L_2})=\lambda_{\min}(G_{L_1})\lambda_{\min}(G_{L_2})$.
3. **Tensor-power trick.** Suppose $A\ge1$, $C\ge0$ are such that every linearly independent closed list $L$ of $k$ states has $\lambda_{\min}(G_L)\ge A^{-1}k^{-C}$. Then every such list has $\lambda_{\min}(G_L)\ge k^{-C}$.
4. **Exponent floor.** The pair $(|0^3\rangle,|{+}^3\rangle)$ is linearly independent and closed with $\lambda_{\min}=1-2^{-3/2}$. Hence a positive answer to S43822 needs $C\ge\log_2\frac1{1-2^{-3/2}}=0.6294\ldots$. More generally it needs $C\ge\log(1/\lambda_{\min}(G_L))/\log k$ for every linearly independent closed list $L$ of $k\ge2$ states.

5. **Word lists and stars.** Let $a=|0^3\rangle$, $b=|{+}^3\rangle$, $\mu=\langle a|b\rangle=2^{-3/2}$. For $W\subseteq\{0,1\}^m$ the word list $(w_u)_{u\in W}$, $w_u=\bigotimes_{i=1}^m(a\text{ if }u_i=0\text{ else }b)$, on $3m$ qubits is linearly independent and closed, with Gram matrix $K_W(u,v)=\mu^{d(u,v)}$ ($d$ the Hamming distance). For the star $W=\{0,e_1,\dots,e_d\}\subseteq\{0,1\}^d$, $\lambda_{\min}(K_W)\le\frac{1-\mu^2}{1+\mu^2d}=\frac7{8+d}$. Consequently a positive answer to S43822 needs $C\ge1$.

### Proof

**(1).** A sublist $L'$ is independent. A stabilizer state $\psi\in V_{L'}\subseteq V_{L_1}$ is $c\,a_i$ for some $i$ by closedness of $L_1$; since $\psi\in V_{L'}$ and $L_1$ is independent, $a_i\in L'$.

**(2), Gram and independence.** $\langle a_i\otimes b_j|a_{i'}\otimes b_{j'}\rangle=\langle a_i|a_{i'}\rangle\langle b_j|b_{j'}\rangle$, so the Gram matrix is the Kronecker product. Its eigenvalues are the products of eigenvalues of the factors, all positive. So the list is independent and $\lambda_{\min}$ multiplies. Its span is $V_1\otimes V_2$ with $V_i=V_{L_i}$.

**(2), closedness.** Let $\psi$ be a stabilizer state on $n_1+n_2$ qubits with $\psi\in V_1\otimes V_2$. Write $\mathsf A$ for the first $n_1$ qubits, $\mathsf B$ for the rest, and $\rho_{\mathsf A}=\mathrm{tr}_{\mathsf B}|\psi\rangle\langle\psi|$.

*Step 1: $\mathrm{range}\,\rho_{\mathsf A}\subseteq V_1$.* Write $\psi=\sum_r v_r\otimes w_r$ with $v_r\in V_1$, which is possible because $\psi\in V_1\otimes V_2$. Then $\rho_{\mathsf A}=\sum_{r,s}\langle w_s|w_r\rangle|v_r\rangle\langle v_s|$ has range in $V_1$.

*Step 2: the range is a stabilizer code.* Let $S$ be the stabilizer group of $\psi$ (signed Paulis, $|S|=2^{n_1+n_2}$, $-I\notin S$), and $S_{\mathsf A}=\{g_{\mathsf A}:g_{\mathsf A}\otimes I_{\mathsf B}\in S\}$, a group of signed Paulis on $\mathsf A$ without $-I$. Then $\rho_{\mathsf A}=2^{-n_1}\sum_{g\in S_{\mathsf A}}g$ (standard: $|\psi\rangle\langle\psi|=2^{-n}\sum_{g\in S}g$ and $\mathrm{tr}_{\mathsf B}$ kills every $g$ that is not the identity on $\mathsf B$). So $\rho_{\mathsf A}=2^{-e}\Pi$, with $\Pi$ the projector onto the code space $Q$ of $S_{\mathsf A}$ and $2^{e}=\dim Q=2^{n_1}/|S_{\mathsf A}|$. Hence $Q=\mathrm{range}\,\rho_{\mathsf A}\subseteq V_1$.

*Step 3: $e=0$.* Suppose $e\ge1$. The code $Q$ has a logical qubit: Paulis $\bar X,\bar Z$ on $\mathsf A$ that commute with $S_{\mathsf A}$, anticommute with each other, and are not in $\pm S_{\mathsf A}$, together with commuting Paulis $\bar Z_2,\dots,\bar Z_e$ that commute with $\bar X,\bar Z$ and with $S_{\mathsf A}$, independent modulo $S_{\mathsf A}$. Let $S''=\langle S_{\mathsf A},\bar Z_2,\dots,\bar Z_e\rangle$. Its code space $D\subseteq Q$ has dimension $2$. For $P\in\{\bar X,\bar Z,i\bar X\bar Z\}$ (Hermitian up to the sign convention) and $\pm$, the group $\langle S'',\pm P\rangle$ is a maximal stabilizer group, so it fixes a unique stabilizer ray in $D$. The six groups are distinct, so these are six distinct stabilizer rays in $D\subseteq V_1$. By closedness each is $c\,a_i$ for some $i$, with six distinct indices. Six distinct list elements then lie in the $2$-dimensional $D$, which contradicts the independence of $L_1$. So $e=0$.

*Step 4: product.* With $e=0$, $\rho_{\mathsf A}=\Pi$ is pure, so $\psi=\psi_{\mathsf A}\otimes\psi_{\mathsf B}$. Here $\psi_{\mathsf A}$ spans $Q$, the code space of the maximal group $S_{\mathsf A}$, so it is a stabilizer state; likewise $\psi_{\mathsf B}$, by the same argument on $\mathsf B$. Step 1 gives $\psi_{\mathsf A}\in V_1$, and the symmetric step gives $\psi_{\mathsf B}\in V_2$. Closedness gives $\psi_{\mathsf A}=c\,a_i$ and $\psi_{\mathsf B}=c'b_j$, so $\psi=cc'\,a_i\otimes b_j$.

**(3).** Let $L$ be independent and closed with $k\ge2$ states and $\lambda=\lambda_{\min}(G_L)$. By (2), $L^{\otimes m}$ is independent and closed, with $k^m$ states and $\lambda_{\min}=\lambda^m$. The hypothesis gives $\lambda^m\ge A^{-1}k^{-Cm}$, that is $\lambda k^{C}\ge A^{-1/m}$ for every $m$. Letting $m\to\infty$ gives $\lambda\ge k^{-C}$. For $k=1$ the claim is $\lambda=1\ge1$.

**(4).** $|\langle0^3|{+}^3\rangle|=2^{-3/2}$, so the Gram matrix has eigenvalues $1\pm2^{-3/2}$. By S43821(2) with $j=3$, the span holds no stabilizer ray besides the two, so the pair is closed. For an independent closed list $L$ there is exactly one basis of $V_L$ made of unit stabilizer states lying in $V_L$, up to order and phases: the list itself, by closedness and $\dim V_L=k$. Phases conjugate $G_L$ by a diagonal unitary and do not change its eigenvalues. So S43822 with $(A,C)$ requires $\lambda_{\min}(G_L)\ge A^{-1}k^{-C}$ on such lists, and (3) turns this into $\lambda_{\min}(G_L)\ge k^{-C}$. With the pair, $k=2$ gives $C\ge\log_2(1/(1-2^{-3/2}))$.

**(5).** The list $(a,b)$ is independent and closed by (4). The full grid $(a,b)^{\otimes m}=(w_u)_{u\in\{0,1\}^m}$ is independent and closed by (2) applied $m-1$ times, and every word list is a sublist of it, hence independent and closed by (1). Its Gram entry is $\prod_i\langle x_i|y_i\rangle$, which is $1$ at agreeing letters and $\mu$ (real) at differing ones, so $K_W(u,v)=\mu^{d(u,v)}$.

For the star, put $c_0=1$ and $c_{e_i}=-1/(\mu d)$. Then:
- $\|c\|^2=1+\frac1{\mu^2d}$;
- $c^*K_Wc=1+d\cdot\frac1{\mu^2d^2}+2\sum_ic_0c_{e_i}\mu+\sum_{i\ne j}c_{e_i}c_{e_j}\mu^2=1+\frac1{\mu^2d}-2+\frac{d-1}d=\frac{1-\mu^2}{\mu^2d}$, using $d(0,e_i)=1$ and $d(e_i,e_j)=2$.

The Rayleigh quotient is $\frac{1-\mu^2}{1+\mu^2d}$. With $\mu^2=\frac18$ this is $\frac7{8+d}$.

By (3)-(4), a positive answer with $(A,C)$ forces $\frac7{8+d}\ge(d+1)^{-C}$ for every $d\ge1$, i.e. $C\ge\log\frac{8+d}7/\log(d+1)$. The right side tends to $1$ as $d\to\infty$, so $C\ge1$.

# 02-word-proof

## 02 - Claim WORD: counterexample (stars) for every $\mu<1/2$

Setting: $0<\mu<1$, $K_m=G^{\otimes m}$, $K_m(u,v)=\mu^{d(u,v)}$, $\gamma=\log_2\frac1{1-\mu}$.
Claim WORD: $\lambda_{\min}(K_W)\ge(1-\mu)^{\log_2|W|}=|W|^{-\gamma}$.
Note $\gamma<1$ iff $1-\mu>1/2$ iff $\mu<1/2$; the case of interest $\mu=2^{-3/2}$ has $\gamma=0.62940$.

### 1. The route that exposed it: the first-order shadow

As $\mu\to0$, $K_W=I+\mu A_W+O(\mu^2)$ with $A_W$ the adjacency matrix of the subgraph of the
cube induced on $W$, and $(1-\mu)^{\log_2 N}=1-\mu\log_2N+O(\mu^2)$. So WORD forces
$\lambda_{\min}(A_W)\ge-\log_2|W|$, i.e. (bipartite) $\lambda_{\max}(A_W)\le\log_2|W|$, a spectral
form of edge isoperimetry. It is false: the star $K_{1,d}$ is induced in $Q_d$ on $d+1$ vertices
and $\sqrt d>\log_2(d+1)$ once $d\ge17$ (e.g. $\sqrt{25}=5>\log_2 26=4.70$). This is also why
scalar induction on coordinates could never close (Section 4). The literature agrees: for induced
subgraphs of $Q_d$ on $n\le d$ vertices, $\lambda_1\le\sqrt{n-1}$ with equality for stars
(arXiv:1605.06360, "Eigenvalues of subgraphs of the cube"), so stars beat $\log_2 n$.

### 2. The counterexample at finite $\mu$

Take $m=d$ and $W=\{0,e_1,\dots,e_d\}$, $N=d+1$. Entries: $K(0,0)=K(e_i,e_i)=1$, $K(0,e_i)=\mu$,
$K(e_i,e_j)=\mu^2$ ($i\ne j$).

**Rayleigh bound (referee check, one line).** Put $c_0=1$, $c_{e_i}=-\theta$ for all $i$. Then
$c^*K_Wc=1-2d\mu\theta+\theta^2\big(d(1-\mu^2)+d^2\mu^2\big)$ and $\|c\|^2=1+d\theta^2$.
With $\theta=1/(\mu d)$: $c^*K_Wc=1-2+1+\frac{1-\mu^2}{\mu^2 d}=\frac{1-\mu^2}{\mu^2d}$ and
$\|c\|^2=1+\frac1{\mu^2d}$, so
$$\lambda_{\min}(K_W)\le\frac{1-\mu^2}{1+\mu^2 d}.$$
For $\mu<1/2$ the right side is $\Theta(1/d)$ while $(d+1)^{-\gamma}$ with $\gamma<1$ decays slower,
so WORD fails for all large $d$.

**Exact eigenvalue.** On $\mathbf 1^\perp$ inside the leaves $K_W$ acts as $(1-\mu^2)I$. On
$\mathrm{span}\{e_0,\mathbf 1/\sqrt d\}$ it is $\begin{pmatrix}1&\mu\sqrt d\\ \mu\sqrt d& s\end{pmatrix}$ with
$s=1+(d-1)\mu^2$, determinant $s-d\mu^2=1-\mu^2$. Hence
$\lambda_{\min}(K_W)=\frac{1-\mu^2}{\lambda_+}$, $\lambda_+=\frac{1+s}2+\sqrt{\big(\frac{s-1}2\big)^2+d\mu^2}$,
and $\lambda_{\min}\sim\frac{1-\mu^2}{\mu^2 d}$. (The brief's "about $1-\mu^2$" holds only for $d\mu^2\ll1$.)

### 3. Numbers at $\mu=2^{-3/2}$ ($\mu^2=1/8$, $1-\mu=0.6464466$, $\gamma=0.629398$)

| $d$ | $N$ | exact $\lambda_{\min}$ | $N^{-\gamma}$ | ratio |
|---|---|---|---|---|
| 140 | 141 | 0.04527 | 0.04439 | 1.020 |
| 150 | 151 | 0.04251 | 0.04251 | 1.000 (borderline) |
| 160 | 161 | 0.04007 | 0.04083 | 0.981 |
| 200 | 201 | 0.03260 | 0.03556 | 0.917 |
| 255 | 256 | 0.025946 | $(1-\mu)^8=0.030497$ | 0.851 |

Cleanest certificate: $d=255$, $N=256$. Rayleigh bound $\frac{7/8}{1+255/8}=\frac7{263}=0.026616$
and $(1-\mu)^8=0.0304973$, so $\lambda_{\min}(K_W)\le0.02662<0.03050=|W|^{-\gamma}$.
Threshold: WORD fails for stars with $d\ge151$ (ratio $0.998$ there); $d\le150$ is consistent with the
reported numerics ($|W|\le24$ never reaches it).

### 4. Consequences

- (iii) $c^*K_mc\ge\|c\|_2^{2+2\gamma}/\|c\|_1^{2\gamma}$ implies WORD, so it is false for every $\mu<1/2$
  (same star vector; its checks at $m\le3$ cannot see $d\ge151$).
- The failure of scalar induction on unbalanced splits was not a technical gap: the sharp
  exponent $\gamma$ is wrong when $\gamma<1$.
- Not refuted: WORD for $\mu\ge1/2$ ($\gamma\ge1$; at $\mu=1/2$ the star gives $\sim3/d\ge1/(d+1)$).
- Not refuted: the polynomial form $\lambda_{\min}\ge A^{-1}|W|^{-C}$; stars force $C\ge1$ when $\mu<1/2$.
  Hamming balls of radius $r$ in $d\to\infty$ dimensions also give $\lambda_{\min}=\Theta_r(N^{-1})$
  (triangular Gram in the symmetric sector, off-diagonal scale $\mu\sqrt d$), so a natural repaired
  conjecture is $\lambda_{\min}(K_W)\ge c_\mu|W|^{-\max(\gamma,1)}$. Unproved, untested.
- Subcube $\times$ star products give $\lambda=(1-\mu)^k\lambda_{\rm star}(d)$, $N=2^k(d+1)$: consistent
  with exponent $\max(\gamma,1)$, no worse.

### Verdict

**COUNTEREXAMPLE** to WORD for every $\mu\in(0,1/2)$, in particular for $\mu=2^{-3/2}$:
$m=255$, $W=\{0,e_1,\dots,e_{255}\}$, $|W|=256$, $\lambda_{\min}(K_W)=0.025946$ (exact formula of
Section 2), certified by the explicit vector $c_0=1$, $c_{e_i}=-2^{3/2}/255$ with Rayleigh quotient
$7/263=0.026616<(1-\mu)^8=0.030497$. Hence (iii) is false too. WORD for $\mu\ge1/2$ and the
polynomial form (with $C\ge\max(\gamma,1)$ necessary) remain OPEN; no proof found.
