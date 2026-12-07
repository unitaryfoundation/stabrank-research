# Referee report on S46740

Referee: fresh-context referee (not the prover), 2026-12-07. Read: the card, `01-agent-config.md` (Setting, Results 1 and 2, P0, P1, P2, P7), and the cards S41561 (definition, via its object index), S43100, S44023, S43146.

## What I checked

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

## Required fixes

None.

## Optional fixes

1. **Description, "of a product state".** Part 1 covers the powers $\psi^{\otimes b}$, not general products. Either say "of a power $\psi^{\otimes b}$", or note that the same proof gives $(1\otimes\Pi_B\otimes\Pi_C)\bigotimes_jL_{\psi_j}$ for $\psi_1\otimes\dots\otimes\psi_b$.
2. **Description, "a pencil of two simultaneously diagonal $4\times4$ matrices".** $\Pi$ itself has slices $I$ and the cyclic shift. Write "simultaneously diagonalizable", or say the pencil is diagonal for the isomorphic $\Theta_{\mathbb Z_4}$.
3. **Part 4 lower bound.** The Description could note that $t_A,t_B,t_C\le1$ (because $E_{ab}$ is a restriction of $\langle2\rangle$), so the max is just $2^{1+t_A}$. That also explains why the agent's $4^{t_A}$ was safely dropped.
4. **$|T\rangle$.** The Statement writes "$T=|T\rangle$" without a source. Point to S0001 or S44023 for the normalisation $|0\rangle+e^{i\pi/4}|1\rangle$ (up to a scalar, which is harmless here). The Statement also cites [[S43146]] for $\Lambda_G$ while S43146 sits in `related`, not `uses`. S44023 sets the same precedent, so this is acceptable.
5. **Proof file P1(ii).** The direct pencil argument above (shift matrix diagonalised by the Fourier matrix) is a two-line alternative to the detour through P7.

## Novelty note

Parts 1 to 3 are direct computations: Fourier diagonalisation of the $\mathbb Z_4$ group algebra, and the Pauli tensor of S43102 seen one qubit at a time. The lower bound $2^{1+t_A}$ is Li's inequality applied to the split $\{0,2\}\sqcup\{1,3\}$, the same mechanism S43102 uses for one non-stabilizer qubit. The upper bounds are elementary restrictions. Nothing here needs a literature check beyond S43100. The value of the card is as a normal form for later cards.

Verdict: Correct
