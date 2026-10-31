# Referee R23 (round 37)

Cards: S0242, S0308, S0340, S0343, S0344, S0347. Each verdict was reached from the Statement and the public proof pointers. Nothing in `attacks/dicke-program/` or `writeup/dicke-proxy/` was opened. For S0340 I also read Peleg, Shpilka, Volk, arXiv 2106.03214 (pages 1 to 10), fetched for this check.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0242 | Minor | yes | Every clause rechecked at $n\ge5$ and $n=4$. Route and referee test only single classes and parity classes for flatness; residue sets of size 2 and 3 need excluding too, done in the notes. |
| S0308 | Minor | yes | Items 1 and 2 follow from S0307. Item 3 needs the quadratic bound for $T$, which S0307 does not state and S0306 does; add S0306 to `uses`. |
| S0340 | Overclaimed | unknown | The sfc bound is proved. "Consequently" is proved only for arguments valid for arbitrary $\Phi$, yet the sealed text writes linear $c\cdot\xi$. The note's "at most" is dropped, and PSV certifies nothing at $\delta_{n,k}$. |
| S0343 | Minor | yes | All clauses hold. The proof of the $d-1\to d$ step assumes dimension exactly $d-1$ where the hypothesis gives at least $d-1$; repaired in one line. |
| S0344 | Correct | yes | Identity and all five stabilizer claims rechecked by hand; $5\le\chi(D^7_2)$ is S0328, which is in `uses`. |
| S0347 | Minor | yes | Relations follow from S4200. The private SAT step and the uncarded $\rho_2(\delta_{7,1})=4$ are replaced by hand proofs; Note 5's witness is not of the first kind, but another six-term decomposition is. |

## 2. Clauses that stand

**S0340.**
- Stands: sentence 1, $\mathrm{sfc}(\delta_{n,k})\le m$ for every integer $m>e(k+2)((k+2)\ln n+\ln2)$, $n\ge2$, $1\le k\le n$.
- Stands: an argument valid for every representation $\delta_{n,k}=\Phi(t_1,\dots,t_r)$ with arbitrary $\Phi$ certifies at most $\mathrm{sfc}=O_k(\log n)$.
- Stands, for PSV's own targets $H^{\otimes n}$, $R^{\otimes n}$ only: the argument needs only that the target is a function of the term values (their Section 1.5 says so), and it gives $\Omega(n)$ there. Its threshold is $r\le n/100$; $r<n/3$ is only where Claim 3.3 keeps positive dimension.
- Does not stand as written: the same claim with the linear $c\cdot\xi$ as the input, and "certifies $\Omega(n)$" read for $\delta_{n,k}$ at fixed $k$.

## 3. `uses` corrections

- S0242: none.
- S0308: add S0306 (item 3). The other three are invoked.
- S0340: none among cards. Add to `proofs` a literature pointer for the PSV clause: `peleg2022lower` Lemma 3.1, Claims 3.3 and 3.4, Section 1.5.
- S0343: none.
- S0344: none.
- S0347: invoked with no card: $\rho_2(\delta_{7,1})=4$ (Note 8c cites `labib-inprep`) and the flat rank of the second kind (a SAT run, in neither S4200 nor S4230). Proofs of both are in the notes below; add this file to `proofs`. No card defines $u_{n,\epsilon},v_{n,\epsilon}$; the definition is Note 4, eq. (uv).

## 4. Notes

**S0242.** $\Sigma(V)$: the proof must exclude every proper $C\subset\mathbb Z_4$ except the parity classes. Three-point sums, all landing outside $C$: $\{0,1\}$ and $\{0,1,3\}$: $0,e_1,e_2\mapsto e_{12}$. $\{1,2\}$ and $\{0,1,2\}$: $e_1,e_2,e_3\mapsto e_{123}$. $\{2,3\}$: $e_{12},e_{13},e_{14}\mapsto e_{1234}$. $\{0,3\}$: $0,e_{123},e_{124}\mapsto e_{34}$. $\{0,2,3\}$: $0,e_{12},e_{123}\mapsto e_3$. $\{1,2,3\}$: $e_1,e_2,e_{12}\mapsto0$. These need only $n\ge4$; the singles are as in referee 08 §8. At $n=4$ the sizes 2, 4, 6, 4 of the classes confirm that the only new support is class 0. Full-support rays by $S_n$-invariance of $(\ell,Q)$, ratio $\pm i$ on a parity class by $g(e_{1234})=0\ne g(e_{12})+g(e_{13})+g(e_{14})$ and $g(e_{123})=1\ne0$. Lattice, quotient, $a_{\max}$ and all $e^{\min}$ values recomputed from $f\mapsto(f_0-f_2,f_1-f_3)\bmod2$ and S0101. Presented depth 4: all four coefficients are $\frac14\cdot$unit.

**S0308.** (1) is $c_\phi\le4(2^{d'}-1)c_T\le12(2^{d'}-1)c_\psi$. (2) closes the cycle through $\chi(\psi^{\otimes m})\ge\frac12 2^{c_T\lfloor m/3\rfloor}$ and $c_T\ge c_\psi/(4(2^d-1))$; "some" excludes stabilizer $\psi$ because $c_\psi>0$. (3) is $\frac12\chi(T^{\otimes\lfloor m/3\rfloor})$ plus the literature bound, stated in S0306. I also rechecked the third-moment identity, $\kappa_1,\kappa_2,\kappa_3$, and the reduction to one qubit.

**S0340.** Union bound rechecked: $(1-p)^{|x|}p\ge1/(e(k+2))$, at most $2n^{k+2}$ pairs, $Y(x)=\mathrm{supp}\,x$ for $|x|\le k+1$ and $|Y(x)|\ge k+2$ otherwise. Three faults in sentence 2. (a) The note defines the input as validity for every $\Phi$; the sealed text writes $\delta_{n,k}(x)=c\cdot\xi(x)$, which is the whole decomposition. Read literally the clause fails: the linear bound $\chi(D^n_k)\ge\lceil(n-k+1)/2\rceil$ (S0311) starts from that identity and exceeds $O_k(\log n)$. "Argument" is not a formal object, so I record this as Overclaimed, not Wrong. (b) Note 8 Cor 4 says "certifies at most $r=\Omega(n)$"; the sealed text drops "at most", and the corollary has no proof. (c) PSV Lemma 3.1 gives $y,z$ with $|y|\ne|z|$ and $F(y)=F(z)$. That contradicts $H^{\otimes n}$, whose values separate weights. It does not contradict $\delta_{n,k}$, which vanishes on every other layer. So if "this dependence" is the one for $\delta_{n,k}$, sentence 2 contradicts itself at fixed $k$.

**S0343.** Each construction rechecked: the $d$-flat of pairs (needs $2d\le n$, which follows from $d\le\min(k,n-k)$); the phase $(-1)^{y_2y_3}$ on $y_1+y_2=1$ gives profile $2e_1$ on three qubits; $\sum_\zeta\zeta^j=4[4\mid j]$ with $j\le d\le3$; reversal by $X^{\otimes n}$; $s(0^n)\ne0$ for full support. Repair for the step $d-1\to d$: the hypothesis $\varpi_{d-1}=1$ gives a state of dimension at least $d-1$. If its dimension is at least $d$ then $\varpi_d=1$ already; otherwise the note's $t-t'=2t''$ applies. Block bound: one point mass per tuple, and $\binom{m+k-1}k=O_k(m^k)=o(n^2)$. "Block-profile rank" is not defined in the sealed text; Note 8d `thm:block` defines it as $\varpi_{\mathbf U}$, and $\varpi_{\mathbf U}\le\chi$ is what "certifies" means there.

**S0344.** $\frac12(u_A-v_A)$ is the indicator of $\{x\in A:|x|\equiv2\ (4)\}$: the 15 edges in $S=\{1,3,4,5,6,7\}$ and $p$. $(e_6+e_7)+(e_1+e_2)+q=p$ and $(e_2+e_3)+(e_2+e_4)+(e_2+e_5)=q$, so both supports are planes with sign $-1$ at the point $(1,1)$, a quadratic phase. Adding: $p$ and $q$ cancel, leaving 15 edges, $\{6,7\}$ again, and the six edges at vertex 2, which is 21 edges in all with $\{6,7\}$ doubled. $v_A$ is stabilizer: $S^{\otimes7}$ on a state on the flat $A$.

**S0347.** Level relations re-derived from the digit expansion: with $D=2$, $I_0=\{1,2\}$, (L0) gives $A_1=A_2$, (L1) gives the $H$ relation, and (L2) with the carry $\mathbf 1_{A_1\cap A_2}=\mathbf 1_A$ gives $\bar\delta+\mathbf 1_{A\setminus(Q_1\triangle Q_2)}=\sum_{I_1}\mathbf 1_{A_i\setminus H_i}+\sum_{I_2}\mathbf 1_{A_i}$, at most $r-2$ flats. For $u,v$: $B_2=\lfloor((|x|+c)\bmod4)/2\rfloor$, one residue class. $J_{7,2}=\delta_{7,6}$, $J_{8,2}=\delta_{8,6}$. $(8,2)$: $\rho_2(\delta_{8,6})=\rho_2(\delta_{8,2})\ge\rho_2(\delta_{7,2})\ge6$ by S4230. Three repairs follow; the last two exceed the three-line limit for Minor and are written out under standing instruction 7.

*Attained.* Note 5's witness (eq:d72) has level-zero terms $|0\rangle\otimes u_{6,0}$, $|0\rangle\otimes v_{6,0}$ on a 5-flat, so it is not of the first kind as sealed. The bound is attained by $\delta_{7,2}=\frac12(u_{7,0}-v_{7,0})-X^{\otimes7}\delta_{7,1}$, $2+4$ terms, $I_0=\{u,v\}$, $I_1=\emptyset$, residue class $\{|x|\equiv2\ (4)\}$. "The rank-6 witness" holds only with this reading.

*Lemma A: $\rho_2(\delta_{n,1})\ge\lceil n/2\rceil$.* Work in $\mathbb F_2[\mathbb F_2^n]=\mathbb F_2[t_1,\dots,t_n]/(t_i^2)$ with $t_i=1+[e_i]$ and maximal ideal $\mathfrak m$. Put $L(x)=\sum_{i\in x}t_i$ and $E(x)=\sum_{i<j\in x}t_it_j$, so $[x]\equiv1+L(x)+E(x)$ modulo $\mathfrak m^3$ and $E(x+y)=E(x)+E(y)+L(x)L(y)$. Modulo $\mathfrak m^3$: a point $[x]$ is $1+L(x)+E(x)$; a line $[x](1+[v])$ is $L(v)+E(v)+L(x)L(v)$; a plane is $L(v)L(w)$; higher flats vanish. The target $\sum_i[e_i]$ is $n+L(1^n)$. Let $p_j$ be $x$ for a point and $v$ for a line, points last. Then $\sum p_j=1^n$, and expanding $E(\sum p_j)$ with the vanishing degree-2 part writes $E(1^n)$ as $\sum_jL(p_j)L(a_j)$ plus the plane terms, with $a_j=\sum_{k>j}p_k$ for a point and $a_j=x_j+\sum_{k>j}p_k$ for a line with base $x_j$. That is at most $t$ products of linear forms, and at most $t-1$ if a point exists, since the last summand then vanishes. Each product has alternating rank at most 2, and $E(1^n)$ is $J+I$ of rank $n$ ($n$ even) or $n-1$ ($n$ odd). For odd $n$ the number of points is odd, so $n-1\le2(t-1)$; for even $n$, $n\le2t$. With the pairing upper bound, $\rho_2(\delta_{7,1})=4$, so the first kind has $r\ge6$.

*Second kind at $(7,2)$, no SAT.* Restricting to the even class and translating by $1^6$ turns $\bar\delta_{7,2}+\mathbf 1_{J'_{7,2}}$ into $f=1+g$ on $\mathbb F_2^6$, $g=\mathbf 1_G$, $G=\{0,e_1,\dots,e_6\}$, affinely independent, $\rho_2(g)=\rho_2(\delta_{7,1})=4$. Suppose $f=\sum_{j\le t}\mathbf 1_{B_j}$, $t\le4$. No $B_j$ is the whole space, else $g$ is a sum of at most 3 flats. $|f|=57$ is odd, so the number of point flats is odd; three points leave at most $3+32<57$, so there is exactly one point $p$, and the other flats have total size at least 56, hence one is a hyperplane with complement $H$. Then $w:=g+\mathbf 1_p=\mathbf 1_H+\mathbf 1_{B_2}+\mathbf 1_{B_3}$ has weight 6 or 8, with $|B_2|+|B_3|\ge24$. If $|B_2|=32$: $\mathbf 1_H+\mathbf 1_{B_2}$ is $0$ (then $g$ is at most 2 flats), $1$ (then $|w|\ge32$), or a hyperplane (then $|B_3|=32$ and $|w|\in\{0,32,64\}$). If sizes are $16,16$: $w$ has degree at most 2 and $0<|w|<16$, against $\mathrm{RM}(2,6)$. If $16,8$: $|w|\ge32-24$ forces $B_2,B_3$ disjoint in $H$ and $w=H\setminus(B_2\sqcup B_3)$ a flat of 8 points, $G\cup\{p\}$; it contains a plane avoiding $p$, four points of $G$ with sum $0$, impossible. So $\rho_2(f)\ge5$ and $r\ge7$. The upper bound $\rho_2(f)\le5$ is the note's.

## 5. Flags outside the batch

- `writeup/series/08f_filtration.tex`, Theorem 6 (`thm:pair`) and the remark after its proof: "attained by the rank-6 witness of Note 5" cites a decomposition that is not of the first kind.
- `writeup/series/08_obstructions.tex`, Corollary 4: "certifies at most $r=\Omega(n)$" should read $O(n)$, and the threshold $n/3$ is not PSV's ($r\le n/100$).
- No card states $\rho_2(\delta_{n,1})=\lceil n/2\rceil$; Note 8c takes it from `labib-inprep`. Lemma A above is a candidate for one.
- No card defines $u_{n,\epsilon},v_{n,\epsilon}$, though S0347 seals them.
- S0766 gives $\rho_2(\delta_{7,2})=7$, which would raise S0347's first-kind bound at $(8,2)$ to $r\ge9$; not sealed there, not checked here.
