# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s46740

## Referee report on S46740

Referee: fresh-context referee (not the prover), 2026-12-07. Read: the card, `README.md#01-agent-config` (Setting, Results 1 and 2, P0, P1, P2, P7), and the cards S41561 (definition, via its object index), S43100, S44023, S43146.

### What I checked

**Part 1.** Two Paulis are proportional iff their letter strings agree, so $g\mapsto(\sigma_{g,1},\dots,\sigma_{g,b})$ is injective on $G$ and $\Pi_C:(\mathbb C^4)^{\otimes b}\to\mathbb C^G$ is well defined. After reordering, $L_\psi^{\otimes b}=\sum_{\vec\sigma}(\bigotimes_j\sigma_j\psi)_A\otimes|\vec\sigma\rangle_B\otimes|\vec\sigma\rangle_C$. Applying $1\otimes\Pi_B\otimes\Pi_C$ keeps exactly the strings $\vec\sigma(g)$ and gives $\sum_g\lambda_g(\bigotimes_j\sigma_{g,j}\psi)\otimes|g\rangle|g\rangle=\sum_g(P_g\psi^{\otimes b})_A\otimes|g\rangle_B\otimes|g\rangle_C=\Lambda_G(\psi^{\otimes b})$, with $\Lambda_G$ as in S43146. The phases sit at $B$ only, as stated. Correct.

**Part 2, recomputed at $b=1$.** With $|T\rangle\propto|0\rangle+\omega|1\rangle$, $\omega=e^{i\pi/4}$:
- $X|T\rangle=\omega(|0\rangle+\omega i^3|1\rangle)$, $Y|T\rangle=-i\omega(|0\rangle+\omega i|1\rangle)$, $Z|T\rangle=|0\rangle+\omega i^2|1\rangle$. This matches $\kappa(I,Y,Z,X)=(0,1,2,3)$ of S44023. Rescaling at $B$ and applying $\mathrm{diag}(1,\omega)^{-1}$ at $A$ gives $L_T\cong\Theta_{\mathbb Z_4}=\sum_kv_k\otimes|kk\rangle$ with $v_k=|0\rangle+i^k|1\rangle$.
- $A$-slices of $\Theta_{\mathbb Z_4}$ (as $B\times C$ matrices): $M_0=I_4$, $M_1=\mathrm{diag}(1,i,-1,-i)$.
- $A$-slices of $\Pi$: $N_0=I_4$, $N_1$ the cyclic shift ($(h,h+1)$ entries equal to $1$).
- The shift has the four fourth roots of unity as simple eigenvalues. So $N_1=F\,\mathrm{diag}(1,i,-1,-i)\,F^{-1}$ for an invertible $F$ (a Fourier matrix up to a column permutation). The $B$-map $F^{-1}$ and the $C$-map $F$, with the identity at $A$, carry $\Pi$ to $\Theta_{\mathbb Z_4}$. So $L_T\cong\Pi$ under invertible local maps.

I also checked the route in the proof:
- Lemma F: $\sum_hf_{-h}\otimes f_{g+h}=\sum_{k,k'}\chi_g(k')\sum_h\chi_h(k'-k)|kk'\rangle=|H|\sum_k\chi_g(k)|kk\rangle$.
- P7 at $b=1$, $H=\mathbb Z_4$: $K=\{0\}$, $\Gamma=\mathbb Z_4$, $D=\{0,1\}$, and $\iota$ is the identity on $\mathbb C^2$.

Both are correct. "Structure tensor of $\mathbb Z_4$ cut to $\{0,1\}$ at $A$" describes $\Pi$ exactly.

**Part 3.** $I|0\rangle=Z|0\rangle=|0\rangle$, $X|0\rangle=|1\rangle$, $Y|0\rangle=i|1\rangle$. So $L_{|0\rangle}=|0\rangle(|II\rangle+|ZZ\rangle)+|1\rangle(|XX\rangle+i|YY\rangle)$. The $B$-map $|Y\rangle\mapsto-i|Y\rangle$ removes the $i$. The result is a direct sum: at $A$ by $\{|0\rangle\},\{|1\rangle\}$, at $B$ and $C$ by $\{I,Z\},\{X,Y\}$. Each block is $E_{BC}$, of value $2^{t_A}$, so additivity gives $2^{1+t_A}$. Correct.

**Part 4, each bound.**
- **Lower bound $2^{1+t_A}$.** $\Theta_{\mathbb Z_4}=\Theta_{\{0,2\}}+\Theta_{\{1,3\}}$ shares $V_A=\mathbb C^2$, and its $B$- and $C$-spaces are $\mathbb C^{\{0,2\}}\oplus\mathbb C^{\{1,3\}}$: exactly the configuration $U\in V_A\otimes V_B\otimes V_C$, $V\in V_A\otimes W_B\otimes W_C$ of S43100. The pairs $v_0,v_2=|0\rangle\pm|1\rangle$ and $v_1,v_3=|0\rangle\pm i|1\rangle$ are bases of $\mathbb C^2$, so each piece is isomorphic to $\langle2\rangle=|000\rangle+|111\rangle=1\oplus1$, of value $2$ by additivity and $\phi(1)=1$.
  - For $t_A>0$, S43100 gives $\phi(L_T)^{1/t_A}\ge2\cdot2^{1/t_A}$, so $\phi(L_T)\ge2^{1+t_A}$.
  - For $t_A=0$, the target is $2$, and restricting to $\Theta_{\{0,2\}}$ (projecting $B$ and $C$) gives $\phi\ge2$.
- **Lower bounds $2^{t_B}$ and $2^{t_C}$.**
  - $\langle0|_B\Pi=\sum_g|g\rangle_A|g\rangle_C=E_{AC}$, of value $2^{d(A,C)}=2^{t_B}$.
  - $\langle1|_C\Pi=|0\rangle_A|1\rangle_B+|1\rangle_A|0\rangle_B\cong E_{AB}$, of value $2^{t_C}$.

  Both are correct. Both are also redundant, see below.
- **The dropped $4^{t_A}$.** $E_{BC}=\langle0|_C\langle2\rangle$, so $\phi(E_{ab})\le2$ and $0\le t_A,t_B,t_C\le1$. Hence $4^{t_A}\le2^{1+t_A}$, and also $2^{t_B},2^{t_C}\le2\le2^{1+t_A}$. Dropping $4^{t_A}$ loses nothing; the whole max equals $2^{1+t_A}$.
- **Upper bound $4$.** $\Theta_{\mathbb Z_4}=(X\otimes1\otimes1)\langle4\rangle$ with $X|k\rangle=v_k$, and $\phi(\langle4\rangle)=4$.
- **Upper bound $2^{2t_A+t_C}$.** $E_{AB}(2)\otimes E_{BC}(4)=\sum_{a\in\{0,1\},c\in\mathbb Z_4}|a\rangle_A|a,c\rangle_B|c\rangle_C$. The $B$-map $|a,c\rangle\mapsto|c-a\rangle$ gives $\sum_{a,c}|a\rangle|c-a\rangle|c\rangle$, and with $h=c-a$ this is $\sum_{a,h}|a\rangle|h\rangle|a+h\rangle=\Pi$. The value is $\phi(E_{AB})\,\phi(E_{BC}^{\otimes2})=2^{t_C}4^{t_A}$, using $E_{BC}(4)\cong E_{BC}^{\otimes2}$ and $t_C=d(A,B)$. The pairing of each distance with its party pair is right.
- **Upper bound $2^{2t_A+t_B}$.** $E_{AC}(2)\otimes E_{BC}(4)=\sum_{a,h}|a\rangle_A|h\rangle_B|a,h\rangle_C$. The $C$-map $|a,h\rangle\mapsto|a+h\rangle$ gives $\Pi$. The value is $2^{t_B}4^{t_A}$ with $t_B=d(A,C)$. Correct.

**Description.** Accurate, apart from the wording points under Optional fixes. The proof sketch matches P1 and P2.

### Required fixes

None.

### Optional fixes

1. **Description, "of a product state".** Part 1 covers the powers $\psi^{\otimes b}$, not general products. Either say "of a power $\psi^{\otimes b}$", or note that the same proof gives $(1\otimes\Pi_B\otimes\Pi_C)\bigotimes_jL_{\psi_j}$ for $\psi_1\otimes\dots\otimes\psi_b$.
2. **Description, "a pencil of two simultaneously diagonal $4\times4$ matrices".** $\Pi$ itself has slices $I$ and the cyclic shift. Write "simultaneously diagonalizable", or say the pencil is diagonal for the isomorphic $\Theta_{\mathbb Z_4}$.
3. **Part 4 lower bound.** The Description could note that $t_A,t_B,t_C\le1$ (because $E_{ab}$ is a restriction of $\langle2\rangle$), so the max is just $2^{1+t_A}$. That also explains why the agent's $4^{t_A}$ was safely dropped.
4. **$|T\rangle$.** The Statement writes "$T=|T\rangle$" without a source. Point to S0001 or S44023 for the normalisation $|0\rangle+e^{i\pi/4}|1\rangle$ (up to a scalar, which is harmless here). The Statement also cites [[S43146]] for $\Lambda_G$ while S43146 sits in `related`, not `uses`. S44023 sets the same precedent, so this is acceptable.
5. **Proof file P1(ii).** The direct pencil argument above (shift matrix diagonalised by the Fourier matrix) is a two-line alternative to the detour through P7.

### Novelty note

Parts 1 to 3 are direct computations: Fourier diagonalisation of the $\mathbb Z_4$ group algebra, and the Pauli tensor of S43102 seen one qubit at a time. The lower bound $2^{1+t_A}$ is Li's inequality applied to the split $\{0,2\}\sqcup\{1,3\}$, the same mechanism S43102 uses for one non-stabilizer qubit. The upper bounds are elementary restrictions. Nothing here needs a literature check beyond S43100. The value of the card is as a normal form for later cards.

Verdict: Correct

# 03-referee-s46741

## Referee report: S46741 (packing bound for cuts of the T-configuration)

Referee: fresh-context agent, 2026-12-07. Read: the card S46741; the proof file `attacks/auto-S43146-configuration-degenerations/README.md#01-agent-config` (Setting, Results 1, 3, 4, proofs P1, P3, P4); the cards S41561, S43100, S43146, S43147, S44023; the proof file of S43147, `attacks/auto-S43146-configuration-tensors/README.md#04-reduction`, Section 0 (F4') and Section 1. The card file of S46740 was not opened (it is not yet in `INDEX.md`); $L_T=L_{|T\rangle}$ was checked against Result 1 of the proof file, which is what S46740 cards.

### What I checked

**Inputs.**
- S44023 states $v_k=(\Delta^{k_1}\otimes\dots\otimes\Delta^{k_b})v_0$ with $\Delta=\mathrm{diag}(1,i)$, $V_B=V_C=\mathbb C^S$, and $\Lambda_G(|T\rangle^{\otimes b})=(L_A\otimes L_B\otimes L_C)\Theta_{\kappa(G)}$ with invertible maps and $\kappa$ injective on $G$, so $|G|=|S|$. Since $\Delta^4=1$, exponents may be read mod 4, and $v_{k+a}=\Delta^{k+a}v_0=\Delta^a\Delta^kv_0=\Delta^av_k$. Correct.
- $L_T\cong\Theta_{\mathbb Z_4}$: $L_T=\Lambda_{\{I,X,Y,Z\}}(|T\rangle)$ with $b=1$, so S44023 applies. $\Theta_{\mathbb Z_4^b}=\Theta_{\mathbb Z_4}^{\otimes b}$ because $v_{(k_1,\dots,k_b)}=\bigotimes_jv_{k_j}$ and $|k\rangle=\bigotimes_j|k_j\rangle$. So $\phi(\Theta_{\mathbb Z_4^b})=\phi(L_T)^b$.
- S43100 (refereed): $t=d_\phi(B,C)>0$, $U,V$ in the same $V_A$, sum taken in $V_A\otimes(V_B\oplus W_B)\otimes(V_C\oplus W_C)$. This is exactly the shape of (c) below.
- F4' (monotonicity under degeneration) is not in S41561, but it is proved in the proof file of the refereed card S43147 (Section 0 of `#04-reduction`). I rechecked it: with $N e+1$ distinct nonzero $\epsilon_l$, Vandermonde gives $W^{\otimes N}=\sum_l\lambda_l(W+\sum_j\epsilon_l^jW_j)^{\otimes N}$; each summand is a restriction of $V^{\otimes N}$; subadditivity and multiplicativity give $\phi(W)\le(Ne+1)^{1/N}\phi(V)\to\phi(V)$. Correct. The degeneration notion of the card ("in the sense of S43146") is the same as in S43147's Statement.

**Cut facts.**
- (a) For $S'\subseteq S$, projecting $\mathbb C^S\to\mathbb C^{S'}$ at $B$ and $C$ gives $\Theta_{S'}$. Correct.
- (b) $\Theta_{S+a}=\sum_{k\in S}v_{k+a}\otimes|k+a\rangle|k+a\rangle=(\Delta^a\otimes\tau_a\otimes\tau_a)\Theta_S$ with $\tau_a:\mathbb C^S\to\mathbb C^{S+a}$, $|k\rangle\mapsto|k+a\rangle$. The same label $k$ sits at $B$ and $C$, so the same $\tau_a$ acts at both; $\tau_a$ is a bijection between different coordinate spaces, so the two tensors are restrictions of each other and have equal value. Correct (also for $a\in\mathbb Z_4^{bm}$, which is how it is used).
- (c) For disjoint $S_1,S_2$, $\mathbb C^{S_1\cup S_2}=\mathbb C^{S_1}\oplus\mathbb C^{S_2}$ at $B$ and at $C$, and both pieces have $A$-space $(\mathbb C^2)^{\otimes b}$. This is the hypothesis of S43100. Correct.
- (d) $\Theta_S\otimes\Theta_{S'}=\Theta_{S\times S'}$ after reordering factors, so $\phi(\Theta_{S^m})=\phi(\Theta_S)^m$. Correct.
- (Li$_q$) Induction: $U=\sum_{j<q}U_j$ lives in $V_A\otimes(\bigoplus_{j<q}B_j)\otimes(\bigoplus_{j<q}C_j)$, and $U_q$ has $B$-, $C$-spaces in direct sum with these. S43100 then the induction hypothesis. Correct.

**Packing correspondence.** $S^m$ is a product set, so $S^m-S^m=(S-S)^m$, and $S^m+a$, $S^m+a'$ meet iff $a-a'\in(S-S)^m$. In the strong power, distinct $a,a'$ are adjacent iff for every block $j$, $a_j=a'_j$ or $a_j-a'_j\in(S-S)\setminus\{0\}$. Because $S\ne\emptyset$ gives $0\in S-S$, this is $a-a'\in(S-S)^m$. So independent sets of $\Gamma_S^{\boxtimes m}$ are exactly index sets of pairwise disjoint translates. ($S-S$ is symmetric, so $\Gamma_S$ is an undirected loopless graph.) Correct.

**The bound, $t_A>0$.** With $I$ a maximum independent set and $U=\bigsqcup_{a\in I}(S^m+a)$: (c) and (Li$_q$) give $\phi(\Theta_U)^{1/t_A}\ge\sum_{a\in I}\phi(\Theta_{S^m+a})^{1/t_A}$, and (b), (d) make each term $\phi(\Theta_S)^{m/t_A}$. (a) gives $\phi(\Theta_U)\le\phi(\Theta_{\mathbb Z_4^{bm}})=\phi(L_T)^{bm}$. Hence $\phi(\Theta_S)\le\phi(L_T)^bN_m^{-t_A/m}$ for every $m$, and the infimum over $m$ of the right side is $\phi(L_T)^b\,\mathrm{cap}(S)^{-t_A}$ since $t_A>0$ and $\mathrm{cap}(S)\le4^b<\infty$. Correct.

**The case $t_A=0$.** The claim is $\phi(\Theta_S)\le\phi(L_T)^b$ (as $\mathrm{cap}(S)^0=1$), which is (a) with $S\subseteq\mathbb Z_4^b$. Correct; Li is not needed and not used.

**Second form of part 1.** $\delta(S)=\log_2\frac{4^b}{|S|\mathrm{cap}(S)}$ gives $\mathrm{cap}(S)^{-1}=|S|2^{\delta(S)}4^{-b}$. Correct.

**Part 2 (the defect).**
- $\delta\ge0$: $N_m$ pairwise disjoint sets of size $|S|^m$ in $\mathbb Z_4^{bm}$ give $N_m\le(4^b/|S|)^m$. Correct.
- $\delta\le\log_2(4^b/|S|)$: $\mathrm{cap}(S)\ge\alpha(\Gamma_S)\ge1$. Correct.
- $\delta\le\log_2(|S-S|/|S|)$: $\Gamma_S$ is the Cayley graph of $\mathbb Z_4^b$ with connection set $(S-S)\setminus\{0\}$, regular of degree $|S-S|-1$; greedy gives $\alpha\ge4^b/|S-S|$, and $\mathrm{cap}\ge\alpha$ (the $m=1$ term of the sup). Correct.
- Tiles: $4^b/|S|$ pairwise disjoint translates covering $\mathbb Z_4^b$ form an independent set, so $\mathrm{cap}\ge4^b/|S|$ and $\delta\le0$; with $\delta\ge0$, $\delta=0$. A subgroup or coset tiles by cosets. Correct.

**Part 3.** $W+\sum_j\epsilon^jW_j$ is a restriction of $\Lambda_G(|T\rangle^{\otimes b})=(L_A\otimes L_B\otimes L_C)\Theta_S$, hence of $\Theta_S$; so $W$ is a degeneration of $\Theta_S$ and F4' gives $\phi(W)\le\phi(\Theta_S)$. With part 1 and $|G|=|S|$:
$\log_2\phi(W)\le b\log_2\phi(L_T)+t_A(\log_2|S|+\delta(S)-2b)$. Then
$J\le\frac1b\big(b\log_2\phi(L_T)+t_A\log_2|S|+t_A\delta-2bt_A-b+bt_A-t_A\log_2|S|\big)=\log_2\phi(L_T)-1-t_A+\frac{t_A}b\delta(S)$.
I recomputed this. The left side of part 3 is, term for term, the bracket of S43147's Statement divided by $b$ (with $d_\phi(B,C)=t_A$, block size $b$, $\log_2|G|$), so it is the per-qubit exponent of the configuration bound. If $W=0$ the left side is $-\infty$ and the claim is trivial.

**Attainment.** All $4^b$ Paulis (one per letter string) are pairwise non-proportional, $S=\mathbb Z_4^b$, and $W=\Lambda_G(|T\rangle^{\otimes b})$ is a degeneration of itself ($e=0$). Then $\phi(W)=\phi(\Theta_{\mathbb Z_4^b})=\phi(L_T)^b$, $\log_2|G|=2b$, and $J=\log_2\phi(L_T)-(1-t_A)-2t_A=\log_2\phi(L_T)-1-t_A$. Correct, for every $b$.

**Statement against proof.** The three parts match Results 3 and 4 with $\Theta(\Gamma_S)$ renamed $\mathrm{cap}(S)$. No hidden hypothesis: nonemptiness of $S$ is stated in the Setting of the card; in part 3 it is implicit (see optional fix 1).

### Required fixes

None. The Statement is true as written and the proof (P1(ii), P3, P4, with F4' from S43147's proof file) is complete.

### Optional fixes

1. Part 3 of the Statement cannot be edited, but a successor or the Description could say "nonempty set $G$": $\delta(S)$ is defined only for nonempty $S$, and S43147 assumes $G\ne\emptyset$. As written, part 3 is meaningful only for nonempty $G$, which is the reading anyone would take.
2. Description, second proof bullet: "bounds it from below by $N_m\phi(\Theta_S)^{m/t_A}$" should read "bounds $\phi(\Theta_U)^{1/t_A}$ from below by $N_m\phi(\Theta_S)^{m/t_A}$", $U$ the union.
3. Description, last bullet: give the pointer for monotonicity under degeneration (F4', `attacks/auto-S43146-configuration-tensors/README.md#04-reduction`, Section 0, the proof file of S43147). S41561 lists only restriction monotonicity.
4. The Statement says "degeneration (in the sense of [[S43146]])" but S43146 is in `related`, not `uses`. Either add S43146 to `uses` or note in the Description that S43147, which is in `uses`, states the same definition.
5. Description, "What it says": "the best configuration bound at a spectral point is the single-qubit full-Pauli value" is right as an upper bound on the exponent attainable through S43147 with Pauli cuts of $T$ powers; "best" could say "the largest exponent S43147 can give".
6. Proof file P3: the step "take $m$-th roots and the supremum over $m$" uses $t_A>0$ to turn $\sup_mN_m^{1/m}$ into the infimum of $N_m^{-t_A/m}$; one clause would make this explicit.

### Novelty note

The argument combines three standard ingredients: Li's semi-superadditivity under semidirect sums (S43100, Li arXiv:2611.04175), packing disjoint translates in an abelian group, and the Shannon capacity of the difference graph to pass to powers. I know of no published statement of this bound for Pauli cuts of $T$-configurations; it is specific to this ledger's configuration bound S43147. The packing defect is natural for Li's inequality, which needs disjoint $B$/$C$ supports; the open case (overlapping translates, e.g. $S=\{0,1,2\}$) is exactly where a fractional untwisting lemma would be needed, as the proof file notes for CUT.

Verdict: Correct

# 04-referee-s46742

## Referee report: S46742 (CONF witnesses force FULL up to the packing defect)

Referee: fresh-context agent, 2026-12-07. Proof read: `README.md#01-agent-config`, Results 5 and 6, proofs P5, P6, P8. Cards read: S46740, S46741, S46743 (title), S46744, S43146 (via its dossier), S43147, S43148, S43104, S44023, S43100, S41561, S41562. Statements of S46740 and S46741 taken as given; I also re-derived the parts used here.

### What I checked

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

### Required fixes

None.

### Optional fixes

1. Description, first sentence: "CONF is reduced to one inequality" can be read as "FULL implies CONF". Say instead that a tiling witness forces FULL, a necessary condition; refuting FULL excludes all tiling witnesses, while FULL itself does not produce a witness.
2. Description, "the only explicitly known ones": hedge to "the explicitly known three-party points recorded in the ledger". The three-site planar points of [[S41562]] realise the same metrics as quantum functionals; the existence results with $\Sigma>2$ ([[S43101]]) are not explicit. As stated it is a literature claim not proved in the file.
3. Proof file, P5 or the card: add one clause that a point with $\mu>0$ and $t_A=0$ excludes every witness, so the expression $2^{P\mu/t_A}$ in part 2 is only ever evaluated at $t_A>0$.
4. Proof file, "Proposed cards" and P8: the suggested ids there (packing bound S46742, this theorem S46744, FULL S46745, part 3 S46746, CUT S46748) do not match the ledger (S46741, S46742, S46743, S46742(3), S46744). P8 cites "CUT (S46748)". Align when folding into `README.md#01-agent-config`, so the pointer of this card lands on text that names it correctly.
5. `uses`: [[S44023]] (for $|S|=|G|$ and $\Lambda_G\cong\Theta_S$) enters directly in P5; it is reached through [[S46741]], so adding it is optional.

### Novelty note

The ingredients are known: Li's semidirect-sum inequality ([[S43100]]), Shannon capacity of Cayley graphs as a packing count, quantum functionals (Christandl, Vrana and Zuiddam). The combination, reducing tiling CONF witnesses to one inequality on the $2\times4\times4$ tensor $L_T$ and the barrier at $\Sigma\le2$, is an internal result of this project; I know of no literature statement of it. It is a necessary condition and a barrier, not progress toward a witness.

Verdict: Correct
