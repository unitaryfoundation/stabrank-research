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
- Next: (a) decide whether the closed case ($V$ has no stabilizer states besides the list, S43820) can have $1-c$ superpolynomially small, by enumerating stabilizer states in $V$ at $d\le4$ for the extremal pairs; a closed ill-conditioned family would refute IN-FID through S44543. (b) Otherwise prove IN-FID on heavy sectors using the splitting $V=A\oplus V'$ and the stabilizer states of $V'$.
