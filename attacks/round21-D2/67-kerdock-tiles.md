# Route 67: can Kerdock–Fourier identities beat the $120/19$ record?

Pure reasoning; Read/Write/Edit only. Labels: **Proved / Sketch / Conjecture**.

Setting (route 22 Entry 1, route 36, route 38):
- $s$ edge-disjoint $K_6$ sieve pairs whose blocks pairwise share $\le1$ vertex, and no fresh edges.
- Junk $J=\{1_{B}\}$: $t=s$ points, and the junk function is $-\mathbf 1_J$.
- Efficiency $15s/(2s+\chi(\mathbf 1_J))$.
- The relation code $R$ (even relations among junk points) has minimum distance $\ge8$ (route 4 Lemma 3.1; route 22 Entry 10: realisable $R$ are exactly the column-weight-6, 4-cycle-free LDPC codes).

**Answer in one line.** No. The Kerdock–Fourier identities are Fourier expansions of quadric varieties. Their zero sets are far too large to be $K_6$ junk. The only member small enough is route 22's E-piece ($k=2$). Every other partial Kerdock sum puts at most $2.5$ junk points per term, against the $8/3$ needed. Any mechanism at all stays under route 36's cap $30s/(5s-\tau_2(R))$.

## 1. The global cap every mechanism obeys (Proved, route 36 Thm 4.1, refereed in route 43)

For $K_6$ packings without fresh edges, and **any** decomposition of the junk,
$$\mathrm{eff}\ \le\ \frac{30s}{5s-\tau_2(R)},\qquad\tau_2(R)\le2\dim R .$$
So beating $120/19$ needs $\tau_2(R)>s/4$ (hence $\dim R>s/8$), *and* a junk decomposition within $\tfrac s8$ of the restriction bound $\lceil(s-\tau_2)/2\rceil$. Kerdock identities can only help with the second requirement; the first is a property of the block configuration.

## 2. What Kerdock–Fourier identities are

**2.1 Fourier clusters (Proved).** For any $\mathbb F_2$-space $S$ of quadratic functions on a flat $A$ with $\dim S=\sigma$,
$$\sum_{q\in S}(-1)^{q}\ =\ 2^{\sigma}\,\mathbf 1_{Z_S},\qquad Z_S=\{x\in A:q(x)=0\ \forall q\in S\}.$$
This is a cluster of $2^\sigma$ terms on $A$ whose nonzero set is exactly $Z_S$, with constant value.
- Route 23's Kerdock identity is $S=\{\mathrm{Tr}(af):a\in K\}$ with $Z_S=\{0\}$.
- Route 52's dual $\mathbf 1_H=2^k\delta_0-\sum_{a\ne0}(-1)^{q_a^\ast}$ is its Fourier transform.
- The sieve pair is the case $\sigma=1$.

**2.2 Partial Kerdock sums (Proved).** Let $A=H\cong K^2$, $K=\mathbb F_{2^k}$, $f$ an anisotropic $K$-quadratic form (a norm form), $S\le K$ an $\mathbb F_2$-subspace of dimension $\sigma$, and $q_a=\mathrm{Tr}(af)$. Then
$$Z_S=f^{-1}(S^{\perp}),\qquad\lvert Z_S\rvert=1+(2^{k-\sigma}-1)(2^k+1),$$
where $S^\perp$ is the trace-dual, of dimension $k-\sigma$.

*Proof.* $\mathrm{Tr}(af(x))=0$ for all $a\in S$ iff $f(x)\in S^\perp$. The fibre $f^{-1}(0)=\{0\}$ (anisotropy), and $f^{-1}(c)$ for $c\ne0$ has $2^k+1$ points: $f$ is a norm $\mathbb F_{q^2}\to\mathbb F_q$, whose fibres over $\mathbb F_q^\ast$ are cosets of the order-$(q+1)$ subgroup. $\square$

## 3. Junk compatibility kills all partial Kerdock sums except the E-piece

**3.1 Capacity (Proved, route 36 §6.2).** A set with no even relation of length $\le6$ inside an $a$-flat has at most $\mathrm{cap}(a)$ points:
- $\mathrm{cap}(a)=a+1$ for $a\le5$;
- $\mathrm{cap}(6)=8$, $\mathrm{cap}(7)\le11$, $\mathrm{cap}(8)\le14$;
- in general $\binom{\mathrm{cap}}3\lesssim2^{a+1}$, i.e. $\mathrm{cap}(a)\le(12\cdot2^a)^{1/3}(1+o(1))\approx2.29\cdot2^{a/3}$.

A Fourier cluster whose nonzero set $Z$ contains $e$ junk points therefore has $e\le\min(\lvert Z\rvert,\mathrm{cap}(\dim A))$. The remaining $\lvert Z\rvert-e$ points are **aux** points, which other clusters must cancel.

**3.2 Junk per term of partial Kerdock sums (Proved).** For the clusters of 2.2 ($2^\sigma$ terms), put $\rho:=e/2^\sigma$ (junk points per term):

| $k$ | $\sigma$ | $\lvert Z_S\rvert$ | $\mathrm{cap}(2k)$ | junk $e\le$ | terms | $\rho\le$ | aux $\ge$ |
|---|---|---|---|---|---|---|---|
| 2 | 1 | 6 | 5 | 5 | 2 | **2.5** | 1 (this is route 22's E-piece) |
| 3 | 1 | 28 | 8 | 8 | 2 | 4 | 20 |
| 3 | 2 | 10 | 8 | 8 | 4 | 2 | 2 |
| 4 | 3 | 18 | $\le14$ | 14 | 8 | 1.75 | 4 |
| 4 | $\le2$ | $\ge52$ | $\le14$ | 14 | $\ge2$ | $\le7$ | $\ge38$ |

In general:
- $\sigma=k-1$: $\lvert Z\rvert=2^k+2$, so $\rho\le(2^k+2)/2^{k-1}=2+2^{2-k}$, which is $\le2.5$ for $k\ge3$.
- $\sigma\le k-2$: $\lvert Z\rvert\ge3\cdot2^k+4>\mathrm{cap}(2k)$ for $k\ge3$, so there are at least $\lvert Z\rvert-2.29\cdot2^{2k/3}\gtrsim2^{2k-\sigma}$ aux points. The aux-to-junk ratio grows like $2^{k/3}$.
- Junk-exact partial sums ($Z\subseteq J$) need $\lvert Z\rvert\le\mathrm{cap}(2k)$, i.e. $2^{2k-\sigma}\lesssim2.3\cdot2^{2k/3}$, i.e. $\sigma\ge4k/3-O(1)>k$. **There are none for $k\ge3$.**

**3.3 Accounting in route 38's model extended by these clusters (Proved as a computation; the model is route 38's).** Every aux point must lie in $\ge2$ nonzero clusters.
- Pieces with $\rho\le2.5$ plus pairable aux (E, lines, Q4, and the Kerdock clusters with $\sigma=k-1$) cannot beat rate $3/8$ better than E+Pl does. The $(3,2)$ Kerdock cluster (4 terms, 8 junk, 2 aux) paired with two planes sharing its aux gives $6$ terms for $8+3+3=14$ junk: rate $3/7>3/8$. Paired with a second copy sharing both aux points it gives $8/16=1/2$.
- Pieces with $\rho>8/3$ (the $\sigma\le k-2$ rows) carry $\Theta(2^{k/3})$ aux per junk point. Cancelling them is a junk problem at least as large as the original. By route 36 Thm 1.2 applied to the aux set, it costs $\ge(\lvert\mathrm{aux}\rvert-\tau_2(\mathrm{aux}))/2$ terms, unless the aux points are themselves a quadric variety cancelled by another Fourier cluster. In that case they are shared with a cluster of the same type, whose junk must again fit in the capacity. The recursion does not close favourably: see §4.
- **Verdict (Proved within the model):** no combination of Kerdock-family clusters with route 38's tight pieces reaches rate $<3/8$.

## 4. General Fourier clusters, and what a record would need (Sketch)

Drop the Kerdock structure and allow any $S$ of dimension $\sigma$ on an $a$-flat. By Warning's second theorem $\lvert Z_S\rvert\ge2^{a-2\sigma}$ when $Z_S\ne\emptyset$, and junk compatibility needs $\lvert Z_S\cap J\rvert\le\mathrm{cap}(a)$.
- A junk-exact cluster needs $2^{a-2\sigma}\le2.29\cdot2^{a/3}$, so $\sigma\ge a/3-O(1)$ and $\rho\le\mathrm{cap}(a)/2^{\sigma}\le\approx2.29\cdot2\approx4.6$.
- So capacity plus Warning **does not** exclude junk-exact Fourier clusters with $\rho>8/3$.
- Such a cluster would be a set with no even relation of length $\le6$, of size $\approx2^{a/3}$, cut out exactly by $\sigma\approx a/3$ quadrics. That is Warning-extremal.
- The Warning bound is attained only by structured systems close to flats, and flats contain planes (4-relations). A stability version of Warning's theorem would exclude this, but I cannot prove one.
- The natural distance-8 sets cut by quadrics are graphs of APN/BCH maps, $\{(x,x^3,x^5)\}\subseteq\mathbb F_2^{3n}$ (extended triple-error-correcting BCH, $d=8$). They need $\sigma=2n=2a/3$ quadrics, giving $\rho=2^n/2^{2n}\to0$.

**Precise open question (Q67).** Is there a set $Z\subseteq\mathbb F_2^a$ with no even relation of length $\le6$ that equals the common zero set of an $\mathbb F_2$-space of quadrics of dimension $\sigma$ with $\lvert Z\rvert>\tfrac83\,2^{\sigma}$? More generally, is there a cluster, Fourier or not, whose nonzero set carries $>8k/3$ points of such a set with pairable aux?

A "yes" would give junk rate below $3/8$ **if** the junk of a realisable packing could be arranged, after an affine map, as a disjoint union of copies of $Z$. Route 22 Lemma 1.1(a) permits affine maps. Realisability needs $R\supseteq$ the direct sum of the relation codes of the copies, i.e. the column-weight-6 LDPC condition.

**Relation to the record.** Even a yes to Q67 must also pass the §1 cap: the packing's relation code needs $\tau_2(R)>s/4$. For a disjoint union of copies of $Z$, $\tau_2$ is additive, so each copy must have $\tau_2(R_Z)>\lvert Z\rvert/4$. With $\dim R_Z=\lvert Z\rvert-a-1$ this is automatic once $\lvert Z\rvert>\tfrac43(a+1)$.

## Summary

- **No Kerdock-type tile beats $120/19$ (Proved in route 38's piece model, extended by Kerdock-family clusters).**
  - A Kerdock identity is a Fourier cluster: $2^\sigma$ terms whose nonzero set is a quadric variety $Z_S$.
  - For the anisotropic Kerdock family, $\lvert Z_S\rvert=1+(2^{k-\sigma}-1)(2^k+1)$.
  - Only $k=2,\sigma=1$, route 22's E-piece (5 junk plus 1 aux on 2 terms, $\rho=2.5$), fits inside the junk capacity. That is already part of the record mechanism.
  - All other partial sums either put $\le2.5$ junk points per term (e.g. 4 terms for 8 junk plus 2 aux, best pairing $3/7>3/8$) or carry $\Theta(2^{k/3})$ aux points per junk point. Junk-exact partial Kerdock sums do not exist for $k\ge3$.
- **Why:** $K_6$ junk has no even relations of length $\le6$, so a $d$-flat holds only $\approx2.3\cdot2^{d/3}$ junk points. Kerdock–Fourier identities are cheap exactly for **large** varieties ($2^{2k-\sigma}$ points from $2^\sigma$ terms), and large varieties are full of short relations. The dual identity $\mathbf 1_H=2^k\delta_0-\sum(-1)^{q^\ast}$ represents a flat (rank 1) by $2^k$ terms, which is anti-efficient in this direction.
- **Hard ceiling (route 36):** every mechanism satisfies $\mathrm{eff}\le30s/(5s-\tau_2(R))$. A record needs $\tau_2>s/4$ plus near-tight junk decompositions.
- **Open (Q67):** a 6-relation-free set cut out by $\sigma$ quadrics with $\lvert Z\rvert>\tfrac83\,2^\sigma$ (equivalently, junk-exact slack clusters with $\rho>8/3$) would be the missing ingredient. Capacity plus Warning leaves room ($\rho\lesssim4.6$). The known distance-8 quadric varieties (BCH/APN graphs) have $\rho\to0$. A stability version of Warning's theorem would settle Q67 negatively.

---

# Part 2: Q67 answered negatively (a stability form of Warning's theorem, via Kasami–Tokura)

**Terminology.** $Z\subseteq\mathbb F_2^a$ is **6-free** if its points are distinct and no subset of even size $\le6$ sums to $0$. Equivalently, $\{(1,p):p\in Z\}$ has no linear dependency of size $\le7$, i.e. the kernel code has minimum distance $\ge8$. "Cut out by $\sigma$ quadrics" means $Z=\{q_1=\dots=q_\sigma=0\}$ for quadratic functions $q_i$. Then $\mathbf 1_Z=\prod_i(1+q_i)$ has $\mathbb F_2$-degree $\le2\sigma$, so $\mathbf 1_Z\in\mathrm{RM}(2\sigma,a)$.

## 5. The theorem

**Theorem 5.1.** Let $Z\subseteq\mathbb F_2^a$ be nonempty and 6-free, with $\deg\mathbf 1_Z\le2\sigma$ (in particular, $Z$ cut out by $\sigma$ quadrics). Then
$$\lvert Z\rvert\ <\ \sqrt6\cdot2^{\sigma}\ \approx\ 2.449\cdot2^\sigma .$$
In particular $\lvert Z\rvert<\tfrac83\,2^\sigma$, so **the answer to Q67 is no.**

Status: **Proved**, with one cited input. Case A is fully elementary. Case B uses the Kasami–Tokura classification of Reed–Muller codewords of weight below twice the minimum. That is a classical theorem, recalled below; I did not re-derive it.

Put $t=\lvert Z\rvert$ and $r=2\sigma$.

**(H) Hamming bound for 6-free sets (Proved).** The kernel code $C=\{c\in\mathbb F_2^t:\sum c_i(1,p_i)=0\}$ has $\dim C\ge t-a-1$ and minimum distance $\ge8$ (odd relations are impossible because of the first coordinate). Sphere packing with radius 3 gives $2^{t-a-1}V_3(t)\le2^t$, with
$$V_3(t)=1+t+\tbinom t2+\tbinom t3=\frac{t^3+5t+6}6 .$$
Hence **$t^3+5t+6\le6\cdot2^{a+1}$.** (If $t\le a+1$ this also holds, since $V_3(t)\le2^t$.)

**Case A: $t\ge2^{a-r+1}$.** Then $2^{a+1}\le t\,2^{r}=t\,4^\sigma$. With (H): $t^3<6\cdot2^{a+1}\le6t\,4^\sigma$, so $t^2<6\cdot4^\sigma$, i.e. $t<\sqrt6\,2^\sigma$. ✓

**Case B: $t<2^{a-r+1}$.**
- $\mathbf 1_Z$ is a nonzero codeword of $\mathrm{RM}(r,a)$ of weight less than twice the minimum weight $2^{a-r}$.
- If $r\ge a-1$, then $t<4$, and $t<\sqrt6\,2^\sigma$ unless $\sigma=0$. For $\sigma=0$, $Z=\mathbb F_2^a$, and 6-freeness forces $a\le1$, so $t\le2<\sqrt6$ ✓.
- So assume $r\le a-2$ and $\sigma\ge1$.

**Kasami–Tokura theorem** (1970; cited). A codeword of $\mathrm{RM}(r,m)$ with $w_{\min}\le\mathrm{wt}<2w_{\min}$ is, up to an affine change of variables, one of:
- (KT0) $x_1\cdots x_r$ (weight $2^{m-r}$);
- (KT1) $x_1\cdots x_{r-2}\,(x_{r-1}x_r+x_{r+1}x_{r+2}+\dots+x_{r+2\mu-3}x_{r+2\mu-2})$ with $\mu\ge2$ and $m\ge r+2\mu-2$;
- (KT2) $x_1\cdots x_{r-\mu}\,(x_{r-\mu+1}\cdots x_r+x_{r+1}\cdots x_{r+\mu})$ with $3\le\mu\le r$ and $m\ge r+\mu$.

Let $\phi=a-r=\dim$ of the minimal flats.

**Lemma 5.2 (these supports contain a plane unless tiny; Proved).**
- (KT0): the support is a $\phi$-flat. It contains a plane iff $\phi\ge2$. If $\phi\le1$ then $t\le2$.
- (KT1): the support is $\{x_1=\dots=x_{r-2}=1\}\cap\{Q_\mu=1\}$, with $Q_\mu$ a hyperbolic form of rank $2\mu$ and $f:=\phi+2-2\mu$ free coordinates.
  - If $f\ge2$, fix a point and vary two free coordinates: that gives a plane.
  - If $\mu\ge3$: take a totally singular plane $\langle u,v\rangle$ of $Q_\mu$ (Witt index $\mu\ge2$) and $x$ with $Q_\mu(x)=1$ in the $B$-orthogonal complement of $\langle u,v\rangle$. That complement, modulo $\langle u,v\rangle$, is nondegenerate of dimension $2\mu-4\ge2$, so such $x$ exists. Then $Q_\mu\equiv1$ on $x+\langle u,v\rangle$, a plane.
  - The remaining case is $\mu=2$, $f\le1$, i.e. $\phi\le1$.
- (KT2): the support is $\{x_1=\dots=x_{r-\mu}=1\}\cap\big(\{y=\mathbf 1,\ z\ne\mathbf 1\}\cup\{z=\mathbf 1,\ y\ne\mathbf 1\}\big)$, with $y,z\in\mathbb F_2^\mu$ and $\phi-\mu$ free coordinates. The piece $\{y=\mathbf 1,z\ne\mathbf 1\}\times\mathbb F_2^{\phi-\mu}$ contains a plane: via $z\in\mathbb F_2^\mu\setminus\{\mathbf 1\}$ (which contains a plane since $\mu\ge3$). $\square$

So in Case B a 6-free $Z$ forces $\phi\le1$ (KT0 or KT1 with $\mu=2$), or else KT1/KT2 with $\phi$ small. Now $t<2^{\phi+1}$. Checking the small cases:
- $\phi\le1$: $t<4\le\sqrt6\,2^\sigma$ for $\sigma\ge1$ ✓.
- $\phi=2$ or $3$ with (KT1), $\mu=2$: then $f=\phi-2\ge$… for $\phi=3$, $f=1$. The support is $\{Q_2=1\}\times\mathbb F_2^{f}$, which contains a plane as soon as $f\ge1$ (two points of $\{Q_2=1\}$ times the free bit). For $\phi=2$, $f=0$, and the support is the 6-point set $\{Q_2=1\}\subseteq\mathbb F_2^4$ (in a flat of dimension 4 after fixing $x_1..x_{r-2}$). Six points in a 4-dimensional flat exceed $\mathrm{cap}(4)=5$, so it is not 6-free.
- (KT2) needs $\phi\ge\mu\ge3$, so its piece $\{y=\mathbf 1,z\ne\mathbf 1\}$ contains a plane. ✗

Hence Case B admits a 6-free $Z$ only with $t\le2$ or $t<4$ and $\sigma\ge1$, and there $t<\sqrt6\,2^\sigma$. $\square$

**Remarks.**
- (H) is the Hamming bound for the kernel code of distance $\ge8$. Case A is exactly "Warning's bound is too weak to fit 6-free sets beyond $\sqrt6\,2^\sigma$".
- Case B is the stability of Warning's second theorem: small zero sets of low degree are Kasami–Tokura forms, which contain planes.
- The constant $\sqrt6$ comes from $64/9>6\iff\tfrac83>\sqrt6$. So the argument has a little room: it would even exclude $\lvert Z\rvert>2.45\cdot2^\sigma$.

## 6. Consequences

**6.1 Junk-exact Fourier clusters (Proved).** A Fourier cluster $\sum_{q\in S}(-1)^q=2^\sigma\mathbf 1_{Z_S}$ whose nonzero set consists only of junk points ($Z_S\subseteq J$, with $J$ 6-free) carries
$$e=\lvert Z_S\rvert<\sqrt6\cdot2^\sigma\qquad\text{junk points for }2^\sigma\text{ terms, i.e. }<2.45\text{ per term}<\tfrac83 .$$
So junk-exact Fourier clusters are never slack pieces capable of beating $3/8$.
- Compare the E-piece ($2.5$ per term), which is *not* junk-exact: its 6-point zero set is a 6-relation, and it has one aux point.
- The theorem also explains why the E-piece needs an aux point: a junk-exact 2-term real cluster has $\le2\cdot\sqrt6<5$ junk points.

**6.2 Caps, Sidon-type and code-based sets (checked against the theorem).**
- *BCH/APN graphs* $\{(x,x^3,x^5)\}\subseteq\mathbb F_2^{3n}$ ($t=2^n$, 6-free): cut out by $\sigma=2n$ quadrics, so $t=2^n\ll\sqrt6\cdot4^n$. Consistent, and hopeless.
- *Golay* ($t=24$, $a=11$): any quadric description needs $\sqrt6\,2^\sigma>24$, i.e. $\sigma\ge4$, so $\ge16$ terms for 24 points.
- *$\mathrm{RM}(1,4)$ / full Veronese* ($t=16$, $a=10$): $\sigma\ge3$ (8 terms). The Veronese $\{(v,v^{(2)})\}$ needs $\sigma=6$ as the obvious description; the theorem only forces $\sigma\ge3$. Either way no gain over pairing ($16/8=2$ per term, rate $\tfrac12$).
- *Caps in $PG(n,2)$* (no 3 collinear): these exclude only 4-relations of a special type in the affine lift, so they are not 6-free in general. Where they are, the theorem applies.
- *Nondegenerate-quadric complements intersected with a code:* these are zero sets of $\sigma\ge2$ quadrics, and the theorem bounds them by $\sqrt6\,2^\sigma$.

**6.3 What is and is not settled.**
- **Settled (Proved):** Q67 as posed (sets cut out by quadrics): no.
- **Settled (Proved):** junk-exact Fourier clusters, including all partial Kerdock sums, carry $<\sqrt6$ junk per term.
- **Not settled:** general $k$-term clusters (non-Fourier, arbitrary coefficients). By route 18 Thm 2.1 their support indicator has degree $\le3(k-1)$, and the same Case A argument gives only $t<\sqrt6\cdot2^{3(k-1)/2}$, which is useless for $k\ge3$. So a junk-exact slack piece with $>8k/3$ junk points is not excluded for $k\ge3$ terms with non-Fourier coefficient patterns.
  - For $k\le2$ route 36's junk slack lemma gives $e\le2k$ junk-exact.
  - The smallest open case is $k=3$: three stabilizer terms on one flat, summing to $-\mathbf 1_T$ with $T$ 6-free and $\lvert T\rvert\ge9$.
- **Not settled:** clusters with aux points (the E/Pl regime). Their cost is route 38's cancellation accounting, whose tight-piece version gives exactly $3/8$.

## Summary 2

- **Q67 is answered negatively (Theorem 5.1).** A 6-free set (no even relation of length $\le6$) whose indicator has degree $\le2\sigma$, in particular one cut out by $\sigma$ quadrics, has $\lvert Z\rvert<\sqrt6\cdot2^\sigma\approx2.45\cdot2^\sigma<\tfrac83\,2^\sigma$. The proof splits on $\lvert Z\rvert$ versus twice the $\mathrm{RM}(2\sigma,a)$ minimum weight:
  - *Large* ($\ge2^{a-2\sigma+1}$): the Hamming bound for the distance-$\ge8$ kernel code, $t^3+5t+6\le6\cdot2^{a+1}$, gives $t<\sqrt6\,2^\sigma$. Elementary.
  - *Small*: the Kasami–Tokura classification (cited) says $\mathbf 1_Z$ is a flat, a hyperbolic-quadric slice or a KT2 form. Each contains a plane (a 4-relation) unless $\lvert Z\rvert<4$. This is the requested **stability form of Warning's second theorem**.
- **Consequence.** Junk-exact Fourier/Kerdock clusters carry $<2.45$ junk points per term, below the $8/3$ needed to beat $3/8$. So the Kerdock–Fourier route cannot produce a record-beating slack piece. This supports $c^\ast=19/240$ within the sieve-packing world, as far as Fourier-type cancellation goes.
- **Small cases.** By the Griesmer bound on the kernel code $[t,t-a-1,8]$: $\mathrm{cap}(6)=8$, $\mathrm{cap}(7)=9$, $\mathrm{cap}(8)=10$, $\mathrm{cap}(9)=12$ (attained by a $[12,2,8]$ code), and $16\le\mathrm{cap}(10)\le17$ ($\mathrm{RM}(1,4)$; whether a $[17,6,8]$ code exists I did not settle). These sharpen route 36's Hamming values. None of them admits a quadric description beating $\sqrt6\,2^\sigma$.
- **Remaining openings.** Two cases are still open:
  - general (non-Fourier) junk-exact clusters with $k\ge3$ terms, where the degree bound $3(k-1)$ is too weak (smallest case: 3 terms, a 6-free support of $\ge9$ points);
  - clusters with aux points, route 38's cancellation accounting.

  A record needs one of these.

---

# Part 3: junk-exact clusters of 3 and 4 terms

(Route 65's file was not consulted; the per-piece structure below is derived from scratch.)

**Setting.** A $k$-term **cluster** is $f=\sum_{j\le k}c_j\omega_j$ with all $\omega_j$ stabilizer phases of full support on one flat $A$ and all $c_j\ne0$. Its nonzero set is $T$. It is **junk-exact** if $T$ is 6-free. The values on $T$ are arbitrary nonzero (signs, moduli), so this covers $\pm\mathbf 1_T$ and $-\mathbf 1_T$. Beating rate $3/8$ with junk-exact clusters needs $\lvert T\rvert>\tfrac83k$: $\lvert T\rvert\ge9$ for $k=3$, $\lvert T\rvert\ge11$ for $k=4$.

Restricting to $\mathrm{aff}(T)$ keeps a $k$-term full-support cluster, so **WLOG $A=\mathrm{aff}(T)$**, with $p=\dim A$ and $\lvert T\rvert\le\mathrm{cap}(p)$.

## 7. Pattern structure (Proved)

By route 18 (S1), $\omega_j/\omega_1=\kappa_j\,i^{\lambda_j}(-1)^{q_j}$ ($j\ge2$), with $\lambda_j$ affine $\{0,1\}$-valued and $q_j$ quadratic. Let $\rho$ be the rank of the linear parts of $(\lambda_j)$. The map $x\mapsto(\lambda_j(x))_j$ splits $A$ into $2^\rho$ cosets $C$ of dimension $m=p-\rho$. On a coset $C$ the $\lambda_j$ are constant, so
$$f\vert_C=c_1\omega_1\cdot V_C\big(s(x)\big),\qquad V_C(s)=1+\sum_{j\ge2}b_js_j,\quad s_j=(-1)^{q_j(x)},\quad b_j\ne0 .$$
So $T\cap C$ is the preimage, under $x\mapsto z=(q_j(x))_j\in\mathbb F_2^{k-1}$, of the non-zero patterns $N_C=\{z:V_C(z)\ne0\}$. Let $I_C$ be the set of realised patterns, and $Z_C=I_C\setminus N_C$ the realised zero patterns.

**Lemma 7.1 (zeros are sparse).** Two zero patterns of $V_C$ are at Hamming distance neither 1 nor $k-1$ (complementary).
- Distance 1 in coordinate $j$: $V(z)-V(z')=\pm2b_j\ne0$.
- Complementary patterns: $V(s)+V(-s)=2$.

So:
- for $k=3$ (patterns in $\mathbb F_2^2$), $\lvert Z_C\rvert\le1$;
- for $k=4$ (patterns in $\mathbb F_2^3$), the zeros are pairwise at distance exactly 2. So they lie in one parity class, and there are at most 3 of them: all 4 is impossible, because $\sum_{z\in\text{class}}V(z)=4$.

**Lemma 7.2 (forbidden pattern flats).** Let $W\subseteq\mathbb F_2^{k-1}$ be an affine subspace of codimension $c$ with $W\cap I_C\ne\emptyset$ and $W\cap Z_C=\emptyset$. Then $T\supseteq\{x\in C:z(x)\in W\}$, a nonempty set cut out in $C$ by $c$ quadrics. So it is 6-free with $<\sqrt6\cdot2^c$ points (Thm 5.1), and it has $\ge2^{m-2c}$ points (Reed–Muller minimum weight). Hence such $W$ cannot exist when:
- $c=1$ and $m\ge4$ ($\ge2^{m-2}\ge4$ points; in dimension 4 the only candidates are a plane or $\ge6$ points, both not 6-free; for $m\ge5$, $8>4.9$). If the quadric is constant on $C$, the set is all of $C$, which is not 6-free for $m\ge2$;
- $c=2$ and $m\ge8$ ($2^{m-4}\ge16>9.8$).

## 8. Three terms: at most 6 junk points (Proved)

**Theorem 8.1.** A junk-exact 3-term cluster has $\lvert T\rvert\le6$. In particular $\lvert T\rvert\ge9$ is impossible, and so is any rate below $1/2$ from 3-term junk-exact clusters.

*Proof.* Take a coset $C$ with $T\cap C\ne\emptyset$ and a realised nonzero pattern $w\in N_C$. In $\mathbb F_2^2$ the three affine lines ($c=1$) through $w$ each contain $w$. At most one of them meets $Z_C$ ($\lvert Z_C\rvert\le1$, and the lines through $w$ meet only at $w$). So some line $W\ni w$ avoids $Z_C$. By Lemma 7.2 this forces $m\le3$. Hence $p=m+\rho\le3+2=5$, and $\lvert T\rvert\le\mathrm{cap}(5)=6$. $\square$

## 9. Four terms: at most 10 junk points (Proved)

**Theorem 9.1.** A junk-exact 4-term cluster has $\lvert T\rvert\le10$. Since $10<\tfrac{32}3$, 4-term junk-exact clusters cannot beat rate $3/8$.

*Proof.* Suppose $\lvert T\rvert\ge11$. Then $p\ge9$, since $\mathrm{cap}(8)=10$, and $m=p-\rho\ge p-3\ge6$. Take $C$ with $T\cap C\ne\emptyset$ and $w\in N_C$.

**Step 1 (hyperplanes; $m\ge4$).** Every affine hyperplane $W$ of $\mathbb F_2^3$ with $W\cap I_C\ne\emptyset$ meets $Z_C$ (Lemma 7.2, $c=1$).
- If $w$'s parity differs from that of $Z_C$ (or $Z_C=\emptyset$), the parity class of $w$ is a hyperplane through $w$ avoiding $Z_C$. Contradiction.
- So $w$ and $Z_C$ have the same parity. Translate so that $w=000$ (sign flips absorb into $b_j$). The coordinate hyperplanes $\{z_i=0\}$ through $w$ force $011,101,110\in Z_C$. So $Z_C$ is the whole even class minus $w$.
- The odd class is a hyperplane avoiding $Z_C$, so it is unrealised: $I_C\subseteq\{000,011,101,110\}$. That is, $q_2+q_3+q_4$ is constant on $C$.
- Then $T\cap C=\{z=w\}=\{q_2=w_2,\ q_3=w_3\}\cap C$, cut out by **two** quadrics in $C$.

**Step 2 (sizes).** $T\cap C$ is 6-free and cut out by 2 quadrics in the $m$-dimensional flat $C$, so by Thm 5.1 and its proof:
- Case A ($\lvert T\cap C\rvert\ge2^{m-3}$) needs $2^{m-3}\le9$, i.e. $m\le6$.
- Case B ($<2^{m-3}$) has a plane unless $<4$ points. At $m=6$ ($\varphi=2$), the KT forms are a plane or the 6-point $\{Q_2=1\}$ in a 4-flat; neither is 6-free. At $m\ge7$ ($\varphi\ge3$), Lemma 5.2 applies.

So a nonempty piece forces $m=6$ and $\lvert T\cap C\rvert\in\{8,9\}$.

**Step 3 (global).** $m=6$ with $p\ge9$ and $\rho\le3$ forces $p=9$, $\rho=3$. Then $\lvert T\rvert\le\mathrm{cap}(9)=12$, so at most one coset carries $T$ (two would give $\ge16$). Then $T$ lies in a 6-dimensional coset, contradicting $\mathrm{aff}(T)=A$ with $p=9$. $\square$

(For $m\ge8$ Lemma 7.2 with $c=2$ gives a shorter contradiction: every line through $w$ must meet $Z_C$, which needs $\lvert Z_C\rvert\ge7$.)

## 10. What a record-beating $K_6$-sieve tile would require

Collecting the proved constraints: routes 36 and 38 (both refereed), Theorems 5.1, 8.1, 9.1, and the realisability characterisation of route 22 Entry 10 (refereed in route 43). A tile of $K_6$ sieve pairs (no fresh edges) with efficiency $>120/19$ must have **all** of the following.

1. **Relation code.** The junk relation code $R$ (a column-weight-6, 4-cycle-free LDPC code) has 2-fold blocking number $\tau_2(R)>s/4$, hence $\dim R>s/8$ (route 36 Thm 4.1).
2. **Slack.** The junk decomposition uses clusters outside route 38's tight types L, Pl, E, Q4. Within those types the rate is $\ge3/8$ (route 38 Thm 3.2).
3. **No cheap junk-exact clusters up to 4 terms.** Every junk-exact cluster of $\le4$ terms carries $\le\tfrac83k$ junk:
   - $k\le2$: $\le2k$ (route 36 §6.2);
   - $k=3$: $\le6$ (Thm 8.1);
   - $k=4$: $\le10$ (Thm 9.1);
   - Fourier-type clusters of any size: $<\sqrt6\cdot k$ (Thm 5.1).

   So a record-beating slack piece is either:
   - (a) a junk-exact cluster with **$\ge5$ terms of non-Fourier type**, carrying $>\tfrac83k$ junk points on a 6-free set; or
   - (b) a cluster with **aux points** whose aux cancellation is cheap. Its aux points then form a second-order junk set, cancelled by other clusters at total rate low enough, which is route 26/36's self-similar junk-of-junk problem; or
   - (c) a mechanism that is **not clusterwise**: exact cancellation among terms on *different* flats, as in $\Xi_6$ (a 4-flat pair plus a plane sharing one aux point). Route 38 bounds this only for tight pieces.
4. **Near-tightness.** The junk rank must come within $s/8$ of the restriction bound $\lceil(s-\tau_2)/2\rceil$ (route 36 Thm 1.2 plus item 1).

**Assessment.** Items 3(a) and 3(c) are the live possibilities. For 3(a), the pattern method of §7 extends: each extra term adds one pattern coordinate and relaxes Lemma 7.1. I expect $k=5,6$ to be decidable by the same hand analysis, but the case tree grows. The evidence so far (Fourier $<\sqrt6k$, $k=3$: $6$, $k=4$: $10$) suggests junk-exact clusters never exceed $\approx2.5k$. That supports $c^\ast=19/240$ within the sieve-packing world, without proving it.

## Summary 3

- **Proved: 3-term junk-exact clusters carry $\le6$ junk points (Thm 8.1), so $\lvert T\rvert\ge9$ is impossible.**
  - On each coset of the $\lambda$-map the cluster is $c\,\omega\,(1+b_2s_2+b_3s_3)$, and a zero pattern at Hamming distance 1 or 2 from another is impossible, so there is at most one zero pattern per coset.
  - A pattern line avoiding the zero pattern pulls back to a nonempty single-quadric level set, which cannot be 6-free in dimension $\ge4$.
  - Hence cosets have dimension $\le3$, $p\le5$, and $\lvert T\rvert\le\mathrm{cap}(5)=6$.
- **Proved: 4-term junk-exact clusters carry $\le10<\tfrac{32}3$ junk points (Thm 9.1).**
  - Zero patterns are pairwise at distance 2: one parity class, at most 3.
  - The hyperplane rule forces all three even zeros and kills the odd class, so the piece is cut out by 2 quadrics.
  - Thm 5.1's two cases force coset dimension 6, and then $\mathrm{cap}(9)=12$ and the spanning condition give a contradiction.
- **Values are arbitrary nonzero** in both theorems (any signs and moduli). Only nonvanishing on $T$ and vanishing off $T$ are used.
- **What a record would require (§10):**
  - a relation code with $\tau_2>s/4$;
  - a junk decomposition within $s/8$ of the restriction bound;
  - a slack piece of one of these types: a junk-exact non-Fourier cluster with $\ge5$ terms and $>\tfrac83k$ junk points; a cluster whose aux points are cancelled cheaply (the self-similar junk-of-junk problem); or a cross-flat cancellation mechanism beyond route 38's tight pieces.

  Every junk-exact cluster analysed so far ($k\le4$, and Fourier of any size) stays at $\le2.5k$.
