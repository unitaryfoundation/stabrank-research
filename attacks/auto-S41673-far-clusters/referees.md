# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s42860-s42863

## Referee report on S42860 to S42863

I am a fresh-context referee; I did not write the proofs in `README.md#01-far-clusters`.

Sources read: the four cards, `README.md#01-far-clusters`, [[S4550]], [[S41819]] (card, and Theorem 1.1 of `attacks/round66-exponent-push/19-exact-capture-S41812-and-seed-compression-routes.md`), [[S41673]]. Every step below was redone by hand.

### S42860

Checked (Theorem A of the proof file).

1. Symmetry of $M$: $\|P_{V_i}P_{V_j}\|=\|(P_{V_j}P_{V_i})^\dagger\|=\|P_{V_j}P_{V_i}\|$, so $\eta_{ij}=\eta_{ji}$ and $M$ is real symmetric; $\lambda_{\min}$ is well defined.
2. Cross terms: for $x_i\in V_i$, $x_j\in V_j$, $\langle x_i|x_j\rangle=\langle x_i|P_{V_i}P_{V_j}|x_j\rangle$, so $|\langle x_i|x_j\rangle|\le\eta_{ij}y_iy_j$. Correct.
3. $\|x\|^2=\sum_iy_i^2+\sum_{i\ne j}\langle x_i|x_j\rangle$ (ordered pairs; the sum is real, so it equals its real part) $\ge\sum_iy_i^2-\sum_{i\ne j}\eta_{ij}y_iy_j=y^{\mathsf T}My\ge\lambda\|y\|^2$, with $y\in\mathbb R^r$. Correct.
4. Directness: a decomposition of $0$ gives $0\ge\lambda\|y\|^2$, so $y=0$ when $\lambda>0$. Correct. Hence every $x$ has a unique decomposition (the proof's phrase "any such decomposition" is harmless).
5. Capture: $|\langle x|\psi\rangle|\le\sum_j|\langle x_j|P_{V_j}\psi\rangle|\le\sum_jy_j\sqrt{c_j}\le\|y\|(\sum_jc_j)^{1/2}$, and $\|y\|^2\le\|x\|^2/\lambda$. Maximising $|\langle x|\psi\rangle|^2$ over unit $x\in W$ gives $\|P_W\psi\|^2$. Correct.
6. Gershgorin: the eigenvalues of the real symmetric $M$ lie in $\bigcup_i[1-R_i,1+R_i]$, $R_i=\sum_{j\ne i}\eta_{ij}$, so $\lambda\ge1-\max_iR_i$. Correct.
7. Monotonicity: $M=I-E$ with $E$ symmetric, entrywise $\ge0$, zero diagonal. Then $\lambda_{\min}(M)=1-\lambda_{\max}(E)$ and, for symmetric nonnegative $E$, $\lambda_{\max}(E)=\max_{\|v\|=1}v^{\mathsf T}Ev$ is attained at a nonnegative $v$ (replacing $v$ by $|v|$ does not decrease the form). If $0\le E\le E'$ entrywise, $|v|^{\mathsf T}E|v|\le|v|^{\mathsf T}E'|v|$, so $\lambda_{\max}(E)\le\lambda_{\max}(E')$ and $\lambda_{\min}$ does not increase. Correct. The proof file's appeal to "spectral radius is monotone" is the same fact.

Edge cases tried.

- $r=1$: $\lambda=1$, the bound is $\mathrm{cap}_W\le\mathrm{cap}_{V_1}$ for $W\subseteq V_1$. True.
- $V_1\subseteq V_2$ or a nonzero intersection: $\eta_{12}=1$, so the $2\times2$ block has eigenvalue $0$ and, by interlacing, $\lambda\le0$; excluded, consistent with directness.
- Three lines in $\mathbb R^2$ at $120^\circ$ (pairwise trivially intersecting, not direct): $\eta=\tfrac12$, $M=\tfrac32I-\tfrac12J$, $\lambda=0$; excluded. Two orthogonal lines plus their diagonal: $\eta_{13}=\eta_{23}=2^{-1/2}$, $\eta_{12}=0$, $\lambda=1-1=0$; excluded. No counterexample.
- $\lambda\to0^+$: the bound degenerates but stays valid. Zero subspaces: $\eta=0$, harmless.

Minor remark (no fix required): "replaced by larger numbers" must be read as a symmetric replacement ($\eta'_{ij}=\eta'_{ji}\ge\eta_{ij}$), otherwise $\lambda_{\min}$ of the new matrix is not defined as a real eigenvalue. All uses in the proof file are symmetric.

Novelty: standard. It is the usual near-orthogonality (Gram/Schur-type) estimate for sums of almost orthogonal subspaces; I would not claim it as new.

Verdict: Correct

### S42861

Checked (Lemma B of the proof file).

1. Hermiticity: an abelian group with $-I\notin G$ cannot contain $\pm iP$ (it squares to $-I$), so all elements are $\pm P$, Hermitian, squaring to $I$. With rank $r_k$, $|G_k|=2^{r_k}$ and $P_{C_1}=2^{-r_1}\sum_{g\in G_1}g$. Correct.
2. Killed terms: if $g\in G_1$ anticommutes with $h\in G_2$, then using $hP_{C_2}=P_{C_2}h=P_{C_2}$: $P_{C_2}gP_{C_2}=P_{C_2}g\,hP_{C_2}=-P_{C_2}h\,gP_{C_2}=-P_{C_2}gP_{C_2}$, so it is $0$. (The proof file's route via the sign-flipped projector $P'=gP_{C_2}g^\dagger$ with $P'P_{C_2}=0$ is also correct.)
3. Surviving terms: $g\in H$ commutes with every $h\in G_2$, hence with $P_{C_2}$, and $P_{C_2}gP_{C_2}=gP_{C_2}$. So $P_{C_2}P_{C_1}P_{C_2}=2^{-r_1}\sum_{g\in H}gP_{C_2}=2^{\mathrm{rank}H-r_1}P_HP_{C_2}$, since $H\le G_1$ is a subgroup with $|H|=2^{\mathrm{rank}H}$ and $-I\notin H$. This is exactly the displayed identity of the Statement.
4. When the product vanishes: $P_H$ and $P_{C_2}$ commute, and $P_HP_{C_2}$ is the projector onto the joint $+1$ space of the abelian group $\langle H,G_2\rangle=HG_2$ (products of commuting Hermitian Paulis are Hermitian; $\pm iI$ cannot occur). If $-I=gh$ with $g\in H$, $h\in G_2$, then $g=-h$, i.e. $-g\in G_2$, and any joint $+1$ vector $v$ has $v=gv=-hv=-v$, so the projector is $0$. Otherwise $\langle H,G_2\rangle$ is a stabilizer group with $-I$ excluded, its code has dimension $2^{n-\mathrm{rank}}\ge1$, and the projector has norm $1$. Correct.
5. $\|P_{C_1}P_{C_2}\|^2=\|(P_{C_1}P_{C_2})^\dagger P_{C_1}P_{C_2}\|=\|P_{C_2}P_{C_1}P_{C_2}\|$. Correct. So the Statement's dichotomy holds.
6. Note $g\in G_1$ with $-g\in G_2$ automatically lies in $H$ (it commutes with $G_2$ because $-g$ does), so "inconsistent signs on a shared Pauli" is exactly the zero case. Checked on an example: $G_1=\langle Z_1\rangle$, $G_2=\langle -Z_1\rangle$ on one qubit: $H=G_1$, $-Z_1\in G_2$, product $|0\rangle\langle0|\cdot|1\rangle\langle1|=0$. Another: $G_1=\langle Z\rangle$, $G_2=\langle X\rangle$: $H=\{I\}$, $\|P_{C_1}P_{C_2}\|^2=\tfrac12=2^{-(1-0)}$. Correct.
7. Stabilizer states ($r_1=r_2=n$): the centraliser of the maximal group $G(b)$ among Hermitian Paulis is $\pm G(b)$, so $H=\{g\in G(a):\pm g\in G(b)\}$; when $\langle a|b\rangle\ne0$ no sign clash occurs and $H=G(a)\cap G(b)$, giving $|\langle a|b\rangle|^2=2^{-(n-\mathrm{rank}(G(a)\cap G(b)))}$. For non-orthogonal pairs the signed and unsigned intersections coincide, so the reading of "$G(a)\cap G(b)$" does not matter there.

Asymmetry check: the formula uses $r_1$ and the centraliser of $G_2$ in $G_1$; swapping roles must give the same nonzero value. It does (both equal the norm of the same operator), so there is no hidden inconsistency.

Novelty: standard (the overlap formula for stabilizer codes; for states it is the textbook $|\langle a|b\rangle|\in\{0,2^{-m/2}\}$, e.g. Aaronson–Gottesman, García–Markov–Cross). The card already says "probably standard".

Verdict: Correct

### S42862

Checked (Theorem C and Corollary E of the proof file, and the card Statement, which is the case $W_j=C_j$ of Corollary E).

1. Main part: [[S42860]] with $V_j=W_j$, $\psi=T^{\otimes n}$ and $\lambda>0$ gives a direct sum, hence $\dim W=\sum_j\dim W_j$, and $\mathrm{cap}_W\le\lambda^{-1}\sum_j\mathrm{cap}_{W_j}\le\lambda^{-1}F^n\sum_j\rho_j\dim W_j\le F^n\sum_j\dim W_j=F^n\dim W$, the last step being the hypothesis $\lambda\sum\dim W_j\ge\sum\rho_j\dim W_j$. Correct. The matrix in the Statement is the one of [[S42860]] with $V_j=W_j$, so the citation matches. Nothing is assumed about $W_j$ being stabilizer spans, and nothing needs to be.
2. Code capture: [[S4550]] is stated for every abelian group $H$ of signed Hermitian Paulis with $-I\notin H$, $|H|=2^\ell$: $\|P_HT^{\otimes n}\|^2\le F^\ell$. A stabilizer code of dimension $2^{D}$ is the code of such a group with $\ell=n-D$, so $\mathrm{cap}_C\le F^{n-D}=\xi^DF^n$. The citation is accurate, for every stabilizer code (no restriction to CSS or to particular signs).
3. Slack for full codes: $\rho_j=\xi^{D_j}/2^{D_j}=(\xi/2)^{D_j}$; $\xi/2=2-\sqrt2\approx0.5858<1$, so with $D_j\ge1$, $\rho_j\le2-\sqrt2$. If $\lambda\ge2-\sqrt2$ then $\lambda>0$ and $\lambda\sum\dim C_j\ge(2-\sqrt2)\sum\dim C_j\ge\sum\rho_j\dim C_j$. Correct. Arithmetic: $\xi=1/F=4/(2+\sqrt2)=2(2-\sqrt2)=4-2\sqrt2$, and $1-(2-\sqrt2)=\sqrt2-1$; the Gershgorin sufficient condition $\sum_{j\ne i}\|P_{C_i}P_{C_j}\|\le\sqrt2-1$ gives $\lambda\ge2-\sqrt2$. Correct.
4. The conclusion $\mathrm{cap}_{C_1+\dots+C_r}\le F^n\dim(C_1+\dots+C_r)$ follows, with $\dim=\sum_j2^{D_j}$ by directness.

Edge cases tried.

- Equal or nested codes, or codes sharing a vector: some $\|P_{C_i}P_{C_j}\|=1$, $\lambda\le0$, excluded.
- Two codes with sign-inconsistent shared stabilizer (orthogonal codes, [[S42861]] zero case): $\eta=0$; e.g. $C_1=|0\rangle\otimes\mathbb C^{2^{n-1}}$, $C_2=|1\rangle\otimes\mathbb C^{2^{n-1}}$, $D=n-1$: the sum is the whole space, capture $1\le F^n2^n$. True.
- $r=1$, one code of dimension $2^D\ge2$: the claim is [[S4550]] plus $\xi^D\le2^D$. True.
- $D_j=n$: the code is everything and every other code has overlap $1$; only $r=1$ survives, trivially true.
- The proof file's Remark (overlaps of enclosing codes dominate overlaps of subspaces, $P_{W_i}P_{W_j}=P_{W_i}P_{C_i}P_{C_j}P_{W_j}$) is correct and is only used in Corollary E for proper subspaces, which is description-level here.

Minor (description, not Statement): `uses` should arguably list [[S41819]] and [[S42041]] only if the description's mixed-piece remarks are relied on; as written they are illustrations and the Statement does not need them. No change required.

Novelty: the main part is an immediate specialisation of [[S42860]]; the code sentence combines it with [[S4550]]. Not known to me as a stated result, but routine once those two are in hand.

Verdict: Correct

### S42863

Checked (Corollary D of the proof file).

1. Inputs. Top states: $|\langle+|T\rangle|^2=|\langle{+i}|T\rangle|^2=|1+e^{\pm i\pi/4}|^2/4=F$, so a top state has $f=F^n$, $\rho=1$. Non-top states: Theorem 1.1 of the [[S41819]] proof file states $f(s)\le\tfrac12F^{n-2}=(12-8\sqrt2)F^n$ for every $s\notin\{|+\rangle,|{+i}\rangle\}^{\otimes n}$, $n\ge2$; the card requires $n\ge2$. Identity $\theta=1/(2F^2)$: $F^2=(3+2\sqrt2)/8$, $1/(2F^2)=4/(3+2\sqrt2)=12-8\sqrt2$. Correct. Sanity check of tightness at $n=2$: $(|00\rangle+i|11\rangle)/\sqrt2$ has fidelity $\tfrac12=\theta F^2$ with $T^{\otimes2}$.
2. Overlaps: for $W_j=\mathbb Cs_j$, $\eta_{ij}=\||s_i\rangle\langle s_i|s_j\rangle\langle s_j|\|=|\langle s_i|s_j\rangle|\le t$; Gershgorin ([[S42860]]) gives $\lambda\ge1-(d-1)t$.
3. Reduction to [[S42862]] with $\dim W_j=1$: need $\lambda d\ge\tau+(d-\tau)\theta$. It suffices that $d-d(d-1)t\ge\tau+(d-\tau)\theta$, i.e. $d(d-1)t\le(d-\tau)(1-\theta)$. Correct.
4. $\lambda>0$: under the condition, $\lambda\ge(\tau+(d-\tau)\theta)/d\ge\theta>0$, so positivity is automatic (simpler than the proof file's case split, which is also correct).
5. Case $\tau=d$: the condition forces $t=0$, impossible for $d\ge2$ because two top states overlap with modulus $2^{-k/2}>0$ ($k$ = number of differing tensor factors, $|\langle+|{+i}\rangle|=2^{-1/2}$), and equal states have $t=1$. Vacuous; correct.
6. Repeated or proportional states: then $t=1$ and the condition $d(d-1)\le(d-\tau)(1-\theta)<d$ fails for $d\ge2$, so the claim $\dim W=d$ is never asserted for a degenerate family. Consistent.
7. $d=2$, $\tau=0$: condition $t\le1-\theta\approx0.3137$, i.e. $m\ge4$; consistent with [[S41819]] (all 2-dimensional spans hold anyway).
8. Threshold: $1-\theta=8\sqrt2-11$, $1/(1-\theta)=(8\sqrt2+11)/7=3.18767264$. I recomputed $\ln3.18767264=\ln3+\ln(17/16)+\ln(1.0000541628)=1.098612289+0.060624622+0.000054161=1.159291072$, so $\log_2=1.6725035$ and $2\log_2(1/(1-\theta))=3.3450070<3.3451$. The proof file writes $1.672507$ and $3.345014$ (off in the sixth decimal); harmless, the stated constant $3.3451$ remains a valid upper bound.
9. "In particular": with $\tau=0$, every non-orthogonal pair has $|\langle s_i|s_j\rangle|=2^{-m_{ij}/2}$ with $m_{ij}=n-\mathrm{rank}(G(s_i)\cap G(s_j))$ ([[S42861]], point 7 of my S42861 section; for non-orthogonal pairs the signed and unsigned intersections agree). If every such $m_{ij}\ge2\log_2(d-1)+3.3451$, then $t\le(d-1)^{-1}2^{-1.67255}<(1-\theta)/(d-1)$, which is the condition with $\tau=0$. Orthogonal pairs contribute $0$. Correct.
10. Consequence quoted in the Description: at $d=3$ the threshold is $5.345$, so a 3-dimensional counterexample to [[S41673]] needs a non-orthogonal pair with $m\le5$. Correct.

Counterexample search: tried $\tau=d$, $\tau=d-1$ (e.g. $d=3$, $\tau=2$: condition $6t\le1\cdot(1-\theta)$, i.e. $t\le0.0523$; the two top states differ in $k$ factors with overlap $2^{-k/2}$, so it needs $k\ge9$, hence $n\ge9$, and is then a genuine, true instance), repeated states, $d=2$, $n=2$. None violates the Statement.

Minor fix: the "In particular" sentence uses the overlap formula of [[S42861]], which is not in `uses` (currently `[S41819, S42860, S42862]`). Add S42861 to `uses`. Optionally correct the digits $1.672507\to1.672504$, $3.345014\to3.345007$ in the proof file.

Novelty: a direct Gershgorin/Gram argument on top of [[S41819]] Theorem 1.1; I know of no prior statement in this form, but the method is standard.

Verdict: Correct with minor fixes (add S42861 to `uses`; proof-file digits 3.345014 should read 3.345007, which does not affect the stated constant 3.3451)
