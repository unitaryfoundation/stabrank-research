# Referee U06 (line M03: S4564, S4565, S4566, S4567)

Independent referee of `attacks/round40-conditioning/M03-note.md`, Sections 0, 2, 4, 5. No History or other referee file read. Math in $...$.

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4564 | Correct | yes | Lemma 4.1 rechecked line by line, including the Schur identity; refinement gives $r\le\lvert S\rvert-1$; $\ell$ is nondecreasing; the closed forms follow from the recursion; $\gamma\le3$ from S3505 at $J=[n]$. |
| S4565 | Correct | yes | Clause (1) is Cauchy-Schwarz on an orthonormal basis starting at $p_1$. Recursion depth is at most $h$, exactly $\lfloor\log_2s\rfloor$ at $a=2$. $\beta\le4$ is S4460(g) after rescaling $p$. |
| S4566 | Correct | yes | $\bar AGA^T=I$ gives $\mathrm{tr}\,G^{-1}=\lVert A\rVert_F^2=\sum_U\prod_{i\in U}\gamma_i$. Count: $\Delta_1\subseteq\Delta_0$, $\psi(1)=0$, $\psi'\ge0$, $\beta\ge1$. Checked at $m=1$, star, tower. |
| S4567 | Minor | yes | All steps hold, but Lemma 5.1 reads $\lambda_{\min}(G^0)$ from $\lambda_{\max}(Q)$ without $G^0\succ0$. Repair: $G^0$ is a Gram matrix of independent products, so positive semidefinite, and $QG^0=I$ makes it definite. |

## Notes

**S4564.** Lemma 4.1. With $R_{b1}=\Gamma_{1b}$, $\sum_{b'\ge2}\bar R_{bb'}R_{cb'}=\Gamma_{bc}-\Gamma_{b1}\Gamma_{1c}$, the Schur complement, so $\lVert\tilde R^Tw\rVert^2=w^*\tilde\Gamma w\ge\lambda_1\lVert w\rVert^2$. The last display is $(P\alpha+\rho_1T\beta)^2\le(P^2+\rho_1^2T^2)(\alpha^2+\beta^2)$ plus $T^2\beta^2\le T^2(\alpha^2+\beta^2)$. The empty case $\Psi_{\ne1}=\emptyset$ needs $L=0$, which is the convention, and then $C=0$.

Theorem 4.2. Chosen coordinates have at least two letters, so the hypothesis on $\gamma$ applies there. $\lvert\Psi_{\ne1}\rvert\le\lvert S_j\rvert-\lvert\Psi_1\rvert\le\lfloor(1-\frac1a)\lvert S_j\rvert\rfloor<\lvert S\rvert$, so the induction closes. $\Psi_{\ne1}$ is a free list on coordinates $i_1,\dots,i_{j-1}$. The note asserts that $\ell$ is nondecreasing; it is, by strong induction, since $m_s=\lfloor(1-\frac1a)s\rfloor\le s-1$ is nondecreasing in $s$ and $\ell(2)=1+\gamma\ge\ell(1)$.

Closed forms. $\ell(s)\le\gamma s\,\ell(m_s)$ needs $\ell(m_s)\ge1$, that is $m_s\ge1$, true for $s\ge2$, $a\ge2$. Iterates satisfy $s^{(h)}\le1$, so the chain hits $1$ within $h$ steps. At $a=2$: $f(h)=h\log_2(\gamma s)-\binom h2$, $f'=\log_2(\gamma s)-h+\frac12>0$ on $[0,\Lambda]$, and $f(\Lambda)=\frac12\Lambda^2+(\log_2\gamma+\frac12)\Lambda$. With $\gamma=3$: $\log_23+\frac12=2.085\le2.09$.

$\gamma$ for $(1,p)$: both letters give $(1+\eta^2)/(1-\eta^2)$. S3505(2),(3) at $J=[n]$ applied to $p$ times the character $(-1)^{\mathbf 1\cdot x}$ gives $\lvert\mathbb Ep\rvert\in\{0,2^{-\mathrm{rk}M/2}\}$. $M=0$ and nonconstant gives mean $0$. So $\eta^2\le\frac12$, tight at $p=i^x$. $\mathcal B\le s/\lambda_{\min}$ from (0.1), the list being independent.

Recomputed: $\ell(4)\le1+3\cdot\frac53\cdot\frac83=\frac{43}3<15$, true tower $L=4$. Star with two petals, $\eta=\frac12$: $L=2.457$ (eigenvalues $0.75$, $1.843$, $0.407$) against $\ell(3)=\frac{13}3$. $7/0.0993=70.5<71$. $\log_7(1/0.0993)=1.187$. S4461(2): $(2-4^{-L})4^L\ge4^L$ and $s=3L+1$, five letters with the one relation $\sum_{a,b}B_{ab}=2$. S4461(1) is a free list on the singular alphabet $1,i^x,(-i)^x$, so neither S4461 example contradicts the card.

**S4565.** Clause (1): $R_{1b'}=0$ puts $h_{b'}$ in $U_2$ for $b'\ge2$, and $h_1\in U_1$. $\lvert e_1\rvert=1$ gives $\sum_{b'\ge2}\lvert e_{b'}(y)\rvert^2=K_{\mathcal E}(y)-1$. Zero spaces, including $U_2=0$, read correctly with $K_0=0$. Clause (2), which the note compresses to one sentence: let $f(r)$ be the sup of $\mathcal B$ over subsets of size at most $r$ on at most $m$ of the coordinates. Peeling gives $K_{S_j}\le K_{S_{j-1}}+(\beta-1)K_{S'}$, with $\lvert S'\rvert\le m_s$, using $1\le K_{\mathcal E}\le\beta$. Telescoping gives $f(s)\le1+(\beta-1)mf(m_s)$. With $A=1+(\beta-1)m\ge1$, $1+(A-1)A^k\le A^{k+1}$, so $f(s)\le A^{\text{depth}}$. Depth is at most $h$, and is $\lfloor\log_2s\rfloor$ at $a=2$ since $\lfloor\lfloor s/2\rfloor/2\rfloor=\lfloor s/4\rfloor$. $\beta\le4$: $\overline{p(x_0)}\,p$ has the same span with $1$, so S4460(g) covers every $x_0$; constant $p$ gives $K=1$.

Recomputed: tower $K=4^m$, exact at each step. $S=\{00,11\}$, bound $7$, true at most $4$. Leaf peel on a tree: $K(s)\le K(s-1)+3$, giving $3s-2$. The five-letter alphabet of S4461(2) has $\beta=4$: the four $B_{ab}$ are orthonormal on four points.

**S4566.** From $u_U=\sum_TA_{UT}\phi_T$: $\bar AGA^T=I$, $G^{-1}=A^T\bar A$, $\mathrm{tr}\,G^{-1}=\sum_{U,T}\lvert A_{UT}\rvert^2=\sum_U\prod_{i\in U}\sigma_i^{-2}(1+\eta_i^2)$. $A$ is triangular with nonzero diagonal, so the list is independent. Count: the induction on $m$ has base $\Delta=\{\emptyset\}$; the case $\Delta_1=\emptyset$ is trivial; $\gamma\ge\gamma_i\ge1$ gives $\beta\ge1$ once $m\ge1$. $m=1$: $\mathrm{tr}\,G^{-1}=2/(1-\eta^2)=1+\gamma_1$. Star, two petals: $\frac{13}3\le3^{1.415}=4.73$. Tower: $(8/3)^m$, equality in the last bound. $\log_2\frac83=1.415<1.42$. No card is needed, and `uses: []` is right.

**S4567.** $QG^0=I$ rechecked for general $\rho$ and at $\rho=\frac12$. Gershgorin gives eigenvalues of $Q$ in $[1-\frac13\Delta,1+\Delta]$, so it only bounds $\lvert\mu\rvert\ge(1+\Delta)^{-1}$ for eigenvalues $\mu$ of $G^0$. The sign needs one line, absent from the note and the card:

> $G^0$ is the Gram matrix of $\prod_{f\in\mathrm{path}(v)}p_f$ with $p_f$ independent $\pm1$-valued of mean $\rho$, since root-path symmetric differences are tree paths. So $G^0\succeq0$, and $QG^0=I$ gives $G^0\succ0$ and $\lambda_{\min}(G^0)=1/\lambda_{\max}(Q)$.

The rest holds. $v^*Qv\le s+\frac23(s-1)+\frac43(s-1)=3s-2$. Lemma 5.2: $\mathbb E(-1)^{ab}=\frac12$ for independent forms; for $d>D$, $\lvert\mathbb E(-1)^q\rvert\le2^{-\mathrm{rk}/2}$ by the squaring in Section 0, which needs no card, and $2^{-d}\le2^{-D-1}$. The row sum gives $\lVert G-G^0\rVert\le\frac32s2^{-D}=\theta/(1+\Delta)\le\theta\lambda_{\min}(G^0)$. S4560(1) then gives $\lambda_{\min}$ and $N_G(v)\le(3s-2)/(1-\theta)$ at $v=\overline{\phi(x)}$, and $\theta\le\frac12$ gives $6s-4$. S4460(b) gives $s\le\mathcal B$ by independence. $s=2$, $\Delta=1$: $\lambda_{\min}=\frac12$, $K=4=3s-2$, both tight when $D\ge1$. The hypothesis $\theta\le\frac12$ forces $D\ge5$ whenever $s\ge2$ with $\Delta\ge1$, except $s=2$, where $D\ge4$ suffices.

## `uses` corrections

- S4564, S4567: $\mathcal B$ appears in the sealed text undefined; its definition is in S4451, listed only under `related`. Add S4451 to `uses` of both, or accept it as ledger notation. Frontmatter only.
- S4564: S0001 is not invoked beyond the notion of a phase. Harmless.
- S4565, S4566: no change.

## Flags

- New cards taken as given: S4560(1), used by S4567, and S4561(2), used by S4564. I rechecked both clauses and they hold.
- S4567: $D$ must be read as an integer. For real $D$, $2^{-d}\le2^{-D-1}$ can fail at $d=\lceil D\rceil$. Same reading in Lemma 5.2, hence S4568 and S4569.
- The omission in Lemma 5.1 is inherited wherever the tree kernel is used: S4568 and any general $\rho$ use. The same line repairs it.
- S4564 Description, "short exact relations in a block are the only enemy": a slogan, not proved. Unsealed, so no action.
- S4532, whose alphabet S4564 cites in its Description, is `proved`, not refereed. Unsealed; its value $\lambda_{\min}\approx0.0993$ was not recomputed here.
