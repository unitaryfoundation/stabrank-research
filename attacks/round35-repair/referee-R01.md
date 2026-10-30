# Referee R01, round 35

Batch: S0311, S0345, S0348, S2360, S2361, S2362, S2363.

## Verdict table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0311 | Correct | yes | Restriction to a weighted W state with S0030 and S0317 ($k=1$) proves both clauses for all $n\ge k\ge1$. |
| S0345 | Minor | yes | All clauses hold. Repairs: edge bound $\mu(d)$ and Note 7 Prop 3 absent from `uses`; proof omits the whole-cube flat at $n=4,5$. |
| S0348 | Overclaimed | no | $F(W_n)=9/(4n)$ sealed without range; false at $n=1,2$, where $F=1$. Proof gives $n\ge3$ (S0032). All other clauses proved. |
| S2360 | Minor | yes | Route proof correct. Code extent bound is S2300(1), not the mis-cited S0303; card's inline Part 3 has two cancelling sign slips; S0543 attribution stale. |
| S2361 | Wrong | no | Isotropic bound $2d_1d_2/2^n$ false: $n=2$, $\mathcal C_1=\mathcal C_2=\mathbb C\vert00\rangle$ gives $1\le1/2$. True bound $2d_1d_2$. Other clauses hold. |
| S2362 | Wrong | no | Over $\mathbb Z[\zeta_8]$, $\gamma=1+i$ (for $g=Y$) has valuation 2, not an associate of $\varpi$; $g=-Z$ gives support $H_l$, not $A_l\setminus H_l$. Parts 2, 3 hold. |
| S2363 | Wrong | no | Part 1 false: $n=7$, $k=2$, $\frac12u-\frac12v-\sum_{\vert x\vert=6}\vert x\rangle$ has $\dim6>4$; sieve pair refutes "Moreover". Route never proves Part 1. Part 2 holds for $M_0>I_*$. |

## Notes

### S0311

Checked `writeup/series/03_linear_lower_bound.tex` Theorem 3 with the cited inputs. Restricting $k-1$ coordinates to $1$ leaves $\sum_{p\notin S}\alpha_{S\cup p}|e_p\rangle$ on $m=n-k+1\ge1$ qubits, with all weights nonzero. Restriction does not increase $\chi$ (Note 0, Lemma 1). The unweighted clause is S0030; the weighted clause is the $k=1$ case of S0317, whose Statement carries exactly this form with no $|0^m\rangle$ term. The note cites the weighted form as a black box, but both needed inputs are in `uses` and refereed. Endpoint $n=k$ gives $1$. Every clause proved.

### S0345

Pointer used: `writeup/series/08e_free_weights_norms.tex` Theorem 4, with its citations Note 8c Theorem 2(3) and Note 7 Proposition 3 read in `writeup/series/`. No private file opened. The flat formula is the triangle inequality with equality at $q=0$; it is correct. The enumeration values in the Description are not in the Statement.

Repair 1 (dependencies). The proof rests on $|A\cap\Lambda_2|\le\mu(d)$, and on $r\|a\|^2\ge1/F$; neither is in `uses`. The second is the last clause of S0348. The first is S2604(3) (status proved), or this: for the edge graph of $A$ with $V$ non-isolated vertices and $c$ components, the edge vectors have rank $V-c$, so their affine span has dimension $V-c$, or $V-c-1$ when the graph is bipartite. Superadditivity then gives at most $\binom{d+1}2$, resp. $\lfloor(d+2)^2/4\rfloor$, edges. That is $\mu(d)=1,2,4$ for $d\le2$ and $\binom{d+1}2$ for $d\ge3$.

Repair 2 (cases $n=4,5$). The proof says flats have $d\le n-1$, omitting $A=\mathbb F_2^n$. The bound $\mu(n)$ does not cover this, so use $\binom n2$ edges: $d=5,n=5$ gives $25/8<25/4$, and $d=4,n=4$ gives $9/4<9/2$. The aside "$\mu_n(d)=\mu(d)$ whenever $d+1\le n$" fails at $(n,d)=(2,1),(3,2)$, but it is used only at $d=3,4,5$, where it holds.

Checked: $2^{-d}\mu(d)^2$ peaks at $225/32$ for $d=5$, the ratio is $((d+2)/d)^2/2<1$ for $d\ge5$, and the parity class is an $(n-1)$-flat. All sealed clauses hold.

### S0348

Note 7, Theorems 1 and 4, Corollary 2, Proposition 3. Block identity checked: $k$ odd block weights summing to $k$ force every block weight to be $1$; Pauli projections do not raise $\chi$ (Note 0, Lemma 1). Fidelity bounds checked: injective projection of $A$ to $d$ coordinates gives $|A\cap\Lambda_k|\le\sum_{j\le\min(k,d)}\binom dj$, so $1/\binom nk\le F\le C_k/\binom nk$ with $C_k<\infty$. Proposition 3 is Cauchy-Schwarz. All of these are proved.

Clause at fault: "with $F(W_n)=9/(4n)$" carries no range. Note 7, Corollary 2 and S0032 state it for $n\ge3$. At $n=1,2$ the value exceeds $1$, while $F(W_1)=F(W_2)=1$ ($W_2$ is a stabilizer state). The proof proves $n\ge3$ only, and that case is correct.

### S2360

Pointer: route 04 Theorem 1.1, plus the card's inline proof. Part 1: telescoping, ranks $2^{n-j}$, and the diagonal case checked. Part 2: $\sum_{g\ne I}Q_g=2^{m-1}(I-P_{\mathcal C})$, Cauchy-Schwarz gives the factor $2-2^{1-m}$, and the sealed "$d$" is weaker than the route's $\sqrt d$. Part 3: a nontrivial $\chi$ trivial on $H_{j-1}$ has $\chi(g)=-1$ for a fraction $2^{m-j}/(2^{m-j+1}-1)$ of $g\notin H_{j-1}$; the recursion, the partial sums, $C_m$, $C_1$, $C_2$ and $\sup C_m$ all check. Strictness needs $b>0$, which is automatic when $P_{\mathcal C}v\ne v$.

Repair 1. Parts 2 and 3 need $\Lambda_S(P_{\mathcal C}v)\le\sqrt d\|P_{\mathcal C}v\|$ for every stabilizer code. That is S2300(1) (refereed), which should be in `uses`. The card cites S0303, which is the $T$-transfer theorem and contains no such bound. Part 3's "if spanned by $d$ orthogonal stabilizer states" is no restriction, as every stabilizer code has such a basis.

Repair 2. The card's inline Part 3 is wrong in two signs that cancel: $c_j=1/(2\sqrt{\bar q_j})$ is increasing, not decreasing, and concavity gives $\sum\sqrt{q_j}\le\sum\sqrt{\bar q_j}+\sum c_j(q_j-\bar q_j)$, with last sum $\le0$ by summation by parts. The route's Schur-concavity argument is correct as written.

S0543 is the $a_{\max}$ direct-sum lemma and contains no coset partition, so "of `S0543`" is a stale attribution; the partition is proved here directly. `S0047` and `S0543` are not used by the proof. No clause is affected.

### S2361

Clause at fault: Part 2, the isotropic bound $\dim\mathcal C_{12}\le\min\{2^n,\,2(\dim\mathcal C_1)(\dim\mathcal C_2)/2^n\}$. This clause is not in route 04 Lemma 2.1; it exists only in the card.

Counterexample: $n=2$, $\mathcal C_1=\mathcal C_2=\mathbb C|00\rangle$, $G_1=G_2=\{Z^u\}$, diagonal and isotropic. Then $\dim\mathcal C_{12}=1$ while the bound is $\min\{4,1/2\}=1/2$. An orthogonal instance: $|00\rangle,|01\rangle$ give $\dim\mathcal C_{12}=2$ against the same $1/2$.

The card's own proof gives $|G_1\cap G_2|\ge2^n/(d_1d_2)$, hence $\dim\mathcal C_{12}\le2d_1d_2$. The sealed "$/2^n$" is an arithmetic slip, and the correct clause is $\min\{2^n,2d_1d_2\}$.

Everything else holds. Part 1 and the index-2 dichotomy: checked via $\mathrm{Tr}(P_1P_2)=\frac{2^n}{|H_1||H_2|}\sum_{p}\delta_{12}(p)$. "Smallest stabilizer code" needs one unstated line: a Pauli fixing $\mathcal C_i$ pointwise lies in $H_i$. Part 3 is proved only inline (the route has a different Part 3); its diagonal claim needs $\Delta$ restricted to $G_Z$, with $\mathcal Z_n$ read as signed.

### S2362

The route proves Part 1 over $R=\mathbb Z_{(2)}[i]$, $\varpi=1+i$. The card re-seals it over $\mathbb Z[\zeta_8]$, $\varpi=1-\zeta_8$, and two sub-clauses of Part 1 become false.

Counterexample A ($\gamma$). $\phi=|0\rangle+|1\rangle$, $g=Y=iXZ$ ($a=u=1$, $\epsilon=+1$). Then $(I-g)\phi=(1+i)(|0\rangle-i|1\rangle)$, so $|\gamma|=\sqrt2$. In $\mathbb Z[\zeta_8]$, $1+i$ has norm $4$, so $v_\varpi(1+i)=2$, while units times $\{1,\varpi,2\}$ have valuations $\{0,1,4\}$. So $\gamma\notin\{0,1,\varpi,2\}$ up to units; clause (2a) with $\delta$ odd fails. Pad with $n-1$ further qubits to embed $\phi$ in any decomposition with basis-state terms.

Counterexample B (support). $\phi=\mathbf 1_{\mathbb F_2^n}$, $g=-Z_1$ ($a=0$, $u=e_1$, $\epsilon=-1$). The ratio is $-(-1)^{x_1}$, and evaluating at $x=0$ forces $\delta=2$, $w=e_1$, $H_l=\{x_1=0\}$. Then $(I-g)\phi=2\cdot\mathbf 1_{x_1=0}$ has support $H_l$, not the sealed $A_l\setminus H_l$. The sealed branch is right only for $\delta\equiv0\pmod 4$.

What survives. The consequences $v_\varpi(\gamma)\ge0$ and $\dim\tilde A_l\le\dim A_l$ after restriction hold. Part 2 (X-weight bound) and Part 3 (contraction, annihilation of pieces in $\mathcal C$) are correct as sealed; I checked each step. Clause (2b) can only have $\gamma\in\{0,2\}$, since $g$ has eigenvalues $\pm1$. A successor over the route's ring, with $\tilde A_l$ the half-flat where the ratio is $-1$, is the route's Theorem 3.1(1).

### S2363

Route 04 Theorem 4.1(1) is a different statement (the $X(F)$ closure bound). Nothing in the route has $\mathcal N_F(l)$, Kraft or a radical. The inline proof cites S0740 and S1120 for a "Walsh-Hadamard congruence" and a $\sqrt{2(\dim-1)}$ bound; neither card states them. The parity identity $\sum_{l\in L_E(F)}\mathbf 1_{A'_l}\equiv0\pmod2$ is correct, but it does not imply Part 1, which is false.

Counterexample C ($\dim V'_l\le2|\mathcal N_F(l)|+2$). $n=7$, $k=2$, $F=\mathbb F_2^7$, $u=\mathbf 1_{E}$, $v=i^{|x|}\mathbf 1_{E}$, $E$ the even-weight flat. Then $\mathbf 1_{\Lambda_2}=\frac12u-\frac12v-\sum_{|x|=6}|x\rangle$ is exact, with independent terms. $E_{\rm depth}=4$, $L_E=\{u,v\}$, $\mathcal N_F(u)=\{v\}$, $\dim V'_u=6>4$.

Counterexample D ("Moreover", same-flat). $n=5$, $k=2$, the optimal sieve pair $\mathbf 1_{\Lambda_2}=\frac12u-\frac12v$ on the 4-flat $E$. The ratio $(-1)^{|x|/2}$ has radical $E\cap E^\perp=0$, so it is bent: neither constant nor affine-split. Yet $|\mathcal N_F(u)|=1$, against the claimed $\ge3$. With one neighbour Kraft needs $c'=0$, so no reading of the "replacement" parenthesis rescues $c'_m\ge1$ and Kraft together.

Counterexample E ("Moreover", no same-flat pair). $n=4$, $k=2$, $c=\varpi^{-1}$: $\mathbf 1_{\Lambda_2}=c\mathbf 1_{\mathbb F_2^4}-c\mathbf 1_{x_1=0}-c\mathbf 1_{x_1=1}+\sum_{|x|=2}|x\rangle$ (dependent family; the Statement does not exclude this). The full piece has two neighbours with $c'=1$, against $\lceil\sqrt6\rceil=3$.

What survives. Parity identity; with no same-flat neighbour, $\sum2^{-c'_m}\ge1$ (union bound) and $|\mathcal N_F(l)|\ge2$. Part 2: the potential argument is correct, with $M_0>I_*$ required (for $M_0\le I_*-r_{\min}$ the exponent is negative while one leaf exists). The bound $t_{\max}\le m_*e$ must count the final code step: a root-to-leaf path has at most $e=\lceil(M_0-I_*)/r_{\min}\rceil$ steps of either kind. Route Theorem 4.1 proves different bounds, so Part 2 stands on the inline proof.
