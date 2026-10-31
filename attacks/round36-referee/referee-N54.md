# Referee N54 (round 36)

Cards S0660, S0663, S0664. Proof pointer for all three: `attacks/round29-depth/03-catch-up.md` (Lemma 2.3, Prop 4.1, Def 3.1, Theorem 3.2 with Section 3.1, Cor 3.4). Verdicts written before any History or referee file was opened. No computation was run; every check below is by hand.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0660 | Minor | yes | All identities check pointwise. The "Consequently" clauses need $e^{\min}$ invariant modulo $L_S(V)$, which is Nakayama S0101, not in `uses`; "basis $B$ of pieces" must mean the pieces themselves. |
| S0663 | Correct | yes | Atoms, one relation, flat classification, phases and the dual functional $f=x_{u^0}$ all re-derived; every clause proved, $L\ge1$ guard correct, (ND) used exactly where needed. |
| S0664 | Correct | yes | $L=\lfloor(M-2)/4\rfloor$ with S0663, S0422 for $M\ge6$; $A(2)\ge2$ for $M\le5$; $g(M)\ge(M-1)/2$; $8>7.61$. Explicit S0662 instance verified for every $L$. |

## 2. Clauses that stand

None needed: no card is Gap, Overclaimed or Wrong. For S0660, see Note 2: every clause stands for every sign chain if $L_B$ is read as the $R$-span of the whole family of pieces.

## 3. `uses` corrections

- S0660: add S0101 (invoked for $e^{\min}(V,t)=\min\{e:\varpi^et\in L_S(V)\}$, $t\in L_V$). S0100 and S0562 both invoked.
- S0663: none. S0001, S0100, S0562, S0661, S0662 all invoked. S0101 is not needed: $L_{B'}\subseteq L_S(V)$ gives the lower bound for any basis $B'$, and the piece basis gives the upper bound.
- S0664: add S0662 (the explicit instance gives existence of a non-degenerate chain at each $L$; S0663 is only universally quantified). S0392, S0421, S0422, S0663 all invoked.

## 4. Notes

**S0660.**
1. Pointwise: on $T^k_a$, $(-1)^{q}=\epsilon_k$ on $Z_k$ and $-\epsilon_k$ on $N_k$, so $\sum_au'^k_a=t_k-n_k$; $t_k+n_k=\epsilon_k\mathbf 1_{G_k\times k}=w_{k-1}$, also at $k=0$; $\sum_jB^{k-1}_j=t_{k-1}+w_{k-1}$. $V$ contains all of $t_k,n_k,w_k$ by induction from $2t_k=w_{k-1}+\sum_au'^k_a$. Pieces are stabilizer states, so $L_B\subseteq L_S(V)$.
2. The sealed "basis $B$ of pieces" needs care: S0562 does not assert independence. With $N_k=\emptyset$ (allowed; Prop 4.1 cites it) the pieces are dependent. Example: $m=2$, $L=1$, $q_0=x_0$, $F^0_1=Z_0$, $c=0$, $e=1$, $q^1=0$; then $u^0+u'^0=2B^0-2u'^1$, $\dim V=3$, and for the sub-basis $\{u^0,u'^0,u'^1\}$ one gets $t_0+w_0=B^0=\tfrac12u^0+\tfrac12u'^0+u'^1\notin L_B$. So read: the pieces form $B$, or $L_B$ = $R$-span of all pieces. The "Consequently" clauses use only $L_B\subseteq L_S(V)$ and hold in every sign chain on that reading.
3. The step "$t-n\in L_B$ so equal $e^{\min}$" is not immediate from $e^{\min}=\min_{B'}e(B',\cdot)$, because an arbitrary $B'$ need not contain $L_B$. It follows from S0101 ($t_k,n_k,w_k\in L_V$). Then $2t_k\equiv w_{k-1}\equiv-t_{k-1}$ and $v(2)=2$ give the $+2$ law.
4. $e^{\min}(V,w_{k-1})=e^{\min}(V,t_{k-1})$ and the $+2$ law mean $k\ge1$: $t_{-1}$ is undefined. The clause scope is loose, not false.

**S0663.**
1. Step 2 redone: $e(h+n)=2x_{B^{k-1}}+x_{B^k}$, $e(h-n)=2x_{u'}+x_{B^k}$, so $x_{B^0_a}=X_a$; independence follows since $v=0$ forces all $x=0$; $\dim V=K-1$.
2. Step 3: slices are cosets of one $D$ (kernel of the projection of the direction space to the label space). Sizes: level $0$ has $2^{m-2},2^m$, level $k\ge1$ has $2^{m-2-k},2^{m-1-k}$. Only equal pair: atom at $k$, $T$ at $k+1$. Three levels are impossible; $\mathrm{dir}T^{k+1}_b=\mathrm{dir}H^k_b$ with (ND) at $k$ forces $b=a$. $N_0$, $Z_0$ are non-flats at level $0$.
3. Step 4(iii): with a $\mathbb Z_4$ form $Q(d,\varsigma)$, constancy at $\varsigma=0$ kills the $d$-linear and $d$-quadratic terms, so $Q(d,1)$ is constant plus $2\cdot$affine; hence $h'/n'=\pm1$. With $h'+n'=2e^ke^{k+1}y\ne0$ this gives $h'=n'$. Both outcomes match $B^k_a$, $\sigma^k_a$ with the signs stated. Step 4(i): exponent mod $2$ is $q_0$, not affine, excludes $\gamma/\alpha=\pm i$.
4. Step 5: $f(t_L)=(-1)^L2^{-L-1}$, checked directly at $L=1$: $t_1=-\tfrac14(u^0+u'^0)+\tfrac12\sum_a(B^0_a+u'^1_a)$. Downward induction gives all coordinates in $2^{-L-1}R$ for $v\in L_V$. Count: $4L+2+2(L-1)=6L$; the $\sigma$ are new rays by support.
5. Tried and failed to attack: extra rays on $G_k$ or cross pairs (ND excludes), non-parallel two-level flats, $L=1$ with $m=4$ by hand (exactly $6$ rays).

**S0664.**
1. $g(M)=2\lfloor(M-2)/4\rfloor+2$: $\lfloor(M-2)/4\rfloor\ge(M-5)/4$ gives $g(M)\ge(M-1)/2\ge M/2-1$. $g(14)=8$, $2\log_214\approx7.61$. Linear growth kills $C\log_2M$ and $CM^\theta$, $\theta<1$.
2. S0662 instance rechecked for all $L\ge1$: $H^k_1=\{x_0=x_2=x_3=\dots=x_{k+2}=0\}$, $H^k_2=\{x_0=1,x_2=x_1,x_3=\dots=x_{k+2}=0\}$, disjoint by $x_0$, $q^k_a=x_{k+2}+\text{const}$, $e_1\in\mathrm{dir}H^k_1\setminus\mathrm{dir}H^k_2$, $|H^L_a|=2$.
3. $A(2)\ge2$ independently: on $3$ qubits $V=\mathrm{span}(\mathbf 1,(-1)^{x_0x_1+x_2})$ has only those two rays (Step 4(i) argument) and $\mathbf 1_{Z}=\tfrac12(u+u')$ has depth $2$. S0422 rechecked: a ray meeting both sides of $V'$ has a point state as slice, so it adds nothing to $L_S$.

## 5. Flags outside the batch

- S0562 does not state independence of pieces, so its $M$ counts pieces, not $\dim V$; cards that take $M=\dim V$ for general sign chains need this as a hypothesis.
- Route `03-catch-up.md` Theorem 3.2 runs over $L\ge0$ in Cor 3.4, where clause (a) fails ($|\Sigma|=2\ne6L$); S0662, S0663 guard this. Other cards quoting the route for $\Sigma(V)$ at $L=0$ would not be covered.
- S0664 Description points at `cards-03/SETTLES.md`, which no longer exists (`attacks/round29-depth/cards-03/` is empty); dangling body pointer.
