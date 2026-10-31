# Round 37 referee R11

Batch: S3722, S3723, S3724, S3725. Proof pointer for all four: `attacks/round35-repair/succ-14-note.md`, Sections 2 and 3. Verdicts were reached from the sealed Statements and the pointer, before any History or referee file.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3722 | Correct | yes | Subadditivity: a shorter decomposition of the sub-sum plus the terms outside $P$ beats $M$. The "in particular" follows from $\chi(0)=0$, or directly by dropping $P$. |
| S3723 | Correct | yes | $d=e_{l_1}-e_{l_3}\ge3$ on $\Omega_T$ feeds [[S3720]]; ultrametric at a cell point gives $v(c_{\mathrm{eff}})=-e_{l_3}$; a sum of two $\mu_4$ elements with $v\ge3$ vanishes. |
| S3724 | Correct | yes | The lower pair gains one valuation, or is integral if $e_{l_3}=0$, so $d\ge3$ in both cases and [[S3720]] applies. The boundary $\delta=2$, $e=3$ checked by hand. |
| S3725 | Correct | yes | Sum in $\varpi^3R$ iff $(p,q)\in\{(0,0),(\pm2,\pm2),(\pm4,0),(0,\pm4)\}$; count check of multisets recovers exactly the four orbits. |

## 2. Clauses that stand

Not applicable: all four cards are Correct, every clause stands.

## 3. `uses` corrections

- S3722: none. [[S0001]] is the only card invoked.
- S3723, S3724, S3725: add [[S2100]]. It is where $\Omega_T=\{x:T(x)=T\}$ and "realised" are defined, and every proof needs $t(x)=\sum_{l\in T}c_ls_l(x)$ on $\Omega_T$. [[S0100]] does not define cells. [[S2500]], [[S2504]] and [[S3801]] list [[S2100]] in `uses` for this notation. Nothing else from [[S2100]] is invoked.
- No listed card is unused: [[S0100]] gives $R$ and unit entries, [[S2342]](1) gives the $u_j$, [[S3720]] is the pair lock (S3723, S3724).

## 4. Notes

**S3722.** Checked $\le$ (the given sum) and $\ge$: if $\chi(\sum_Pc_ls_l)=k<|P|$ then $t$ has a decomposition with $M-|P|+k<M$ terms. The proof works over $\mathbb C$ as [[S0001]] states $\chi$; no field restriction is needed. The note's paragraph stops before the "in particular". It follows from $\chi=|P|\ge1$ with $\chi(0)=0$, the empty sum, which is the ledger's reading (History of [[S2323]]). For $M=0$ there is no non-empty $P$.

**S3723.** $e_{l_3}>e_{l_4}\ge0$ gives $e_{l_3}\ge1$ and $e_{l_1}\ge4$, so $v(c_{l_3})=-e_{l_3}$ exactly and $\alpha_1,\alpha_2$ are units. At $x\in\Omega_T$: $c_{l_1}s_{l_1}+c_{l_2}s_{l_2}=t-c_{l_3}s_{l_3}-c_{l_4}s_{l_4}\in\varpi^{-e_{l_3}}R$, which is the [[S3720]] hypothesis with $D=\Omega_T$, $d=e_{l_1}-e_{l_3}$. In $c_{\mathrm{eff}}s_{l_2}=t-c_{l_3}s_{l_3}-c_{l_4}s_{l_4}$ the term $c_{l_3}s_{l_3}$ alone has valuation $-e_{l_3}$ ($v(t(x))\ge0$, $v(c_{l_4})\ge-e_{l_4}>-e_{l_3}$, also if $c_{l_4}=0$). Then $\alpha_1\zeta+\alpha_2\in\varpi^3R$, so $u_1\zeta\equiv-u_2$, and [[S2342]](1) gives equality. Tried against the note's $(10,10,5,1)$ point example: $u=(1,-1)$, $\zeta=1$, $c_{\mathrm{eff}}=\varpi^{-5}$. No failure. Boundary: at gap $2$ the pivot clause does fail. One point, $c_{l_1}=c_{l_2}=\varpi^{-3}$, $c_{l_3}=\varpi^{-1}$, $c_{l_4}=1$, $s_{l_3}=i$, the other $s=1$: depths $(3,3,1,0)$, $t=1$ since $2\varpi^{-3}=-i\varpi^{-1}$, and $u_1\zeta+u_2=2$. So the gap hypothesis is sharp for that clause.

**S3724.** Write $f=e_{l_3}=e_{l_4}$. If $f\ge1$, $v(c_{l_3})=v(c_{l_4})=-f$, and two units sum to valuation $\ge1$ since $R/\varpi=\mathbb F_2$; so the top pair lies in $\varpi^{-(f-1)}R$ on $\Omega_T$ and $d=e-f+1\ge3$. If $f=0$, $c_{l_3},c_{l_4}\in R$ and $d=e\ge3$. Attack at the boundary: $e=3$, $f=1$, $c_{l_1}=c_{l_2}=\varpi^{-3}$, a point with $s_{l_1}=s_{l_2}$ gives valuation $-1$ on top, while the lower pair at depth $1$ is always integral, so such a point cannot lie in the cell, as the card says. Both hypotheses are needed. For $e=3$, $f=2$ on $\mathbb F_2$: $s=(1,(-1)^x,1,i^{x+1})$, $c=(\varpi^{-3},\varpi^{-3},\varpi^{-2},\varpi^{-2})$ gives $t=(-i,0)$ with non-constant ratio. For $e=2$, $f=0$: $c_{l_1}=c_{l_2}=\frac12$, $s_{l_2}/s_{l_1}=(-1)^x$, lower pair $0$. On Example E of the note ($\alpha_j=-1$, $\zeta=-1$ on $N_0$) the conclusion holds, and the hull claim in the Description checks ($N_0$ spans $\mathbb F_2^4$).

**S3725.** $\varpi^3=2i\varpi$, so $\varpi^3\mathbb Z[i]=\{2m+2ni:m+n\text{ even}\}$, which matches the note, and $\varpi^3R\cap\mathbb Z[i]=\varpi^3\mathbb Z[i]$. With counts $n_a$ of $a\in\mu_4$: $(0,0)$ gives $(n_1,n_i)$ pairs $\{1,1,-1,-1\}$, $\{i,i,-i,-i\}$, $\{1,-1,i,-i\}$; $(\pm2,\pm2)$ forces no opposite elements, giving the four rotations of $\{1,1,i,i\}$; $(\pm4,0),(0,\pm4)$ give the rotations of $\{1,1,1,1\}$. Exhaustive, and the sealed list is exact. The point example for $\{1,1,i,i\}$ in the note sums to $-i+i=0$ as claimed.

## 5. Flags outside the batch

- `attacks/round35-repair/succ-14-note.md` Section 0 says $\Omega_T,W_T$ are "as in [[S3521]]", but [[S3521]] uses them without defining them. The definition is [[S2100]]. The same dangling reference reaches every other successor proved in that note.
- S3723 Description attributes "the ratio statement and the tie" to [[S2504]](1b). [[S2504]] is refuted, superseded by [[S3810]]. The proof here does not use it, and the Statement is unaffected.
- S3725 Description compares with [[S3089]](3), which is refuted, superseded by [[S3928]]. A comparison only; [[S3089]](3) lists pairs and the quartet and omits $\{1,1,i,i\}$ and $\{1,1,1,1\}$.
- Type $(2+1+1)$ at gap exactly $2$: the ratio is still constant on $\Omega_T$, since the top pair has exact valuation $-e_{l_3}$ at every cell point while the two possible values differ by $2c_{l_1}\zeta$ of that same valuation. Not carded, and possibly useful to users of [[S3723]].
