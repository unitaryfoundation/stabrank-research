# Route 2 (round 21): breaking the $n/2$ cap for $D^n_2$

Labels: **Proved** / **Sketch** / **Conjecture** / **False**. Pure reasoning; all checks by hand.

## Plan
1. Re-derive the Bell-pair identity and the $\gamma$-drift; ask whether $\chi(D^m_2+\gamma\delta_0)$ depends on $\gamma$ in a way that makes the adversary pay (direction (a)).
2. Make the adversary explicit: is there an actual decomposition for which *every* Lemma A$^+$ step can be answered by a Bell-pair projection? If the cap is only against the *proof method* we need a precise "adversary state class" closed under the moves.
3. Direction (c): use $x_n=1$ slice ($W_{n-1}$, rank $\lceil (n-1)/2\rceil$) together with $x_n=0$.
4. Direction (b)/(d): multi-kill with a weighted potential; aim for a precise cap theorem if no gain.
5. Summary.

## 1. Normal form and the exact one-qubit slice formula

Conventions: $W_{(a,b)}=i^{a\cdot b}X^aZ^b$ (Hermitian), $(W_{(a,b)}\psi)(x)=i^{a\cdot b}(-1)^{b\cdot(x+a)}\psi(x+a)$ (P4 of round 3-W). For a stabilizer state $s$ write $L_s$ for its Lagrangian, $A_s=\{a:(a,b)\in L_s\}$ (X-part), $B_s=\{b:(0,b)\in L_s\}$ (Z-part), so $B_s=A_s^\perp$.

**Lemma 1.1 (even terms; Proved).** In every optimal decomposition $D^n_2=\sum_{j\le r}c_js_j$, every $s_j$ is supported on the even-weight subspace, i.e. $+Z_{[n]}\in\mathrm{Stab}(s_j)$; hence $A_{s_j}\subseteq\{a:\lvert a\rvert\text{ even}\}$ and $\mathbf 1\in B_{s_j}$.

*Proof.* Let $\Pi_E=\tfrac12(1+Z_{[n]})$. $\Pi_ED^n_2=D^n_2$, so $D^n_2=\sum c_j\Pi_Es_j$, and each $\Pi_Es_j$ is a stabilizer state or $0$; by optimality none is $0$ and we may replace $s_j$ by $\Pi_Es_j$ (normalised). Terms that were not already even-supported get replaced, so WLOG all are. (Equivalently: if some $s_j$ had $P=W_{(a,b)}\in\mathrm{Stab}(s_j)$ with $\lvert a\rvert$ odd, then $\Pi_E\Pi_{-P}D^n_2=\tfrac12D^n_2$ because $PD^n_2$ is odd-supported, so Lemma A$^+$ would give $\chi(D^n_2)\ge1+\chi(D^n_2)$.) $\square$

Consequence: multiplying $P$ by $Z_{[n]}$ never changes $\Pi_{-P}D^n_2$ (since $Z_{[n]}D^n_2=D^n_2$); the prover's real freedom for a term $s$ is $L_s/\langle(0,\mathbf 1)\rangle$.

**Lemma 1.2 (slice formula; Proved).** Let $\psi$ be any vector on $n$ qubits, $P=\tau W_{(a,b)}$ ($\tau=\pm1$), $a\ne0$, and $i\in\mathrm{supp}(a)$. Then
$$\chi(\Pi_{-P}\psi)\ \ge\ \chi\big(\psi\vert_{x_i=0}-(P\psi)\vert_{x_i=0}\big),$$
with equality. For $\psi=D^n_2$ the right side is, on the coordinates $[n]\setminus i$,
$$\Phi_{P,i}\ =\ D^{n-1}_2\ -\ \sum_{j\ne i}\theta_j\,\delta_{a'+e_j},\qquad a'=a+e_i\ (\lvert a'\rvert=\lvert a\rvert-1),\quad \theta_j=\tau\,i^{a\cdot b}(-1)^{b_i+b_j},$$
where $a'+e_j$ is read in $\mathbb F_2^{[n]\setminus i}$ (so $j=k$ gives $\delta_0$ when $a'=e_k$).

*Proof.* $\ge$: restriction to $x_i=0$ is stabilizer-preserving (P2), and $\Pi_{-P}\psi=\tfrac12(\psi-P\psi)$. $\le$: the map $v\mapsto(1-P)(\lvert0\rangle_i\otimes v)$ is stabilizer-preserving (tensor, then Pauli projection) and inverts the slice on the $-1$ eigenspace of $P$, because $P$ flips $x_i$. Formula: for $x=(y,0_i)$, $(P D^n_2)(x)=\tau i^{a\cdot b}(-1)^{b\cdot(x+a)}D^n_2(x+a)$, and $x+a$ has $i$-coordinate $1$, so $D^n_2(x+a)=1$ iff $x+a=e_i+e_j$, i.e. $x=a'+e_j$; then $b\cdot(x+a)=b_i+b_j$. $\square$

So **one Pauli projection costs exactly one qubit** and adds a signed radius-1 sphere around $a'$ (with $\lvert a'\rvert$ odd by Lemma 1.1). All loss in the Bell-pair move comes from what happens to this sphere, not from the projection. For $\lvert a\rvert=2$, $a=e_i+e_k$: the sphere is $\{0\}\cup\{e_k+e_j\}$, so
$$\Phi_{P,i}=D^{[n]\setminus\{i,k\}}_2-\theta_k\delta_0+\sum_{j\ne i,k}(1-\theta_j)\,\delta_{e_k+e_j},$$
i.e. **$D^{n-1}_2$ with the star of $k$ reweighted by $1-\theta_j$** and a unit $\delta_0$. The Bell move is the case $\theta_j\equiv1$ (star deleted: then restrict $x_k=0$, total cost $2$).

## 2. Cancellation calculus for weight-2 moves (Lemma A$^+$ freedom)

Fix a term $s$ (even, by Lemma 1.1) and $a=e_i+e_k\in A_s$. The Paulis of $\mathrm{Stab}(s)$ with X-part $a$ are $P_c=\tau_0\lambda_cW_{(a,b_0)}Z^c$, $c\in B_s$, where $\tau_0W_{(a,b_0)}s=s$ and $Z^cs=\lambda_cs$, $\lambda_c=(-1)^{\lambda(c)}$ with $\lambda$ **linear** on $B_s$ ($Z^cZ^{c'}=Z^{c+c'}$ exactly) and $\lambda(\mathbf 1)=0$. Each $P_c$ fixes $s$, so $\Pi_{-P_c}$ kills $s$.

**Lemma 2.1 (Proved).** With $\theta_j(c)$ the coefficients of Lemma 1.2 for $P_c$:
$$\theta_j(c)=\theta_j(0)\,(-1)^{\ell(c)+c_j}\quad(j\ne i,k),\qquad \theta_k(c)=\theta_k(0)(-1)^{\lambda(c)},\qquad \ell(c):=\lambda(c)+c_i,$$
and $\ell$ is linear on $B_s$ with $\ell(\mathbf 1)=1$.

*Proof.* $(P_c\psi)(x)=\tau_0\lambda_c\,i^{a\cdot b_0}(-1)^{b_0\cdot(x+a)}(Z^c\psi)(x+a)$ and $(Z^c\psi)(y)=(-1)^{c\cdot y}\psi(y)$; at $x+a=e_i+e_j$ the extra factor is $\lambda_c(-1)^{c_i+c_j}$, and $c_i=c_k$ because $c\perp a$. $\ell(\mathbf 1)=0+1$. $\square$

(Check: $c=\mathbf 1$ leaves all $\theta$ unchanged, as it must since $Z_{[n]}D^n_2=D^n_2$.)

**Corollary 2.2 (imaginary case; Proved).** $a\cdot b_0$ (integer) $\equiv(b_0)_i+(b_0)_k$ is independent of the choice in the coset. If it is odd, all $\theta_j\in\{\pm i\}$ and every star weight $1-\theta_j\in\{1\pm i\}$ is nonzero: **no cancellation at all**, $\Phi$ is $D^{n-1}_2$ with the star of $k$ multiplied termwise by $1\pm i$.

**Real case.** Write $\theta_j(0)=(-1)^{z_j}$ on $R=[n]\setminus\{i,k\}$; edge $kj$ dies iff $\theta_j=1$. Put $V=\{(c+\ell(c)\mathbf 1)\vert_R:c\in B_s\}\le\mathbb F_2^R$. The number of dead star edges for $P_c$ is $\#\{j\in R:z_j+v_j=0\}=d_H(z+\mathbf 1_R,\,v)$ with $v=(c+\ell(c)\mathbf 1)\vert_R$, so

**Lemma 2.3 (Proved).** $\min_c\#\{\text{dead edges}\}=d_H(z+\mathbf 1_R,V)\le\mathrm{codim}_{\mathbb F_2^R}V\le\dim A_s$.

*Proof.* The first equality is the display. A coset of a subspace of codimension $\kappa$ is within distance $\kappa$ of every point (complete a basis of $V$ by $\kappa$ unit vectors). The linear map $c\mapsto(c+\ell(c)\mathbf 1)\vert_R$ on $B_s$ ($\dim=n-\dim A_s$) has kernel inside $\{c:c\vert_R\in\{0,\mathbf 1_R\}\}\cap B_s$, which has dimension $\le2$; so $\dim V\ge n-\dim A_s-2$ and $\mathrm{codim}\le\dim A_s$. $\square$

**Proposition 2.4 (the Bell term is not an adversary for Lemma A$^+$; Proved).** Let $s=\beta_{12}\otimes\lvert v\rangle$ with $\beta$ a two-qubit maximally entangled stabilizer state (so $\dim A_s=1$, $A_s=\langle e_1+e_2\rangle$). Then some $P\in\mathrm{Stab}(s)$ gives $\Phi_{P,1}$ = $D^{n-1}_2$ with the star of vertex $2$ reweighted by nonzero coefficients except at most one edge.

*Proof.* If $\beta$ has a $Y$-type stabilizer ($a\cdot b_0$ odd) use Cor. 2.2. Otherwise $\beta\in\{\lvert00\rangle\pm\lvert11\rangle,\lvert01\rangle\pm\lvert10\rangle\}$ up to phase; $B_s=\{c:c_1=c_2\}$, $\lambda(c)=c_R\cdot v+\epsilon c_1$ with $\epsilon=0$ for $\lvert00\rangle\pm\lvert11\rangle$ and $\epsilon=1$ for $\lvert01\rangle\pm\lvert10\rangle$. So $\ell(c)=c_R\cdot v+(1+\epsilon)c_1$. If $\epsilon=0$, $c_1$ is free and independent of $c_R$, so $V=\mathbb F_2^R$: zero dead edges. If $\epsilon=1$ then $\lvert v\rvert$ is odd (evenness), $\ell=c_R\cdot v$ and $V=\{c+(c\cdot v)\mathbf 1\}=v^\perp$ (it lies in $v^\perp$ as $(c+(c\cdot v)\mathbf 1)\cdot v=(c\cdot v)(1+\lvert v\rvert)=0$, and has codimension $1$): at most one dead edge. $\square$

Explicitly, for $s=\tfrac1{\sqrt2}(\lvert00\rangle+\lvert11\rangle)\lvert0^{n-2}\rangle$ and $P=X_1X_2Z_3\cdots Z_n$ (hand check via Lemma 1.2: $\theta_2=+1$, $\theta_j=-1$ for $j\ge3$):
$$\chi(\Pi_{-P}D^n_2)=\chi\Big(D^{n-1}_2-\delta_0+\sum_{j\ge3}\delta_{e_2+e_j}\Big),$$
the star of $2$ **doubled**, not deleted; whereas $P=X_1X_2$ (the brief's move) deletes it. So the Bell identity caps Lemma A (where $Q$ is adversarial), **not** Lemma A$^+$. What it does show is that the unweighted family $\{D^m_2+\gamma\delta_0\}$ is not a closed induction class for A$^+$: the prover's good move leaves the family and lands in vertex-weighted states.

## 3. The true adversary for Lemma A$^+$: matched terms

Lemma 2.3 says cancellation is bounded by $\dim A_s$, so an adversarial term needs a large X-part. The extreme case:

**Definition.** $n=2d$, pairs $f_p=e_{2p-1}+e_{2p}$. For a symmetric $S\in\mathbb F_2^{d\times d}$ let $s_S$ be a stabilizer state with $A_s=\langle f_1,\dots,f_d\rangle$, $B_s=A_s^\perp=\{c:c_{2q-1}=c_{2q}\ \forall q\}$ and, for each $p$, a stabilizer element with X-part $f_p$ and Z-part $b^{(p)}$ satisfying $b^{(p)}_{2q-1}+b^{(p)}_{2q}=S_{pq}$. (Isotropy $\iff$ $S$ symmetric; it exists.) Take $S=J-I$ (zero diagonal, ones off it): the **matched adversary**. Concretely it is, up to local Cliffords, $\lvert\Phi^+\rangle^{\otimes d}$ on the pairs followed by $CZ$ between one qubit of every two pairs.

**Proposition 3.1 (Proved).** For the matched adversary $s=s_{J-I}$:
1. The only weight-2 vectors of $A_s$ are the $f_p$. For $a=f_p$ the integer $a\cdot b^{(p)}$ is even (diagonal $0$), so we are in the real case, and **every** $P\in\mathrm{Stab}(s)$ with X-part $f_p$ kills exactly one endpoint's edge from each other pair: $\Phi_{P,i}$ is $K_{n-2}$ (weights $1$) plus the vertex $k$ joined with weight $2$ to a transversal $H$ of the other $d-1$ pairs and with weight $0$ to the complementary transversal.
2. For $\lvert a\rvert=2t\ge4$ the sphere of Lemma 1.2 contains $\ge n-2t$ points of weight $2t\ge4$; to return to the radius-2 ball one must restrict a coordinate $u\in a'$, which leaves $D^{n-2}_2$ plus one point $a'+e_u$ of weight $2t-2$. For $t=2$ that point is an edge with weight $1-\theta_u\in\{0,2\}$.
3. Z-type elements $Z^c$, $c\in B_s$ ($c$ a union of pairs $C$), give $W_C\otimes W_{\bar C}$ or $D^C_2\otimes\delta_0+\delta_0\otimes D^{\bar C}_2$ according to the character.

*Proof.* (1) A sum of distinct $f_p$ has weight $2\cdot\#$. In Lemma 2.1 with $i=2p-1,k=2p$: $\theta_j(0)=\pm(-1)^{b^{(p)}_j}$ is opposite on the two coordinates of each pair $q\ne p$ (since $S_{pq}=1$), and every $v=(c+\ell(c)\mathbf 1)\vert_R$ is constant on pairs ($c\in B_s$), so $z+v$ has exactly one zero on each pair $q\ne p$, for every $c$. (2) is Lemma 1.2 with $\lvert a'\rvert=2t-1$: sphere points $a'+e_j$ have weight $2t-2$ ($j\in a'$) or $2t$ ($j\notin a'$), and restricting $x_u=0$, $u\in a'$, kills all sphere points except $a'+e_u$. (3) $\Pi_{\mp Z^c}$ restricts to $\{c\cdot x=1\}$ or $\{c\cdot x=0\}$; a weight-2 string has $c\cdot x=1$ iff it has one endpoint in $C$. $\square$

So against this term the prover's options are: (i) a half-star state on $n-1$ qubits, (ii) $D^{n-2}_2$ plus one point, (iii) $W_C\otimes W_{\bar C}$ with $C$ a union of pairs (this is the REPORT's "reduces to $\chi(W_{n/2}\otimes W_{n/2})$" and is capped at $\approx n/2$ by what is known about $\gamma$).

**Theorem 3.2 (clique-class cap; Proved).** Call a lower-bound argument *clique-inductive* if it proves $\chi(\psi)\ge f(m)$ for all $\psi$ in the class $\mathcal K_m$ of radius-2 states (arbitrary $\delta_0$, $\delta_{e_i}$ coefficients) whose edge graph is the complete graph $K_m$, by: Lemma A$^+$ in frame $L_Z$ on one term, then any sequence of coordinate restrictions and cost-free contractions landing in $\mathcal K_{m'}$, then $f(m)\ge1+f(m')$. If every non-basis term of the decomposition is a matched adversary (possibly with different pairings), then $m'\le m-2$ for every available move, so such an argument proves at most $f(m)\le\lceil m/2\rceil+O(1)$.

*Proof.* By Prop. 3.1 every X-move yields a state whose edge graph on $m-1$ vertices misses $\ge d-1\ge1$ edges at $k$ (case i) or requires a further restriction (case ii); after the slice the edge graph has clique number $m-2$ ($k$ is non-adjacent to one vertex of every other pair). Restriction or contraction against a stabilizer state $\lambda$ on a qubit set $U$ outputs, at a weight-2 point $y$ of the remaining qubits, $\sum_{x_U}\overline{\lambda(x_U)}\psi(x_U,y)=\overline{\lambda(0)}\psi(0,y)$ (only $x_U=0$ stays in the radius-2 ball), and $0$ at weight $\ge3$; so the new edge graph is contained in the induced subgraph on $[m-1]\setminus U$. Hence the largest reachable complete class is $\mathcal K_{m-2}$ (drop $k$). Z-moves give bipartite edge graphs. $\square$

(The pairing argument needs $m$ even; odd $m$ adds one unpaired qubit, which changes only the $O(1)$.) The cap is now located precisely: **the loss is the vertex $k$ that keeps half its star.** Any argument beating $n/2$ must assign positive value to half-connected vertices.

**Remark 3.3 (parity view of the half-star; Proved).** The slice $\Phi$ of Prop. 3.1(1) is even, so by the CNOT-to-$x_k$ reduction $\chi(\Phi)=\chi(D^{n-2}_2+2W_H+c\delta_0)$ ($c$ a unit, $W_H=\sum_{j\in H}\delta_{e_j}$, $\lvert H\rvert=d-1$), while $\chi(D^{n-1}_2)=\chi(D^{n-2}_2+W_{[n-2]})$. So in the class $\mathcal P_m:=\{D^m_2+W_u+\gamma\delta_0:u\in\mathbb C^m,\gamma\in\mathbb C\}$ the matched move goes $\mathcal P_{n-1}\to\mathcal P_{n-2}$: **cost one**. The trouble is only that $\mathcal P$ is not closed: the next move on a $\mathcal P$-state creates a *second* special vertex (the parity qubit is the first). Note also $\chi(D^m_2+W_u+\gamma\delta_0)\ge\chi(D^m_2+\gamma\delta_0)$ (apply $\Pi_{+Z_{[m]}}$, which kills the odd part $W_u$), so one special vertex is always free to discard, which is the $n/2$ bound again.

## 4. Global counterweight: shared Z-groups force quadratic rank

**Lemma 4.1 (sector lemma; Proved).** Let $C\le\mathbb F_2^n$ and suppose every term of a decomposition $D^n_2=\sum_jc_js_j$ is an eigenvector of every $Z^c$, $c\in C$. Then $r\ge\sum_\sigma\chi(D_\sigma)\ge\#\{Hx:\lvert x\rvert=2\}$, where $H$ is a check matrix with row space $C$ and $D_\sigma$ is the restriction of $D^n_2$ to the syndrome class $\sigma$.

*Proof.* Each $s_j$ is supported in one syndrome class; the projection onto class $\sigma$ is stabilizer-preserving and maps $D^n_2$ to $D_\sigma$ and each term to itself or $0$. $\square$

**Corollary 4.2 (Proved).** If all non-basis terms of a decomposition are matched terms for one common pairing, then $r\ge\binom d2+1=\Theta(n^2)$. (For the pairing code $C=\langle f_p\rangle$: syndromes of weight-2 strings are $0$ and $\epsilon_p+\epsilon_q$, $\binom d2+1$ classes; basis terms are eigenvectors of every $Z^c$ too.)

So the matched adversary of Section 3 only survives if **different terms use different pairings**, and then no common Z-group exists. Lemma 4.1 with mixed groups degrades to the fibre-counting bound $\sum_\sigma\chi(D_\sigma)\le\sum_j2^{\dim C-\dim(C\cap B_{s_j})}$, which is useless as soon as the pairings of the terms are in general position with $C$ (for two perfect matchings $\pi,\pi'$, $\dim(C_\pi\cap C_{\pi'})$ is the number of cycles of $\pi\cup\pi'$), exactly as the $2$-design cap (Thm B2 of the paper) predicts. Direction (a) of the brief ("the adversary cannot keep the Bell structure for all terms simultaneously") is therefore **true for a common pairing and empty for varying pairings**, as far as sector counting goes.

## 5. What a slope-$(1/2+\epsilon)$ proof must look like

**5.1 The $\gamma$-drift is worthless (Proved).** $\lvert\chi(\psi+\gamma\delta_0)-\chi(\psi+\gamma'\delta_0)\rvert\le1$ for all $\gamma,\gamma'$, so any potential that tracks $\gamma$ along a chain of moves gains at most $1$ in total. (Direction (a) of the brief, the $\delta_0$ part: closed.)

**5.2 Multi-kill does not change the accounting (Proved).** A code projection $\Pi^M_\varepsilon$ whose isotropic $M$ has X-part of dimension $j$ is, by $j$ applications of Lemma 1.2 (choose $i_1,\dots,i_j$ as pivots of an echelon basis of the X-part), equivalent to a state on $n-j$ qubits: $D^{n-j}_2$ plus $j$ superposed sphere perturbations. So killing $j$ terms at once costs exactly $j$ slice-qubits plus perturbation damage, the same as $j$ single kills. Nothing is gained per qubit; everything is decided by the perturbation damage. (The description-length barrier allows up to $\approx2$ kills per qubit, so slope $1$ is not excluded by any known barrier.)

**5.3 The potential inequality.** Let the induction class be states $\psi$ whose edge graph contains a core $K_c$ with unit weights plus $t$ *special* vertices, each with $\ge c/3$ nonzero edges into the core (arbitrary weights elsewhere). A potential $\Phi=\alpha c+\beta t$ supports a Lemma A$^+$ induction against the matched move (core $-2$, specials $+1$, one term killed) iff $\Delta\Phi=-2\alpha+\beta\ge-1$, i.e. $2\alpha-\beta\le1$ (the potential may drop by at most $1$ per kill; *corrected in Part II*: the first version had the inequality reversed). The good Bell move of Prop. 2.4 has the same shape (vertex $2$ keeps a full star but with weight $2$, which is not unit, so it becomes a special: core $-2$, specials $+1$). With $\alpha=\tfrac12+\epsilon$, $\beta=2\epsilon$ both moves have $\Delta\Phi=-1$ exactly, and if every move satisfied $\Delta\Phi\ge-1$ then $\chi(D^n_2)\ge\Phi=(\tfrac12+\epsilon)n$ would follow.

**Conjecture HS (half-star lemma).** There are $\epsilon>0$, $C_0$ such that for every such $\psi$ with $t\le c$:
$$\chi(\psi)\ \ge\ \big(\tfrac12+\epsilon\big)c+2\epsilon t-C_0 .$$
At $t=0$, $\psi=D^c_2+(\text{radius-1 part})$ and HS is the target $\chi(D^c_2)\ge(\tfrac12+\epsilon)c-C_0$. HS is **consistent with every adversary found here** (Bell: Prop. 2.4; matched: Prop. 3.1 gives $\Delta\Phi=-2\alpha+\beta=-1$), and it is exactly what Theorem 3.2 says is needed: specials must carry positive weight $\beta$.

What is missing for a proof of HS by the same induction (Sketch of the obstacle, not a proof): (i) the cancellation calculus of Section 2 on a *weighted* star: contracting $i$ into $k$ gives $\beta_{kj}-\theta_j\beta_{ij}$, so special stars can be cancelled by later moves when a later term's $\theta$-pattern matches the ratio pattern $\beta_{kj}/\beta_{ij}$ (for unit ratios this is the same coset problem as Lemma 2.3, for ratios outside $\{\pm1,\pm i\}$ it never cancels — the generic-weights mechanism of round 4-D Thm 3); (ii) a term whose $A_s$ has no weight-2 vectors inside the core (Prop. 3.1(2)-type moves) costs two core vertices and creates no special, so $\Delta\Phi=-2\alpha<-1$. **This is fatal, not easy** (the first version said the opposite because of the reversed inequality); see §8, the GHZ$_4$ adversary; (iii) Z-moves (Prop. 3.1(3)) are never needed by the prover, since every non-basis term has an X-move. So the whole difficulty is (i): **a later move may cancel an earlier special's half-star**, and one needs a charging argument showing each term can cancel $O(1)$ specials' worth of $\beta$ on average, or a choice of move within $\mathrm{Stab}(s)$ that protects them. Lemma 2.3's coset freedom ($\dim V\ge n-\dim A_s-2$) is the resource: protecting $t$ specials imposes $\le t$ extra parity constraints on the choice of $c\in B_s$... but matched terms have $\dim A_s=n/2$, so only $\approx n/2$ free bits remain, and with $t$ up to $n/4$ specials the count is tight up to constants. I could not close this.

**Remark 5.3' (two versions of HS).** If the core is allowed arbitrary nonzero weights (class $\mathcal K_c$ of Thm 3.2), the good Bell move of Prop. 2.4 stays inside the core class at cost one ($\mathcal K_n\to\mathcal K_{n-1}$ up to the $\le1$ dead edge), so Bell terms are *beaten* and only half-star (matched-type) terms force specials. But then HS at $t=0$ asserts $\min_{\psi\in\mathcal K_c}\chi(\psi)\ge(\tfrac12+\epsilon)c-C_0$, a statement about **all** weightings of $K_c$; the only known bound is $\lceil(c-1)/2\rceil$ (the $\Delta/2$ bound of R3), and whether some weighting of $K_c$ has rank $\approx c/2$ is open (**Question Q1**; for $c\le6$ the unit weighting already has $\chi=\lceil(c-1)/2\rceil$, so small cases do not decide it). If Q1 has a positive answer (a weighted $K_c$ family of rank $c/2+O(1)$), then weighted-core induction is capped at $c/2$ **by an honest state**, and only the unit-core version of HS can work. This is the cleanest test to run next (by hand or by the D1 solver): is there a weighted $K_7$ state of stabilizer rank $3$?

**5.4 Direction (c) (Proved, small).** Let $r^{(i)}_1$ be the number of terms supported in $\{x_i=1\}$. Restricting to $x_i=0$ kills them and gives $D^{n-1}_2$, so $r\ge\chi(D^{n-1}_2)+\max_ir^{(i)}_1$. Hence in a counterexample to slope $1$ no term fixes a coordinate to $1$; terms fixing $x_i=0$ are killed only by $\Pi_{-Z_i}$, which lands in $W_{n-1}$ (useless), and the two slices together give nothing beyond Lemma 1.2 because the slice formula already *is* the combination of both slices ($\Pi_{-P}$ glues $x_i=0$ to $x_i=1$ by the Pauli $P$).

## Summary

No bound beyond $\lceil(n-1)/2\rceil$ was proved. The $n/2$ cap has been located exactly and shown to be weaker than stated.

**Proved.**
1. (Lemma 1.1) WLOG all terms are even; stabilizers with odd X-part never occur.
2. (Lemma 1.2, slice formula) $\chi(\Pi_{-P}D^n_2)=\chi\big(D^{n-1}_2-\sum_j\theta_j\delta_{a'+e_j}\big)$ exactly. A projection costs **one** qubit, and all further loss comes from a signed radius-1 sphere around $a'$. For $\lvert a\rvert=2$ this reweights one star by $1-\theta_j$.
3. (Lemmas 2.1, 2.3, Cor. 2.2) Cancellation calculus for Lemma A$^+$. Over $P\in\mathrm{Stab}(s)$ the dead-edge sets form a coset of a subspace $V$ of codimension $\le\dim A_s$, so the minimum number of dead edges is at most $\dim A_s$. Y-type pairs never cancel.
4. (Prop. 2.4) The Bell-pair identity caps Lemma A, **not** Lemma A$^+$. For a Bell term, some $P\in\mathrm{Stab}(s)$ doubles the star instead of deleting it (at most one edge dies), e.g. $P=X_1X_2Z_3\cdots Z_n$.
5. (Prop. 3.1, Thm 3.2) The true adversary is the matched term ($\lvert\Phi^+\rangle^{\otimes n/2}$ with $CZ$ between all pairs, $S=J-I$). Every one of its X-moves leaves a vertex with only half its star, so every *clique-inductive* argument (induction class = complete edge graph, any weights) is capped at $n/2+O(1)$. This is the precise form of the cap.
6. (Lemma 4.1, Cor. 4.2) If all terms share one pairing, then $r\ge\binom{n/2}2+1$. The adversary must use varying pairings, and then sector counting collapses to fibre counting (2-design cap).
7. (5.1, 5.2) The $\gamma$-drift is worth at most $1$ in total. Multi-kill code projections cost exactly $j$ qubits for $j$ kills, so they gain nothing per qubit.

**Conjecture HS** (half-star lemma, 5.3): $\chi\ge(\tfrac12+\epsilon)c+2\epsilon t-C_0$ for a unit-weight core $K_c$ plus $t$ special vertices with $\ge c/3$ core edges each. It is consistent with every adversary found here, and it would give $\chi(D^n_2)\ge(\tfrac12+\epsilon)n$. The obstruction to proving it is that later moves can cancel earlier specials' stars (weighted version of Lemma 2.3). A charging or protection argument is needed. The coset freedom is tight up to constants against matched terms.

**Question Q1** (Remark 5.3'): does some weighting of $K_c$ have $\chi\approx c/2$? Concretely: is there a weighted $K_7$ of rank $3$? A yes caps all weighted-core inductions by an honest state. A no supports the weighted HS, which beats Bell terms outright.

**Most promising next step:** decide Q1 at $c=7,8$ (small computation, outside this round's rules), then attempt HS with the unit core via a charging argument on the cancellation cosets.

---

# Part II (after Q1 was answered: route 5, `13-weighted-rank3.md` Thm 4.1, no weighted $K_7$ of rank $3$)

Task: prove weighted HS, or a weighted induction giving $\chi\ge(\tfrac12+\epsilon)n$ for an explicit $\epsilon$, with Thm 4.1 as base; say exactly what is needed.

## 6. Base cases alone cannot move the slope

**Observation 6.1 (Proved).** Any induction whose step is $f(m)\ge1+f(m-2)$ (one kill, two vertices) gives $f(m)\ge m/2+(\text{base constant})$, whatever the base. So Thm 4.1 can at best improve the additive constant.

Even that is not free. On the weighted complete class, a Lemma A step with $\lvert a\rvert=4$ costs up to **three** vertices, not two, by hand check. Lemma 1.2 with $i\in a$ leaves a triangle $a'$ plus weight-4 points. After restricting $x_p=0$ ($p\in a'$), the surviving point is the edge $a\setminus\{i,p\}$, with new weight $\beta_{a\setminus ip}-\theta_p\beta_{ip}$ (the complementary pair). If $b\vert_a\in\{0000,1111\}$ and the sign is adversarial, this weight cancels for all three matchings of $a$. So a second restriction is needed. This is the "$1,2,2,3$" of R3.

Hence the naive Lemma A induction on the weighted complete class proves only about $n/3$ plus the base. The known $\lceil(n-1)/2\rceil$ comes from restriction to $W_{n-1}$, not from this induction. I therefore do **not** claim $\chi(D^n_2)\ge\lceil(n+1)/2\rceil$.

**Caveat on $\delta_0$.** The slices of Lemma 1.2 create a $\delta_0$ term, and Thm 4.1 is stated for states supported on $\Lambda_2$. With $\gamma\delta_0$ allowed it gives only $\ge3$, unless extended (need (N0) in §8). The radius-1 part $\sum\alpha_i\delta_{e_i}$ is harmless: $\Pi_{+Z_{[n]}}$ removes it.

So the slope needs either (A) a step costing fewer than two vertices per kill on average (weighted HS), or (B) a **superadditivity** statement that turns a finite base value $\chi(D^s)>s/2+O(1)$ into a slope. I pursue both and state exactly what each needs.

## 7. Route (B): direct sums

For states $A$ on qubits $C$ and $B$ on qubits $Q$ (disjoint) put $A\oplus B:=A\otimes\delta_0^Q+\delta_0^C\otimes B$ (values add at the common point $0$).

**Lemma 7.1 (Proved).** For every partition $[n]=C\sqcup Q$: $\chi(D^n_2)\ge\chi(D^C_2\oplus D^Q_2)$. More generally for a weighted radius-2 state $\psi$, $\chi(\psi)\ge\chi(\psi_C\oplus\psi_Q)$, where $\psi_C$ is the restriction to $\{x_Q=0\}$ (it keeps $\delta_0$, $\delta_{e_i}$ for $i\in C$ and edges inside $C$) and $\psi_Q$ keeps only the edges inside $Q$.

*Proof.* Apply the Z-type projection onto $\{\lvert x_Q\rvert\text{ even}\}$. A point of weight $\le2$ with $\lvert x_Q\rvert$ even is $0$, an $e_i$ with $i\in C$, or an edge inside $C$ or inside $Q$. $\square$

**Lemma 7.2 (locality of moves under $\oplus$; Proved).** Let $P=\tau X^{a}Z^{b}$ with $0\ne a$ supported in $C$ and $i\in\mathrm{supp}\,a$. Then the slice of $\Pi_{-P}(A\oplus B)$ at $x_i=0$ equals $A'\oplus B$, where $A'$ is the slice of $\Pi_{-P_C}A$ and $P_C=\tau X^aZ^{b_C}$. The same holds with $C,Q$ exchanged. Moreover, if **no** term of a decomposition of $A\oplus B$ has a stabilizer with nonzero X-part inside $C$ or inside $Q$, then $r\ge\max(\lvert\mathrm{supp}A\setminus0\rvert,\lvert\mathrm{supp}B\setminus0\rvert)$.

*Proof.* In Lemma 1.2 the translated points are $x+a$ with $x_i+a_i=1$, so only the $A$-part (on $\{x_Q=0\}$) is translated, and the Z-signs $(-1)^{b\cdot(x+a)}$ see only $b_C$. For the last claim: if $A_s\cap\mathbb F_2^C=0$ then each fibre of $\mathrm{supp}\,s$ over a fixed $x_Q$ is a single point, so each term meets $\{x_Q=0\}$ in at most one point. Restricting to $x_Q=0$ gives $A+B(0)\delta_0$, so $r\ge\lvert\mathrm{supp}A\setminus0\rvert$; symmetrically for $B$. $\square$

**Proposition 7.3 ($\oplus$ is additive for projection certificates; Proved).** Define the halved Lemma-A certificate by $L_{1/2}(\psi):=\min\big(\tfrac12\lvert\mathrm{supp}\,\psi\setminus0\rvert,\ 1+\min_{P,i}L_{1/2}(\text{slice of }\Pi_{-P}\psi)\big)$, the minimum over all $P$ with nonzero X-part. Then $\chi(A\oplus B)\ge L_{1/2}(A)+L_{1/2}(B)$.

*Proof.* Lemma A applied to $A\oplus B$, with Lemma 7.2. Either some term has a local X-element, and we recurse on $A'\oplus B$ or $A\oplus B'$ at cost one kill; or $r\ge\max(s_A,s_B)\ge\tfrac12(s_A+s_B)$. Unrolling along any sequence of $t_A$ moves on $A$ and $t_B$ moves on $B$ gives $t_A+t_B+\tfrac12(s_{A_t}+s_{B_t})\ge L_{1/2}(A)+L_{1/2}(B)$. $\square$

This is useless for the slope: every projection certificate of $D^s$ is itself capped near $s/2$ (Thm 3.2, Obs. 6.1). Additivity would need the **true** ranks of the blocks:

**Conjecture DS($\kappa$).** $\chi(D^a_2\oplus D^b_2)\ge\chi(D^a_2)+\chi(D^b_2)-\kappa$ for all $a,b$.

Tight small cases (hand checks):
- $\kappa\ge1$ is necessary. $D^3_2=\mathbf 1_{\mathrm{Even}_3}-\delta_0$, so $D^3\oplus D^3=\mathbf 1_{E}\otimes\delta_0+\delta_0\otimes\mathbf 1_E-2\delta_0$ has rank $\le3=2+2-1$.
- $D^2\oplus D^2=\lvert1100\rangle+\lvert0011\rangle$ has rank $1=1+1-1$.
- The loss mechanism in both is the shared $\delta_0$ plus one cross-merge.

I have neither a proof nor a counterexample for $\kappa=1$ on Dicke blocks. For general blocks, $\kappa$ may need to be larger (W-type blocks with $\delta_0$ shifts, e.g. $g_a\oplus(W_b-\delta_0)=W_{a+b}$, if $\chi(W_b-\delta_0)=b/2+1$ for even $b$; not verified).

**Theorem 7.4 (conditional; Proved from DS).** DS($\kappa$) together with Lemma 7.1 gives $\chi(D^n_2)\ge\chi(D^{n-s}_2)+\chi(D^s_2)-\kappa$, hence $\chi(D^n_2)\ge\lfloor n/s\rfloor(\chi(D^s_2)-\kappa)$. So:
- With $\kappa=1$, the slope exceeds $\tfrac12$ iff some $s$ has $\chi(D^s_2)\ge\lfloor s/2\rfloor+2$. The first candidates are $\chi(D^7_2)\ge5$ (slope $4/7$, $\epsilon=1/14$), $\chi(D^8_2)\ge6$ (slope $5/8$), $\chi(D^9_2)\ge6$ (slope $5/9$). The best constructions ($6,7,8$) satisfy these, so if they are optimal, DS(1) gives slope $\ge5/8$.
- With $\kappa=0$, Thm 4.1 alone gives slope $4/7$. But $\kappa=0$ is false at $a=b=3$.
- The weighted version (Lemma 7.1 is weight-free) needs the same inequalities for $\min_{\text{weights}}\chi(\text{weighted }K_s)$. Thm 4.1 gives $4$ at $s=7$, which is enough only with $\kappa=0$.

**Link to route 1:** under DS(1), $\chi(D^7_2)\ge5$ would already give $\chi(D^n_2)\ge\tfrac47n-O(1)$.

## 8. Route (A) is blocked: the GHZ$_4$ adversary

**Proposition 8.1 (Proved).** Let $Q=\{1,2,3,4\}$ and $s=\tfrac1{\sqrt2}(\lvert0000\rangle+\lvert1111\rangle)_Q\otimes\lvert0^{n-4}\rangle$ (even, so admissible by Lemma 1.1). Then:
1. $A_s=\langle\mathbf 1_Q\rangle$. Every $P\in\mathrm{Stab}(s)$ with nonzero X-part has $a=\mathbf 1_Q$, and $B_s=\{c:\lvert c\cap Q\rvert\text{ even}\}$.
2. For $i=1$ (any $i\in Q$ is symmetric), the slice of $\Pi_{-P}D^n_2$ is
$$\Omega=D^{n-1}_2-\sum_{j\in\{2,3,4\}}\theta_j\,\delta_{\{2,3,4\}\setminus j}-\sum_{j\ge5}\theta_j\,\delta_{\{2,3,4,j\}},$$
namely $D^{n-1}_2$ with the triangle on $\{2,3,4\}$ reweighted (edge opposite $j$ gets $1-\theta_j$), plus the $n-4$ weight-4 points $\{2,3,4,j\}$ with unit coefficients $-\theta_j$.
3. Suppose restrictions and contractions (against stabilizer states on subsets $U$) turn $\Omega$ into a state supported in weight $\le2$. Then either $U$ meets $\{2,3,4\}$, or $U\supseteq\{5,\dots,n\}$, or the output is $0$ on all edges. In the first case (the only useful one) the output is at best $D^{n-2}_2$ plus one reweighted edge, with weight in $\{0,2,1\pm i\}$ for $a\cdot b$ even or odd.
4. Every Z-type $P\in\mathrm{Stab}(s)$ has $Ps=+s$, so it restricts $D^n_2$ to $\{c\cdot x=1\}$, giving $W_S\otimes W_{\bar S}$ with $S=\mathrm{supp}\,c$.

*Proof.* (1) $s$ is GHZ on $Q$ times a basis state. (2) is Lemma 1.2: $\psi\vert_{x_1=1}=\sum_{j\ne1}\delta_{e_j}$ is translated by $a'=e_2+e_3+e_4$, and $D^n_2(e_1)=0$, so there is no centre term. (3) Contraction against $\lambda$ on $U$ outputs $\sum_{x_U}\overline{\lambda(x_U)}\Omega(x_U,y)$. If $U\cap\{2,3,4\}=\emptyset$ and $j\notin U$, the point $y=\{2,3,4,j\}\setminus U$ has weight $\ge4-\lvert U\cap\{j\}\rvert\ge3$, and its value is $\overline{\lambda(0)}(-\theta_j)$. This is nonzero unless $\lambda(0)=0$, and $\lambda(0)=0$ kills every edge value $\overline{\lambda(0)}\Omega(0,y)$. If $U\ni p\in\{2,3,4\}$, then $p$ is gone, and the weight-4 points vanish only if $\lambda(x_p=1,\cdot)$ contributes nothing to them, which is restriction $x_p=0$ on that coordinate. What remains is the edge $\{2,3,4\}\setminus p$ with weight $1-\theta_p$. (4) GHZ has $Z_uZ_v=+1$, and the $\lvert0\rangle$'s have $Z_j=+1$. $\square$

**Theorem 8.2 (radius-2 inductions are capped at slope $1/2$; Proved for potentials, Sketch for the full method).** Let $\Phi$ be any potential on radius-2 states satisfying:
- (a) $\Phi$ does not increase when one edge weight is changed within $\{0,2,1\pm i\}$ times its old value;
- (a') $\Phi$ does not increase under restrictions and contractions (true of $\chi$ and of every potential used so far);
- (b) $\Phi$ is used in an induction of the form: Lemma A$^+$ on one term, then the slice, then restrictions or contractions back into radius-2, with $\Phi(\text{next})\ge\Phi(\psi)-1$.

If $\Phi(D^n_2)\ge\Phi(D^{n-2}_2)+1+\eta$ for some $\eta>0$, then the induction step fails at a GHZ$_4$ term. Hence any such induction proves at most $\Phi(D^n_2)\le\Phi(D^{n-2}_2)+1$, i.e. slope $\tfrac12$.

*Proof.* By Prop. 8.1(3) every next state reachable from the X-moves is a restriction or contraction of "$D^{n-2}_2$ plus one tweaked edge". By (a) its potential is $\le\Phi(D^{n-2}_2)$ up to the tweak, and further restrictions do not help the prover. Z-moves give $W_S\otimes W_{\bar S}$. For these, a potential with $\Phi(W_S\otimes W_{\bar S})\ge\Phi(D^n_2)-1$ would itself be a lower bound of slope $>\tfrac12$ for $\gamma(a,b)$, which no known method provides (fibre-counting and 2-design caps). The Sketch part is exactly this last point: I do not prove that no radius-2 potential exceeds $n/2$ on $W\otimes W$. $\square$

The same holds for the HS potential of §5.3: GHZ$_4$ moves give $\Delta\Phi=-2\alpha$ (or $-3\alpha+\beta$ if the leftover edge cancels and a vertex is demoted), which is $<-1$ for $\alpha>\tfrac12$. So **weighted HS cannot be proved by a radius-2 induction**, whatever the weights, and Thm 4.1 cannot rescue it: it acts only at the base.

**What the induction would need (precise list).**
- **(N1, shifted-W lemma):** a lower bound for the non-radius-2 slice $\Omega$ of Prop. 8.1(2) that loses only one vertex, e.g. $\chi(\Omega)\ge\chi(D^{n-2}_2)+1+\eta$, or a class containing both $D^m_2$ and "$D^m_2$ plus a translated weighted $W$" ($X^{a'}W_\theta$, $\lvert a'\rvert=3$) with a potential dropping by $\le1$ per kill. By hand: $\Omega$ restricted to odd parity on $\{2,3,4\}$ is $\lvert W_3\rangle\otimes W_R+\lvert111\rangle\otimes W_{\theta,R}$, which after CNOTs is $(\lvert00\rangle+\lvert01\rangle+\lvert10\rangle)W_R+\lvert11\rangle W_{\theta,R}$. For $\theta\equiv1$ this is $\lvert{+}{+}\rangle\otimes W_R$, so the parity sectors alone do not give (N1); it has to use the interaction of the $D$ part with the shifted $W$.
- **(N2, durability of half-stars):** the §5.3 charging statement against matched terms.
- **(N0):** Thm 4.1 with $\gamma\delta_0$ allowed (affects constants only).
- **Alternatively (route B):** DS(1) plus $\chi(D^s_2)\ge\lfloor s/2\rfloor+2$ for one $s$ (e.g. $\chi(D^7_2)\ge5$). No $\sigma(3)$-type bound is needed for route B. For route A, $\sigma$-bounds only enter base cases and cannot change the slope.

## Summary 2

**No $\epsilon>0$ was obtained.** Weighted HS cannot be proved by any radius-2 induction. Part I had an inequality reversed; with the sign fixed, a new adversary blocks it.

**Proved (Part II):**
1. **Base cases only shift constants (Obs. 6.1).** Thm 4.1 of route 5 cannot change the slope of a one-kill-per-two-vertices induction. The naive weighted-core Lemma A induction pays up to $3$ vertices per kill ($\lvert a\rvert=4$ moves whose leftover edge cancels), so I withdraw any claim of $\lceil(n+1)/2\rceil$. Thm 4.1 as stated also excludes $\delta_0$, which the slices create (N0).
2. **Direct sums (Lemmas 7.1, 7.2, Prop. 7.3).**
   - $\chi(D^n_2)\ge\chi(D^C_2\oplus D^Q_2)$ for every partition (parity projection).
   - Local Pauli moves commute with $\oplus$.
   - $\oplus$ is exactly additive for halved projection certificates. This is useless in itself, since those certificates are capped.
3. **Conditional slope (Thm 7.4).** Conjecture DS($\kappa$) is $\chi(D^a\oplus D^b)\ge\chi(D^a)+\chi(D^b)-\kappa$. It implies $\chi(D^n_2)\ge\lfloor n/s\rfloor(\chi(D^s_2)-\kappa)$.
   - $\kappa\ge1$ is necessary: $D^3\oplus D^3$ has rank $3$.
   - With DS(1): $\chi(D^7_2)\ge5$ gives $\epsilon=1/14$; $\chi(D^8_2)\ge6$ gives slope $5/8$.
   - If the known constructions are optimal, DS(1) gives slope $\ge5/8$.
   - DS(0) with Thm 4.1 would give $4/7$, but DS(0) is false.
4. **The GHZ$_4$ adversary (Prop. 8.1, Thm 8.2).** Take the term $\mathrm{GHZ}_Q\otimes\lvert0\rangle$ with $\lvert Q\rvert=4$.
   - Its only X-move leaves $n-4$ weight-4 points.
   - Returning to radius $\le2$ by restrictions or contractions costs a second vertex. The result is $D^{n-2}_2$ plus one tweaked edge, with no special created.
   - Its Z-moves give $W_S\otimes W_{\bar S}$.
   - So every radius-2 potential induction (monotone under restriction and edge tweaks) has slope $\le1/2$ unless it proves slope $>1/2$ for $W\otimes W$ directly. This kills route (A) / weighted HS as an induction; HS itself is still open as a statement.

**Corrections to Part I.**
- §5.3's inequality should read $2\alpha-\beta\le1$.
- "HS is consistent with every adversary" is false: GHZ$_4$ breaks the induction.
- The Summary's list stands otherwise.

**What a proof of $\epsilon>0$ needs (exactly one of):**
- (B) DS(1) plus one finite value $\chi(D^s_2)\ge\lfloor s/2\rfloor+2$. Route 1's $\chi(D^7_2)\ge5$ would suffice.
- (A') A non-radius-2 induction class containing "$D^m_2+X^{a'}W_\theta$" (shifted-W lemma N1), together with N2 (half-star durability) for matched terms.
- A slope $>1/2$ for $\gamma(m,m)$ (route 3), which bypasses everything.

