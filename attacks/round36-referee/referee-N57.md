# Referee N57

Batch N57: S0337, S0350, S0374, S0378, S0421, S0422, S0563, S0580. Date 2026-10-30. Verdicts written before any History or referee file was opened.

## 1. Table

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S0337 | Unverifiable | yes | Only proof pointer is private. Own public proof in Notes: restricting $\Pi\psi$ to a flat gives $\gamma(a,b)\ge cb+\gamma(a-2,b)$, and induction closes. |
| S0350 | Correct | yes | 06g Theorem 4 proves every clause from S0318, S0319, S0321, S0372, S0323, S0324. Arithmetic and cell list rechecked. Lower bounds at $(4,4),(3,6),(4,5)$ rest on `proved` computation cards. |
| S0374 | Correct | yes | Identity checked as $2\times2$ coefficient matrices; the $m$-fold bound is pairing plus $\chi(\psi)\le2$; S0122 supplies the third ray of a non-rigid span. |
| S0378 | Correct | yes | Each link re-derived: restriction to $x_5=\dots=0$, odd hyperplane bijection with extension by zero, $y_1=0$. $\chi(t_2)\le2$ is S0125. General clause is restriction to a product flat. |
| S0421 | Minor | yes | Every clause follows from S0183, S0125, S0124, S0422; $a_{\max}(V_2^{\otimes2})=4$ rechecked by hand. Sealed $V_1$ is undefined and needs S0105, which is not in `uses`. |
| S0422 | Correct | yes | A flat of $V'$ meets $x_{n+1}=1$ in at most the point $0^n$, so slices give both lattice splittings and the quotient is unchanged. $A$ is a sup over all $n$. |
| S0563 | Minor | yes | Closes after two repairs: $P$ Hermitian, and $s\pm Ps=cw$ with $c\in R$, not a unit as the route says. Then $2\varpi^at\in L_S(V)$ and $\varpi^2=2i$ give the bound. |
| S0580 | Correct | yes | S0373(4) with $r=3$ on S0583's two decompositions. No lift, rechecked by hand: a bent ratio gives at least 5 nonzero points against 3. A separate 5-qubit log agrees. |

## 2. Clauses that stand

- S0337: not checked against its pointer. Every clause holds by the proof in Notes: the definition of drop and $c$-separability, $\gamma(a,b)\ge\frac c2ab-\frac{ca_0}2(a+b)$ for all $a,b\ge1$, and $\gamma(m,m)\ge\frac c2m^2-ca_0m$.

## 3. `uses` corrections

- S0337: not judged against the private pointer. The proof in Notes needs only S0001, S0004, S0301; it does not need S0316.
- S0350: S0317 is listed but 06g's proof never invokes it (only the Description's alternative route to $\lambda(3)\ge\frac12$). Harmless. Nothing missing.
- S0374, S0378, S0422: none.
- S0421: add S0105 (defines $V_1$, gives $a_{\max}(V_1)=1$ and rigidity). It is only in `related`.
- S0563: none.
- S0580: none. S0374 is reached only through S0583.

## 4. Notes

**S0337.** Public definition: 06i line 205, $Q_{u,v}$ is a Hermitian Pauli with $X$-part $u$. Let $T$ be optimal for $\psi_{a,b}$ and let $(u,v,\epsilon)$ have $i,j\in\mathrm{supp}\,u_L$ and drop at least $cb$. On $F=\{x_i=x_j=0\}$, $(Q\psi)(x)$ is a phase times $\psi(x+u)$, which is $0$ since $x+u$ has left weight at least $2$. So $(\Pi\psi)|_F=\frac12\psi_{a-2,b}$, with $\psi_{0,b}=0$. Each $\Pi s$ is $0$ or a stabilizer state and $\Pi\psi$ is in their span, so $\gamma(a,b)=|T|\ge cb+\dim\mathrm{span}\{\Pi s\}\ge cb+\chi(\Pi\psi)\ge cb+\gamma(a-2,b)$. The right side is symmetric.
Put $f(a,b)=\frac c2ab-\frac{ca_0}2(a+b)$ for $a,b\ge0$. If $\min(a,b)<a_0$ then $f\le0\le\gamma$. If $a,b\ge a_0$ then $cb+f(a-2,b)=f(a,b)+ca_0\ge f(a,b)$, and likewise on the right, so induction on $a+b$ gives $\gamma\ge f$. Setting $a=b=m$ gives the last clause. The coordinator may cite this file as a public proof.

**S0350.** Monotonicity and subadditivity are the restriction and the split of $\delta_{b_1+b_2,1}$ in 06g; both check. $\gamma(3,6)\le5$ does not need the stored witness: S0319 with $k=1$, $l=2$ gives $4+\gamma(1,2)=5$. $(9^j+3)/4$ solves $g_j\le2\cdot9^{j-1}+g_{j-1}$, $g_0=1$. The identity of S0318 and the sharing of $p\otimes p'$ terms in S0319 were rechecked.
Cells: $(3,3),(3,4),(3,5)$ already follow from refereed S0317 ($3,3,4$). $(4,4),(3,6),(4,5)$ need S0372, S0323, S0324, whose certificates are private and whose status is `proved`, so those three cells are only as good as those cards. No card in the ledger settles $(3,7),(3,8),(4,6)$ (searched), so "open" stands.

**S0374.** Right side in the basis $(g_2,g_3)$ is $\begin{pmatrix}v_1^2&v_1v_2\\v_1v_2&v_2^2\end{pmatrix}$. Rescaling to $g_1=g_2+g_3$ is possible since three pairwise non-proportional vectors in a plane give nonzero coefficients. Odd $m$ uses $\chi(\psi)\le2$, which holds as $\psi\in\mathrm{span}(g_2,g_3)$.

**S0378.** $t_2^{(4)}$ is the weight-1 indicator, so $x\mapsto(x_1,x_2,x_3)$ on the odd hyperplane sends it to $u$. Extension by zero of a stabilizer state on $H^m$ is one on $\mathbb F_2^{4m}$, which gives the equality. $u|_{y_1=0}\cong u'$. Restriction of $\tau\mathbf 1_A$ to any flat is $0$ or a stabilizer state, which covers the general clause. Route Lemma 1.1 states only the chain; the general clause is its §0.

**S0421.** By hand at $n_0=4$: a ray of $V_2^{\otimes2}$ is constant on the four cells $\mathrm{wt}1/\mathrm{wt}3\times\mathrm{wt}1/\mathrm{wt}3$. No proper union of cells is a flat. Values must be $\pm1$ after scaling since $e_2$ and $e_2(x)+e_2(y)$ are non-affine, and the $e_2(x)e_2(y)$ term has degree 4. So there are exactly 4 rays, and the Smith form of $H\otimes H$ gives $(0,2,2,4)$. $(0,1,2,3)$ for $V_1\otimes V_2$ follows from S0124. $A(1)=0$: $L_V=Rs$. The excess $2m-(m+1)=m-1$ checks. The clause "least $M$ is 4" and $A(3)\le2$ rest on refereed S0183, opened but not re-refereed. The route cites refuted S0110; the card's `uses` already has S4181, and S4181(iii) gives $a_{\max}(V_2)=2$ since neither level set of $e_2$ on the odd flat is a flat.

**S0422.** If a flat $A$ meets $\{x_{n+1}=1\}$ then that part is the single point $(0^n,1)$, so $|A|\le2$. The slice at $x_{n+1}=0$ is $0$ or a stabilizer state in $V$, unit-normalised, hence in $L_S(V)$. The reverse inclusion and $L_{V'}$ are immediate.

**S0563.** Repair 1: read $P$ as Hermitian, $P^2=1$, as $\frac12(1\pm P)$ and S0205's $\pm S_s$ require. For $P=XZ$ on one qubit, $V=\mathbb Q(i)^2$, both $1\pm P$ are invertible, $V_\pm=V$, and only the dimension clause fails; that is not the intended object. Repair 2: the route's "up to a unit" is false. For $s=\mathbf 1$ on one qubit and $P=Z$, $s+Ps=2\delta_0$; for $s=(1,i)$ and $P=X$, $s+Ps=\varpi(1,1)$. The conclusion survives: the unit-entry state $w$ has $s\pm Ps=cw$ with $c\in R$, since $s\pm Ps$ is integral, and $w\in V$ since $PV=V$. The rest ($V_\pm\subseteq V$, $t\pm Pt\in L_{V_\pm}$, $\varpi^{a+2}t=2i\varpi^at$) checks.

**S0580.** Slices checked: $a=u'\otimes u'$, $b=u'\otimes\delta_{00}$, three support points. For either decomposition of S0583 a lift is $b=f\pm\mu_3\delta_w$, with $f$ half the sum of two Pauli images of the first two pieces. If both are nonzero their ratio is $(-1)^{x_0x_1+x_2x_3+\ell}$ up to a constant, bent on 4 bits, equal to a constant on at most 10 points, so $f$ has at least 6 nonzero points and $b$ at least 5. If one is zero, $f$ is nowhere zero. If both are zero, $|\mathrm{supp}\,b|\le1$. So no lift, for any scalars. `spans` in `scripts/r28_03_spans.py` was read: `canon` is projective over $\mathbb Q(i)$, and the $M=3$ grouping is complete given $\chi(a)=3$. Log `r28_03_lift.log` and log `r28_03_five_upu.log` match the card's figures. Lower bound 3 is S0378 with S0583, upper bound 4 the product.

## 5. Flags outside the batch

- S0583 and route 03 §3.5 cite `attacks/round28-amax/logs/r28_03_verify.log`; S0580's Evidence too. The file is not in the repository; only `scripts/r28_03_verify.py` is.
- S0583's Statement cites S0374 for $\chi(a)=3$, but S0374 gives only $\le3$; the lower bound is the computation `scripts/r26_01_rank2spans.py`, and S0583's `spans` run assumes it.
- S0421's Statement says "A(M) as in S0106", which is deprecated; the notation is now S0392. Its Description still cites refuted S0110.
- S0350's cells $(4,4),(3,6),(4,5)$ depend on S0372, S0323, S0324, all `proved` with private certificates; no public referee of those exists.
- Route `attacks/round28-amax/02-bounds.md` Prop 4.1 says "up to a unit" (see S0563 Notes); any card quoting that sentence inherits the slip.
