# Referee U05, line M03: cards S4560-S4563

Round 40. Independent referee of `attacks/round40-conditioning/M03-note.md`, Sections 0-3. Card Histories have no referee verdict yet. No other referee file was opened.

## Verdicts

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4560 | Correct | yes | (1) is the order argument. (2): diagonal kept, dropped entries below $2^{-R/2}$ by S3505(3) at $J=[n]$ after a character, row sum, $\theta=\frac12$, peak by S4460(a),(c). All rechecked. |
| S4561 | Minor | yes | Clause (2) is Schur. Clause (1) holds for $v\ne0$; at $v=0$ the displayed $1/0$ must be read as $+\infty$. Nothing else needed. |
| S4562 | Correct | yes | $G-G^0$ is exactly $E$ and its adjoint. Additivity of $L$ and $N$ reconfirmed by the independent identity $(G^0)^{-1}=[G_1^{-1}]+[G_2^{-1}]-[G_A^{-1}]$. S4560(1) closes it. |
| S4563 | Correct | yes | Induction rechecked: $(2n-1)\theta\le(2N-1)(2N-2)/(4N^2)<1$ gives $(2n-2)/(1-\theta)\le2n-1$. Telescoping the exact case uses $N-1$ internal nodes. |

## Notes

**S4560.** (1): $G^0-G\preceq\|G-G^0\|I\preceq\theta\lambda_{\min}(G^0)I\preceq\theta G^0$. Inversion reverses the order on positive definite matrices. (2): $\bar\phi_j\phi_k$ has form $M_j+M_k$, since $2z^T(M_k-M_j)u\equiv2z^T(M_j+M_k)u\pmod4$. S3505 is about $\Pi^{(-)}_{[n]}$, so apply it to $(-1)^{|u|}\bar\phi_j\phi_k$, same $M$, at $z=0$: this gives $|\mathbb E\bar\phi_j\phi_k|\in\{0,2^{-\mathrm{rk}/2}\}$. I also rederived this from $|\mathbb E i^q|^2=2^{-n}\sum_{y\in\ker M}i^{q(y)}$. Diagonal pairs have rank $0\le R$, so $G^{(R)}$ has unit diagonal and is Hermitian. The peak formula: $(\sum c_j\phi_j)(x)=v^*c$ with $v=\overline{\phi(x)}$, and $\|\sum c_j\phi_j\|^2=c^*Gc$ under $G_{jk}=\langle\phi_j,\phi_k\rangle$. This is the convention of note Section 0; the card does not restate it, and the sealed formula needs it. Non-vacuous: if all pairs have rank above $R$ then $G^{(R)}=I$. $s=1$ needs $R\ge2$, then reads $1\le2$.

**S4561.** (1): $G=\sum\mu_aG_a$ and $c^*G_ac\ge|v^*c|^2/N_{G_a}(v)$ by Cauchy-Schwarz. The last step divides by $N_G(v)$, which needs $v\ne0$. Repair: restrict to $v\ne0$, or read $1/0=+\infty$ on both sides; the inequality is then trivial at $v=0$. No $a$ with $G_a\succ0$ gives an empty sum, fine. (2): fibre Gram is $D_y^*G^\alpha D_y$, $D_y=\mathrm{diag}(\beta_j(y))$ unitary. Points $y$ of mass $0$ are dropped. Description rechecked: $\mathrm{tr}\,G^{-1}\ge L$ and $\mathbb E_\tau\tau^*G^{-1}\tau=\mathrm{tr}\,G^{-1}$, so $L\le K^\infty\le sL$.

**S4562.** $E_{jk}=\langle P\phi_j,P\phi_k\rangle$ follows from $Q\phi_k=\sum b_\alpha\phi_\alpha$, $G_Ab=G_{Ak}$. $G_A$ is invertible as a principal block of $G_1$. Every inequality in Proposition 3.1 was rechecked, including $(\|a\|+\|b\|)^2+\|c_2\|^2\le(\|a\|+\sqrt{\|b\|^2+\|c_2\|^2})^2$. The Riesz vector splits as $r_A+r_1+r_2$, giving the $N$ identity. Independent route: the zero-padded inverse identity gives both $L(G^0)\le L_1+L_2$, since $G_A^{-1}\succeq0$, and the $N$ identity. Theorem 3.3 uses $\|G-G^0\|=\|E\|=\theta/(L_1+L_2)\le\theta\lambda_{\min}(G^0)$. Edge cases: $A=\emptyset$; $A=I_1$ or $A=I$, where $E$ is empty, $G^0=G$; $s=1$; $v=0$; identical vectors across blocks force $\theta\ge1$ ($A=\emptyset$, $E=1$, $\theta=2$). Test with $E\ne0$: path $\rho=\frac12$ with $G_{13}=\frac38$, $\theta=\frac12$: bound $L\le8$, true $2.19$; at $(1,-1,1)$ bound $14$, true $43/7$. $E=0$ iff the cross block of $G^{-1}$ vanishes: Schur complement on $A$.

**S4563.** Binary means two children, so $N-1$ internal nodes. Theorem 3.3's bound is increasing in $L_1+L_2$ below $1/\|E\|$, so upper bounds may be substituted. $\theta<1$ holds at every node. $N=1$ is trivial. $E_\nu$ needs $G_{A_\nu}$ invertible, which the induction supplies bottom-up. The sealed $K$ clause says "functions" while S4562 says "unimodular functions". The note covers functions in Section 0 and Theorem 3.2, and unimodularity is never used: point evaluation is $c\mapsto\overline{\phi(x)}^*c$ for any functions. $V_{\emptyset}=0$ has $K\equiv0$, the empty sum. The exact clause reads under the standing leaf hypothesis $L_0<\infty$. Tree check: $4(s-1)-(s-2)=3s-2$, S4451(3).

**Examples recomputed.**

- Path, $\rho=\frac12$: $E=0$, eigenvalues $\frac34$, $\approx1.843$, $\approx0.407$, so $L\approx2.457$. $N(1,-1,1)=7=4+4-1$.
- Gadget S4532. I computed all $21$ means by eliminating variables. With order $(1,2,5\,|\,3,4,7\,|\,6)$, $8G$ has $8$ on the diagonal, $2$ inside $\{1,2,5\}$, $-1$ inside $\{3,4,7\}$, $-1$ between them, and row $6$ is $-4$ on $\{1,2,5\}$ and $-1$ on $\{3,4,7\}$. Applied to the weight vector with $2$ at index $6$ and $1$ elsewhere, $G$ gives $\frac18$ in every row, as the identity requires, so $N(\mathbf 1)=8\cdot8=64$.
- Spectrum of $8G$: $6,6,9,9$ and the roots of $\mu^3-26\mu^2+156\mu-108$, with trace $56$. Least root $\approx0.7942$, so $\lambda_{\min}\approx0.0993$ and $2L\approx20.14$.
- $0.049/0.0993<\frac12$ gives $N\le126.4\le128$. Glued copies: $s=13$, $K(0)=127\le13\cdot20.2$.
- $s=2$, $A=\emptyset$: $\lambda_{\min}\ge\frac12-|G_{12}|$. The tower has no separator: $G^{-1}$ is a tensor power with no zero entry.

## `uses` corrections

- S4561: S4460 is listed but no sealed clause invokes it. It may be removed.
- S4560, S4562, S4563: `uses` exact. S4563 reaches $K$ of S4460 through S4562.

## Flags

- New cards taken as given: S4560(1), cited by S4562, and S4562, cited by S4563. Both are checked above in this batch.
- S4532 is `proved`, not refereed. Only the note's checks and the Evidence of S4562 use it, not any proof. My Gram matrix agrees with its $\lambda_{\min}$ and confirms the identity at the seven inner products only, not at all 64 points.
- Prose in note Section 1, not sealed: "same $L$ up to a factor about 2". At $\theta=\frac12$ Lemma 1.1 gives a ratio up to $3$, using $G\preceq(1+\theta)G^{(R)}$ for the lower side.
- S4560 does not state the Gram convention. Any future card restating its peak clause should keep $G_{jk}=\langle\phi_j,\phi_k\rangle$.
