# Referee N64

Batch: S2121, S2124, S2125, S2126, S2127, S2129. Proof pointer for all: `attacks/round30-structure/23-cell-01-rank.md`. Points of $\mathbb F_2^2$ are written $00,01,10,11$, and vectors list values in that order. On $\mathbb F_2^1$ the order is $0,1$.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2121 | Wrong | no | Item 2's form $i^{\eta+2\lambda+2q}$ is not the route's $\kappa i^\lambda(-1)^q$. Counterexample: $s_1=(-1)^{x_1+x_1x_2}$, $\lambda=x_1$, $q=x_1x_2$; both item 2 conclusions fail. Items 1 and 3 stand. |
| S2124 | Wrong | no | Link $s(\rho_T)\le e(B^{\rm cell})$ is false: $(1,1),(1,i)$ give $2\le1$. "$-v(b_l)=0$" is false for $t=2s_1$. Pinning and clauses 2, 3 stand. |
| S2125 | Correct | yes | $\tilde\kappa_T=g|_T-\varpi^ec_T$ proves item 1; saturation, $\Delta e\ge0$ and the top slice are immediate. |
| S2126 | Wrong | no | Sealed (F1)-(F3) is not route Definition 2.3a. A legal 4-piece forest has $\rho_{N_r}=2$ and $-v(y_r)=4$; the edge identity is off by $x_{F_b}\alpha_p\mathbf 1_{N_p}$. |
| S2127 | Minor | yes | Every clause proved. "Owned" must be the route's child-owner convention, not S0920's; the sealed count forces this. |
| S2129 | Minor | yes | Follows from S2127. The depth step needs a three-line repair for blocks with an empty cell; $M$ must be read as the piece count. |

## Clauses that stand

**S2121.** Item 1 in full. Item 2 with $\tau_l=\kappa_li^{\lambda_l}(-1)^{q_l}$, $\lambda_l$ $\mathbb F_2$-affine, as in the route: after absorbing $b_l$, $\lambda_l$ is constant on $\mathrm{aff}(C_{\{l\}})$, $s_l$ is real there, and $q_l|_{C_{\{l\}}}\equiv0$ once $q_l$ is normalised at a point of the cell. Item 3 in that normal form; its conclusion $b_ls_l=\mathbf 1_{A_l}$ does not depend on the form.

**S2124.** The preamble. Clause 1 as $-v(b_l)\le\epsilon_T(V,t)\le\min(s(\rho_T),e(B^{\rm cell}))\le s(\mu)$, with uniqueness of $b_l$. First bullet as $-v(b_l)\le0$, i.e. $b_l\in R$. Second bullet. Clauses 2 and 3.

**S2126.** Inside the sealed text: if $\rho_{N_p}=1$ and $\tau_p|_{N_p}$ is non-constant then $t|_{N_p}\equiv0$; Case B's constancy of $\tau_p$ on $N_p$; the formula for $\mathbf 1_{N_p\sqcup F_b}$ with $\chi=1$. Outside it: route Theorem 2.3 under Definition 2.3a, items 1-4, is correct except the parenthetical in item 1 (see flags). Users should cite that setting, not (F1)-(F3).

## `uses` corrections

- S2121: S0001 and S2100 listed, never invoked.
- S2124: none.
- S2125: S0164 and S0165 listed, never invoked. S2124 and S2120 supply notation only ($\mathcal T$, $N_T$, $\epsilon_T(V,t)$), no theorem.
- S2126: S2100 invoked (for $s(\cdot)$), not listed.
- S2127: none.
- S2129: none.

## Notes

**S2121.**
- Items 1 and 3 checked; for $d\le1$ the density forces $C_{\{l\}}=A_l$, so the Reed-Muller step is safe.
- Counterexample: $n=2$, $s_1=(-1)^{x_1+x_1x_2}\mathbf 1_{\mathbb F_2^2}=(1,1,-1,1)$, $s_2=\mathbf 1_{\{10\}}$, $t=s_1+s_2=(1,1,0,1)$, $b_1=b_2=1$. Private cell $C=\{00,01,11\}$, $\mathrm{aff}(C)=\mathbb F_2^2$. With $\eta=0$, $\lambda=x_1$, $q=x_1x_2$ the sealed form holds.
- But $\lambda(00)=0\ne1=\lambda(11)$ and $(-1)^{q(11)}=-1$, so "$\lambda$ constant" and "$(-1)^q|_C\equiv1$" both fail.
- Attack: taking $\lambda=0$, $q=x_1+x_1x_2$ rescues this $s_1$. Then the formula misses complex pieces: on $\mathbb F_2^1$, $s_1=(1,i)$, $s_2=(0,1)$, $t=s_1-is_2=(1,0)$ has private cell $\{0\}$, and $s_1$ has exponents of both parities, so no such writing exists.
- "$\mathrm{Im}(i^{2\lambda})=0$" is vacuous, since $i^{2\lambda}=\pm1$. The route's squaring proof is right for its own form. The card's unsealed note says the same but cannot change the sealed text.

**S2124.**
- The pinning proof is right: $b|_T-c_T\in\ker_K(N_T)$ and $l\notin K_T$ give $b_l=c_{T,l}$.
- First counterexample: $n=1$, $s_1=(1,1)$, $s_2=(1,i)$, $t=(1,0)$, $b_1=\frac{1-i}2$, $b_2=\frac{1+i}2$. $T=\{1,2\}$, $K_T=\emptyset$, $\rho_T=2$, $s(2)=2$. Here $B^{\rm cell}=B$, $L_V=R^2$, $\det=i-1$, so $e(B^{\rm cell})=1$. The sealed link reads $2\le1$.
- Second counterexample: $B=(s_1)$, $s_1=(1,1)$, $t=2s_1$: $T=\{1\}$ is private, $-v(b_1)=-2\ne0$. The clause's own "i.e. $b_l\in R$" shows that $\le0$ was meant.
- Other links checked: $s(\rho)\le s(\rho+1)$ holds (append column $\mathbf 1$ and the row (first row of $N'$, $-1$); row reduction gives a block with entry $-2$, and the last invariant factor does not drop). So $s(\rho_T)\le s(\min(|T|,|C_T|))$ and $e(B^{\rm cell})\le s(\mu)$ hold.
- Route Theorem 2.1(1) contains the same false link. Clause 3 is not in the route but is immediate from clause 2, since flats are non-empty.

**S2125.** Checked: $\epsilon_T(V,t)\le e$ because $\varpi^et|_{C_T}=N_T(g|_T)\in\Lambda_T$, so $\Delta e\ge0$ is automatic. Mod $\varpi$ the top slice says $|T\cap W_0|$ is even. The card's note says "Smith Normal Form over $\mathbb Z[i]$"; the route's proof uses neither, and $R$ is the DVR of S0100.

**S2126.**
- The pointer does not reach the sealed setting. Route: disjoint blocks, bridge on $F_b\sqcup B_b$ constant on each half, any number of children. Sealed: bridge on $N_p\sqcup F_b$ with $F_b\subseteq Z_p$. A flat needs $|N_p|+|F_b|$ a power of $2$, so $F_b=Z_p$ and a parent has at most one child; (F3) at $N_c$ forbids $u'_p$ and $B_{F_p}$ of a non-root parent, so trees have depth at most $1$.
- Legal forest, $n=2$: root $r$, $F_r=\mathbb F_2^2$, $N_r=\{x_1=0\}$; child $c$, $F_c=Z_r$, $N_c=\{10\}$, $Z_c=\{11\}$; $\tau_r\equiv1$. Pieces $u^0_r=(1,0,0,-1)$, $u'_r=(1,-1,0,0)$, $B_{F_c}=(1,1,1,1)$, $u'_c=(0,0,1,-1)$. Independent; (F2) trivial; (F3) holds: only $B_{F_c},u'_c$ meet $N_c$, and $\tau_r,\tau'_r$ span $K^{N_r}$.
- Case A fails: $t=(1,0,0,0)=\frac12u^0_r+\frac14u'_r+\frac14B_{F_c}-\frac14u'_c$ has $\rho_{N_r}=2$ and $-v(y_r)=4>2$. $N_r$ is two cells, so pinning does not apply.
- Clause 2 fails: $t=B_{F_c}$, $x_{F_c}=1$, $\alpha=\beta=n_r=1$: left side $(2,2,1,1)$, right side $(1,1,1,1)$. The same $t$ gives "$t|_{F_c}=x_{F_c}\tau_r|_{F_c}+S_c$" as $(1,1)=(2,2)$: the bridge is counted twice.
- Attack: if "supported on $F_b$" meant full support, (F3) at $N_c$ excludes every edge and all edge clauses are empty. Either way the card says nothing usable about forests with edges.
- Also: Case B's "constant on $N_p$, hence on $F_b$" is false as an inference ($(-1)^{x_1x_2}$ on $\mathbb F_2^2$); I found no legal forest testing it, as it needs a grandchild. $x_{F_r}$ at a root, $\tau_b$ at a leaf and $z_p$ are undefined. The last display is not in the route.

**S2127.**
- Checked: $t_{>k_0}$ vanishes on levels below $k_0$ and on $N_p\times\{k_0\}$, so $g_b,n_b\in\{0,1\}$ on every edge of the truncated chain and each edge group is at most one state. Level $k_0$ costs at most $1$, or $2$ via $\mathbf 1_{Z_p}=\frac12(\mathbf 1_{T_p}+\epsilon u'_p)$. The sums match clauses 1-3.
- S0920 gives $B_F$ to the parent-level block; then levels $\le k_0$ own $2\sum_{k\le k_0}\beta_k+\beta_{k_0+1}$ pieces, against the sealed count. So "owned" here means the route's convention, the child owns its bridge. "$Q_k$" means $q^k_a$.

**S2129.**
- Clause 1 and the induction checked; $\chi(t)=M$ makes every coefficient non-zero, so $L'=L$.
- S0923's closed forms need both cells of a block, which can be empty. Repair: put $A_b=x_{F_b}+y_b$, $D_b=x_{F_b}-y_b$. An $N$-cell gives $D_b\in\mathbb Z$, a final $Z$-cell gives $A_b\in\mathbb Z$, a child cell gives $x_{F_c}=\pm g_c-A_b$, so $A_c=2x_{F_c}-D_c$ when $c$ has an $N$-cell. Solve top-down: a parameter meeting no final $Z$-cell would give a linear dependency among the pieces. Hence $2^{L-k}A_b\in\mathbb Z$ and all coefficients lie in $2^{-(L+1)}\mathbb Z$.
- $M$ is the piece count of S0562, S0920, so "$\chi(t)=M=\dim V$" carries independence. With $M$ only $\dim V$, clause 2 fails: $m=4$, $L=1$, $q^0\equiv0$, $F^0=\mathbb F_2^4$, $c=0$, $q^1=x_1x_2+x_3x_4$; then $\dim V=3$ and $t=\mathbf 1_{\mathbb F_2^4\times0}+\mathbf 1_{\{q^1=0\}\times1}$ has $\chi(t)=3$ by S0180, but $2\sum\beta_k=4$.
- "Super-exponential" is a label; the bound is exponential. "S1222 settled" holds only for the card's polynomial-size parenthetical.

## Flags outside the batch

- S1222 is deprecated with `superseded_by: S2129`, but its sealed question (a family with $L\to\infty$) stays open: S2129 only forces $M\ge2^{L+1}$.
- Route 23 Theorem 2.3(1) parenthetical $v(x_p)=v(y_p)\in\{0,-1,-2\}$ repeats the refuted tie of S2122; S4190 gives valuations $(0,1)$ at minimum $0$.
- S0923 and route 23 Prop 3.2(1) (S2131): the closed forms assume both cells non-empty; the S2129 repair above covers the bound.
- Users of S2124 relying on $s(\rho_T)\le e(B^{\rm cell})$, and users of S2126's (F1)-(F3), need rereading. The S2126 note points to S2200-S2203, which I did not check.
