# Referee N113 (round 36): successors S4220-S4225

Date 2026-10-31. Each Statement was checked clause by clause against its own proof pointers: `attacks/round25-exchange/05-small-rank-ground-truth.md` with `referee-N59.md`; `attacks/round25-exchange/06-projections.md` with `referee-N58.md`; `attacks/round26-towers/03-invariant-subwebs.md` with `referee-N90.md`; `attacks/round26-towers/05-referee-r25-03.md` section 8 with `referee-N96.md`. Also read: `attacks/round24-k5/10-exact.md` Prop 10.7, and cards S0001, S0041, S0055, S0100, S0141, S0184, S0200, S0201, S0316, S4181, each only up to its History. Verdicts were written before any History of a batch card was read. All checks by hand.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S4220 | Correct | yes | Every case re-derived: splits, triangles, (b'), (c) with (T1), (T2); all exchanges and overlaps recomputed; both halves in (i) checked by private points. The route's false Thm 6.1 list is not what the card says. |
| S4221 | Correct | yes | Equalities from the direct sum; induced depth from $u_l$; the iff from spanning plus the count; the Cramer basis gives the $e^{\min}$ bounds; exchange by term count. Only `uses` wants S0141. |
| S4222 | Correct | yes | Cover sets, invariance, dimensions from the direct sum; exclusion is $\chi(w_W)=1<2L+1$ by S0141. Checked at $T=L=1$. Coefficients and the dropped uniqueness clause are right. |
| S4223 | Correct | yes | Eigenvector clause re-proved; the rest is substitution with the stated conventions, and at $W=[M]$ the bound is trivial. Proved without S0316's private files. |
| S4224 | Correct | yes | Each clause re-derived. Subcase split by the sign of $v(t)-m-\delta$ is exact; integer valuations force $\delta=2$. Last sentence checked by hand on Part B: $v(t)=\infty$, third pieces at $m+1$ only. |
| S4225 | Correct | yes | Subadditivity gives "exactly one"; (2') from S4221 at $W=[M]$; (1') by termwise projection; $Z$-type depth equality both ways. The non-$Z$ depth clause is absent, as it should be. |

## 2. Clauses that stand

Not applicable: all six are Correct, and every clause stands.

## 3. `uses` corrections

- S4220: none. S0184 and S4181 are the two cards invoked; S0100, S0041, S0001 give the vocabulary. S0205, cited by the route, is context only.
- S4221: add S0141. The proof says "minimality in sub-sum form", which is that card; the route's preamble also has it in one line, so nothing rests on an unlisted claim.
- S4222: none.
- S4223: none. S0141 is needed only to read the bound as true, not for the substitution the Statement makes; keep it.
- S4224: none.
- S4225: none. N58's suggested S0204 is not needed: the card projects termwise by S0201 directly.

## 4. Notes

**S4220.**
- Bounds. Cases $|W|\le1$, $|W|=2$ (S4181), (H), ($\Delta$, determinant $-\sigma_{13}-\sigma_{12}\sigma_{23}$, valuation $\le2$), (b') with two values off $A_3$: all give depth $\le2$.
- (b') constant $\tau_0$ off $A_3$: on the hyperplane the ratio is $i^\lambda(-1)^Q$ with $\lambda\in\{0,\ell\}$, $Q=\ell q'$; on codimension 2, $\lambda\equiv0$ and the second derivative across $A_3$ forces $(-1)^{\mathbf 1_{A_3}}$; codimension $\ge3$ is dependent. Then $i(-1)^{q'}-1=\varpi i\cdot i^{q'}$, and $(-1)^{\ell q'}-1=-2\ell q'$.
- New basis: $c_1+c_2\tau_0\in R$ at points off $A_3$; the rest is a nested pair (depth 0) or same-flat pair (S4181). Kind (i) in (b') with both halves, which the route does not write out: private points of $\{\ell=0\}$ give the first coefficient, S4181 on $A_3$ gives the rest.
- (c): rederived the classes $0,i,\varpi,1$ for $\tau=1,i,-1,-i$; both branches give exactly (T1), (T2); elementary divisors of $L'$ are $\varpi,\varpi^3$ for every value set of (T1) and for (T2); real triples give $L'=2R^2$. Identities $\tau+i\bar\tau=\varpi(-1)^q$, $\tau-i\bar\tau=(1-i)(-1)^{q+\lambda}$ confirmed.
- Overlaps: $\frac12$ for $i^\ell(-1)^{\ell q'}$ with $q'$ non-constant on $A_3$, $2^{-1/2}$ if constant, $\frac12$ for $(-1)^{\ell_1\ell_2}$. Example: $|S|=22$, degree 3, so $\chi=3$; presented depth 4.
- "i.e.": only first clause $\Rightarrow$ $\varpi^2L_V\subseteq L_S(V)$ is needed, and that is immediate. Last clause: common support forces (c) or depth $\le2$, so the true codimension is $\le1$; the sealed $\le2$ is weaker and holds.
- Attack: tried for a depth-$\ge3$ configuration outside the list, and for a (b') case where $s_2'\propto s_3$ (excluded by independence). None. The sealed list needs the card's Description, not route Thm 6.1, as the card says.

**S4221.**
- $PV_W=V_W$ gives $\Pi_\pm V_W\subseteq V_W$ and the direct sum. S0201 gives images that are multiples of stabilizer states or $0$. $\lvert W\rvert=\chi(w_W)\le\chi(\Pi_+w_W)+\chi(\Pi_-w_W)\le\lvert W\rvert$.
- Iff: nonzero images span $\Pi_\epsilon V_W$, so $N$ terms are independent iff $N=\dim=\chi$. Terms are nonzero since $b_l\ne0$.
- Cramer: numerator minors have valuation $\ge$ that of the least determinant, so $v(c_{ji})\ge0$ and $v(\beta_i)\ge\min_lv(b_lu_l)$. $Z$-type (signs included) has $u_l\in\{0,1\}$. If $\Pi_\epsilon w_W=0$ the first clause gives $d=0$.
- Exchange and the $e^{\min}$ bound: $M$ terms sum to $t$; depths blockwise. $P=\pm I$ and $W=\emptyset$ are trivially fine.

**S4222.**
- $P_t,Q_t$ ($t\ge1$) have $c_0=1$; $X_1\subset P_0$; $Z^{c_0}\mathbf 1_{P_0}=2w-\mathbf 1_{P_0}$. Independence gives $\dim V_W=2L+1$, hence $\dim\Pi_-V_W=2L$.
- At $T=L=1$ the sum vanishes on $X_1,Y_1$ and is $1$ on $H_0$.
- A decoration's sub-sum is $b\tau\mathbf 1_{H_0}$; a Clifford extension times a chain piece is a Clifford piece. So $\chi(w_W)=1<\lvert W\rvert$ and S0141 excludes it.
- The coordinates $c_0$, $H_0$ and "consequence 3" live in Prop 10.7, not in sealed S0055. The reference is unambiguous, since `10-exact.md` is S0055's proof pointer and route 06 section 5 restates them.
- Description's aside, "with pieces alone the exclusion is false": rank $\le2L$ points are a finite union of proper subspaces, since there are finitely many stabilizer states. It is right.

**S4223.**
- $P\notin\pm S_l$ gives Hermitian $Q\in S_l$ anticommuting with $P$; $\Pi_{\epsilon P}\Pi_{-Q}t=\frac12t$, so $\chi(t)\le\chi(\Pi_{-Q}t)\le M-1$. Sign step by $\Pi_{\epsilon P}$ killing $s_l$.
- Substitution: $\{e^{\min}(w_W),e^{\min}(0)\}$ gives the stated max; $W=[M]$ with $e_\emptyset=0$ gives the identity. Hypothesis $P\ne\pm I$ is not needed but harmless. The N90 example checked again: $0\le2$ at $W=\{1\}$.

**S4224.**
- $t(x)-r(x)=b_l\tau_l(x)(1+c\rho(x))$ with $v(b_l)=m(x)$; $\zeta=\rho(x)/\rho(x_0)$ gives $\delta(x)=v(1-\zeta)$. If $v(t)>m+\delta$ then $v(r)=m+\delta$. If $v(t)<m+\delta$ then $v(r)=v(t)$, and $m<v(t)<m+\delta\le m+2$ forces $\delta=2$.
- Part B by hand at $(1,0)$: $2\varpi^{-3}=-i\varpi^{-1}$ and $(i-1)\varpi^{-2}=i\varpi^{-1}$ cancel, $t=0$; $m=-3$, $\delta=2$, third pieces at $-2$, none at $-1$. At $(0,0)$: $\delta=\infty$, $v(t)=-2>m$. So "exactly" fails without the restriction.
- $\tau_j(x)$ off $A_j$ is read as $0$ in $r(x)$, and $\mu_4$-valuedness comes from S0100. Both are the plain reading.

**S4225.**
- $\chi(\psi\otimes\lvert0\rangle)=\chi(\psi)$ and restriction with the same coefficients give the $Z_i$ translation, in both directions, for rank and for $e^{\min}$.
- (1'): a rank-attaining decomposition of $\Pi_\epsilon t$, projected termwise, keeps all its terms, since fewer would beat $\chi$; pieces land in $E_\epsilon(P)$, so the union has invariant span. No property of the layer is used. If $\Pi_\epsilon t=0$ the clause is trivial.
- $Z$-type depth: $\le$ by the construction with unchanged coefficients; $\ge$ by S4221 at $W=[M]$, Cramer basis.
- $n=5$ has $D^4_5$ undefined; read $\chi=0$, $e^{\min}(0)=0$ as in S4221. Then (1) holds with depth $0$. $n<5$ is vacuous.

## 5. Flags outside the batch

- S4220's Description says it states what S3881 and S3886 read off the list; not checked here.
- S0316's proof pointers are partly private and were not opened; S4223 does not rest on them, since route 03 Prop 1.1 is self-contained.
- Route 05 section 6(c) repeats "overlap $2^{-1/2}$ or $\frac12$, 05 Lemma 2.1", the dangling label N59 flagged. Cards outrank it.
