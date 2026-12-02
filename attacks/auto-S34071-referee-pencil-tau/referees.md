# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s34070-s34071

## Referee report: S34070, S34071

Date: 2026-12-02. Fresh-context referee.

### 01-referee-s34070-s34071

Verdicts: S34070 Correct; S34071 Correct. Sources: `attacks/round52-first-rungs/43-pencil-tau.md` (43.1, Lemma 43.3, Corollary 43.4, Section 43.5, Proposition 43.5). I glanced at `48-referee-43.md` for orientation only; every step below was redone from scratch. Definitions used: $\chi_{\rm sub}(U)$ is the least number of stabilizer states whose span contains $U$. $\sigma(b)=\chi_{\rm sub}(\mathbb C^2\otimes W_b)$ (as restated in [[S33460]]). $\tau_3(\ell)=\chi_{\rm sub}(W_3\otimes\mathbb C^\ell_{(1)})$ (title of [[S33623]]). $\gamma(a,b)=\chi(W_a\otimes W_b)$ ([[S0301]]).

Two standard facts are used throughout. (P) A Pauli projector $\Pi^\pm_Q$, or a one-qubit bra $\langle0|,\langle1|$, or a stabilizer bra on a register, maps a stabilizer state to a stabilizer state or to $0$ ([[S0373]](1) for slices). (C) $\chi$ and $\chi_{\rm sub}$ are invariant under Clifford unitaries and under $U'\mapsto U'\otimes|c\rangle$ with $|c\rangle$ a basis state. The upper bound is by tensoring the family; the lower bound is by contracting with $\langle c|$, using (P).

#### S34070

**(a), five sub-clauses.**
- $\tau_3(\ell)=\Gamma(3,\ell)$ holds by definition.
- $\sigma(b)=\Gamma(b,2)$. The CNOT with control pencil qubit 1 and target pencil qubit 2 sends $|10\rangle\mapsto|11\rangle$ and $|01\rangle\mapsto|01\rangle$, so it maps $\mathbb C^2_{(1)}$ onto $\mathbb C^2\otimes|1\rangle$. By (C), $\Gamma(b,2)=\chi_{\rm sub}(W_b\otimes\mathbb C^2)=\sigma(b)$, after a qubit permutation. Correct.
- $\Gamma(a,b)\ge\gamma(a,b)$, because $W_a\otimes W_b=W_a\otimes\sum_ie_i$ lies in the subspace. Correct.
- $\Gamma(1,b)=\Gamma(2,b)=b$. The subspace has dimension $b$, so at least $b$ states are needed. $W_1=|1\rangle$ and $W_2=|01\rangle+|10\rangle$ are stabilizer states, so the $b$ states $W_a\otimes e_i$ suffice. Correct.
- Genericity. "$\le$" holds because the vector lies in the subspace. For "$\ge$", take $r=\chi(W_a\otimes\sum t_ie_i)$ stabilizer states, scaled to entries in $\{0,\pm1,\pm i\}$, with span $S$. Then $S=\ker A$ for a matrix $A$ over $\mathbb Q(i)$. The set $\{\theta: W_a\otimes\sum\theta_ie_i\in S\}$ is $\ker M$, where the column $M_{\cdot i}=A(W_a\otimes e_i)$ has entries in $\mathbb Q(i)$. Each row $m$ of $M$ satisfies $\sum_im_it_i=0$, so $m=0$ by the linear independence of the $t_i$ over $\mathbb Q(i)$. Hence $M=0$, $S$ contains the whole subspace, and $\Gamma(a,b)\le r$. Correct.

  The hypothesis is weaker than the algebraic independence of [[S33623]](a), and the argument above covers it.

**(b).** Let $H=\{\theta:\sum h_i\theta_i=0\}$ with $h_k\ne0$, so $e_k\notin H$. The bra $\langle0|$ on pencil qubit $k$ sends $e_i\mapsto e_i$ for $i\ne k$ (with qubit $k$ deleted) and $e_k\mapsto0$. On $\mathbb C^\ell_{(1)}$ its kernel is $\mathbb Ce_k$, which meets $H$ only in $0$. So it maps $H$, of dimension $\ell-1$, injectively and hence onto $\mathbb C^{\ell-1}_{(1)}$. Tensoring with $\mathbb 1$ on $W_3$ and using (P), a spanning family of $W_3\otimes H$ gives a family no larger whose span contains $W_3\otimes\mathbb C^{\ell-1}_{(1)}$. Correct. At $\ell=1$ the clause is trivial, since $H=0$.

**(c).** Let $F$ be a minimal family, $r=\tau(\ell)$, and identify $U=W_3\otimes\mathbb C^\ell_{(1)}$ with $\mathbb C^\ell_{(1)}$ through the $\mathbb Q(i)$-basis $W_3\otimes e_i$, so that [[S33921]] applies. By [[S33921]](a), each $H_j$ is a rational hyperplane. By [[S33921]](b), $\chi_{\rm sub}\le r-1=\tau(\ell-1)$, and by (b) above it is $\ge\tau(\ell-1)$, so equality holds.

Non-coordinate: suppose $H_j=\{\theta_k=0\}$. Then $W_3\otimes H_j\subseteq E_+(Z_k)$ pointwise, and it is cheap. [[S33921]](c) gives $\Pi^-_{Z_k}U=\mathbb C\,W_3\otimes e_k\subseteq\mathbb C\,\Pi^-_{Z_k}s_j$. So $W_3\otimes e_k$ is a multiple of a stabilizer state, and contracting with $\langle e_k|$ makes $W_3$ one, which is false (its support has size 3). Correct. At $\ell=1$ the hypothesis fails ($\tau(1)=2$), so the clause is vacuous.

**(d)** (my own complete proof; it closes the two gaps of the line-43 proof). Write $P=c\,P_L\otimes X^aZ^z$ and suppose $W_3\otimes H\subseteq E_\varepsilon(P)$, with $\dim H=\ell-1\ge2$. For $0\ne\theta\in H$, $P(W_3\otimes\theta)$ is the rank-one tensor $(P_LW_3)\otimes(X^aZ^z\theta)$, up to $c$. So $P_LW_3\propto W_3$ and $\theta$ is an eigenvector of $P_P:=X^aZ^z$. Translation by a nonzero $a_L$ is a fixed-point-free involution and cannot preserve a set of odd size 3, so $a_L=0$. Then $Z^{z_L}W_3\propto W_3$ forces $z_L\in\{000,111\}$, so $P_L$ acts on $W_3$ as $\pm1$. Hence $P$ is a scalar on the pencil iff $P_P$ is a scalar on $\mathbb C^\ell_{(1)}$. $P_P$ sends $e_i$ to a multiple of the basis vector of $e_i+a$.
- $|a|$ odd: $P_P\mathbb C^\ell_{(1)}$ lies on even strings, which are orthogonal to $\mathbb C^\ell_{(1)}$. So $P_P\theta=\pm\theta$ forces $\theta=0$, i.e. $H=0$. Contradiction.
- $|a|\ge4$ even: same argument, since $e_i+a$ has weight at least 3.
- $|a|=2$, $a=e_k+e_{k'}$: for $i\notin\{k,k'\}$, the components $\theta_ie_i$ go to distinct weight-3 strings, which must vanish. So $H\subseteq\mathrm{span}(e_k,e_{k'})$, which forces $\ell=3$ and $H=\mathrm{span}(e_k,e_{k'})$. There $P_P$ is anti-diagonal with nonzero entries, hence not scalar, so its eigenspaces are lines and cannot contain $H$. Contradiction.
- $a=0$: $P_P=Z^z$ has eigenvalue $(-1)^{z_i}$ on $e_i$. Not scalar means $z|_{[\ell]}\notin\{0,\mathbf 1\}$, so both eigenspaces are proper coordinate subspaces. A hyperplane inside one of them is equal to it, and that is $\{\theta_k=0\}$.

So (d) holds exactly as stated. The hypothesis "not a scalar on the pencil" is needed (the Description's examples are right), and so is $\ell\ge3$: at $\ell=2$ the lines $e_1\pm e_2$ and $e_1\pm ie_2$ are symmetric.

Verdict S34070: Correct

#### S34071

**Reduction $\tau_3(3)=\chi_{\rm sub}(U)$.**
- $L$ side: the CNOT circuit of [[S0326]](2) sends $W_3\mapsto|1\rangle\otimes g$, with $g=\mathbf 1\{00,01,10\}$. Then $X\otimes X$ sends $g\mapsto h=\mathbf 1_N$.
- Pencil side: $y\mapsto(y_1+y_3,y_2+y_3,y_1+y_2+y_3)$ is invertible over $\mathbb F_2$. It sends $e_1,e_2,e_3$ to $101,011,111$, so $\mathbb C^3_{(1)}\mapsto\mathbb C[N]\otimes|1\rangle$.
- By (C), $\tau_3(3)=\chi_{\rm sub}(h\otimes\mathbb C[N])$. This needs no Corollary 43.2a. Here $\dim U=3$.
- If $\tau_3(3)=5$, five states spanning $V\supseteq U$ form a minimal family. They are independent (otherwise fewer would do), so $\dim V=5$ and $V/U\cong\mathbb C^2$. $U$ contains no stabilizer state ($h\otimes f$ is not one, since $|{\rm supp}\,h|=3$), so $\pi(s)\ne0$ for every stabilizer $s\in V$.

**(F1).** Let $Q$ be a Hermitian Pauli on $P'$ with X-part $a\ne0$, and let $\varepsilon=\pm$.
- $\ker(\Pi^\varepsilon_Q|_{\mathbb C[N]})=\mathbb C[N]\cap E_{-\varepsilon}(Q)$ has dimension $\ge1$ (it is $3+2-4$). It has dimension 2 only if $E_{-\varepsilon}\perp\delta_{00}$, i.e. only if $\delta_{00}\in E_\varepsilon(Q)$, which is impossible since $X^a$ moves $\delta_{00}$. So the image is all of $E_\varepsilon(Q)$, and $\Pi^\varepsilon_QU=h\otimes E_\varepsilon(Q)$ with a line $h\otimes k$ of $U$ killed.
- A Clifford on $P'$ conjugates $\varepsilon Q$ to $Z_1$. By (C), $\chi_{\rm sub}(h\otimes E_\varepsilon(Q))=\chi_{\rm sub}(W_3\otimes\mathbb C^2)=\sigma(3)\ge4$ ([[S33460]], $b=3$).
- If a stabilizer $s\in V$ had $\Pi^\varepsilon_Qs=0$, then $V\cap\ker\Pi^\varepsilon_Q\supseteq\mathrm{span}(h\otimes k,s)$, which is 2-dimensional because $h\otimes k$ is not a stabilizer state. So $\dim\Pi^\varepsilon_QV\le3$. A basis of $\Pi^\varepsilon_QV$ can be taken among the nonzero $\Pi^\varepsilon_Qs_j$, which are stabilizer states by (P). That gives at most 3 stabilizer states spanning a space containing a space of $\chi_{\rm sub}\ge4$. Contradiction.
- Both signs are covered, so no stabilizer state of $V$ is a $Q$-eigenvector. Correct.

**(F2).** Fix $y\in N$, and let $w\ne0$ with $w\cdot y=0$. Then $\{w\cdot x=1\}=N\setminus\{y\}$ and $\{w\cdot x=0\}=\{0,y\}$.
- $\Pi^-_{Z^w}$ maps $U$ onto $h\otimes\mathbb C[N\setminus\{y\}]$ and kills $h\otimes\delta_y$.
- A $\mathrm{GL}_2(\mathbb F_2)$ CNOT on $P'$ sends $N\setminus\{y\}$ to $\{10,01\}$. With $h\cong W_3$ this gives $\chi_{\rm sub}=\tau_3(2)=4$ ([[S33623]](c)).
- A stabilizer $s\in V$ supported in $\{0,y\}$ is killed by $\Pi^-_{Z^w}$, and the count of (F1) gives a contradiction. The case $\{0\}$ is contained in $\{0,y\}$, so it is covered. Correct.

**(F3).** The $P'$-support of a stabilizer state is the projection of an affine set, so it is a point, a line, or $\mathbb F_2^2$. (F2) removes points and lines through $0$. The Schmidt rank across $L|P'$ is $\mathrm{rank}\,\rho_{P'}=2^{2-\mathrm{rk}S_{P'}}$, with $S_{P'}$ the elements of ${\rm Stab}(s)$ supported on $P'$; by (F1) these are all $Z$-type.
- Line $\{w\cdot y=1\}$: $-Z^w\in S_{P'}$. Rank 2 would make $S_{P'}$ all $\pm Z^{w'}$ and the support a point. So $\mathrm{rk}=1$ and the Schmidt rank is 2.
- Full support: any $\pm Z^w\in S_{P'}$ with $w\ne0$ would confine the support to a line. So $S_{P'}$ is trivial and the Schmidt rank is 4. Then $S_L$ is also trivial, since $|L|=|P'|$ gives $\mathrm{rk}S_L=\mathrm{rk}S_{P'}$. So ${\rm Stab}(s)$ projects bijectively onto the Pauli classes of $L$ and of $P'$. The induced map is symplectic, because elements of ${\rm Stab}(s)$ commute. It is realized by a Clifford, with Pauli sign corrections, so $s\propto(\mathbb 1\otimes C)|\Phi\rangle$.
- A product state has Schmidt rank 1, which is excluded. Correct.

**(F4).** Suppose $0\ne u=h\otimes f=\alpha s+\beta s'$. Then $\alpha\beta\ne0$, since $u$ is not a stabilizer state, so $\chi(u)\le2$. Undo the reduction: $u\cong W_3\otimes\sum_if_ie_i$, a weighted $W$ on ${\rm supp}\,f$.
- $|{\rm supp}f|=3$: [[S0317]] with $k=2$ blocks of size 3 and all coefficients $f_j\ne0$ gives $\chi\ge3$.
- $|{\rm supp}f|=2$: the vector is $W_3\otimes(a|10\rangle+b|01\rangle)\cong W_3\otimes(b|0\rangle+a|1\rangle)$. [[S33120]](4) gives $\chi\ge3$ unless $a/b\in\{\pm1,\pm i\}$.
- So $f\propto\delta_y$ or $f\propto\delta_y+\mu\delta_{y'}$ with $\mu^4=1$, and $\chi(u)=\chi(W_3)=2$. The decomposition $u=\alpha s+\beta s'$ is therefore optimal, and [[S0316]] applies.
- $f=\delta_y$: every $Z^w$ on $P'$ fixes $u$, so $s$ is supported on one $P'$-string, against (F2).
- $f=\delta_y+\mu\delta_{y'}$: $X^{y+y'}Z^z$ swaps $\delta_y,\delta_{y'}$ with signs $(-1)^{z\cdot y},(-1)^{z\cdot y'}$. It fixes $f$ up to sign iff $\mu^2=(-1)^{z\cdot(y+y')}$, and such a $z$ exists because $y+y'\ne0$. After a phase it is Hermitian with nonzero X-part, so $s$ would be its eigenvector, against (F1).
- Distinct points: if $\pi(s_j)\propto\pi(s_k)$, then $s_j-cs_k\in U\setminus0$ by independence, against the above. Correct.

**(F5).** Let $\gamma\not\propto\langle00|$ be a stabilizer bra on $P'$.
- $\langle\gamma|$ is a nonzero functional on $\mathbb C[N]=\delta_{00}^\perp$, so $\langle\gamma|U=\mathbb Ch$. Then $\langle\gamma|V$ is spanned by stabilizer states or $0$ (P) and contains $h$, so its dimension is $\ge2$. Hence $\dim(V\cap\ker\gamma)\le3$.
- $U\cap\ker\gamma$ is 2-dimensional. Two killed non-proportional rays would give a plane meeting it inside a space of dimension $\le3$, against (F4).
- Pair-type terms have column $00$ equal to $0$. $\Phi:v\mapsto\langle00|_{P'}v$ kills $U$, so $\Phi=\Psi\circ\pi$.
  - $\Psi\ne0$: pair-type terms lie over the point $\mathbb P(\ker\Psi)$, so there is at most one by (F4).
  - $\Psi=0$: no term has full support, so all five are pair type by (F3). The pair-type terms on the line $N\setminus\{y\}$ are killed by $\langle y|$, so there is at most one per line, three lines, three terms in all: $5>3$, a contradiction.
- Hence at most one term is pair type and at least four are full type. Correct.

**Closing relation.** Take three full-type terms $s_1,s_2,s_3$. $\pi(s_1),\pi(s_2)$ are a basis of $V/U$, and $\pi(s_3)=\alpha\pi(s_1)+\beta\pi(s_2)$ with $\alpha\beta\ne0$, because the three points are distinct. Then $s_3-\alpha s_1-\beta s_2\in U$, and it is nonzero by independence, so it equals $h\otimes f$ with $0\ne f\in\mathbb C[N]$. As matrices $M(x,y)$ this reads $M_3-\alpha M_1-\beta M_2=hf^T$. The relation is invariant under rescaling the terms. Correct.

Verdict S34071: Correct

#### Notes

These remarks fall outside the Statements and need no new cards.

1. S34070 `uses`:
   - Add [[S0301]], which defines $\gamma$.
   - Add [[S33460]] (or [[S33342]]) for the definition of $\sigma$ in (a). [[S33460]] is listed only under `related`, by way of [[S33342]].
   - [[S0373]] is used correctly, for the restriction in (b).
2. S34071 `uses`:
   - [[S33920]] is used only through Corollary 43.2a, which the reduction does not need (see my reduction above), so it is superfluous.
   - [[S34070]] is not used by any step.
   - [[S33921]](a), linear independence of a minimal family, is used implicitly for $\dim V=5$ and in (F4) and (F5). Consider adding it.
   - [[S0373]] (contractions and restrictions map stabilizer states to stabilizer states) and [[S0030]] ($\chi(W_3)=2$, used in (F4)) are used tacitly.
3. Proof text, line 43, (F3): the phrase "a second generator would make $s$ a product $u\otimes w'$ with $w'$ a stabilizer state on the line" is loose. It is still valid read either way: a 2-point-support $w'$ has an X-type stabilizer, against (F1), or rank 2 with only Z-type elements forces point support. Line 43's Corollary 43.4(c) also has the two gaps that the card's Description lists; my proof of (d) above closes them. The cards' Evidence pointers (43 together with 48 §1.3 and §1.5) are right.
4. Since [[S34072]] (refereed) and [[S34073]] give $\tau_3(3)=6$, the hypothesis $\tau_3(3)=5$ of S34071 is false, and the card is vacuously true. It keeps its value as the proof step S34071 → [[S34073]]. No change is needed.
5. The S34070 Description (six symmetric lines at $\ell=2$, the reproof of $\tau_3(2)=4$, the $+2$-step equivalence) checks out. At $\ell=2$, a hypothetical 3-term family has cheap zeros at points $\varphi$ with $\kappa_\varphi(3)\le2$, which are stabilizer points by [[S33120]](4). For each of the six, $\Pi^{-\varepsilon}_PU=W_3\otimes\varphi^\perp$ is not a stabilizer line.
