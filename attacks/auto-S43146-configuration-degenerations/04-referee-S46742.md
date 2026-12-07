# Referee report: S46742 (CONF witnesses force FULL up to the packing defect)

Referee: fresh-context agent, 2026-12-07. Proof read: `01-agent-config.md`, Results 5 and 6, proofs P5, P6, P8. Cards read: S46740, S46741, S46743 (title), S46744, S43146 (via its dossier), S43147, S43148, S43104, S44023, S43100, S41561, S41562. Statements of S46740 and S46741 taken as given; I also re-derived the parts used here.

## What I checked

**Value of $M_{P,Q}$.** By [[S41561]], $\phi(E_{AB})=2^{d(A,B)}=2^{t_C}$, $\phi(E_{AC})=2^{t_B}$, $\phi(E_{BC})=2^{t_A}$. Multiplicativity on $M_{P,Q}=(E_{AB}\otimes E_{AC})^{\otimes P}\otimes E_{BC}^{\otimes Q}$ gives $\log_2\phi(M_{P,Q})=P(t_B+t_C)+Qt_A$, as in [[S43148]]. The distance-to-$E_{ab}$ assignment matches the card's convention $t_A=d_\phi(B,C)$ etc.

**Sign of $t_A$.** $E_{BC}$ restricts to the scalar $1$ and is a restriction of $\langle2\rangle$, so $0\le t_A\le1$. The requirement $t_A\ge0$ is satisfied at every spectral point.

**Part 1, step by step.**
- $\phi(M_{P,Q})\le\phi(\Theta_S)$: by [[S44023]], $\Lambda_G(|T\rangle^{\otimes2P})=(L_A\otimes L_B\otimes L_C)\Theta_S$, so a degeneration of the former is a degeneration of $\Theta_S$ (compose the restriction maps); spectral points are monotone under degeneration (F4', recorded in [[S43147]]). Also $|S|=|G|$ since $\kappa$ is injective on $G$ ([[S44023]]).
- [[S46741]](1) at $b=2P$: $\log_2\phi(\Theta_S)\le2P\log_2\phi(L_T)+t_A(\log_2|S|+\delta(S)-\log_24^{2P})$, and $\log_24^{b}=2b=4P$. Correct.
- Witness size: $32\log_2|G|\le32Q+37P$ is $\log_2|S|\le Q+\frac{37}{32}P$. Multiplying by $t_A\ge0$ keeps the direction: $t_A(\log_2|S|-4P)\le t_A(Q+\frac{37}{32}P-\frac{128}{32}P)=t_A(Q-\frac{91}{32}P)$. So $\frac{91}{32}=4-\frac{37}{32}$. Correct.
- Cancelling $Qt_A$ and dividing by $P\ge1$: $t_B+t_C+\frac{91}{32}t_A\le2\log_2\phi(L_T)+\frac{t_A}{P}\delta(S)$. Correct.
- Cross-check: the same inequality follows from [[S46741]](3) with $W=M_{P,Q}$, $b=2P$: multiplying by $2P$ gives $P(t_B+t_C)+Qt_A+4Pt_A-t_A\log_2|G|\le2P\log_2\phi(L_T)+t_A\delta(S)$, and the witness bound gives the same result. Consistent.
- Sanity at $t_A=0$: part 1 reads $t_B+t_C\le2\log_2\phi(L_T)$, which holds anyway by $\phi(L_T)\ge2^{t_B},2^{t_C}$ ([[S46740]](4)). No inconsistency.

**Part 2.**
- Tiles: [[S46741]](2) gives $\delta(S)=0$ when $\mathbb Z_4^{2P}$ is a disjoint union of translates of $S$, so part 1 is FULL. Correct (implicitly for the $S=\kappa(G)$ of a witness, which is how the Statement reads).
- Contrapositive: part 1 gives $\mu\le\frac{t_A}P\delta(S)$. With $\mu>0$ and $\delta\ge0$ this forces $t_A\delta(S)>0$, hence $t_A>0$ at that point and $\delta(S)\ge P\mu/t_A$; then $\delta(S)\le\log_2(|S-S|/|S|)$ ([[S46741]](2)) gives $|S-S|\ge|S|\,2^{P\mu/t_A}$. Correct. If the violating point had $t_A=0$, part 1 shows there is no witness at all, so the Statement holds vacuously there; P5 handles this correctly ("so $t_A>0$"), since it argues for a given witness.

**Part 3.** [[S46740]](4) gives $\phi(L_T)\ge2^{1+t_A}$, so $2\log_2\phi(L_T)\ge2+2t_A$. FULL follows when $t_B+t_C+\frac{91}{32}t_A\le2+2t_A$, that is $t_B+t_C+\frac{27}{32}t_A\le2$ ($\frac{91}{32}-\frac{64}{32}=\frac{27}{32}$). Since $t_A\ge0$, $t_B+t_C+\frac{27}{32}t_A\le t_A+t_B+t_C$, so distance sum at most $2$ suffices. Correct.

**Inputs re-derived (no inconsistency found).**
- [[S46740]](4) lower bound: $\Theta_{\mathbb Z_4}=\Theta_{\{0,2\}}+\Theta_{\{1,3\}}$ is a semidirect sum along $A$ of two copies of $\langle2\rangle$; [[S43100]] (hypothesis $t_A>0$, $A$ shared, $B,C$ in direct sum: met) gives $(2\cdot2^{1/t_A})^{t_A}=2^{1+t_A}$; for $t_A=0$ the bound is $\phi\ge2$ by restriction. The window is nonempty: $2^{1+t_A}\le2^{2t_A+t_B}$ needs $t_A+t_B\ge1$, which holds since $\langle2\rangle$ is a restriction of $E_{AC}\otimes E_{BC}$ (project $C$ onto $\mathrm{span}\{|00\rangle,|11\rangle\}$).
- [[S46741]](1),(2): the Li packing argument (disjoint translates of $S^m$, iterated [[S43100]], translates of equal value via $v_{k+a}=\Delta^av_k$, cut of $\Theta_{\mathbb Z_4^{bm}}\cong L_T^{\otimes bm}$), $\delta\ge0$ by counting, greedy bound on the Cayley graph of degree $|S-S|-1$, and $\delta=0$ for tiles. All correct.

**Witness.** The card's parenthetical (degeneration of $\Lambda_G(|T\rangle^{\otimes2P})$ to $M_{P,Q}$, and $32\log_2|G|\le32Q+37P$) matches [[S43146]]; the remaining conditions ($P\ge1$, $Q\ge0$ integers, $G$ pairwise non-proportional $2P$-qubit Paulis) come with "witness of [[S43146]]". $P\ge1$ is what allows the division by $P$, and non-proportionality is what makes $\kappa$ injective. Correctly described.

**Description claims.**
- Quantum functionals: $d(a,b)=\theta_a+\theta_b$ gives $\Sigma=2(\theta_A+\theta_B+\theta_C)=2$. Planar points of [[S41562]] on three sites: $\Sigma$ = perimeter of the triangle over half the perimeter of its hull $=2$. Both as recorded in [[S43104]]. Correct.
- "the kind that certifies $\omega>2$": $2^\Sigma=\phi(E_{AB}\otimes E_{BC}\otimes E_{CA})\le\tilde R(\langle2,2,2\rangle)=2^{\omega}$ ([[S43104]]), so $\Sigma>2$ forces $\omega>2$. Correct; by part 3 a violating point needs even $t_B+t_C+\frac{27}{32}t_A>2$.
- CUT ([[S46744]]) is [[S46741]](1) with $\delta=0$; the part-1 computation then gives FULL for every witness. Correct.
- P8 (quantum functionals): $F^\theta(M_{P,Q})=2^{P(1+\theta_A)+Q(1-\theta_A)}$, $F^\theta(\Theta_S)\le2^{2P\theta_A}|S|^{1-\theta_A}$, comparison equivalent to $|S|\ge2^{P+Q}$ when $\theta_A<1$; CUT at $F^\theta$ and $F^\theta(L_T)=2^{2-\theta_A}$. Arithmetic re-done, correct given the cited facts on $F^\theta$ (from memory in the file).

## Required fixes

None.

## Optional fixes

1. Description, first sentence: "CONF is reduced to one inequality" can be read as "FULL implies CONF". Say instead that a tiling witness forces FULL, a necessary condition; refuting FULL excludes all tiling witnesses, while FULL itself does not produce a witness.
2. Description, "the only explicitly known ones": hedge to "the explicitly known three-party points recorded in the ledger". The three-site planar points of [[S41562]] realise the same metrics as quantum functionals; the existence results with $\Sigma>2$ ([[S43101]]) are not explicit. As stated it is a literature claim not proved in the file.
3. Proof file, P5 or the card: add one clause that a point with $\mu>0$ and $t_A=0$ excludes every witness, so the expression $2^{P\mu/t_A}$ in part 2 is only ever evaluated at $t_A>0$.
4. Proof file, "Proposed cards" and P8: the suggested ids there (packing bound S46742, this theorem S46744, FULL S46745, part 3 S46746, CUT S46748) do not match the ledger (S46741, S46742, S46743, S46742(3), S46744). P8 cites "CUT (S46748)". Align when folding into `README.md#01-agent-config`, so the pointer of this card lands on text that names it correctly.
5. `uses`: [[S44023]] (for $|S|=|G|$ and $\Lambda_G\cong\Theta_S$) enters directly in P5; it is reached through [[S46741]], so adding it is optional.

## Novelty note

The ingredients are known: Li's semidirect-sum inequality ([[S43100]]), Shannon capacity of Cayley graphs as a packing count, quantum functionals (Christandl, Vrana and Zuiddam). The combination, reducing tiling CONF witnesses to one inequality on the $2\times4\times4$ tensor $L_T$ and the barrier at $\Sigma\le2$, is an internal result of this project; I know of no literature statement of it. It is a necessary condition and a barrier, not progress toward a witness.

Verdict: Correct
