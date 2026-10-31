# Referee Q18: group P09

Round 38, date 2026-10-31. Referee of S4405 and of the prover's rejection of S3537. Proof note: `attacks/round38-prove/P09-note.md`. Everything by hand, nothing run.

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4405 | Minor | yes | Sign laws, Walsh inversion, S3720 and the block count all check. One repair: $\vert\sigma_B\vert^2=2^{v(\sigma_B)}$ is not in a sealed clause of S1320; Parseval on the fibre gives it in one line. |

| root | what the prover claims | confirmed? | reason, at most 40 words |
|---|---|---|---|
| S3537 | Example P: twisted pieces dependent, S3520 fails at a slice. Deprecate, successor S4401. | yes, for the sealed words | Every entry of P rechecked; pair $i=1$ cancels at $z=1$, so independence and (a), (b) fail. But $\chi(\tilde t)\le2<8$, which route 14's lift excludes: deprecate, do not refute. |

## Notes on S4405

1. **Valuations.** With $\xi,\eta,\xi'$ the coordinates of $B,u',B'$, [[S1541]](3) at $k=j<L$ gives $v(\xi)=v(\eta)=v_j$, $v(\xi')=v_{j+1}=v_j+2$. Pieces through $N^j_a\times j$ are $B,u'$; through $H^j_a\times j$ they are $B,u',B'$, all with value $e^j_a$ on $H$, and $u'=-e^j_a$ on $N$. So $\xi-\eta=e^j_an$, $\xi+\eta+\xi'=e^j_ah$. Both as in the note. For $j\le L-2$: $v_{j+1}\le-\delta-2\le-3$.
2. **Quiet $x$.** Both slices are zero or both non-zero at each $z$. $b_z(x)/s'_B=en+(1+\rho)\eta$ is integral ([[S1680]](2)). $\rho=1$ has valuation $v_{j+1}<0$; $\rho=\pm i$ has $v_j+1<0$. So $\rho=-1$ at all such $z$, and $b_z(x)=en\,s'_B(x,z)$ for all $z$. $W$ is invertible on the fibre, so $\tilde t(x,\cdot)=en\,\sigma_B^{-1}\tilde s_B(x,\cdot)$. If $n\ne0$, unit entries of $\tilde s_B$ ([[S0100]]) and $\tilde t\in\{0,1\}$ give $|n|=|\sigma_B|$.
3. **Quiet $x'$.** $b_z(x')/s'_B=en+(1+\rho)\eta+\xi'\tau$ with $\tau\in\mu_4$. $\rho=-1$ leaves valuation $v_{j+1}<0$; $\rho=\pm i$ leaves $v_j+1$ strictly below the term $v_j+2$. So $\rho=1$. Then $v(\xi+\eta)=v_{j+1}$ because $\xi+\eta+\xi'$ is integral, so $v(c_1),v(c_2)\le v_{j+1}\le-3$. A $y$ in one fibre only gives a non-integral value of $\tilde t$. Fibres are non-empty because $\sigma_lr_l(x')\ne0$. At a common $y$ integrality forces equal valuations $-e$, $e\ge3$. [[S3720]] with $d=3$ applies: the sum lies in $R\subseteq\varpi^{-(e-3)}R$. Applying $\Phi_\varphi$ to $\tilde t(x',\cdot)=\kappa\tilde s_B(x',\cdot)$: $h=\kappa\sigma_Be^j_a$, and $\kappa\ne0$ forces $|\kappa|=1$.
4. **Repair.** The note passes from $|n|=|\sigma_B|$ to $n\in\mu_4\varpi^{v(\sigma_B)}$ using $|\sigma_B|^2=2^{v(\sigma_B)}$. Sealed [[S1320]](1) gives only $\sigma\in\mathbb Z[i]\setminus\{0\}$; the scalar form is in that card's Evidence. Write out: for $x\in A_B$, Parseval gives $|\sigma_B|^2\,|\{z:s'_B(x,z)\ne0\}|=2^k\,|\mathrm{supp}\,\tilde s_B(x,\cdot)|$, both sets are non-empty flats, so $|\sigma_B|^2$ is a power of $2$ and $\sigma_B\in\mu_4\varpi^{v(\sigma_B)}$.
5. **Count.** Blocks $T^j_a\times j$ are disjoint. Level $0$ lies in the span of $u^0,u'^0,\mathbf 1_{F^0_1\times0}$, cost $3$. Each of the $2L$ blocks costs at most $2$ ($\mathbf 1_{H},\mathbf 1_{N}$). If $hn=0$ the cost is at most $1$; if $n/h=\mu\in\mu_4$ the block is $h\mu^\lambda\mathbf 1_T$, one stabilizer state ($\lambda$ the affine indicator of $N$ in $T$). Two degenerate pairs give $3+2(2L-2)+2=4L+1<M$. The note's "see S4403" is not a dependency: this count is complete.
6. **Ranges.** $L\le2$: vacuous. $\delta=1$, $j=L-2$: $e=3$ exactly, S3720 still applies; $j=L-1$ would give $e=2$, where S3720 is false, so the range is sharp for the method. $c=0$ is excluded by depth. Quiet sets cannot be empty at $z=0$. $h=n=0$ is allowed. Any $k\ge1$, any full-support $\varphi$: no case split. Test: Example K$'$ at $L=3$, $j=1$ has $\xi=\eta=-\frac18$, $\xi'=\frac14$, so $h=n=0$; at $z=1$ no piece lands on level $1$. Consistent.
7. **`uses`.** Add S4292 (setting) and S0663 (atoms $N^j_a$, values $h^j_a,n^j_a$; neither is defined in S4292, nor in the card's Statement). All cited cards S0662, S1320, S1541, S1680, S3720 are `refereed`. Read $N^j_a=T^j_a\setminus H^j_a$, $h^j_a=c|_{H^j_a\times j}$, $n^j_a=c|_{N^j_a\times j}$.

## Notes on S3537

1. **Term check.** "$k$-ancilla lift" has no definition in the card or in `uses` (S2640, S3085, S3086, S3520), nor in the other cards that use the phrase. Route 14 line 202 defines it with $\chi(\tilde t)=M$, $\chi(c)=M$, $c$ $0/1$. Cards outrank route files, so the sealed words carry none of these. S1680's lift is the fair reading.
2. **Example P, entry by entry.** All confirmed:
   - $\lambda_i(e_i)=1$; $A_i\cap A_{i'}=A^+$ for $i\ne i'$, so the realised cells are the four $2$-cells $\{w=e_i\}$ and the $8$-cell $A^+$, no $3$-cell.
   - Independence: $a_i^+=a_i^-$ from $\{w=e_i\}$, then the four $\psi_i$ are distinct characters up to sign.
   - $c$: $\frac12\sum_i\psi_i=(1,1,1,-1)$ on $(u,v)=00,01,10,11$, which is $(-1)^{uv}$; zero on $\{w=e_i\}$.
   - $z=1$: $i=1,2$ give $r_i^-$ and $-r_i^-$; $(-1)^v\psi_3=1$ and $(-1)^{1+u+v}\psi_4=1$, so $b_1=\mathbf 1_{A^+}$.
   - Pieces: $\tilde s=\varphi(y)\delta_{y=f(x)}r$ with $f=\lambda_i$, $1$, $v$, $1+u+v$; so $\sigma_l=1$, $d_l=0=d_0$, and the sealed display holds with $\gamma_{l,1}=\pm\frac14$. I summed $\sum_lx_l\tilde s_l$ at all four $(u,v)$ and on $\{w=e_i\}$: it is $\mathbf 1_{A^+}\delta_{y=uv}$.
   - $\varpi^4=-4$, so $u_l=-1$, $d_l=\frac14$, $E=4$. For $\mathcal C=\{r_1^+,r_1^-\}$: $\sum_{\mathcal C}d_ls'_l(\cdot,1)=0$, so (b) of [[S3520]](2) fails on $A^+$ and (a) has no $3$-cell.
3. **What fails.** "S3520 applies to $\bar b_z$" is false in P: its hypothesis of independence fails at $z=1$, and so does its conclusion. If the sealed "active $\ge4$-cell boundary" only means a realised cell meeting $\mathcal C$, the colon clause holds, by S4401. So the sealed text has one false reading and one true one; the prover's split (R1), (R2) is right. Deprecation is the right action.
4. **Scope.** $\chi(\tilde t)\le2$: $\delta_{y=uv}=\delta_{u=0}\delta_{y=0}+\delta_{u=1}\delta_{y=v}$. And $c\in\Sigma(V)$, so $e^{\min}(V,c)=0$: the depth $4$ is only that of the presented basis. With $\chi(\tilde t)=M$, or a basis attaining $e^{\min}$, the claim is open: P does not refute it, and the independence gap stays.
5. **The $0/1$ objection falls.** Same $\tilde t$, $\varphi=(1,1)$, and $\psi=(1,-1,1,1),(-1,1,1,1),(1,1,1,-1),(1,1,-1,1)$ on $00,01,10,11$, all quadratic phases and independent. Slices as in P for $i=1,2$; $s'^\pm_3$ constant in $z$; $s'^\pm_4=(-1)^{zu}r_4^\pm$. Then $c=\mathbf 1_{A^+}$ is $0/1$, $b_1=(-1)^{uv}\mathbf 1_{A^+}$, and the pair $i=1$ cancels at $z=1$ as before.
6. **S3537 has no users** in `ledger/cards/`, so nothing is re-pointed. I read S4400, S4401 and their proofs: the parity and pair steps check, (c$_0$) is excluded by independence, (a) passes between slices. This is a reading, not a verdict on those cards.

## Flags

- S4405 cites new card S4403 for rule (R) and the block count. Both are re-derived above, so S4405 does not depend on S4403.
- S4401's Description says "depth 4" for Example P. That is basis depth; $e^{\min}(V,c)=0$. Worth one clause there.
- S4405's Description counts level $2$ of Example K$'$ as quiet and degenerate, which is outside its range $j\le L-2$ at $L=3$. Harmless.
- `P09-note.md` ends with a stray duplicate heading "## S2283 (pending)".
- S3537's sealed "S2640 applies" has no literal sense: S2640 is sealed for decompositions of $\mathbf 1_{\Lambda_k}$. Moot once deprecated.
