# Referee N118 (round 36)

Date 2026-10-31. Cards S4270-S4276. Each verdict was reached from the Statement and the card's own proof pointers, before reading any History. The referee files N69, N74 and N79 were opened only as the cards' proof pointers.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S4270 | Correct | yes | Exponent recomputed: $\zeta=i^{R(u)-R(0)}$; parity from the defining identity at $x=u$. All regimes, signs, $\tilde B$, the hyperplane and exhaustiveness rederived pointwise. Checked on four small examples. |
| S4271 | Correct | yes | Clauses 1-2: S-L Lemmas 4.4-4.6, Theorem 4.7 transcribe with support codimension; recursion $D+4b$ rederived. Clause 3: both cases of the arithmetic checked. The route's chain link is gone. |
| S4272 | Correct | yes | Decoupling, regrouping and counts rederived against sealed S2200. Cost bounds hold in exactly the listed cases; the last inequality is conditional, so counterexample B no longer applies. Clause 3 follows from clause 2. |
| S4273 | Correct | yes | Star argument with S4190 gives clause 1; S4190(1), S2500 and S3809(b) give clause 2; regrouping gives clause 3. The sealed text claims constancy only cell by cell and on $\Omega_T$, not on all of $N_p$ or $F_b$. |
| S4274 | Correct | yes | A definition, so nothing to prove. Both moves are well defined: $\zeta$ exists by S3726, zero terms are omitted. The Description's monotonicity and terminal claims check. |
| S4275 | Correct | yes | Clause 1: multiply by $\varpi^e$, two units sum to $0$ or valuation at most $2$. Clause 2: Y11 N2 rechecked cell by cell; every depth-$E$ term is original and its partner has depth $E$. |
| S4276 | Correct | yes | Tie and tight link on each effective 2-cell; $w_a-w_b\in R$ along paths; the bracket is non-zero of valuation $1$ or $2$, so the gap is $1$ or $2$ and depth strictly decreases. |

## Clauses that stand

Not needed: no card in this batch is below Minor.

## `uses` corrections

- **S4270.** None.
- **S4271.** None. S2300 is used through its clause 2 and the merging run of clause 3; its second alternative is in $\Lambda_S$, so the terminal case must be redone with Property 4 (done in S-L Lemma 4.5).
- **S4272.** None. S0921 is used for its proof's Lemma 2.1, not its Statement; see Notes.
- **S4273.** None. Same remark on S0921.
- **S4274.** None.
- **S4275.** None. S2204 is used only for the name of the holonomy; S3721 is reached through S4274.
- **S4276.** None. S2500 is used through its proof; see Notes.

## Notes

**S4270.** $X^u\lvert\phi_j\rangle=i^{a_j(u)-a_j(0)}Z^{B_ju}\lvert\phi_j\rangle$ and $Z^wX^u=(-1)^{w\cdot u}X^uZ^w$ give $X^uZ^{B_ju}\lvert\phi_j\rangle=i^{a_j(u)-a_j(0)+2u^TB_ju}\lvert\phi_j\rangle$. The exponent in $g\lvert\phi_\ell\rangle$ is $R(u)-R(0)+2(u^TB_1u+u\cdot v+u^TB_\ell u)$, and the bracket is $2u^TB_\ell u$, even.
Regime II: $\zeta=+i$ gives $\frac12(1-i(-1)^{v\cdot x})=2^{-1/2}e^{-i\pi/4}i^{[v\cdot x]}$; $\zeta=-i$ is the conjugate. $\tilde B$: $f=[v\cdot x]$ has $f(x\oplus w)=f(x)+f(w)-2f(x)f(w)$. Regime III: $\frac12(1-\zeta(-1)^{v\cdot x})$ is non-zero exactly on $v\cdot x=(1+\zeta)/2$.
Examples: $\lvert+\rangle,\lvert{+i}\rangle$ both ways; CZ state with $u=10$ and $u=11$ ($\zeta=1,-1$), by direct amplitudes.
Reading only: in Regime I with $\zeta=1$ the vector is $0$, so "$t=0$" means $t$ is unchanged. Route 05 lines 64 and 73 stay wrong; the proof that counts is the card's Description with N79.

**S4271.** Induction on the number of summands, over all codimensions at once. Property 2: extend the phase, expand $\mathbf 1_A$ in $2^t$ characters, total $2^{t/2}$. Property 3: $\langle G^0,\bar g\rangle\cap\mathcal Z_n$ contains $G^0\cap\mathcal Z_n$ with index at most $2$. Property 4: Pauli translates keep $G_s$.
Elimination: $\Lambda(v)\le2^{a/2}\sqrt D\lVert Pv\rVert+2\cdot2^{(a+1)/2}\sqrt b\,\mathbb E\lVert Q_gv\rVert\le2^{a/2}\sqrt{D+4b}\lVert v\rVert$. Terminal case: $\sum d_j\le K(2K)^{2(r-2)}$, $\sum\lVert v_j\rVert^2\le2\lVert v\rVert^2$. With $D=(2s)^{4r}$, $r=1$ and $D=1$ for clause 2.
Clause 3, $L=\log_2(2s)$. If $s\le8L$: $2s\le2\sqrt8\sqrt{sL}$. If $s>8L$: $\sqrt{s/(2L)}>2$, so $r\ge3$, and $r\le s$ since $L\ge1$; exponent at most $4rL+2s/r+1\le4\sqrt2\sqrt{sL}+4L+1$, with $4L<\sqrt2\sqrt{sL}$ and $1\le\sqrt{sL}$, so under $8.1\sqrt{sL}$.
Display: $\lvert g(x)\rvert=2^{n/2}\lvert\langle x\vert v\rangle\rvert\le\sum\lvert\beta_\alpha\rvert$; at $s=1$ the inner min is empty. $\Lambda_{\mathrm{fs}}$ is attained: the $Z^w\lvert+^n\rangle$ span, the dictionary is finite.
Reading only: $G_\psi$, $\mathcal Z_n$ are undefined in the sealed text; they are S-L Definition 2.6 and Lemma 2.7, and "full-support" fixes the meaning.

**S4272.** Clause 1: a piece of $q\notin\mathcal I$ meets $\bigsqcup_{p\in\mathcal I}B_p$ only in $F_q\subseteq Z^{\mathrm{cut}}_{p(q)}$, and then $p(q)\in\partial\mathcal I$. Roots $q$ are immediate.
Clause 2: $t_{\mathcal I}$ is supported on $\bigsqcup_{\mathcal I}B_p$, since $\mathcal I$ is an ideal, and $t_{\mathcal I}\mathbf 1_{B_p}=n_p\mathbf 1_{B_p}+\sum_{b\in\mathrm{ch}(p)\cap\mathcal I}(g_b-n_p)\mathbf 1_{F_b}+R^{\mathrm{cut}}_p$. Every $n_b,g_b$ needed exists under the hypotheses. Edge term: $a\mathbf 1_{F_b}+c\mathbf 1_{B_b}$ with $a\in\{0,\pm1\}$, $c\in\{0,1\}$ is zero, one flat, or a sign character on the flat $S_b$; this one line replaces S0921 Lemma 2.1.
Counting gives the three bounds. Cost: on $Z^{\mathrm{cut}}_p$ the active $W_{\mathcal I}$ pieces are $s^{\mathrm{br}}_p=\gamma_p$ and $s_p$; sealed S2200 is the standard form, so $\gamma_p$ really is constant on $B_p$. If $\mathrm{ch}(p)\cap\mathcal I=\emptyset$, $t_{\mathcal I}-n_p$ vanishes on $N_p$ and only $C_p$ is active on $B_p$. Both listed cases hold, and the last inequality is $1-c\ge-[c=2]$ for $c\le2$.
Clause 3: only $\lvert\mathrm{ch}(p)\rvert\le1$ and constancy on $Z_p$ are used. $\tau_{p,0}$ is undefined in the sealed text, which is harmless because the conclusion does not use the hypothesis that mentions it.
Attack: counterexample B has $\mathrm{ch}(p)\cap\mathcal I\ne\emptyset$ and $Z^{\mathrm{cut}}_p$ five points, so it meets neither listed case and the sealed inequality is not asserted there; the unconditional middle bound reads $31\ge8$. Pointers: the cost bounds in their sealed form are proved in the Description, with N69's flag; route 27 alone proves the regrouping.

**S4273.** On $N_p$ only pieces of $C_p$ are active, and $s_{p,1}$ is active on all of $B_p$, so every 2-way cell there is $\{s_{p,1},s_{p,k}\}$, and connectivity gives one for each $k$.
Clause 1: on the rank-2 cell, S4190(2) if both coefficients are non-zero; if one is zero the other is in $\{0\}\cup\mu_4$. On any other cell $c_{p,1}+\omega_0c_{p,k}\in\{0\}\cup\mu_4$ or rank 2 again, so all depths are at most $2$.
Clause 2: rank 1 everywhere by clause 1, then S4190(1). For $r_p=2$ the cell $\{s_{p,1},s_{p,2}\}$ exists, S2500 ties both at depth at least $3$, and a 1-way cell $\{s_{p,1}\}$ is excluded by S2500(1). Second sentence: $e(C_p)\ge e_k+2\ge3$, the star ties $C_p$, so $e_{p,1}=e_{p,j}=e(C_p)$ and S3809(b) applies with $k=s_{b,1}$; on $\Omega_T$ we have $s_{p,1}=\gamma_p$, $s_{b,1}=\alpha_b$, so all three phases are constant.
Example A satisfies this: depths $(4,4,2)$, $t=0$ on $F_b$, while $t$ differs between the cells of $N_p$, which the sealed text allows.
Clause 3: as S4272. $c^{\mathrm{cut}}_p\le r_p$: with no child in $\mathcal I$, only $C_p$ is active on $B_p$, and $s_{p,1}|_{B_p}$ is proportional to $\mathbf 1_{B_p}$, giving $1+(r_p-1)$ states. Last display: $r_p-1-c\ge0$ unless $r_p=2$, $c=2$.
Pointers: clauses 1-2 are proved in the Description and N69, since route 11's proof of them is a citation of cards now refuted. Directed cycles in $\mathcal G$ play no part.

**S4274.** Definition, status `stated`, no pointer needed. Reading of Evidence: route 14 Definition 1.6 is the same notion, with S3726's gap-3 collapse in place of the refuted "approximate" pair of S3524.
Well-formed: in a collapse $\zeta$ exists because $t$ is $R$-valued and $e\ge3$; (E) is a subtraction on any current family; zero terms never enter, so S3726 applies at each stage.
Description: (G) removes two terms of depth $e\ge3>e_0$ and adds at most one, so the count above $e_0$ does not rise and any reduction continues to a terminal one. In a terminal family with at most $3$ terms above shell $2$ and $e^*\ge3$, parity gives exactly two top terms; the next shell is $e^*-1$ or $e^*-2$, else a collapse applies.
Small inconsistency, harmless: "$T^*=T$ for $|T|\le3$" keeps terms with $c_l=0$ that the first sentence omits, and such a $T^*$ need not be terminal.

**S4275.** Clause 1: $\varpi^e(c_as_a+c_bs_b)\in\varpi^3R$ and $\varpi^ec_l\equiv u_l$ give $u_as_a+u_bs_b\in\varpi^3R$; $\mu_4+\mu_4$ has valuation $1$, $2$ or is $0$. The three listed cases are tight since $t\in R\subseteq\varpi^{-(e-3)}R$ for $e\ge3$. $-\omega_{a,b}^{-1}=u_b/u_a$ telescopes.
Clause 2: such a reduction exists, by S4274 and the count above. Suppose no step; $\Delta=\sum_{\mathcal C}d_ls_l$. $|T|=1$: parity. $|T|=2$: both in $\mathcal C$, tight. $|T|=3$: top pair adjacent, third depth at most $E-3$ or coefficient $0$, tight.
$|T|\ge4$: a term of depth $E$ is original, since a collapse at shell $e$ gives depth at most $e-3$. A depth-$E$ term surviving in $T^*$ is one of exactly two, next shell $E-1$ or $E-2$ (S3726 applied to $T^*$ with zero collapses; the alternative of at least $4$ top terms is barred by the bound $3$), so it is not in $\mathcal C$.
So each $l\in T\cap\mathcal C$ is removed by a move. In (E) the partner has the same valuation, so depth $E$, so it is original; in (G) the shell is $E$ and both terms are original. Hence the partner is adjacent in $\Gamma$, the pairs are disjoint, each is tight, and $\Delta|_{\Omega_T}=0$. Independence and $d_l\ne0$ finish.
Sanity: chain $L=1$, component $\{u,u'\}$ steps at the 3-cell of depths $(4,4,2)$.
No minimality and no shift enter. Independence is used only in clause 2, as sealed.

**S4276.** Effective 2-cell: subtraction leaves $c_as_a+c_bs_b=t$ on $\Omega_T$. Valuations give $e_a=e_b$: if $e_a>e_b$ the sum has depth $e_a\ge3$, not in $R$. This is (P) of N74 applied to the reduced equation, not sealed S2500, which speaks of $T_{\max}$ of the unreduced cell; the fix is this one line, and the pointer's own (P) covers it, so the verdict stays Correct.
The pair is a tight link of S4275(1) with $e\ge3$, so $u_as_a+u_bs_b=0$, the ratio is constant on the cell, and $\mathrm{Hol}=1$ by telescoping; 2-cycles included.
Clause 2: $t=(w_a-w_b)u_as_a$ gives $w_a-w_b\in R$. At $x\in\Omega_b$, $c_{l_1}s_{l_1}+c_{l_2}s_{l_2}=w_{l_1}(u_{l_1}s_{l_1}+u_{l_2}s_{l_2})+ru_{l_2}s_{l_2}$ with $r\in R$, so $w_{l_1}[\ ]+c_{l_3}s_{l_3}\in\varpi^{-2}R$. Since $e_{l_3}>2$ the bracket is non-zero, and its depth must cancel that of $l_3$, giving $e(C_p)-e_{l_3}\in\{1,2\}$. So no self-loops and no directed cycles.
The proof works for any fixed reduction, as the card says, and with $T^*=T$ on ordinary 3-cells. "Pieces of $[M]$" is read as original terms, which the Description confirms; a collapsed term keeps the label $j_2$ but is excluded. This reading is needed: the proof uses $w_{l_1}$ and depth $e_{l_3}$ of the original coefficient.

## Flags outside the batch

- S3538 sealed line "phantom-collapsible above shell $2$ (`S3525`)" still names the refuted card; its `uses` already points at S4274, so only the reader needs warning.
- Route 05 Lemma 1.1 still shows the false scalar and the hyperplane $(1\mp\zeta)/2$; S4270 cites this route as a proof pointer, so readers should take both from S4270's Statement.
- No card holds the edge-term fact $\chi(a\mathbf 1_{F}+c\mathbf 1_{B})\le1$; S4272 and S4273 cite S0921, whose Statement is about chains.
- S2500 is sealed for unreduced cells; reduced families use its proof. S3726's Description cites S2501(2) for this, unchecked here.
