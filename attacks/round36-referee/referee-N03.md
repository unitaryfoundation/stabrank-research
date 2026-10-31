# Referee N03 (round 36): S2540, S2541, S2542, S2543, S2545, S2580

Date 2026-10-30. Verdicts written before reading file 47, any other referee file except the allowed file 15 Section 4, or any batch card's History. Independence caveat: dependency cards were read whole, including History. The round 35 notes on S2149 and S2150 state the layer-versus-Hilbert gap, so that one S2580 sub-finding is not independent; I rechecked it against the sealed S2149 text. The S2580 counterexample does not depend on those notes. Notation: $D_k(d)=\sum_{j\le k}\binom dj$ is the ledger definition (S0041, also S1120). $E_n$, $O(X)$: even, odd weight vectors.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2540 | Wrong | no | Trailing $\le D_2(d)-1$ fails at $d=0,1,2$ under S0041: $A=\{e_1+e_2\}$ gives $1\le0$. Route's private $D_2$ makes it a tautology. Everything before it is proved. |
| S2541 | Wrong | no | Clause 3 inclusion $E(C_\alpha)\times\{0\}\subseteq A^{(2)}$ fails on matchings: $A=\{00,11\}$ has hull $\{11\}$. Also the $D_2-1$ tail of S2540. |
| S2542 | Minor | yes | All clauses check. Three repairs: $\lvert V_3\rvert\le3d$ by a basis of the span, $\lvert T(y)\rvert\ge2$ directly, undefined $s_l$ read as valuation. |
| S2543 | Wrong | no | Sealed $\delta_l$ is not S1120's depth. At $n=6,k=2,a=1$ the decomposition $\frac12\mathbf 1_{E_6}-\frac12i^{\lvert x\rvert}\mathbf 1_{E_6}-\mathbf 1_{\{1^6\}}+\dots$ gives $15\le14$ and $\dim B=5>4$. |
| S2545 | Wrong | no | $\xi(\hat D^n_2)\ge\binom n2/8$, so the clause 2 parenthesis $\xi=O_k(n)$ is false; S0047 says nothing on extent. Clause 1 stands. |
| S2580 | Wrong | no | Sealed $s_{\mu_4}(4)=4$ is false: an explicit $4\times4$ $\mu_4$ matrix has top exponent 5, and a legal decomposition forces $\tilde c=c$ at depth 5. The S2149 implication is also unproved. |

## 2. Clauses that stand

- **S2540:** clauses 1 and 2 in full. Clause 3 through $\sum_t x_ty_t\le\min(\lfloor(d+2)^2/4\rfloor,\sigma_*(A)(d+1))$. The tail holds for $d\ge3$; for all $d$ the true form is $\le D_2(d)$.
- **S2541:** clause 1 in full. Clause 2 bullets 1 and 2 in full, bullet 3 through the $\min$; its tail holds for $d^{(2)}\ge3$. Clause 3: the biclique half in full, the clique half when $0\in A$ and some $\lvert C_\alpha\rvert\ge3$. In the matching case the slice and the protrusion count hold with $\subseteq A$ in place of $\subseteq A^{(2)}$.
- **S2543:** only the trivial parts: $(A_l\setminus U_{\le a+k})\cap\Lambda_k\subseteq B_l^{(k)}$, $\dim B_l^{(k)}\le d_l^{(k)}$, and the algebraic split of the sum into $L_{\mathrm{hull}}$ and $H_{\mathrm{hull}}$. Both inequalities fail.
- **S2545:** clause 1 in full. Clause 2 without the parenthesis, for $\xi\le\binom nk$ with S2301 and the extent route S2306(2). Clause 3 when the $s_A$ terms are all the terms on $A$ and $g_A\ne0$, the second inequality in any case.
- **S2580:** 1-cell emptiness; the truncated Moebius identity; clauses 1 and 2 and the displayed bound of clause 3, once $s_{\mu_4}$, $s_{\mathbb R}$ are true bounds on $v(d_r)$ of nonsingular $r\times r$ submatrices, $r\le\mu_0$. Safe values: $s_{\mu_4}(\mu_0)=\lceil\mu_0\log_2\mu_0\rceil-(\mu_0-2)$ for all $\mu_0\ge2$ (S0420 with Hadamard), the sealed 4 at $\mu_0\le3$, and $s_{\mathbb R}(\mu_0)=\lceil\mu_0\log_2\mu_0\rceil-2(\mu_0-2)$. The sealed values fail at $\mu_4$, $\mu_0=4,5$ (the same example, with $\lvert T\rvert=4\le\mu_0$) and are unproved at real $\mu_0=7$ (S2162(1) has $s_{\mathbb R}(7)=8$, not 6).

## 3. `uses` corrections

- **S2540:** add S0041 ($D_2$) if the tail survives. S0052 is never invoked; S1120 only lends notation.
- **S2541:** S0052 is never invoked (the route's "from S0052" is not needed). Add S0041 as above.
- **S2542:** S2242 is not invoked by the sealed text. S2240 is cited for a step it does not state. The route uses S2541(1) unlisted; the repair below does not need it.
- **S2543:** add S0041, and S0047 for $h$. S1142 is context only.
- **S2545:** S0047 is invoked only for the false claim, so drop it with that claim. S2306 is a barrier citation, not a proof step.
- **S2580:** add S0620 (cited in the proof) and S0047 (closure to count). S2149 belongs in `assumes`, S0622 and S0023 in `concludes`, if the implication is kept. S2100 and S2243 are never invoked.

## 4. Notes

**S2540.** Fibre locking, the clique and biclique forms, the swap subspace, the rank count $\sum_t(x_t+y_t-1)\le d+1$ (block parity shows independence) and both $\min$ bounds all check. Tail: $D_2(d)-1=d(d+1)/2$ under S0041. Checks in regime 3: $A=\{e_1+e_2\}$, $d=0$: $\min(1,1)=1\not\le0$. $A=\{e_1+e_2,e_1+e_3\}$, $d=1$: $2\not\le1$. $A=(e_1+e_3)+\langle e_1+e_2,e_3+e_4\rangle$, $d=2$, graph $K_{2,2}$: $\min(4,6)=4\not\le3$. Source: route line 165 sets $D_2(m)=1+\lfloor(m+2)^2/4\rfloor$ locally, and then the tail is an identity. That is not the ledger's $D_2$, and sibling S2543 seals $D_2(2)=4$, which only S0041 gives. If the coordinator rules the private reading binding, the card is Correct but its tail says nothing. Either way the tail should go.

**S2541.** Counterexample to clause 3: $n=2$, $A=\{00,11\}$, $C_\alpha=\{1,2\}$. Then $A^{(2)}=\{11\}$ and $E(C_\alpha)\times\{0\}=\{00,11\}\not\subseteq A^{(2)}$. Bullet 2 of the same card states $0\notin A^{(2)}$, so the card contradicts itself, and this does not depend on any $D_2$ convention. Bullets 1 to 3 otherwise check, including $m\le d^{(2)}-1$ in bullet 1 and $m_{\mathrm{bic}}\le d^{(2)}+1$ in bullet 3.

**S2542.** Five 3-edge types and weights $0,4,4,6,2$ checked. The count formula checked on $\mathbb F_2^3$, $E_4$, $O([4])$. Repairs: (a) $\lvert V_3\rvert\le3d$: $\mathrm{span}(A\cap\Lambda_3)\subseteq U$ has a basis of at most $d$ weight-3 points of $A$, and their supports cover $V_3$; the route's parenthesis is garbled. (b) $\lvert T(y)\rvert\ge2$: the terms at $y\notin\Lambda_2$ sum to 0 and each is nonzero; S2240(2) does not literally say this. (c) $s_l$ is undefined; read as $-v_\varpi$ of the coefficient, the lock is S2241(1) with $T_*<\min_ld_l$ and $U=\emptyset$.

**S2543.** Take $k=2$, $n=6$, $a=1$, pieces $\frac12\mathbf 1_{E_6}$, $-\frac12i^{\lvert x\rvert}\mathbf 1_{E_6}$, $-\mathbf 1_{\{1^6\}}$. On $E_6$ the first two sum to 1 at weights 2, 6 and to 0 at weights 0, 4, so this is $\mathbf 1_{\Lambda_2}$ exactly, with $M=3$. $U_{\le3}=\{1^6\}$; $\mathrm{aff}(E_6\setminus U)=E_6$, codim 0, $\delta_1=\delta_2=0$; $d_1^{(2)}=5$. Clause 1: $\dim B_1^{(2)}=5>4=a+k+1+\delta_1$, and $h_{E_6}(2)=D_2(5)=16$, or the in-layer count 15, against $D_2(3)=7$. Clause 2: $15\le7+7+0=14$ fails; piece 3 has $d_3^{(2)}=-1$, so its term is 0 whatever its undefined $\delta_3\ge0$ is. $D_2(3)=7$ under both conventions.
Without low pieces: $n=5$, $a=0$, $\frac12\mathbf 1_{E_5}-\frac12i^{\lvert x\rvert}\mathbf 1_{E_5}$ gives $10\le8$. At $a=a_N$ clause 1 still fails ($n=16$, $\frac12\mathbf 1_F+\frac12(-1)^{x_1}\mathbf 1_F-\mathbf 1_{x_1=0}+$ point masses on $\Lambda_2$: $15>10$). Clause 2 at $a=a_N$ is not refuted, but would give $M\gtrsim n^2/\log^2n$ whenever all $\delta_l=0$, with no proof. $h_{A_l}(k)=h_{A_l^{(k)}}(k)$ is false too: $h_{\mathbb F_2^{16}}(2)=137$, hull $E_{16}$ gives $121$; the true identity is the in-layer count. Cause: S1120's $\delta_l$ is $\max(0,-v(b_l))$; no card defines the sealed codim form, and S1120 is a pairing, not the "adaptive hyperplane" process quoted. Replacing $\delta_l$ by true depth does not rescue it: exempt pieces must vanish under $p_1$, so S1120 gives $D_k(d_l)$, not $D_k(d_l^{(k)})$. Unchecked: S1142's $R$ meets $\Lambda_2$ in four affinely independent points, so a level-0 piece may have $d_l^{(2)}=3$, against the sealed $\le2$.

**S2545.** For a unit stabilizer state on a $d$-flat $A$, $\lvert\langle\phi\mid\hat D^n_2\rangle\rvert^2\le\lvert A\cap\Lambda_2\rvert^2/(2^d\binom n2)\le D_2(d)^2/(2^d\binom n2)\le8/\binom n2$, since $D_2(d)^2/2^d$ peaks at $8$ ($d=5$). With $\xi\ge1/F$, $\xi(\hat D^n_2)\ge\binom n2/8$, so $\xi=\Theta_k(n^k)$ for fixed $k$; $O_k(n)$ is true only at $k=1$. S0047 is the closure lemma and has no extent content. Clause 3 wording: the card says only "$s_A$ terms", the route "a subset". For $D^5_2$ and $s_A=1$, $g_A=\frac12\mathbf 1_{E_5}$ and no other flat, so $10/16\ge1$ fails. The proof needs all terms on $A$. Clause 1 inversion: $s\ge L^2/(288\log_2n+144)$ with $L=n-k\log_2n$ (split at $s\le n^2$). The $O(1)$ must depend on $k$ when $L<0$, which fixed $k$ allows.

**S2580.** Take
$$N'=\begin{pmatrix}1&1&1&1\\1&1&i&-i\\1&i&-i&-1\\1&-1&i&i\end{pmatrix},\quad y=(i,\,1,\,1-2i,\,-2+i)^{\mathsf T},\quad N'y=(0,\,4+4i,\,0,\,0)^{\mathsf T}.$$
Row 1 minus the others gives $N'\cong1\oplus\varpi B$ with $\det B=4$, so $\det N'=4\varpi^3\ne0$. Hence $N'^{-1}e_2=y/(4+4i)$ has valuation $-5$, and the Smith exponents are $(0,1,1,5)$, as S0425's description says. So the matrix ceiling is 5, not 4. S0425 and S2161 bound $a_{\max}$, which S0420 places below $v(d_M)$; the card reverses that inequality.
Decomposition: $n=24$, $k=3$, $\mu_0=4$, $e_{\mathrm{sh}}=0$, so $a_N=11$, $e_*=4$, $T_*=22$. On $A=\mathbb F_2^{24}$ use $\tau_1=1$, $\tau_2=i^{x_1+2x_2}$, $\tau_3=i^{3x_1+x_2+x_3}$, $\tau_4=i^{2x_1+x_2+3x_3}$, $c=y/(4+4i)$; all $v(c_l)=-5$. At $p_1=0$, $p_2=e_3+e_4+e_5$, $p_3=e_1$, $p_4=e_2$ the value matrix is $N'$ and $g=\sum_lc_l\tau_l$ equals $0,1,0,0=\mathbf 1_{\Lambda_3}(p_a)$. Add a point mass $b_x=\mathbf 1_{\Lambda_3}(x)-g(x)$ at each other $x$ where this is nonzero. This is exact, non-minimal and legal. $H_{\mathrm{deep}}=T=\{1,2,3,4\}$, $\mathrm{Ov}_5=\emptyset$, all $p_a\in\Omega_4$. Clause 1 asks for $\tilde c$ with $v\ge-4$ agreeing at all $p_a$; $N'$ invertible forces $\tilde c=c$, $v=-5$. Same pieces at $\mu_0=5$.
Default $e_{\mathrm{sh}}=2$: $n=28$, $c'=\varpi^{-2}c$, plus shallow $(1-\varpi^{-2})\mathbf 1_{\{x_3=1\}}$: $v=-7<-6$. If instead $s_{\mu_4}$ means the true ceiling, the parenthesis "$=4$" is the false clause. Also inconsistent as sealed: $s_{\mu_4}(2)=4$ against $\le2$; $s_{\mathbb R}(3)=4$ against $\le3$; $s_{\mathbb R}(7)=6$ against S2162(1); "$2^{\lvert T\rvert-1}$ sub-flats of S2260" against its $2^{r_\lambda(T)}$ (the proof silently uses relative parities).
Implication: the proof ends "contradicting $h_{E_{\mathrm{ov}}}(k)\le\frac12\binom nk$", but S2149 bounds multiplicity on layer points only, and $E_{\mathrm{ov}}$ lies in $\mathbb F_2^n$. Also $T_0\ne T_*$, the ring is $\mathbb Z[\zeta_8]_{(\varpi)}$, and S2149 allows $O(n^2)$ modified states. "Unconditionally" is wrong for a conditional. No counterexample: Overclaimed, on top of the Wrong above. Steps that check: the row-submatrix inversion, the Moebius recombination, and the S0052 pairing off $W=U^{\mathrm{cell}}\cup E_{\mathrm{ov}}$, where $D_{k-1}(n)$ is unneeded slack.

## 5. Flags outside the batch

- S2544 (same route): its proof replaces $d_l$ by hull dimension through S2543 and uses the private $D_2$.
- S2102: $\bar e(4)=4$ looks below the matrix ceiling 5 on punctured cells, by the same $N'$ (cell cut to four points). Not chased.
- S2260, S2221: quote $s_{\mathbb R}(7)=8$, which conflicts with sealed S2580; any user taking $s_{\mathbb R}$ from S2580 at $\mu_0=7$ inherits it.
- S2150: `uses` S2580 for the step that S2580 does not prove.
- S1142: the claim that its pieces have $d_l^{(2)}\le2$ should be checked against the level-0 piece before anyone reuses it.
- Any card quoting $\xi(\hat D^n_k)=O_k(n)$ is wrong for $k\ge2$; I could not search for such cards under the search rules.
- File 13, line 165: the local $D_2$ contradicts S0041.
