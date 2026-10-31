# Referee N36 (round 36, top old cards)

Referee: N36. Date 2026-10-30. Method: `attacks/round36-referee/00-brief.md`. Status: complete.

**Process note.** My first read of each card was a whole-file read, so the History sections were displayed before my verdicts, against the brief's order. Independence is weakened to that extent. I did not rely on those notes: every clause below is re-derived by hand from the Statement and the proof pointer. No referee file was opened, and no script was run; the computations named in Histories and route files were not re-run and no verdict rests on them.

## 1. Verdicts

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0124 | Minor | yes | Schmidt argument, saturation and Smith bases all check. Route states the $\bigoplus_{i,j}$ isomorphism only for rigid factors; it extends to the Pauli-pair-free case by the same two lines. |
| S0125 | Correct | yes | Neither weight class $1,3$ mod $4$ is a flat for $n_0\ge4$, so $V_2$ is rigid with quotient $R/\varpi^2$; S0123 and S0124 give the tower; coefficients of $t_2^{\otimes m}$ have valuation $-2m$. |
| S0136 | Correct | yes | Every clause follows from independence, S0101's sub-basis embedding, and the ray counts of S0122 and S0205. |
| S0144 | Correct | yes | Residue field $\mathbb F_2$: a sum of units is $0$ mod $\varpi$ iff their number is even. The hypothesis excludes the empty case. |
| S0205 | Correct | yes | Six rays via the logical qubit; all valuation transfers recomputed in cases D and H/T. Unsealed Description has a false sentence, see Flags. |
| S0420 | Minor | yes | Exponent monotonicity, $d_1=1$, minors and Hadamard all check. The falsity of the old $\mu_4$ bound is absent from the route; the card's Description repairs it in one line ($M=2$, $V_2$). |
| S0423 | Correct | yes | $\psi(\tau_{l'})=2^k\delta_{ll'}$ and $\psi(t)\in R$; the second clause is $\varpi^{2k}L_V\subseteq L_B$. |
| S0424 | Minor | yes | Random $L$, the character computation, the coset form and tightness all check. Route omits independence, which S0423 assumes; the card's Description supplies it in one line. |

## 2. Clauses that stand

No card is Gap, Overclaimed, Wrong or Unverifiable, so there is nothing to list.

## 3. `uses` corrections

| id | invoked, not listed | listed, never invoked |
|---|---|---|
| S0124 | S0104 (route cites 01 Prop 2.2 for $L_{V\otimes V'}=L_V\otimes L_{V'}$; that equality sits in S0104's proof and Description, not its Statement); S0136 (rigid implies no Pauli pair) | S0101 (depth in a unique basis is S0100's definition) |
| S0125 | none | none (S0122 is logically redundant, since S0110(iii) alone gives rigidity and $a_{\max}=2$, but the route cites it) |
| S0136 | none | none |
| S0144 | S0100 ($\mu_4$ normalisation, $R$, $\varpi$: S0041 says only "Clifford phases") | none |
| S0205 | none | none |
| S0420 | none | S0101 (Nakayama is not used; $L_B\subseteq L_S(V)\subseteq L_V$ is S0100) |
| S0423 | none | S0101, S0120 (neither Nakayama nor rigidity is used) |
| S0424 | none | S0101 |

S0420 cites the deprecated S0135 only for the notation $N$. Atoms come from the deprecated S0128. The Smith reformulation is re-derived in the route, so `related` is the right place for S0135 and no edge is needed.

## 4. Notes

**S0124.** Across the cut, $w=\sum_{j\le2^r}\alpha_j\otimes\beta_j$ with orthogonal stabilizer Schmidt vectors. Contracting with $\bar\beta_j$, resp. $\bar\alpha_j$, puts $\alpha_j\in V$ and $\beta_j\in V'$. If $r\ge1$, then $\alpha_2\propto C^{-1}X_1C\,\alpha_1$ is a Pauli pair in $\Sigma(V)$ and likewise in $\Sigma(V')$. So $r=0$, the factors lie in $\Sigma(V),\Sigma(V')$, and $L_S$ multiplies. Direct summands tensor to a direct summand spanning $V\otimes V'$, so $L_{V\otimes V'}=L_V\otimes L_{V'}$.

Repair of the slip: take Smith bases with $L_S(V)=\bigoplus\varpi^{a_i}Ru_i$ and $L_S(V')=\bigoplus\varpi^{a'_j}Ru'_j$. Then $L_S(V)\otimes L_S(V')=\bigoplus\varpi^{a_i+a'_j}Ru_i\otimes u'_j$ inside $L_V\otimes L_{V'}$, which also proves the additivity that Prop 3.4 only asserts.

Depth formula: $B\otimes B'$ is the unique basis, with coefficients $c_sc'_{s'}$. The formula stays right when one minimum is positive (e.g. $t=2s$).

**S0125.** $(-1)^{e_2}=(-1)^{\binom{|x|}2}$ is $+1$ on $|x|\equiv1$ and $-1$ on $|x|\equiv3\pmod4$, so the identity for $t_2$ holds. A ray of $V_2$ is constant on the two level sets of $q=e_2|_{\mathrm{odd}}$. Full support with ratio $\pm i$ gives $i^q$, not Clifford since $q$ is non-affine; ratio $\pm1$ gives the basis. Support one level set needs a flat, but $e_1+e_2+e_3$ has weight $3$ and $e_{123}+e_{124}+e_{134}=e_1$ has weight $1$ (01 Cor 5.2; for $n_0=3$ the class $|x|=3$ is a point, so $n_0\ge4$ is needed). The quotient is cyclic of length $v(\det\begin{pmatrix}1&1\\1&-1\end{pmatrix})=2$. Induction on $m$ uses S0123, S0124. The rigidity criterion is symmetric in $c$, so the S0110 slip in Flags does not touch this card.

**S0136.** A stabilizer state of $V_W$ is a multiple of some $s\in B$, and independence forces $s\in W$. Rigid gives $L_S(V)=L_B$, so S0101's embedding gives the exponent bound. A pair with $k=0$, or $k\in\{1,2\}$ non-orthogonal, has at least $3$ rays in its span, all in $\Sigma(V)=B$, against independence. I re-derived the ray counts: $(\delta_{00},\mathbf 1)$ on $\mathbb F_2^2$ gives values $(a+b,b,b,b)$, three rays; $k=1$ gives $\mathbb C^2$, six. Convention: Pauli means Hermitian, as in S0200. Otherwise $P=iQ$ with $Q\in S_u$ would be a trivial exception to the last clause.

**S0144.** Divide by $\varpi^{m(x)}$: left side in $\varpi R$, deeper terms in $\varpi R$, each remaining term a unit, hence $\equiv1$. If no piece through $x$ has a nonzero coefficient then $m(x)=\infty$ and the hypothesis fails, so the count is $\ge1$, hence $\ge2$. No independence, minimality or integrality is used. Note that the argument survives a $\mu_8$ global phase, since the residue field stays $\mathbb F_2$.

**S0205.** The code space of $S_s\cap C(P)$ has logical Paulis $Q,P,iPQ$, and $S_u$ of a ray is that group plus one of the six signed logicals. The $X$-part of $iPQ$ agrees with that of $P$ modulo $\mathrm{dir}A$, and $(iPQ)s=iPs$ multiplies the ratio by $i$, which gives both type claims.

Case D, for $w=\beta s+\beta'Ps$: coefficients $(\beta\pm\beta')/2$ in $B_P$ and $(\beta\mp i\beta')/2$ in $B_{iPQ}$; inverses integral. Case H/T with $P$ halving, $w=\gamma_+h_++\gamma_-h_-$: coefficients $(\gamma_+\pm\gamma_-)/2$ in $B_Q$ and $(\gamma_-\mp i\gamma_+)/2$ in the twisted basis $h_-\pm ih_+$; inverses integral. Between the two large bases the coefficients are $\frac{1\pm i}2$, $v=-1$, both ways. Truncating with $\max(0,\cdot)$ keeps all three inequalities. The route's $\rho''$ is undefined, but any sign gives a valid unit normalisation.

**S0420.** $Nc\in R^{\mathcal A}$ implies $N'c\in R^M$, so the exponent of $L_V/L_B$ is at most $v(d_M(N'))$, and $L_V/L_S$ is a quotient of $L_V/L_B$. $d_1=1$ (unit entries). $2\times2$ minors have $v\ge1$, resp. $v\ge2$ ($ad-bc\in\{0,\pm2\}$), so $v(d_k)\ge1$, resp. $2$, for $k\ge2$; subtract the $M-2$ middle factors from $v(\det N')$. Hadamard with $v(z)\le2\log_2|z|$ gives $M\log_2M$. A nonsingular $N'$ exists since $B$ is independent. Attainment: $N$ is the $4\times4$ Sylvester matrix, $v(\det)=8$, bound $4$, and S0125 gives $a_{\max}=4$. Old bounds: at $M=2$ they give $1$ and $0$ while $a_{\max}(V_2)=2$; the route shows only the real one false.

**S0423.** For $l'\ne l$, $\psi(\tau_{l'}\mathbf 1_A)=\gamma_{l'}\sum_y(-1)^{\alpha_{l'}\cdot y}=0$. For $l'=l$ the hypothesis forces $\gamma_l=1$, $\alpha_l=0$, so $\psi=2^k$. Repetitions are harmless. $k=0$ forces $M=1$, where the claim is trivial. Exponent at most $2k$ means $\varpi^{2k}L_V\subseteq L_B$.

**S0424.** $(M-1)2^{-k}<1$ gives $L$ with $L(\sigma+\sigma_0)\ne0$ for all $\sigma\ne\sigma_0$. Points $x_y\in\Phi^{-1}(L^{\mathsf T}y)$ exist by surjectivity and give nontrivial characters, $\gamma=1$. Coset form: $\gamma_\sigma=(-1)^{(\sigma+\sigma_0)\cdot b}$, and the character is nontrivial iff $\sigma+\sigma_0\notin W^\perp$. Independence, needed by S0423: distinct characters pulled back along a surjection; in the coset form the $\psi_{\sigma_0}$ separate. Tightness: $A=\mathrm{odd}^m$, $Q_j=e_2(x^{(j)})$, $S=\mathbb F_2^m$, bound $2m$. $B$ is not defined in the sealed text; the family is meant. Unsealed: the Description's "needs a thin image" ignores the ceiling, since for $M$ not a power of $2$ the bound exceeds $2\log_2M$.

## 5. Flags outside the batch

- **S0110(iii), sealed clause, refereed card:** "a level set is a flat iff $q+c$ is a product of two affine functions" is off by one; it should be $q+c+1$. Check: $q=x_1x_2$ on $\mathbb F_2^2$, $c=0$: $q$ is a product but $\{q=0\}$ has three points; $c=1$: $\{q=1\}$ is a point but $q+1$ has weight $3$. The same slip is in the proof of 01 Prop 5.1 ("$q+c=\mathbf 1_F$"). The "$q$ or $q+1$" conclusions are symmetric and unaffected.
- **S0205 Description (unsealed), and 06 Q 6.1:** "Pairs of overlap $2^{-1/2}$ ... span only three rays and are not Pauli-invariant" contradicts S0122. Overlap $2^{-1/2}$ is $k=1$, six rays: $\delta_0,\mathbf 1$ on one qubit span $\mathbb C^2$, which is $X$-invariant. Three rays is overlap $1/2$, $k=2$.
- **S0424 Description (unsealed):** the thin-image claim about S0131 and S0384 holds only up to the ceiling in $2\lceil\log_2M\rceil$.
