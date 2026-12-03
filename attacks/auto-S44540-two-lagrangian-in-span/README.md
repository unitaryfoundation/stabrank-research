# auto-S44540-two-lagrangian-in-span (agent E, run 39, 2026-12-03)

**Card.** [[S44540]] (Q IN-FID): every unit vector of a span $W$ of $k$ stabilizer states has fidelity at least $A^{-1}k^{-C}$ with a stabilizer state lying in $W$. It reaches the goal S41800 through S44541 → [[S42120]] → S42121.

**Ids reserved.** S45060-S45099, above PR 156's block S45020-S45059. (The first reservation, S45020-S45059, overlapped PR 156 and was moved.)

**Why this card.** S44860 and S44980 (PR 155, pending) give frames for spans with few Lagrangians, but the frames leave the span: a heavy sector is replaced by a full basis. In-span statements need more. Two Lagrangians are the first case, where the frame argument and the in-span question can be compared directly.

**Method.**
- Reduce to sectors of $K=\Lambda_1\cap\Lambda_2$. Light sectors are already conditioned by their own states.
- A heavy sector is, up to a Clifford, $d$ qubits with $Z$-basis states on $S$ and $X$-basis states on $T$, and $2^d<4|S||T|$. There the in-span fidelity is controlled by the Friedrichs gap of the two-basis pair $(\ell^2(S),\widehat{\ell^2(T)})$ (angle lemma of S43461), together with the stabilizer states the span contains besides the list.
- Study the two-basis gap: exact on cosets, numerically elsewhere, then prove what holds.

## Log

- 2026-12-03 claim opened. A numerical probe (scratch, not kept) of the gap $1-c$, with $c$ the largest singular value of $H_{S,T}/2^{d/2}$ below $1$:
  - With $|S|+|T|=2^d$ (independent lists spanning everything), hill climbing reaches gaps $7.4\cdot10^{-3}$, $8.4\cdot10^{-4}$ and $7.1\cdot10^{-5}$ at $d=4,5,6$, roughly $2^{-d^2/3-1.8}$.
  - With $|S|+|T|\le2^{d-1}$ at $d=6$, the smallest gap found is about $0.1$.
  - So the bad regime is a near-full span, where the span holds many other stabilizer states.
- 2026-12-03 facts established so far (to be written up with proofs). Notation: $N=2^d$, $A=\ell^2(S)$, $B=\mathrm{span}\{H^{\otimes d}|y\rangle:y\in T\}$, $V=A+B$, $c=c(A,B)$ the Friedrichs cosine.
  - **Sector reduction.** For a two-Lagrangian span $W$ and unit $v\in W$, some $K$-sector carries $\|v_\sigma\|^2\ge1/k$, and a stabilizer state in $W\cap\sigma$ sees only $v_\sigma$. Light sectors give fidelity at least $1/(2k)$ from the list itself (Gram floor $\frac12$, S44980 pending). So IN-FID on two-Lagrangian spans reduces to heavy sectors, which are two-basis pairs $(S,T)$ with $N<4|S||T|$.
  - **Angle bound.** By the angle lemma of S43461, $\langle v,(P_A+P_B)v\rangle\ge(1-c)\|v\|^2$ on $V$, so $F_V\ge(1-c)/(|S|+|T|)$.
  - **Cosets.** If $S$ is a coset of a subspace $U$, then $P_A\Pi_TP_A$ is diagonal in the characters of $U$ with eigenvalues $|T\cap(u+U^\perp)|/|U^\perp|$. So the gap is at least $1/|U^\perp|$, which is more than $1/(4|T|)$ in a heavy sector.
  - **Splitting.** $V=A\oplus V'$ with $V'=V\cap\ell^2(S^c)=P_{S^c}B$ (because $P_Sw\in A\subseteq V$ for $w\in V$). Symmetrically $V=B\oplus(V\cap B^\perp)$.
  - **Consequence for the plan.** If the full-span trend ($1-c\approx2^{-d^2/3}$) persists, the plain gap statement "$1-c\ge(|S|+|T|)^{-C}$" is false. IN-FID must then use stabilizer states of $V$ outside the list, which a near-full span has in abundance.
- 2026-12-03 (run 40) mechanism and closure.
  - **Why full spans are ill-conditioned.** Every $m\times m$ sign matrix $((-1)^{B_{ij}})$ is a submatrix $H_{R,T}$ of the Walsh-Hadamard matrix on $d=m$ qubits: factor $B=XY^{\mathsf T}$ over $\mathbb F_2$ with $Y=I$. Take $|S|+|T|=N$ and $R=S^c$. By the CS decomposition, the singular values of $H_{S,T}$ below $1$ are $\sqrt{1-\sigma^2}$ for the singular values $\sigma$ of $H_{R,T}$. So an ill-conditioned sign matrix (Graham-Sloane: $\|A^{-1}\|$ about $2^{\frac12m\log m}$) gives an independent list of $k=N$ two-basis states with Gram floor about $k^{-\log\log k}$. Its span is the whole space, though, and the computational basis gives in-span fidelity at least $1/N$.
  - **Basis closure.** Replace $S$ by $\hat S=\{x:|x\rangle\in V\}$ and $T$ by $\hat T=\{y:H^{\otimes d}|y\rangle\in V\}$; $V$ does not change. In the example above $P_RB=\ell^2(R)$, so $\hat S$ is everything and the gap is $1$. The relevant quantity is therefore the gap of the closed pair.
  - **Numerics (scratch).** Exhaustive in-span fidelity (all $36720$ stabilizer states at $d=4$, hill-climbing over $(S,T)$): the worst found is $F_V\approx0.19$, and at $d=3$ it is $0.32$, attained by a single pair. Closed pairs with $\dim V=N-1$ have least gaps $0.10$, $1.1\cdot10^{-2}$ and $1.6\cdot10^{-3}$ at $d=4,5,6$, about $2^{-3d}$. That is polynomial in $N$, and heavy sectors have $N<k^2$.
  - **Working conjecture (TBG').** There are $A$ and $C$ with $1-c(\ell^2(\hat S),\widehat{\ell^2(\hat T)})\ge A^{-1}2^{-Cd}$ for every basis-closed pair on $d$ qubits. With the sector reduction and the angle bound, TBG' gives IN-FID on two-Lagrangian spans of degree $2C+2$.
- 2026-12-03 (run 41) **TBG' is the wrong statement.** Let $(S_1,T_1)$ be an independent full-span pair on $t$ qubits with gap $\gamma_1$. Let $W\le\mathbb F_2^m$ with $\dim W=m/2\ge1$, and put $S=S_1\times W$, $T=T_1\times W^\perp$ on $t+m$ qubits.
  - $V=A_1\otimes\ell^2(W)+B_1\otimes B_2$, with $B_2$ the $W$-translation-invariant functions. $H_{W,W^\perp}$ has a single nonzero singular value, equal to $1$, so the singular values of $H_{S,T}$ are those of $H_{S_1,T_1}$ and the gap is $\gamma_1$.
  - The pair is basis-closed. Applying $I\otimes P_{W^c}$ kills $A$, and $P_{W^c}B_2$ contains no $|w\rangle$, so $|x\rangle|w\rangle\notin V$ for $w\notin W$. For $x\notin S_1$, $w\in W$, the $S_1^c$-part must lie in $\ell^2(S_1^c)\otimes B_2\not\ni|x\rangle|w\rangle$. The $X$ side is symmetric.
  - Yet $|x\rangle\otimes|W\rangle\in V$ for every $x$: write $|x\rangle=a+b$ in the full-span factor and use $|W\rangle\in\ell^2(W)\cap B_2$. So the bad vector $u_1\otimes|W\rangle$ has in-span fidelity at least $2^{-t}$.
  - Conclusion: the closed-pair gap equals the full-span gap, which numerics put near $2^{-d^2/3}$. The useful in-span states are CSS coset states $|c+U\rangle$ with character phases, for subspaces $U$ other than $0$ and $\mathbb F_2^d$.
  - Explicit full-span families. Bordering the $0/1$ matrix $C=I+S+S^3$ ($S$ the lower shift) gives a sign matrix with $\|A^{-1}\|\ge c\cdot1.466^m$, since $1+x+x^3$ has a root of modulus $0.682$. The resulting gap is only about $N^{-2.1}$, polynomial. A superpolynomial full-span gap needs sign matrices with $\|A^{-1}\|=2^{\omega(m)}$, as in Alon-Vu; not pursued.
- Revised plan: show that a two-basis span $V$ is spanned, with polynomial conditioning in $N$, by the CSS coset states lying in $V$ ("CSS in-span frames"). That gives IN-FID on two-Lagrangian spans. Test it first at $d\le5$ by restricting the stabilizer enumeration to CSS states.
- Next (older plan, superseded by the above): (a) decide whether the closed case ($V$ has no stabilizer states besides the list, S43820) can have $1-c$ superpolynomially small, by enumerating stabilizer states in $V$ at $d\le4$ for the extremal pairs; a closed ill-conditioned family would refute IN-FID through S44543. (b) Otherwise prove IN-FID on heavy sectors using the splitting $V=A\oplus V'$ and the stabilizer states of $V'$.
