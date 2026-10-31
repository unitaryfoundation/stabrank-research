# Round 37 referee batch R19

Cards S3810, S3812, S4191. Each verdict was reached from the card's Statement and route 11 before reading History. For S4191, referee-N29 and Y3-note N1 are the card's own proof pointers, and I read them after re-deriving Regime II myself. Notation: $v=v_\varpi$, $\tilde c=c_i\zeta_{ij}+c_j$, $\omega=\tau_k/\tau_j$.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3810 | Correct | yes | S2500 gives $|T_{\max}|\in\{2,4\}$; reduction mod $\varpi^3$ gives constancy; S2501(2) on three terms gives exactly two tops, and $e_k\ge e_m$ rules out the third pairing. |
| S3812 | Correct | yes | Every cell meeting $C$ is a pair plus at most one piece of depth $\le E_{\max}-3$; $\alpha_l$ is read off $u_l$ mod $\varpi^3$, so no holonomy arises; $S_C=0$ contradicts independence. |
| S4191 | Correct | yes | All four regimes, the split and the last sentence re-derived, including both Regime III formulas with signs and the Regime II valuation list, also directly from the two-value equations. |

## 2. Clauses that stand

Not needed: all three cards are Correct.

## 3. `uses` corrections

- **S3810:** none. S2500 and S2501(2) are invoked; S0100 and S2120 supply notation.
- **S3812:** S2500 is listed but reached only through S3811. Harmless; keeping it is fine. Nothing is missing.
- **S4191:** none. S2500 (parenthesis in the setup), S3808(1,2,3), S3809(b,c) and S4190 are invoked; S0100 and S2120 supply notation and $\rho_T$. S2501 is rightly absent.

## 4. Notes

**S3810.**

- First sentence: $|T_{\max}|$ is even and at most 4, and the ordering makes the top pair $\{i,j\}$.
- Constancy: $e_i\ge\max(e_k,0)+3$ puts $\varpi^{e_i}c_k$, $\varpi^{e_i}c_m$ and $\varpi^{e_i}t(x)$ in $\varpi^3R$. So $\tau_i(x)/\tau_j(x)\equiv-u_j/u_i$ mod $\varpi^3$, and distinct elements of $\mu_4$ differ at valuation at most 2.
- Last clause: $e'_T=\max(\tilde e_{ij},e_k)$ because $e_k\ge e_m$. The count of tops in three terms is even, so it is 2. The pairing $\{p_{ij},m\}$ would need $e_m>e_k$. A triple tie has count 3 and is excluded.
- Zero coefficients: $\tilde c=0$ gives $\tilde e_{ij}=-\infty$, covered by the second alternative. If $e_k=-\infty$ and $\tilde e_{ij}\ge1$, the premise is impossible by parity, so nothing fails.
- Hand tests on a one-point cell with all $\tau=1$: $c=(\varpi^{-5},-\varpi^{-5}+\varpi^{-2},-\varpi^{-2},0)$ gives the first alternative, and $c=(\varpi^{-5},-\varpi^{-5},\varpi^{-2},-\varpi^{-2})$ the second.

**S3812.**

- From S3811, a cell meeting $C$ has $T\cap W_{\max}=\{i,j\}$, an edge, so $i,j\in C$, and $|T|\le3$. A third piece has depth below $E_{\max}$, so under the negation it is at most $E_{\max}-3$, including $c_k=0$.
- $E_{\max}\ge3$ puts $\varpi^{E_{\max}}t(x)$ in $\varpi^3R$. This gives $u_j\equiv-\zeta_{T,ij}u_i$ with $\zeta_{T,ij}\in\mu_4$ on every such cell.
- Connectedness gives $u_l\equiv\alpha_lu_{i_0}$ with $\alpha_l\in\mu_4$, unique by injectivity. Since $\alpha_l$ is a function of $u_l$, cycles cannot conflict, and two cells on the same pair give the same ratio.
- $\alpha_j=-\zeta_{T,ij}\alpha_i$ holds in $\mu_4$ exactly, so $S_C$ vanishes on cells meeting $C$, trivially on others, and off all supports. $S_C$ is a non-trivial combination since $\alpha_l\ne0$ and $C\ne\emptyset$.
- The card's hypothesis (cells meeting $W_{\max}$) is weaker than the route's ($U_{\ge3}$); the proof uses only cells meeting $C$.

**S4191.**

- Split: $|\Theta|=1$ gives $\rho_T\in\{1,2\}$ by whether $\omega$ is constant; $|\Theta|\ge2$ gives III or IV by S3808(2), (1).
- Regime I: $t=\eta\tau_j$, so $\eta=0$ iff $t\equiv0$; otherwise $t\equiv1$ and $\tau_j\equiv\eta^{-1}$.
- Regime II: I redid $u_r=\tilde c+c_k\omega_r$, $c_k=(u_1-u_2)/(\omega_1-\omega_2)$ in all cases and got exactly the pairs $(v(\tilde c),v(c_k))\in\{(-2,-2),(-1,-1),(0,1),(1,0)\}$; S4190 says the same. $c_k=0$ gives $\tilde c\in\{0\}\cup\mu_4$, so "if $e_k\le0$ then $\tilde c\in R$" holds at $e_k=-\infty$. $\tilde c=0\ne c_k$ gives $c_k\tau_k=t$ nowhere 0.
- Regime III: $c_k(\omega(x)-\omega(x'))\in R$ on $S_\pm$ forces constancy at $e_k\ge3$. So $\omega_\pm$ are the only values, and the existential S3808(3) gives $\omega_-=\epsilon i\omega_+$. With $\eta_\pm=\pm c_i\zeta_1+c_j+c_k\omega_\pm$, half sum and half difference give $\frac{1+\epsilon i}2$ and $\frac{1-\epsilon i}2$, matching the sealed signs. $\rho_T=2$ since $(1,1)$ and $(\zeta_1,-\zeta_1)$ are independent on $\{S_+,S_-\}$.
- Regime IV: S3808(1) with $\max(e_k,0)=0$.
- Last sentence: S3809(b) or (c) gives $|\Theta|=1$, and Regime II needs $e_k\le2$ or $c_k=0$.
- Description's example checked: $t=(1,1,0,0)$ on $00,10,01,11$, depths $(2,2,-1)$, $\tilde c=i$, pair $(0,-1)$.

## 5. Flags outside the batch

- S2120 sets $R=\mathbb Z[i]$, while S0100 and the cards here use $R=\mathbb Z[i]_{(\varpi)}$. Only cell notation is used in this batch, so nothing here is affected.
