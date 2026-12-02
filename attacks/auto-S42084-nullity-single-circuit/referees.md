# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 03-referee-s42089

## Referee report on S42089

Referee: fresh-context subagent, 2026-12-02, independent of the prover (agent B).
Card: `ledger/cards/S42089-stabilizer-nullity-bound-for-ball-supported-T-circuit-outputs.md`
Proof: `attacks/auto-S42084-nullity-single-circuit/README.md#01-nullity-bound`, `README.md#02-sums-and-scope` (item 3)
Uses: S42088 (Lemma C1, refereed). Definitions of $t_K,\rho$: S42084 (via S42163).

### Statement as read

$\nu(\psi)=K-\log_2|G(\psi)|$. (1) outputs on $n$ copies have $\nu\le n$; (2) support in $B(K,r)$ with
affine hull of codimension $c$ gives $\nu\ge K-r-c$; (3) a sum of $R=2^{o(K)}$ ball-supported outputs
on $\le n_K\le\tau K+o(K)$ copies, $(2^{-\varepsilon K-o(K)})$-dense on $L_{t_K}$, $0\le\varepsilon<0.3$, forces
$\tau\ge1-\rho-\varepsilon/\log_2\frac1{1-\rho}$.

Quantifiers. Part (3) contains $o(K)$, $n_K$, $R$ and a density bound, so it is only meaningful for a
family $\psi=\psi^{(K)}$ indexed by an infinite set of $K$, with $\tau,\varepsilon$ fixed and the $o(K)$
terms, $n_K$, $R=R_K$, the summands and the circuits allowed to depend on $K$. I read it that way
(this is also how S42084 uses it: "every sufficiently large even $K$"). The proof works along any
infinite set of $K$, so the weakest reading (hypotheses on an infinite set) is what is proved,
which implies the stronger one. Not a gap, but the card would be cleaner saying "for a family indexed
by infinitely many $K$".

### Step 1: Lemma N1, monotonicity of nullity -- Correct

Preliminaries. $G(\psi)$ is abelian (anticommuting $P,Q\in G$ give $\psi=PQ\psi=-QP\psi=-\psi$) and
$-I\notin G$, so $G$ is a stabilizer group, $|G|\le2^K$, $\nu\ge0$. Scalars do not change $G$.

(a) Clifford $U$: $P\mapsto UPU^\dagger$ maps the Pauli group (phases $\{\pm1,\pm i\}$) onto itself and
$G(\psi)$ bijectively onto $G(U\psi)$. Checked.

(b) Ancilla $|0\rangle$: $G(\psi)\otimes\{I,Z\}\subseteq G(\psi\otimes|0\rangle)$, so $|G|$ at least doubles
while $K$ grows by 1. A general stabilizer ancilla is a Clifford on the ancilla register applied
after $|0\rangle^{\otimes a}$, so (a)+(b). Checked.

(c) $\psi=(I\otimes\langle0|_m)\phi\ne0$. I rechecked each piece:
- $H$ = elements of $G(\phi)$ with qubit-$m$ factor in $\{I,Z\}$ up to phase; writing $g=P\otimes Q$
  with all phase in $P$, $\langle0|Q=\langle0|$ gives $P\psi=\psi$, and $(P\otimes Q)(P'\otimes Q')=PP'\otimes QQ'$
  with $QQ'\in\{I,Z\}$ phase-free, so $\pi:g\mapsto P$ is a homomorphism $H\to G(\psi)$.
- Index: $H$ is the preimage of $\{I,Z\}$ under the homomorphism $G(\phi)\to\mathbb F_2^2$ (qubit-$m$
  factor mod phase) with image $J$. Going through the five subgroups $J$ of $\mathbb F_2^2$:
  $[J:J\cap\{I,Z\}]\in\{1,2\}$ in every case. So $[G(\phi):H]\le2$.
- Kernel: $\pi(g)=I$ (phase 1) means $g\in\{I\otimes I,I\otimes Z\}$, so $|\ker\pi|\le2$, and
  $|\ker\pi|=2$ iff $Z_m\in G(\phi)$. (The proof's parenthetical about $\lambda Z_m$, $\lambda\ne1$, is
  not needed for this, since the phase sits in $P$; it is harmless: $-Z_m\in G(\phi)$ would force
  $\psi=0$.)
- If $Z_m\in G(\phi)$: commutation with $Z_m$ (abelian group) puts every qubit-$m$ factor in
  $\{I,Z\}$ mod phase, so $H=G(\phi)$ and $|G(\psi)|\ge|H|/2=|G(\phi)|/2$. Otherwise $\pi$ is injective
  and $|G(\psi)|\ge|H|\ge|G(\phi)|/2$. So $\nu(\psi)=(m-1)-\log_2|G(\psi)|\le\nu(\phi)$. Checked.
  The naive bound (index 2 and kernel 2 together) would only give $|G(\phi)|/4$; the case split is
  exactly what is needed and it is right.

(d) Circuits. A postselection onto the $s$-eigenspace of a Hermitian Pauli $P\ne\pm I$ is
$U^\dagger(|0\rangle\langle0|_1\otimes I)U$ with $U$ Clifford, $UsPU^\dagger=Z_1$; keeping the qubit is
(a),(c),(b),(a); discarding it is (a),(c). Postselection onto a stabilizer state of several qubits
is a Clifford followed by several $\langle0|$. Any reasonable reading of "Pauli postselection" as a
linear map on vectors (the output is a vector, so partial traces are excluded) is of these forms.
Intermediate vectors are nonzero because the output is. Starting value: $\nu(|T\rangle^{\otimes n})\le n$
trivially, and since every step is non-increasing the position of ancillas in the circuit does not
matter. So part (1) of the Statement holds. Checked.

### Step 2: Lemma N2, support structure -- Correct

(i) $\lambda X^aZ^b\mapsto a$ is a homomorphism (products of Paulis add the $a$'s); first isomorphism
theorem gives $|G|=|X(G)|\,|G_Z|$, and $X(G)$ is a linear subspace.
(ii) $\lambda Z^b\psi=\psi$ means $\lambda(-1)^{b\cdot x}=1$ on $\mathrm{supp}\,\psi\ne\emptyset$, so $\lambda=\pm1$; two
signs for one $b$ put $-I$ in $G$. So $b\mapsto s_b$ is a function on a subspace $V_Z$, with
$|G_Z|=|V_Z|$, and $s_{b+b'}=s_bs_{b'}$ because $Z^bZ^{b'}=Z^{b+b'}$ with no phase. Hence
$A=\{x:(-1)^{b\cdot x}=s_b\ \forall b\in V_Z\}$ is cut out by $\dim V_Z$ independent affine equations,
is nonempty (contains the support), and has codimension exactly $\dim V_Z$.
(iii) $(X^aZ^b\psi)(x)=(-1)^{b\cdot(x+a)}\psi(x+a)$, so $\psi(x)=\lambda(-1)^{b\cdot(x+a)}\psi(x+a)$ and
$|\psi(x)|=|\psi(x+a)|$: the support is invariant under $X(G)$. Checked.

### Step 3: part (2) of the Statement -- Correct

Pick $x\in\mathrm{supp}\,\psi$. Then $x+X(G)\subseteq\mathrm{supp}\,\psi\subseteq B(K,r)$, an affine subspace in the ball,
so $\dim X(G)\le r$ by Lemma C1 of S42088. I re-proved C1: an information set $I$ of $V$ makes
$x_0+V\to\mathbb F_2^I$ bijective, so some point has $x_I=\mathbf 1$ and weight $\ge\dim V$. The affine
hull of the support lies in $A$, so $\dim V_Z=\mathrm{codim}\,A\le c$. Then
$\nu=K-\dim X(G)-\dim V_Z\ge K-r-c$. Checked. Sharpness is not claimed and not needed.

Sanity check against an example: the ball indicator $\sum_{|x|\le t}|x\rangle$ has $X(G)=0$ (a translate
of the ball containing $0$ and all $e_i$ is the ball only for $a=0$) and $V_Z=0$, so $\nu=K$, consistent
with $K-t-0$. The $W$-state computation in 02 item 2 ($\nu(W_K)=K-1$, $K\ge3$) is also consistent
with part (2): $r=1$ and the affine hull of $\{e_i\}$ is $\{x:\sum x_i=1\}$, $c=1$, so $\nu\ge K-2$.

### Step 4: part (3) -- Correct

Projection bound (Theorem (2) of 01). Information set $I$ of $U$, $|I|=K-c$; the projection
$U\to\mathbb F_2^I$ is a bijection and $|x_I|\le|x|$, so $U\cap L_w$ injects into $B(K-c,w)$. Checked.

Reduction from sums to one summand (02 item 3). $\mathrm{supp}\,\psi\subseteq\bigcup_j\mathrm{supp}\,\psi_j$, so some
$j=j(K)$ has $|D_j|\ge R^{-1}2^{-\varepsilon K-o(K)}|L_t|=2^{-\varepsilon K-o(K)}|L_t|$ with $D_j=\mathrm{supp}\,\psi_j\cap L_t$,
because $\log_2R=o(K)$. This $\psi_j$ is nonzero and has $\nu(\psi_j)\le n_K$ by part (1). The rest is
the single-output argument applied to $\psi_j$, with $c=c_j$ the codimension of its affine hull $U_j$.

Asymptotics of the layer. $t=t_K=\lfloor\alpha\lfloor\theta K\rfloor\rfloor$ satisfies $\rho K-\alpha-1\le t\le\rho K$,
so $t/K\to\rho$ and $|L_t|=\binom Kt\ge2^{Kh(t/K)}/(K+1)=2^{h(\rho)K-o(K)}$.

Case $c>K-2t$. $|D_j|\le|U_j|=2^{K-c}<2^{2t}\le2^{2\rho K}=2^{0.39472K}$, against
$|D_j|\ge2^{(h(\rho)-\varepsilon)K-o(K)}$. Contradiction for large $K$ iff $h(\rho)-\varepsilon>2\rho$, i.e.
$\varepsilon<0.71662-0.39472=0.32190$; the hypothesis $\varepsilon<0.3$ suffices. Since $\varepsilon$ is fixed, the
contradiction holds for all large $K$ in the index set. Checked.

Case $c\le K-2t$. Then $t\le(K-c)/2$, so $\binom{K-c}i\le\binom{K-c}t$ for $i\le t$ and
$|B(K-c,t)|\le(t+1)\binom{K-c}t$. Telescoping, $\binom{K-c}t/\binom Kt=\prod_{i=0}^{c-1}\frac{K-i-t}{K-i}$
(each ratio $\binom{K-i-1}t/\binom{K-i}t=(K-i-t)/(K-i)$, checked), and $\frac{K-i-t}{K-i}=1-\frac t{K-i}\le1-\frac tK$.
So $2^{-\varepsilon K-o(K)}\binom Kt\le|D_j|\le(t+1)(1-t/K)^c\binom Kt$, i.e.
$c\log_2\frac K{K-t}\le\varepsilon K+o(K)+\log_2(t+1)=\varepsilon K+o(K)$. As $t/K\to\rho>0$ the factor tends to
$\log_2\frac1{1-\rho}>0$, so $c\le\varepsilon K/\log_2\frac1{1-\rho}+o(K)$ ($\varepsilon$ fixed). Checked.

Conclusion. Part (2) with $r=t\le\rho K$: $\tau K+o(K)\ge n_K\ge\nu(\psi_j)\ge K-t-c\ge
(1-\rho-\varepsilon/\log_2\frac1{1-\rho})K-o(K)$. Dividing by $K$ and letting $K\to\infty$ along the
index set gives the claimed bound on $\tau$. Checked. Note that the density hypothesis is only used
on the single layer $L_{t_K}$, and only for the densest summand; nothing else of S42084 is used.

### Step 5: numerics, recomputed by hand -- Correct

- $\rho=0.46010\cdot0.42895=0.46\cdot0.42895+0.0001\cdot0.42895=0.197317+0.000042895=0.197359895$.
- $1-\rho=0.802640105$.
- $\ln(1-\rho)=\ln0.8+\ln(1.00330013)=-0.22314355+0.00329470=-0.21984885$; divided by
  $\ln2=0.69314718$ gives $0.3171748$, matching $\log_2\frac1{1-\rho}=0.3171748508$.
- $1/0.3171748508$: $3.15\cdot0.31717485=0.99910078$, remainder $0.00089922/0.31717485=0.0028351$,
  so $3.152835$. Matches.
- $h(\rho)$: $\ln\rho=\ln0.2+\ln0.986799475=-1.60943791-0.01328842=-1.62272633$, so
  $\log_2\frac1\rho=2.3410992$; $h=0.197359895\cdot2.3410992+0.802640105\cdot0.31717485
  =0.46203909+0.25457726=0.71661635$. Matches $0.71662$. And $2\rho=0.39471979\le0.3948$.
- The card's $0.802640-3.152835\,\varepsilon$ is $1-\rho$ and $1/\log_2\frac1{1-\rho}$ rounded correctly.
- Not part of the Statement, but checked: 02 item 1, $0.02298134/0.014=1.641524$,
  $71.428571-3.152835=68.275736$, $(1.641524-0.802640)/68.275736=0.0122867$, i.e. $0.012287$.

### Summary

Every step of parts (1), (2), (3) checks out; no counterexample found. Editorial points, none of
which affects correctness:
1. The card's `proofs` field lists only `README.md#01-nullity-bound`, but part (3) of the Statement (sums)
   is proved only by combining 01 with `README.md#02-sums-and-scope` item 3; 01's Theorem (3) is stated
   for a single output. Suggest adding 02 to `proofs`.
2. Part (3) should say it concerns a family indexed by an infinite set of $K$ (all $o(K)$ terms,
   $R$, $n_K$ and the circuits depend on $K$; $\tau,\varepsilon$ fixed). The proof covers that reading.
3. In N1(c) the parenthetical about $\lambda Z_m$ is superfluous; the kernel bound follows from
   putting the phase in $P$.
4. 02 item 3 writes "a summand on $n\le\tau K$ copies"; the Statement allows $\tau K+o(K)$, which
   the argument absorbs into $o(K)$.

Verdict: Correct
