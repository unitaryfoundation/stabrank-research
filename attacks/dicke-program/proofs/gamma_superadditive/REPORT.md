# Superadditive lower bounds for $\gamma(a,b)$: the three routes

Date: 2026-10-04. Private. Scope: the three routes of the brief toward a lower bound on $\gamma(a,b) = \chi(W_a \otimes W_b)$ that grows faster than $\lceil a/2 \rceil + \lceil b/2 \rceil - 1$, checked against the complete lists at $(3,3)$, $(3,4)$, and $(4,4)$.

## 0. Summary

Nothing superadditive is proved, and the report shows why the three routes cannot give it in the forms proposed.

Proved.

- Lemma 1 (one-row projection step). A Pauli projection whose $X$-part is $e_p + e_q$ on one side, followed by the restriction of the single coordinate $x_p = 0$, maps $\psi_{a,b}$ to a weighted layer vector on $K_{a-1,b}$ from which the edges $\{q\} \times J_-$ are deleted, where $J_-$ is an explicit cancellation set. This replaces the two-row loss of the additive induction by one row plus $|J_-|$ edges. Lemma 2 identifies the part of $J_-$ forced by the annihilated term: the columns at which the term's layer matrix has equal entries in rows $p$ and $q$. Lemma 3 is the analogous step for $X$-part $e_p + e_q + f_{p'} + f_{q'}$ (one row, one column, at most one further edge). All three identities are verified exactly, in both operator conventions, at every cell up to $(5,5)$, and Lemma 1 is verified on every type-A Pauli of every orbit representative of the complete lists.
- Proposition 4 (star floor). After a projection with nonzero $X$-part, any return to a layer vector by $Z$-type projections or coordinate restrictions deletes at least $\min(a,b)$ layer points, at least $b$ when the $X$-part lies in $L$. So within this operation class a kill never costs a bounded number of edges, and Lemma 1 is the cheapest step.
- Proposition 5 (route 2 is linear). If every optimal decomposition at all cells with $a, b \geq a_0$ has a projection of type (L) or (R) with drop at least $d$, then $\gamma(a,b) \geq \lceil a/2 \rceil + \lceil b/2 \rceil - 1 + (d - 1) \max(0, \lceil (\min(a,b) - a_0 + 1)/2 \rceil)$, and nothing more follows. With $d = 2$ and $a_0 = 4$ this is $\gamma(m,m) \geq 3m/2 - 3$: the drop-$2$ hypothesis of route 2 can improve the additive constant and cannot give superadditivity.

Refuted.

- Route 3 (layer-matrix rank) is refuted by Theorem 1, item 3 of Note 6c: the layer restrictions $M_s$ of stabilizer states include the all-ones matrix itself ($s = u_{a,1} \otimes u_{b,1}$) and span every matrix, so no function of the layer restrictions bounds the number of terms. On the complete lists every term has layer rank at most $2$ (Section 5), so the rank hypothesis of the route is true there and carries no information.
- Route 1 in its strong form (a kill deleting a bounded number of edges) is refuted for single-Pauli kills followed by at most two coordinate restrictions: at $(3,3)$ both optimal decompositions lose $6$ of $9$ edges under every such kill, and at $(4,4)$ there are $112$ optimal decompositions, all with four terms of dimension $6$, under which every such kill loses $8$ of $16$ edges. Proposition 4 extends the floor to arbitrary $Z$-type cleaning.
- The route-2 hypothesis "some side has drop at least $2$" fails at $(3,4)$ on $192$ of the $11{,}208$ optimal decompositions (drop $1$ on both sides), so its restriction to $a, b \geq 4$ is necessary, and its only support is the single cell $(4,4)$.

Open.

- Whether every optimal decomposition at $a, b \geq 4$ has a projection annihilating two terms (true at $(4,4)$, where the annihilating projections are never cheap in the sense of Lemma 1).
- Whether the weighted ranks $\chi(W_3^{w} \otimes W_4)$ with $w = (1/2, 1/2, 1)$ and the variants with weights $(1 \pm i)/2$ on one row equal $4$. If so, Lemma 1 proves what the $(4,4)$ list shows: no type-A Pauli of any optimal decomposition at $(4,4)$ has $J_- = \emptyset$.
- The quadratic question itself, which by Proposition 5 and the star floor needs $\Theta(b)$ annihilated terms per two rows, that is, $c$-separability (Section 3 of the paper), and not a better single-kill step.

## 1. Notation

Notation is that of Section 2.5 and Appendix "Proofs for Section second layer" of `writeup/dicke-proxy/paper/main.tex`. $L = \{1, \dots, a\}$, $R = \{a+1, \dots, a+b\}$, $n = a + b$, $e_i$ and $f_j$ are the unit strings, $\Lambda$ is the set of the $ab$ strings $e_i + f_j$, and $\psi_{a,b} = \sum_{i,j} |e_i + f_j\rangle$ is its indicator, $\gamma(a,b) = \chi(\psi_{a,b})$. A string $x$ is $(x_L, x_R)$. For $u, z \in \mathbb{F}_2^n$ write $Q_{u,z} = i^{u \cdot z} X^u Z^z$, the Hermitian Pauli operator with $X$-part $u$ and $Z$-part $z$, acting by $X^u Z^z |x\rangle = (-1)^{z \cdot x} |x + u\rangle$, so that
$$(Q_{u,z}\phi)(y) = i^{u \cdot z} (-1)^{z \cdot (y + u)} \phi(y + u).$$
$\Pi^{\epsilon}_{Q} = (\mathbb{1} + \epsilon Q)/2$. The Lagrangian $\mathcal{L}_s$ of a stabilizer state $s$ is the set of $(u,z)$ with $Q_{u,z} s = \pm s$; $D_s$ is its projection to the $X$-parts, the direction space of $\operatorname{supp} s$. By the symmetry lemma (Lemma `lem:symmetry` of the paper) every term $s$ of every optimal decomposition of $\psi_{a,b}$ satisfies $Z_L s = -s$ and $Z_R s = -s$, hence every $u \in D_s$ has $|u_L|$ and $|u_R|$ even.

For a bipartite graph $G$ with edge set $E \subseteq L \times R$ let $\mathcal{W}(G)$ be the set of vectors $\phi = \sum_{(i,j) \in E} \alpha_{ij} |e_i + f_j\rangle$ with every $\alpha_{ij} \neq 0$, and $\tilde\gamma(G) = \min \{\chi(\phi) : \phi \in \mathcal{W}(G)\}$; write $\tilde\gamma(a,b) = \tilde\gamma(K_{a,b}) \leq \gamma(a,b)$. Theorem `thm:wproduct`, item 1 of the paper gives $\tilde\gamma(a,b) \geq \lceil a/2 \rceil + \lceil b/2 \rceil - 1$, and the symmetry lemma applies to every $\phi \in \mathcal{W}(G)$, since $Z_L \phi = -\phi$ and $Z_R \phi = -\phi$ for every layer vector. The exact values $\gamma(3,4) = \gamma(4,4) = 4$ are for the all-ones weights only; the weighted values $\tilde\gamma(3,4)$, $\tilde\gamma(4,4)$ are not known.

The drop of $(u, z, \epsilon)$ on a decomposition $T$ is $|T| - \dim \operatorname{span}\{\Pi^\epsilon_{Q_{u,z}} s : s \in T\}$, of type (L) when $|u_L| \geq 2$ and (R) when $|u_R| \geq 2$ (Definition 1 of `proofs/quadratic_weight2.tex`); the drop cap is $\gamma(a,b) - \gamma(a-2,b)$ for type (L) (Proposition 1 of `proofs/separability_3b/REPORT.md`).

## 2. Route 1: the product version of projection separation

The additive induction kills one term with a projection whose $X$-part has two coordinates $p, q$ on one side and restricts $x_p = x_q = 0$, which deletes the two stars of $p$ and $q$ (Note 6b, Lemma 3; Proposition 1 there shows that for $Q = X_p X_q$ with $\epsilon = -1$ the two-vertex cost is exact). The brief asks for a kill that deletes a bounded number of edges. The cheapest kill is the following.

### Lemma 1 (one-row projection step)

Let $G$ be a bipartite graph on $L \sqcup R$, $\phi = \sum_{(i,j) \in E(G)} \alpha_{ij} |e_i + f_j\rangle \in \mathcal{W}(G)$, with $\alpha_{ij} = 0$ off $E(G)$. Let $p \neq q$ in $L$, $u = e_p + e_q$, $z \in \mathbb{F}_2^n$, $Q = Q_{u,z}$, $\epsilon \in \{\pm 1\}$, and for $j \in R$ put
$$\kappa_j = \epsilon\, i^{u \cdot z} (-1)^{z_p + z_j} \in \{\pm 1, \pm i\},$$
where $z_p$ and $z_j$ are the coordinates of $z$ at $e_p$ and at $f_j$. Then the restriction of $\Pi^\epsilon_Q \phi$ to $x_p = 0$ is the layer vector $\phi'$ on $(L \setminus \{p\}) \sqcup R$ with
$$\phi'(e_i + f_j) = \frac{\alpha_{ij}}{2} \quad (i \notin \{p, q\}), \qquad \phi'(e_q + f_j) = \frac{\alpha_{qj} + \kappa_j \alpha_{pj}}{2},$$
and no other nonzero entries. Consequently $\chi(\phi') \leq \chi(\Pi^\epsilon_Q \phi)$, and if $T$ is a decomposition of $\phi$ containing a term $s$ with $Q s = -\epsilon s$, then $\chi(\phi') \leq |T| - 1$.

For $\phi = \psi_{a,b}$: with $J_- = \{j \in R : \kappa_j = -1\}$,
$$\phi' = \frac{1}{2}\, \psi_{L \setminus \{p,q\},\, R} + \sum_{j \in R \setminus J_-} \frac{1 + \kappa_j}{2}\, |e_q + f_j\rangle ,$$
a vector of $\mathcal{W}(G')$ for $G' = K_{a-1,b}$ minus the edges $\{q\} \times J_-$. If $u \cdot z = z_p + z_q$ is odd then $\kappa_j \in \{\pm i\}$ and $J_- = \emptyset$; if it is even then $J_- = \{j : (-1)^{z_j} = -\epsilon (-1)^{z_p}\}$. Hence, whenever some term $s$ of an optimal decomposition of $\psi_{a,b}$ has $(e_p + e_q, z) \in \mathcal{L}_s$ (with $u_R = 0$),
$$\gamma(a,b) \geq 1 + \tilde\gamma(G') \geq 1 + \max\bigl( \tilde\gamma(a-2, b),\ \tilde\gamma(a-1, b - |J_-|) \bigr).$$

Proof. For $y \in \mathbb{F}_2^n$,
$$(\Pi^\epsilon_Q \phi)(y) = \frac{1}{2}\Bigl( \phi(y) + \epsilon\, i^{u \cdot z} (-1)^{z \cdot (y + u)} \phi(y + u) \Bigr).$$
Let $y_p = 0$. The first term is $\alpha_{ij}/2$ at $y = e_i + f_j$ with $i \neq p$ and $0$ at every other such $y$. If the second term is nonzero then $y + u = e_i + f_j$ for some edge $(i,j)$, so $y = e_i + e_p + e_q + f_j$, and $y_p = 0$ forces $i = p$ and $y = e_q + f_j$; there the second term equals $\epsilon\, i^{u \cdot z} (-1)^{z \cdot (e_p + f_j)} \alpha_{pj}/2 = \kappa_j \alpha_{pj}/2$. So the restriction has the stated entries and no off-layer support. The restriction of a layer vector to $x_p = 0$ keeps the strings $e_i + f_j$ with $i \neq p$ and deletes the qubit $p$, which identifies the result with a layer vector on $(L \setminus \{p\}) \sqcup R$. Projections and restrictions do not increase $\chi$ (Lemma `lem:projections` of the paper), and if $Q s = -\epsilon s$ then $\Pi^\epsilon_Q s = 0$, so $\Pi^\epsilon_Q \phi = \sum_{t \in T,\, t \neq s} c_t \Pi^\epsilon_Q t$ lies in the span of $|T| - 1$ vectors that are stabilizer states or zero. For $\psi_{a,b}$ all $\alpha_{ij} = 1$, and $(1 + \kappa_j)/2$ vanishes exactly when $\kappa_j = -1$; when $u \cdot z$ is odd $\kappa_j$ is imaginary. The last display: $\phi' \in \mathcal{W}(G')$ gives the first inequality; restricting $\phi'$ to $x_q = 0$ gives $\frac12 \psi_{a-2,b}$, and restricting it to $x_j = 0$ for $j \in J_-$ gives an element of $\mathcal{W}(K_{a-1, b - |J_-|})$. $\square$

The weights of $\phi'$ are $1/2$ on $a - 2$ rows and $(1 + \kappa_j)/2 \in \{1, (1 \pm i)/2\}$ on the row $q$. They are not all equal, so the exact all-ones values cannot be substituted for $\tilde\gamma$ in the last display; the induction lives in the weighted class, as the induction of Theorem `thm:wproduct`, item 1 already does.

### Lemma 2 (the cancellations forced by the annihilated term)

In the setting of Lemma 1 let $s$ be a stabilizer state with $Q s = -\epsilon s$. For every $j \in R$ with $e_p + f_j \in \operatorname{supp} s$, also $e_q + f_j \in \operatorname{supp} s$ and
$$s(e_q + f_j) = -\kappa_j\, s(e_p + f_j).$$
Hence, for $\phi = \psi_{a,b}$,
$$J_- \supseteq J_-^{\mathrm{fix}}(s; p, q) = \{ j \in R : e_p + f_j \in \operatorname{supp} s,\ s(e_p + f_j) = s(e_q + f_j) \},$$
a set that depends on $s$, $p$, $q$ only: for every $(u, z) \in \mathcal{L}_s$ with $u = e_p + e_q$ and every sign $\epsilon$ with $Q_{u,z} s = -\epsilon s$, the columns of $J_-^{\mathrm{fix}}$ are cancelled. In particular $J_- = \emptyset$ (the case $u \cdot z$ odd) forces $s(e_q + f_j) \neq s(e_p + f_j)$ at every column of the layer block of $s$ containing $p$ and $q$, and if the layer matrix $M_s$ has equal rows $p$ and $q$ on a block of $k$ columns, every kill of $s$ through $e_p + e_q$ costs at least $b + k$ edges.

Proof. Evaluate $Q s = -\epsilon s$ at $y = e_q + f_j$: $(Qs)(e_q + f_j) = i^{u \cdot z} (-1)^{z \cdot (e_p + f_j)} s(e_p + f_j) = \epsilon \kappa_j\, s(e_p + f_j)$, so $-\epsilon\, s(e_q + f_j) = \epsilon \kappa_j\, s(e_p + f_j)$. Both sides are nonzero when $e_p + f_j \in \operatorname{supp} s$, which gives the membership and the ratio. Then $\kappa_j = -1$ exactly when the two entries are equal. $\square$

The elements of $\mathcal{L}_s$ with $X$-part $u$ form a coset of $\{(0, z') : z' \in D_s^{\perp}\}$, and replacing $z$ by $z + z'$ multiplies $\kappa_j$ by $(-1)^{z' \cdot (x_0 + e_p + f_j)}$ for any $x_0 \in \operatorname{supp} s$ (the eigenvalue of $Z^{z'}$ on $s$ times the change of $(-1)^{z_p + z_j}$). For $j \in J_-^{\mathrm{fix}}$ this factor is $1$, as $x_0 + e_p + f_j \in D_s$; for the other $j$ it can be $-1$, but not independently for several $j$. The least $|J_-|$ over the coset is therefore a coset distance, at least $|J_-^{\mathrm{fix}}|$; on the lists it exceeds $|J_-^{\mathrm{fix}}|$ on a large minority of the type-A classes (Section 4).

Two examples. For the term $\frac12 u_{3,1} \otimes u_{3,1}$ of the decompositions of $\psi_{3,3}$ (Equation `eq:w3w3` of the paper) rows $p, q$ of $M_s$ are equal on all three columns, so $J_- = R$ and the one-row step degenerates to the two-row step; this is what the list shows (Section 4). For the pairing term $(|e_p\rangle + |e_q\rangle) \otimes (|f_{p'}\rangle + |f_{q'}\rangle)$, $J_-^{\mathrm{fix}} = \{p', q'\}$, and $J_- = \{p', q'\}$ is attained.

### Lemma 3 (the $(2,2)$ step)

With $\phi \in \mathcal{W}(G)$ as in Lemma 1, let $p \neq q$ in $L$, $p' \neq q'$ in $R$, $u = e_p + e_q + f_{p'} + f_{q'}$, $Q = Q_{u,z}$, and $\kappa = \epsilon\, i^{u \cdot z} (-1)^{z \cdot (e_p + f_{p'})}$. The restriction of $\Pi^\epsilon_Q \phi$ to $x_p = x_{p'} = 0$ is the layer vector on $(L \setminus \{p\}) \sqcup (R \setminus \{p'\})$ with entries $\alpha_{ij}/2$ at every $(i,j)$ except $(q, q')$, where the entry is $(\alpha_{qq'} + \kappa\, \alpha_{pp'})/2$. For $\psi_{a,b}$ the result lies in $\mathcal{W}(K_{a-1,b-1})$ when $\kappa \neq -1$ and in $\mathcal{W}(K_{a-1,b-1} - \{(q,q')\})$ when $\kappa = -1$, and a term $s$ with $Q s = -\epsilon s$ in an optimal decomposition gives $\gamma(a,b) \geq 1 + \tilde\gamma(K_{a-1,b-1} - \{(q,q')\})$.

Proof. As in Lemma 1, a nonzero second term at $y$ with $y_p = y_{p'} = 0$ needs $y = e_i + f_j + u$ with $y_p = 0$, forcing $i = p$, and $y_{p'} = 0$, forcing $j = p'$; so $y = e_q + f_{q'}$ and the second term there is $\epsilon\, i^{u \cdot z} (-1)^{z \cdot (e_p + f_{p'})} \alpha_{pp'}/2$. $\square$

The costs of the three cheap shapes on $\psi_{a,b}$ are therefore $b + |J_-|$ for $X$-part $(e_p + e_q, 0)$, $a + |J_-|$ for $(0, f_p + f_q)$, and $a + b - 1 + [\kappa = -1]$ for $(e_p + e_q, f_{p'} + f_{q'})$. For every other shape the floor below is $\min(a,b)$ and the additive step costs two stars.

### Proposition 4 (star floor)

Let $a, b \geq 3$, let $u \neq 0$ have $|u_L|$ and $|u_R|$ even, $Q = Q_{u,z}$, $\epsilon \in \{\pm 1\}$, and let $\Pi_1, \dots, \Pi_k$ be projectors of the form $\Pi^{\epsilon_l}_{Z^{z_l}}$ (coordinate restrictions are the case $z_l = e_c$ or $f_c$ followed by the deletion of the qubit). Suppose $\phi' = \Pi_k \cdots \Pi_1 \Pi^\epsilon_Q \psi_{a,b}$ is nonzero and supported in $\Lambda$. Then $\phi'$ vanishes at no fewer than $\min(a,b)$ points of $\Lambda$; at no fewer than $b$ when $u_R = 0$, and at no fewer than $a$ when $u_L = 0$. The value $b$ is attained by Lemma 1 when $J_- = \emptyset$.

Proof. The $\Pi_l$ are diagonal, so $\phi' = \frac12 \mathbf{1}_K (\psi_{a,b} + \epsilon Q \psi_{a,b})$ with $K = \{ y : (-1)^{z_l \cdot y} = \epsilon_l \text{ for all } l \}$. The vector $Q \psi_{a,b}$ has unimodular amplitudes exactly on $\Lambda + u$. Let $J = (\Lambda + u) \setminus \Lambda$. Since $\phi'$ is supported in $\Lambda$ and $\psi_{a,b}$ vanishes on $J$, $K \cap J = \emptyset$.

Case 1: $z_l \cdot u = 0$ for all $l$. Then $y \in K$ if and only if $y + u \in K$, so every $x \in \Lambda$ with $x + u \in J$ lies outside $K$ and $\phi'(x) = 0$. A point $x = e_i + f_j$ has $x + u \in \Lambda$ only if $|e_i + u_L| = 1$ and $|f_j + u_R| = 1$, that is, only if $|u_L| = 2$ and $i \in \operatorname{supp} u_L$, or $u_L = 0$, and likewise on $R$. The number of $x \in \Lambda$ with $x + u \in \Lambda$ is thus $2b$ when $u = (e_p + e_q, 0)$, $2a$ when $u = (0, f_p + f_q)$, $4$ when $|u_L| = |u_R| = 2$, and $0$ otherwise. The number of vanishing layer points is at least $ab - 2b = (a - 2) b \geq b$ in the first case, $(b-2) a \geq a$ in the second, $ab - 4 \geq \min(a,b)$ in the third ($a, b \geq 3$), and $ab$ otherwise.

Case 2: some $z = z_l$ has $z \cdot u = 1$. If $z_L$ were constant on $\operatorname{supp} u_L$ and $z_R$ constant on $\operatorname{supp} u_R$ then $z \cdot u$ would be a sum of multiples of the even numbers $|u_L|$ and $|u_R|$; so $z_L$ is not constant on $\operatorname{supp} u_L$ or $z_R$ is not constant on $\operatorname{supp} u_R$, and when $u_R = 0$ the first alternative holds. The projector $\Pi_l$ deletes the layer points $F = \{ e_i + f_j : (-1)^{z_i + z_j} = -\epsilon_l \}$. With $w_L = |\{ i \in L : z_i = 1 \}|$ and $w_R$ likewise, $|F| = w_L (b - w_R) + (a - w_L) w_R$ if $\epsilon_l = 1$ and $|F| = w_L w_R + (a - w_L)(b - w_R)$ if $\epsilon_l = -1$. Each is affine in $w_R$ for fixed $w_L$, so is minimized at $w_R \in \{0, b\}$, where the values are $w_L b$ and $(a - w_L) b$. If $z_L$ is not constant on $\operatorname{supp} u_L$ then $1 \leq w_L \leq a - 1$ and $|F| \geq b$; symmetrically, if $z_R$ is not constant on $\operatorname{supp} u_R$ then $|F| \geq a$. The points of $F$ lie outside $K$, so $\phi'$ vanishes on them. $\square$

Consequences. A single kill followed by $Z$-type cleaning always costs a star, so an induction that removes one term per step and returns to a layer vector by such cleaning takes at most about $a + b$ steps before the graph is empty; it can prove at most a linear bound, and the two-star cost forced at $(3,3)$ by Lemma 2 shows that even the one-star cost is not always available. The brief's product version in the strong sense (bounded edges per kill) is impossible in this operation class. Cleaning by further $X$-type projections or by Clifford unitaries is not covered by Proposition 4; the CNOT-and-restrict variants examined by hand (compressing $u_L$ to one coordinate, then restricting it, or restricting the complementary value) reproduce the costs of Lemmas 1 and 3 or exceed them.

## 3. Route 2: a projection of drop at least two

### Proposition 5 (what a bounded drop can give)

Let $d \geq 1$ and $a_0 \geq 3$, and suppose that for all $a, b \geq a_0$ every optimal decomposition of $\psi_{a,b}$ admits a projection of type (L) with drop at least $d$ or one of type (R) with drop at least $d$. Then for all $a, b \geq 1$
$$\gamma(a,b) \geq \Bigl\lceil \frac{a}{2} \Bigr\rceil + \Bigl\lceil \frac{b}{2} \Bigr\rceil - 1 + (d - 1)\, k(a,b), \qquad k(a,b) = \max\Bigl(0,\ \Bigl\lceil \frac{\min(a,b) - a_0 + 1}{2} \Bigr\rceil \Bigr),$$
and this is the full content of the hypothesis: an adversary that always offers the drop on the smaller side realizes the recursion with equality.

Proof. By the drop cap, a projection of type (L) with drop $\geq d$ on an optimal decomposition gives $\gamma(a,b) \geq \gamma(a-2,b) + d$, and type (R) gives $\gamma(a,b) \geq \gamma(a,b-2) + d$; so for $a, b \geq a_0$, $\gamma(a,b) \geq d + \min(\gamma(a-2,b), \gamma(a,b-2))$. Write $\beta(a,b) = \lceil a/2 \rceil + \lceil b/2 \rceil - 1$ and $F = \beta + (d-1) k$. For $\min(a,b) < a_0$, $k = 0$ and $F = \beta$ is the additive bound. For $a, b \geq a_0$, by induction on $a + b$, $\gamma(a,b) \geq d + \min(F(a-2,b), F(a,b-2))$; since $\beta(a-2,b) = \beta(a,b) - 1$ and $k(a-2,b) \geq k(a,b) - 1$ (the argument of the ceiling drops by at most $1$), $d + F(a-2,b) \geq \beta(a,b) + (d-1) + (d-1)(k(a,b) - 1) = F(a,b)$, and likewise on the other side. For the last claim, the recursion $h(a,b) = d + \min(h(a-2,b), h(a,b-2))$ with $h = \beta$ below $a_0$ has the solution $h = F$: a path with $k_1$ steps on $L$ and $k_2$ on $R$ ending at the additive bound gives $d(k_1 + k_2) + \beta(a,b) - k_1 - k_2$, minimized by the fewest steps, which is $k(a,b)$. $\square$

With $d = 2$ and $a_0 = 4$: $\gamma(a,b) \geq \beta(a,b) + \lceil (\min(a,b) - 3)/2 \rceil$, so $\gamma(m,m) \geq 3m/2 - 3$. A drop of $d$ per two rows yields slope $d/2$ on the smaller side; superadditivity needs $d = \Theta(b)$, which is $c$-separability (Theorem 3 of `proofs/quadratic_weight2.tex`). Route 2 is therefore not a route to a superadditive bound; it would double the additive constant on the diagonal.

### The hypothesis on the lists

Table 1. Largest number of annihilated terms and largest drop over the projections of each type, per optimal decomposition (orbit representatives analyzed, counts weighted by orbit size).

| cell | $(\max\text{killed}_L, \max\text{killed}_R)$ | $(\max\text{drop}_L, \max\text{drop}_R)$ |
|---|---|---|
| $(3,3)$ | $(1,1)$: 2 | $(1,1)$: 2 |
| $(3,4)$ | $(1,1)$: 192; $(1,2)$: 3,400; $(2,1)$: 532; $(2,2)$: 7,084 | $(1,1)$: 192; $(1,2)$: 3,370; $(2,1)$: 532; $(2,2)$: 7,114 |
| $(4,4)$ | $(1,2)$: 1,834; $(2,1)$: 1,834; $(2,2)$: 35,785 | same |

The drops agree with `analysis_psi34.json` and `analysis_psi44.json`. At $(3,4)$ the hypothesis fails on $192$ decompositions, so it needs $a, b \geq 4$; at $(4,4)$ it holds on all $39{,}453$, always by annihilation of two terms. The projections that annihilate two terms are never cheap: at $(4,4)$ every such projection, followed by the best restriction of at most two coordinates that returns to a layer vector, keeps exactly $8$ of the $16$ edges (two stars lost), and at $(3,4)$ it keeps at most $6$ of $12$. The $X$-parts of the two-term annihilators at $(4,4)$ have shapes $(|u_L|, |u_R|) \in \{(2,0), (0,2), (4,0), (0,4), (4,4)\}$ and never $(2,2)$, $(2,4)$, $(4,2)$.

No proof of the hypothesis for $a, b \geq 4$ was found. Pauli counting cannot give it: a term of dimension $d_s$ has $2^n - 2^{n - d_s}$ Lagrangian elements with nonzero $X$-part, the available $(Q, \text{sign})$ pairs with even-even nonzero $X$-part number $(2^{n-2} - 1) 2^{n+1}$, and with $r \leq \lceil a/2 \rceil \lceil b/2 \rceil$ terms the average load per pair is below $r / 2^{n}$, so disjoint Lagrangians are not excluded by counting (Proposition 4 of `proofs/separability_3b/REPORT.md` is the fixed-$a$ version, with constant $K_a$ exponential in $a$). Sector counting cannot give it either (Proposition 2 of `proofs/quadratic_weight2.tex`). The only structural input available, the layer-block structure of Note 6c together with Lemma 2 above, constrains the kill of one term and says nothing about two terms sharing a Pauli.

## 4. Route 1 on the lists

For every orbit representative of the complete lists (2, 483, and 597 representatives under $S_a \times S_b$) and every term $s$, every $(u, z) \in \mathcal{L}_s$ with $u \neq 0$ was enumerated with its eigenvalue, the projector annihilating $s$ was applied to $\psi_{a,b}$, and for every set $S$ of at most two coordinates the restriction $x_S = 0$ was tested for being a layer vector; the largest number of surviving layer entries over $S$ is the number of edges kept by the kill. Type-A Paulis ($u = e_p + e_q$ with $u_R = 0$, or the mirror) were compared with Lemma 1 entry by entry, and their cancellation sets with Lemma 2. Script `kills.py`, records `kills_33.json`, `kills_34.json`, `kills_44.json`; details `details.py`, logs under `logs/`.

Checks. Lemma 1 predicts the restricted vector exactly on every type-A Pauli of the representatives ($24$, $8{,}104$, and $13{,}124$ classes of (term, $X$-part), each with its full coset of $Z$-parts). None has $u \cdot z$ odd, so the branch $J_- = \emptyset$ with imaginary $\kappa_j$ does not occur on the lists; it is covered by the direct identity checks `check_lemmaA.py` and `check_paper_convention.py` at every cell up to $(5,5)$, which include that branch. $J_-^{\mathrm{fix}} \subseteq J_-$ holds in every instance.

Table 2. Existence of cheap kills and their cost.

| cell | decompositions with a type-A Pauli on $L$ / on $R$ / with a $(2,2)$ Pauli | least $\lvert J_- \rvert$ on $L$ | least $\lvert J_- \rvert$ on $R$ | edges kept by the best kill |
|---|---|---|---|---|
| $(3,3)$ | 2 / 2 / 2 | $3$: 2 | $3$: 2 | $3$ of $9$: 2 |
| $(3,4)$ | 11,208 / 11,208 / 11,208 | $1$: 2,216; $2$: 6,812; $3$: 1,416; $4$: 764 | $0$: 884; $1$: 9,215; $2$: 588; $3$: 521 | $9$: 884; $8$: 9,215; $7$: 700; $6$: 409 |
| $(4,4)$ | 39,453 / 39,453 / 39,453 | $1$: 10,640; $2$: 25,301; $3$: 1,056; $4$: 2,456 | same | $11$: 20,256; $10$: 19,085; $8$: 112 |

Every optimal decomposition at the three cells has type-A Paulis on both sides and a $(2,2)$ Pauli, so the cheap shapes are always available; what varies is the cancellation set. At $(3,4)$ the best kill is realized by a $(0,2)$ Pauli with one restriction in $10{,}675$ decompositions, by a $(2,0)$ Pauli in $493$, and by a $(0,4)$ Pauli with two restrictions in $40$; at $(4,4)$ by $(0,2)$ in $18{,}392$ and by $(2,0)$ in $21{,}061$. The least $|J_-|$ over the coset of $z$ exceeds $|J_-^{\mathrm{fix}}|$ on $5{,}712$ (L) and $7{,}104$ (R) weighted type-A classes at $(3,4)$ and on $40{,}560$ per side at $(4,4)$, so the coset distance of Lemma 2, not only its fixed part, governs the cost.

Three readings of the table.

1. At $(3,4)$ the one-row step is tight on the $R$ side: $884$ decompositions have a $(0, f_p + f_q)$ Pauli with $J_- = \emptyset$, giving $\gamma(3,4) \geq 1 + \tilde\gamma(K_{3,3} \text{ with weights } 1/2 \text{ on two columns and } 1 \text{ on one}) \geq 1 + 3 = 4$ by the additive bound alone, which the two-row step ($1 + \gamma(3,1) = 3$) does not reach. On the $L$ side $J_- \neq \emptyset$ throughout, although $J_- = \emptyset$ there would only give $1 + \tilde\gamma(2,4) = 3$.
2. At $(4,4)$, $J_- \neq \emptyset$ for every type-A Pauli on both sides. If $\tilde\gamma$ of the weighted $K_{3,4}$ produced by Lemma 1 (weights $1/2, 1/2, 1$ by rows, or the variants with $(1 \pm i)/2$ on one row) equals $4$, Lemma 1 forces this, since $J_- = \emptyset$ would give $\gamma(4,4) \geq 5$. The weighted value is not established, so the datum is consistent with Lemma 1 but not yet implied by it; the exact rank-$3$ exclusions on five compressed qubits that would settle it are within the reach of `gamma_3b_data/exact_rank3_34.py` after adapting its base census to the weights.
3. The $112$ decompositions at $(4,4)$ on which every kill keeps only $8$ edges (orbits 583 to 596 of `analysis_psi44.json`) all consist of four terms of dimension $6$, each supported on the whole $(\text{odd}, \text{odd})$ flat of $64$ strings; in the compressed picture they are decompositions of $g_3 \otimes g_3$ into four full-support phase states. Every term covers all sixteen layer points, every projection argument sees the full cancellation, and the least $|J_-|$ is $4 = b$ on both sides. These are the extremal case for every route of this report and the natural family to test at larger cells.

## 5. Route 3: the layer matrix

For a term $s$ let $M_s(i,j) = s(e_i + f_j)$ be its $a \times b$ layer restriction, so that $\sum_s c_s M_s = J$, the all-ones matrix. The route proposes that the $M_s$ have rank at most $2$ and that writing $J$ as such a sum forces many terms. It is refuted by Theorem 1 of Note 6c (`writeup/series/06c_two_w_states_obstructions.tex`): $M_s$ is block diagonal with blocks $\lambda_k\, i^{\ell_k(i) + \ell'_k(j)} (-1)^{B_k(i,j)}$ for arbitrary $B_k \in \mathbb{F}_2^{I_k \times K_k}$ (item 2), every such pattern is realized by a stabilizer state (item 3), the patterns span all matrices, and $M_s = J$ for the single term $s = u_{a,1} \otimes u_{b,1}$. So no inequality in the $M_s$ alone can separate $J$ from a single term, and the rank of $M_s$ can be as large as $\min(a,b)$ (for example $B$ the identity on a block). The information that forces $\gamma(3,5) \geq 5$ sits at bidegrees $(4k+1, 4l+1) \neq (1,1)$ (Theorem 2 of Note 6c), which the layer matrix does not see.

On the lists the rank hypothesis itself holds: every term of every optimal decomposition at $(3,3)$, $(3,4)$, and $(4,4)$ has layer rank at most $2$ (rank $0$ occurs for terms with no layer point). Table 3 gives the joint distribution of term dimension and layer rank (weighted term counts).

| cell | $(\dim, \operatorname{rank} M_s)$: count |
|---|---|
| $(3,4)$ | $(1,0)$: 2,324; $(1,1)$: 4,536; $(1,2)$: 2,940; $(2,0)$: 440; $(2,1)$: 6,548; $(2,2)$: 1,284; $(3,0)$: 682; $(3,1)$: 6,878; $(3,2)$: 2,496; $(4,0)$: 240; $(4,1)$: 9,320; $(4,2)$: 3,240; $(5,0)$: 818; $(5,1)$: 2,030; $(5,2)$: 1,056 |
| $(4,4)$ | $(2,1)$: 22,844; $(2,2)$: 12,792; $(3,1)$: 27,960; $(3,2)$: 10,920; $(4,1)$: 13,908; $(4,2)$: 2,124; $(5,1)$: 44,716; $(5,2)$: 20,692; $(6,1)$: 1,856 |

Rank $3$ or $4$ patterns, which stabilizer states on a $4 \times 4$ block can have, do not occur in optimal decompositions at these cells. Whether layer rank $\leq 2$ holds for every term of every optimal decomposition at every cell is open and, by the theorem quoted, would not yield a bound.

## 6. What is open, and what would move it

1. The weighted exact values of Section 4, item 2, which would make the $(4,4)$ cancellation datum a theorem.
2. The two-term annihilation hypothesis for $a, b \geq 4$ (Section 3); its reward is bounded by Proposition 5.
3. A family of optimal or near-optimal decompositions generalizing the $112$ full-support decompositions at $(4,4)$; a family with all kills costing two stars and all drops $O(1)$ would show that no projection argument reaches beyond $O(a + b)$, while its absence for large cells is what separability needs.
4. The quadratic question reduces, by Propositions 4 and 5, to annihilating $\Theta(b)$ terms per two rows, as in Conjecture `conj:quarter` and the separability route of the paper; this report adds no route around that reduction.

## 7. Files

- `kills.py`: enumeration of all Lagrangian elements of all terms of the orbit representatives, kills, restrictions, edges kept, type-A checks against Lemma 1, layer ranks. Records `kills_33.json`, `kills_34.json`, `kills_44.json` (per orbit). Run time at nice 19, one thread: 27 s at $(3,4)$, 96 s at $(4,4)$.
- `details.py`: type-A classes with imaginary $\kappa$ (none), the fixed part of $J_-$ against the coset minimum, the two-term annihilators by shape and term dimensions, the decompositions whose best kill keeps $ab/2$ edges. Logs `logs/details_*.txt`.
- `summarize.py`: the weighted tables of Sections 3 to 5 from the records (`logs/summary.txt`).
- `check_lemmaA.py`, `check_paper_convention.py`: exact identity checks of Lemmas 1 and 3 for all $(p, q, z, \epsilon)$ at $(3,3)$, $(3,4)$, $(4,4)$, $(4,5)$, $(5,5)$ (Lemma 3 on a stride of $z$), in the operator convention of `sr.py` and in that of the paper.
- Inputs: `../structured_rank/results/{list_gg_2_2_rank3, oneup_gg_2_3, avlift_oneup_gg_3_3}.json` and `analysis_psi{33,34,44}.json` (orbit representatives); conventions of `../structured_rank/sr.py`.

Not carded in the ledger; candidate cards are the three lemmas, the star floor, and the linear ceiling of Proposition 5.
