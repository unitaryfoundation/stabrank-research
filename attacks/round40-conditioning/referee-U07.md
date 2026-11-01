# Referee U07: line M03, cards S4568, S4569

Date 2026-10-31. Independent referee of `attacks/round40-conditioning/M03-note.md`, Sections 0, 1, 5, 6, with Sections 2 and 4 as far as the cited S4564 reaches.

## Verdicts

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4568 | Correct | yes | Union bound rechecked term by term: the exponent $6D+2\log_2s+\log_2D+3$ is exact. Rank growth by Darboux. Caterpillar: $\Delta\le q+2$, $\theta\le\frac12$. Rank $2$ follows from GP at $d=1$. |
| S4569 | Correct | yes | Row sum gives $\|G-G^0\|\le s\epsilon$, then $\theta=\frac12$. Constants: $\log_2\frac53+\frac32<2.24$ and $\log_23+\frac32<3.09$. Clause 2 contradicts $K(0)=2^n$ throughout $\Lambda<\sqrt{2n}-4$. |

## Notes

**S4568, first claim.** Fix $t\ne t'$, $F=t\triangle t'$, $d=|F|$.

- $d\le D$: $(2^{2d}-1)2^{-n}<2^{2D-n}\le D2^{6D+2-n}$ by a union over nonzero combinations.
- $d>D$, $\mathrm{rk}A_0\ge4D$: $\mathrm{rk}A_0\le\mathrm{rk}A_D+2D$, so no failure. The event depends only on the forms of $F'$, which are independent of the last $D$ pairs.
- $d>D$, $\mathrm{rk}A_0<4D$: $r_{j-1}\le\mathrm{rk}A_0+2(j-1)<6D$ holds always, by subadditivity. Dependence of $a,b$ modulo $U$ means one of $a,b,a+b$ lies in $U$, probability at most $3\cdot2^{r-n}\le2^{6D+2-n}$. Independence gives $r_j=r_{j-1}+2$: write $A_{j-1}$ in Darboux form, whose functionals are a basis of $U$. These $A_j$ are alternating because $ab^T+ba^T$ has zero diagonal over $\mathbb F_2$.
- Union: $\binom s2D2^{6D+2-n}\le\frac14$ is exactly $n\ge6D+2\log_2s+\log_2D+3$.

Ranges: $s=1$ is vacuous. $D=1$ is fine: the term $d=1$ is covered by the first bullet. The bound needs no relation between $m$ and $n$.

**S4568, second claim.**

- Count: $L+1$ spine vertices plus $Lq$ petals is $s=1+L(q+1)$, the family of S4457.
- Degrees: $v_0$ has $1$; $v_k$ with $1\le k<L$ has $q+2$; $v_L$ has $q+1$; petals have $1$. So $\Delta\le q+2$, with $\Delta=q+1$ at $L=1$. The card's $\lambda_{\min}$ bound uses only $\le$.
- $2^D\ge3s(q+3)$ gives $\theta\le(1+\Delta)/(2(q+3))\le\frac12$, so $(1-\theta)/(1+\Delta)\ge\frac1{2(q+3)}$ in both cases.
- Rank $2$: every edge joins two vertices of $S$ at $d=1\le D$, so GP makes $a_f,b_f$ independent. The card does not state this, and it is true.
- Example $L=q=1$: $s=3$, $D=\lceil\log_236\rceil=6$, $n\ge45$. Path on three vertices: eigenvalues $0.407,\ 0.75,\ 1.843$, so $\lambda_{\min}=0.407\ge\frac18$. $\mathcal B=7\in[3,14]$.

Rechecked inside S4567, as the card rests on it. $QG=I$ for all $\rho$. Gershgorin gives $\lambda_{\max}(Q)\le1+\Delta$. $v^*Qv\le s+\frac23(s-1)+\frac43(s-1)=3s-2$. $|\mathbb E(-1)^q|\le2^{-\mathrm{rk}/2}$ by the inline computation of Section 0, so S3505 is not needed. $|G-G^0|\le2^{-D}+2^{-D-1}$. The check $s=2$ gives $\mathcal B=4$, which is tight.

**S4569, main clause.** $\|G-G^0\|_{\mathrm{op}}\le s\epsilon\le\frac1{2\ell_0}\le\frac12\lambda_{\min}(G^0)$, then S4560(1) at $\theta=\frac12$. For the peak, $|f(x)|^2\le s\|c\|^2\le(s/\lambda_{\min})\|f\|^2$, which needs only unimodularity. Case $s=1$: both sides are consistent since $\ell_0\ge1$.

**Clause 1.**

- The free list on $Y_i=\mathbb F_2^2$, $p_i=(-1)^{uv}$, realizes $2^{-|t\triangle t'|}$, and it has $\rho_b^2=\frac14$, $\lambda_b=\frac34$, $\gamma=\frac53$ at both letters.
- $s\epsilon=\frac32s2^{-D}\le\frac1{2\ell_*}$.
- $\log_2\mathcal B\le1+\Lambda+\log_2\ell_*$, and $1+\log_2\frac53+\frac12=2.237$.
- Case $s=1$ reads $0\le1$. Case $s=4$, tower on disjoint bits: $\ell_*(4)=\frac{43}3$, $D=8$, $\mathcal B=16$, right side $7.48$.

**Clause 2.**

- $\eta\le2^{-1/2}$ for nonconstant phases gives $\gamma\le3$, and S4564 admits any upper bound on $\gamma$.
- If all entries are close, then $G\succeq\frac12G^0$, so a dependent $\Phi$ is excluded too, and $2^n=K(0)\le2s\ell(s)$ by S4460(e).
- So $n\le\frac12\Lambda^2+3.085\Lambda+1$.
- But $0<\Lambda<\sqrt{2n}-4$ gives $\frac12\Lambda^2+3.085\Lambda+1<n-0.915\sqrt{2n}-3.34<n$.
- The range is nonempty only from $n=13$, at $s=2$: $\sqrt{26}-4=1.099>1$.
- Gadget S4532: $s=7$, $n=6$, $\sqrt{12}-4<0$, so it lies outside, as the Description says.
- The indexing of $\Phi^0$ against $\Phi$ is arbitrary; the proof works for each bijection.

**Cited S4564, rechecked where used.** Lemma 4.1: the identity $\tilde\Gamma=\overline{\tilde R}\tilde R^T$ for the Schur complement, $\|c_1\|\le\|d_1\|+\rho_1C$, and the last inequality, whose difference is at least $(P\beta-\rho_1T\alpha)^2\ge0$. Theorem 4.2: greedy refinement, majority letter, $\Psi_{\ne1}$ a smaller free list. Corollary 4.3 at $a=2$: $f(h)=h\log_2(\gamma s)-\binom h2$ increases on $[0,\Lambda]$, and $f(\Lambda)$ is the stated bound. No fault found.

**`uses`.** S4568: [S4567] is exact. S4569: S4460 (a,c,e), S4560 (1), S4564, S4567 are all invoked, and nothing is missing.

## Flags

- Cited new cards taken as given: S4560, S4564, S4567. Status `proved`, this round, unrefereed by me as cards, though the clauses used were rechecked above. S4460 is `refereed`.
- S4569 clause 1 needs the entry bound of Lemma 5.2 for an arbitrary $S$. The sealed Statement of S4567 only gives the tree conclusion, so that step rests on the note, Lemma 5.2, which is in the card's `proofs`. No change to the verdict.
- S4568 Description: "same Gram matrix up to $2^{-D}$" should read $\frac322^{-D}$. Unsealed text, cosmetic.
- S4568 decides the family of `attacks/round39-fullsupport/L01-report.md` for general position in the sense of GP. It says nothing about wrapping chains that have relations of length at most $D$, or low rank on long differences.
