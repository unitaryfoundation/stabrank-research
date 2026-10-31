# Referee N37: top old cards

Round 36, second pass. Batch N37: S0425, S0821, S0822, S0825, S0986, S1722, S1920, S1923.

Disclosure: reading each card whole also displayed its History, against the brief's order. No referee file was opened. Every clause below was re-derived from the route file and the `uses` cards, not from History.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0425 | Correct | yes | Real part by hand. $\mu_4$, $M=4$: seed-and-extend, affine filter and flat atoms all sound; the exponent-5 structure also re-derived by hand, without running scripts. |
| S0821 | Correct | yes | All four clauses and the depth-2 corollary re-derived; the $\mathbb F_2[\varpi]/(\varpi^2)$ digit count gives at most $2K$ flats. |
| S0822 | Correct | yes | Telescoping identity and the hyperplane-complement restriction giving $\rho_2\ge r$ both re-derived; the rank drop is at most 2 per codimension. |
| S0825 | Correct | yes | Atom-constancy and the free-atom identity are direct; $V^{\rm at}$ is stabilizer-spanned by flat atoms and the $\mathbf 1_C$. |
| S0986 | Minor | yes | Route's Prop 1.2(3) bound $(nM)^{C^e}$ is false, but the same iteration gives the sealed weaker bound; (i), (ii), (iv) are as proved. |
| S1722 | Correct | yes | Atoms, inclusion-exclusion, ladders, products and the binomial count all re-derived; last sentence needs S0101, reachable only through S0821. |
| S1920 | Correct | yes | Integrality, equal valuations, spanning-tree propagation and exact cancellation mod $\varpi^3$ re-derived; the local hypothesis is what the proof uses. |
| S1923 | Correct | yes | Injective restriction to $\mathrm{supp}\,x_0$, disjointness forcing $A_l\subseteq\Lambda_k$, the count, and even graphs with 4 edges being $C_4$. |

## 2. Clauses that stand

No card is below Minor, so this section is empty.

## 3. `uses` corrections

- S0425: S0101 is listed but not invoked directly. Bound (2.0) needs only $B\subseteq\Sigma(V)$; S0101 reaches the card through S0420. Nothing missing.
- S0821: none.
- S0822: none.
- S0825: S0741 is listed but never invoked. Relaxed depth appears in the route's Theorem B3.1, not in the sealed text.
- S0986: none.
- S1722: S0101 is invoked but not listed: passing from $t\in L_S(V')$ to at most $\dim V'$ states needs a lattice-maximal basis. It is reachable through S0821, so no status changes.
- S1920: S0144 is listed but never invoked. The two-case argument at a point is direct, with no parity needed.
- S1923: none.

## 4. Notes

**S0425.** The scripts were read but not run (Bash is blocked). They exist, and the logic is sound: $\epsilon$ cannot fall when rows are removed, so seed-and-extend is complete; `smith_exponents` uses minimal-valuation pivots with a unit multiplier.
- Real: $2^{M-1}\mid\det$ and $|\det|\le M^{M/2}<2^{M+1}$ at $M=4,5$, so $v_2(\det)\le M$. Also $d_2,\dots,d_{M-1}$ are even, so $v_2(d_M)\le2$ and $v(d_M)\le4$.
- "Hence" needs more than $a_{\max}\le4$: S0420 with Hadamard gives $\le2$ at $M=2$ and $\le3<2\log_23$ at $M=3$. $M=1$ is trivial.
- $\mu_4$ ceiling: $v(\det)\le8$, with equality only for complex Hadamard matrices, where $N^{-1}=N^*/4$ gives exponent $\le4$. So exponent $\ge5$ means Smith $(0,1,1,5)$, and the mod 2 reductions span dimension 2. The route's $864/3!=144$ agrees.
- By hand, for "affine mod 2 implies injective": take primitive $z$ with $N_Pz\equiv0\pmod{\varpi^5}$, whose number of unit coordinates is 2 or 4.
- Four units: a doubled class differs in 2 coordinates, and all classes present force $w\in\mu_4^3$ mod 4 up to a common unit (with $w$ the last three coordinates of $z$), so all rows are exactly orthogonal to $w$: rank $\le3$.
- Two units, other valuations $(1,1)$: having both even classes forces rank $\le3$. $(1,2)$: no doubling is possible. $(1,3)$: a class is missing, so not affine. $(1,\ge4)$: two row types on three columns, rank $\le3$. $(\ge2,\ge2)$: two equal columns.

**S0821.** (i): forward from a basis attaining the minimum; back through S0101 on the span of the $K$ states. $K\ge\chi(t)$ only makes $e^{(K)}$ defined.
- (iii): the route writes the phase without its constant $\kappa$; that is harmless, since $\kappa$ is absorbed and $\tau\equiv1+\varpi\lambda'\pmod2$ with $\lambda'$ affine.
- The $\varpi$-digit is $\bar t=\sum_i(\beta_i\mathbf 1_{A_i}+\alpha_i\mathbf 1_{A_i\cap\{\lambda'_i=1\}})$, at most $2K$ flats.
- (iv): $i^{\lambda+\lambda'}=i^{\lambda\oplus\lambda'}(-1)^{\lambda\lambda'}$ keeps Clifford form on $A\cap A'$.

**S0822.** The identity needs only the sum of the $p_j$, not independence of the $\ell$'s.
- Lower bound: restrict to $E$. If $F_i\cap A$ is nonempty of codimension $\ge2$ then $\dim A\ge2$, so the complement of a hyperplane containing it is a nonempty flat.
- "Empty, hyperplane or all of $A$" survives passing to a hyperplane coset. So $q|_A$ is affine, $B_q$ vanishes on $\mathrm{dir}A$, and $2r-2K\le0$.

**S0825.** The atom partition does not depend on the basis, since two signatures determine each other linearly. In the last clause $V^{\rm at}$ is spanned by flat atoms and the sets $C$, so $L_S(V^{\rm at})$ is defined. The sealed clause is the route's condition (b), not the wording of Theorem B3.1; (b) proves it.

**S0986.** Route Prop 1.2(3) displays $(nM)^{C^e}$, false at $e=2$ where $K_2=n^C(nM)^{C^2}$. Repair of the sealed (iii):
- $K_0=M$ and $K_{j+1}=(nK_j)^C$ give $K_e\le(nM)^{a_e}$ with $a_e=C+\dots+C^e\le eC^e$ for $C\ge1$.
- For $C<1$, wDL$(C)$ is false, so (iii) is vacuous: at most $2^{(n^2+n+1)\rho}$ functions have $\rho_2\le\rho$, so some $0/1$ $t$ has $\rho_2(t)\ge2^n/(n^2+n+1)>(n2^n)^C$ for large $n$.
- (iv): take $r\ge4/c$, $n=2rm$, $m\to\infty$; then $4^m\le2^m+2mQ(2rm)$ fails. Multiplicatively, $(cr)^m\le P^{2m}2^m$.

**S1722.** The $s_l$ may be dependent, but any $t\in V$ is a combination of them, so it is constant on each $a(T,\zeta)$ directly.
- Inclusion-exclusion at $x$ gives $(1-1)^{|T(x)\setminus T|}=[T(x)=T]$.
- Each $\{\tau_l=\zeta_l\}$ on $A_{T'}$ is one level set of $q_l$ on $A_{T'}\cap\{\lambda_l=a_l\}$; empty cases contribute $0$.
- The count $\sum_{\emptyset\ne T\subseteq T'}(4\lfloor n/2\rfloor+4)^{|T|}=(4\lfloor n/2\rfloor+5)^{|T'|}-1$ is right. $V\subseteq V'$ follows since $s_l\in L_V$.

**S1920.** A component of the cover graph cannot be a single piece, since each of its points lies in a second piece of $C$. Non-tree edges hold because congruence mod $\varpi^3$ is checked on every edge after propagation. Only independence of the pieces in one component is used. For "in particular", take $C=W$: a point in exactly one deep piece would make $t_W$ non-integral.

**S1923.** An even graph with four distinct edges is $C_4$, so "exactly" holds with $a,b,c,d$ distinct, as the parenthesis says. The hypothesis $b_l\ne0$ is the one that forces $A_l\subseteq\Lambda_k$. Equality needs every $|A_l|=2^k$, and the $A_l$ cover $\Lambda_k$ because the target is $1$ there.

## 5. Flags outside the batch

- `attacks/round29-depth/19-integral-rank.md` Prop 1.2(3) still displays the false bound $(nM)^{C^e}$. A grep of `ledger/cards/` finds that form only in S0986's own History.
- S0986's Description has a typo: "$a_e=C^e+C+\cdots+C^e$" should be $a_e=C+\cdots+C^e$.
- S0425's Description still says "For $M=3$ the general bound $2$ is [[S0183]]", though its Evidence says S0183 is not needed.
- `attacks/round26-towers/04-exchange-depth-growth.md` Theorem 1.1 rests $A(2)=A(3)=2$ on S0183, which is outside this batch and was not checked here.
- Process: a whole-file Read of a card shows its History. To honour the brief, read cards with a line `limit` stopping before `## History`.
