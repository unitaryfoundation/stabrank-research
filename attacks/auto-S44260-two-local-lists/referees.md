# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 04-referee-s47500

## Referee report on S47500 (fresh-context referee, 2026-12-09)

Card: `ledger/cards/S47500-capture-of-T-powers-by-block-local-lists-with-varying-partitions-is-at-most-a-frame-factor-times-F-to-the-independence-number-of-the-block-graph.md`
Proof: `attacks/auto-S44260-two-local-lists/README.md#03-proof-independent-set`

### Verdict

**Correct.** The proof establishes the Statement exactly as written, including the "In particular" clause. No required fixes.

Sources read: the card, the proof, [[S43860]], [[S43861]], [[S0040]]. There is no dossier for S47500 yet (not built). I could not open the S4550 card without listing the directory; its content is taken from how [[S43861]] cites it: the stabilizer fidelity of $T^{\otimes\ell}$ is $\cos^{2\ell}(\pi/8)=F^\ell$ (S4550 at $\ell$). This is also the known multiplicativity of stabilizer fidelity for products of single-qubit states.

### Checks

**Setting.** $|T\rangle=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$, so $|\langle x|T\rangle|^2=\frac12$. Single-qubit fidelity: $|\langle+|T\rangle|^2=(1+\cos\frac\pi4)/2=\cos^2\frac\pi8=F$, and $1/F=2/(1+\frac{\sqrt2}2)=4-2\sqrt2$. Checked.

**Step 1 (measurement).** With $P_\sigma=|\sigma\rangle\langle\sigma|_J\otimes I_R$, $\sigma\in\{0,1\}^J$:
- The $P_\sigma$ are pairwise orthogonal projectors summing to $I$, so $v=\sum_\sigma P_\sigma v$ and $V\subseteq W:=\bigoplus_\sigma P_\sigma V$, an orthogonal direct sum. Hence $P_V\le P_W$ and $\|P_Vt\|^2\le\|P_Wt\|^2=\sum_\sigma\|P_{P_\sigma V}t\|^2$.
- $P_\sigma V\subseteq\mathrm{ran}\,P_\sigma$ gives $P_{P_\sigma V}=P_{P_\sigma V}P_\sigma$. Checked.
- $P_\sigma\phi_l=|\sigma\rangle_J\otimes\langle\sigma|_J\phi_l$, so $P_\sigma V=|\sigma\rangle\otimes V_\sigma$ by linearity. $P_\sigma t=\langle\sigma|T^{\otimes J}\rangle\,|\sigma\rangle\otimes T^{\otimes R}$ with $|\langle\sigma|T^{\otimes J}\rangle|^2=2^{-|J|}$. Then $\|P_{|\sigma\rangle\otimes V_\sigma}(c|\sigma\rangle\otimes T^{\otimes R})\|^2=|c|^2\|P_{V_\sigma}T^{\otimes R}\|^2$.
- There are $2^{|J|}$ outcomes of weight $2^{-|J|}$ each, so the average is at most the maximum. Checked.

**Step 2 (contraction and block structure).**
- $\langle\sigma|_J\phi_l=\bigotimes_{B\in\mathfrak B_l}\langle\sigma_{B\cap J}|w^{(l)}_B$ holds because $\phi_l$ is a product over $\mathfrak B_l$ and the $B\cap J$ partition $J$.
- Contraction lemma. Applying $\frac12(I\pm Z_i)$ to a stabilizer state $s$ gives $0$ ($\mp Z_i\in\mathrm{Stab}(s)$), $s$ ($\pm Z_i\in\mathrm{Stab}(s)$), or $2^{-1/2}$ times the stabilizer state obtained by swapping an anticommuting generator for $\pm Z_i$. The projected state $|\sigma\rangle_S\otimes u$ is a stabilizer state whose group contains $(-1)^{\sigma_i}Z_i$, $i\in S$. No other generator can carry $X$ or $Y$ on $S$, since it would anticommute with $Z_i$. Clearing the $Z$'s on $S$ leaves $|R|$ independent commuting generators on the remaining qubits, which stabilize $u$. So $u$ is a stabilizer state. The proof states this; the last step is standard and left implicit (see Remarks).
- If $B\cap R=\emptyset$ the factor is a scalar, possibly $0$. If $B\cap J=\emptyset$ it is $w_B$ itself. Checked.
- Each $B\in\mathfrak B_l$ is a clique of $G$, by the definition of $G$. So a nonempty $B\cap R$ is a clique of $G[R]$, is connected, and lies in one component. The nonempty sets $B\cap R$ partition $R$, so for each component $C$ those inside $C$ partition $C$. Hence $u_C:=\bigotimes_{B\cap R\subseteq C}(\text{factor})$ is a stabilizer state on $C$, and $\langle\sigma|_J\phi_l$ is $0$ or a nonzero multiple of $\bigotimes_{C\in\mathfrak C}u_C$. The blocks of $\mathfrak C$ are nonempty with at most $b'$ qubits. Checked.

**Step 3 (S43860 and fidelity).**
- Hypotheses of [[S43860]]: $b'\ge1$; qubit count $|R|\ge0$ (S43860 allows $n\ge0$); a partition of $R$ into nonempty blocks of at most $b'$ qubits; $k'\ge1$ block-product stabilizer states. The nonzero contracted vectors are nonzero multiples of such states, and rescaling a spanning vector leaves $V_\sigma$ unchanged. $k'\le k$ (with repeats allowed). Checked.
- $k'=0$ means $V_\sigma=0$, which contributes $0$. Checked.
- The bound: $|U|\le\min(2^{|R|},(|R|+1)^{(2^{b'+1}+2)\ln k'})\le\min(2^{|R|},(|R|+1)^{(2^{b'+1}+2)\ln k})$, since $|R|+1\ge1$ and $0\le\ln k'\le\ln k$. Checked.
- The consequence $\|P_{V_\sigma}\psi\|^2\le\sum_{u\in U}|\langle u|\psi\rangle|^2$ is part of S43860's Statement. Each $u$ is a stabilizer state on $R$, so $|\langle u|T^{\otimes R}\rangle|^2\le F^{|R|}$ by S4550 at $\ell=|R|$. Combined with Step 1 this gives the Statement's inequality. Checked.

**Edge cases.**
- $R=\emptyset$: there is one partition-free "state", $T^{\otimes\emptyset}=1$, $V_\sigma\subseteq\mathbb C$, and the bound is $\min(1,1)F^0=1$. True, either trivially or by S43860 at $n=0$.
- $R=[n]$: $J=\emptyset$, there is one outcome of weight $1$, and the hypothesis forces every component of $G$ to have at most $b'$ vertices. Consistent.
- $b'>b$, or $b'>|R|$: nothing in the argument uses $b'\le b$. Allowed.
- $k=1$: the factor is $\min(2^{|R|},1)=1$, giving $|\langle\phi_1|T^{\otimes n}\rangle|^2\le F^{|R|}$. This is implied by $F^n\le F^{|R|}$, so it is consistent (S43860 gives $d=0$, $|U|\le1$).
- The parameter $b$ only bounds the block sizes in $G$; it does not enter the bound. Fine.

**"In particular".** Take $R$ a maximum independent set, $|R|=\alpha(G)$. $G[R]$ has no edges, so its components are singletons and $b'=1$, with $2^{b'+1}+2=6$. Then $\min(2^\alpha,(\alpha+1)^{6\ln k})F^\alpha\le(\alpha+1)^{6\ln k}F^\alpha$. Checked.

**Description and proof extras (not part of the Statement; checked anyway).**
- LOWCAP: $(\alpha+1)^{6\ln k}\le(n+1)^{6A\ln n}$ and $F^\alpha\le F^{cn}$ directly, with no monotonicity in $\alpha$ needed. Then $\eta<c\log_2(4-2\sqrt2)$. Correct.
- Few partitions: $\Delta(G)\le r(b-1)$ and greedy $\alpha\ge n/(\Delta+1)$. Correct.
- Entangled two-qubit stabilizer states are maximally entangled, so their fidelity with any product state is at most $\frac12<F^2\approx0.7286$. Correct.
- The random-pairings estimate $\alpha=O(n\log k/k)$ matches the standard random-regular-graph bound. It is stated loosely, but it sits only in Limits.
- The approximate-rank inequality follows from the "In particular" bound by taking $\log_2$. Correct.

### Issues

None required.

### Remarks

1. (Optional) Step 2 justifies that a computational-basis projection of a stabilizer state is a stabilizer state on all qubits. It leaves implicit that the remaining factor $u$ in $|\sigma\rangle_S\otimes u$ is a stabilizer state on the unmeasured qubits. One sentence would close this: every other generator commutes with the $Z_i$ in the group, so it carries only $I/Z$ on $S$; clearing those gives a stabilizer group for $u$.
2. (Optional) Step 3 could note that rescaling the spanning vectors leaves $V_\sigma$ unchanged, so S43860 applies to the normalised states.
3. The referee did not open the S4550 card itself; the fidelity fact is standard and is cited identically in the refereed card [[S43861]].
