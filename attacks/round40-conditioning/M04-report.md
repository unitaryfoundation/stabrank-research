# M04 report: gadgets and the universal exponent

Round 40, line M04. Ids used: S4570-S4577 (S4578, S4579 free). Proofs: `M04-note.md`. Cards: `cards-M04/`. Everything is by hand. No computation was run.

## Summary

- The gadget of S4532 is now understood: Hermitian forms on $\mathbb F_4^3$, half of the tower plus half of the norm form, glued by the Fourier expansion of $\mathrm{Maj}_3$.
- It is not unique: there is a second, inequivalent 7-term decomposition.
- The real rank of $\delta_0$ is exactly 7 at $h=5$ and at $h=6$, closing the open values of S4524 without a box.
- The natural doubling $(8,12,8)$ does not exist, so constant-weight maps cannot improve $E(8)\le14$.
- No infinite family that beats the exponent was found, and $E(h)\le2^{0.4h}$ was not decided. It is excluded on constant-weight tensors, whose exponent lies in $[2.137,2.22)$.

## 1. Structure (S4571, S4573)

Set $f_j=q_j+q_6$. In the coordinates $a=(x_0+x_1,\ x_0+x_3+x_4)$, $b=(x_5,\ x_2+x_4)$, $c=(x_0,\ x_2)$ on $\mathbb F_4^3$, with $c$ conjugated:

- $f_1=N(a)$, $f_2=N(b)$, $f_5=N(c)$;
- $f_3,f_4,f_7=N(a)+N(b)+N(c)+\mathrm{Tr}(\lambda G)$, $\lambda=\omega,\omega^2,1$, with $G=a\bar b+\omega^2b\bar c+c\bar a$.

Why weight 4: $G=0$ iff at most one coordinate is nonzero. On three nonzero coordinates, the three summands have product $\omega^2\ne1$, so they are not the three distinct nonzero elements of $\mathbb F_4$.

Geometry: a self-polar triangle and three Hermitian curves in $PG(2,4)$. Every point lies on exactly two of the six. Each side is tangent to each curve.

Known objects:
- Each $\mathrm{Tr}(\lambda G)$ is bent, and $G$ is vectorial bent $(6,2)$ with fibres $10,18,18,18$.
- $\{I,T_\lambda,H_\lambda\}$ is the norm-form (Kerdock-type) group of S4492 at $c=3$. In field form the three rank-3 forms are $\mathrm{Tr}_{8/2}(\gamma x^9)$ with $\gamma^3+\gamma^2+1=0$.
- Restricting to $c=0$ gives exactly the spread family of S4471, the $(4,5,4)$ map. Chain: $(2,4,4)\subset(4,5,4)\subset(6,6,4)$.
- Not APN-related: $x^9$ on $\mathbb F_{64}$ has $\gcd(3,6)=3$.

Symmetry group: order 54, containing an element of order 9.

Exchange relation, the real content:
$$1+\psi_1+\psi_2+\psi_3=\psi_1\psi_2\psi_3+\sum_\lambda\chi_\lambda,$$
which is $2\cdot\mathbf 1_{\text{axes}}-1=\mathrm{Maj}_3(\psi_1,\psi_2,\psi_3)$. With $A$ the left side, $B$ the right side and $\psi=\psi_1\psi_2\psi_3$: tower $=(1+\psi)A$, norm form $=(1+\psi)B$, gadget $=A+\psi B$. Seven terms because $A$ and $\psi B$ share the constant.

## 2. Classification (S4572)

Exactly two $(6,6,4)$ maps exist up to $GL_6(2)$:

| class | weights | rank distances from doubled phase | Aut |
|---|---|---|---|
| A (S4532) | 48,48,48,36,36,36 | 2,2,2,6,6,6 | 54 |
| B (new) | 48,48,36,40,40,40 | 2,2,4,4,4,6 | 6 |

Class B on $(p,q,s)\in(\mathbb F_2^2)^3$: $f_1,f_2$ test "row $i$ constant", $f_3=N(p)+N(q)+N(s)$, $f_4=t(q,s)$, $f_5=t(s,p)$, $f_6=t(p,q)$, with $t(u,v)=N(u)+v_1+v_2+u_1v_1+u_2v_2$. Checked on all orbits of the 63 points. Both have $\lambda_{\min}\approx0.0993$.

## 3. Exact values at $h\le6$ (S4575, S4576)

- **Real rank is exactly 7 at $h=5$ and $h=6$.** Hadamard plus weight divisibility forces denominator 8 and $|n_j|\le3$ in a 6-term decomposition. Twelve patterns remain, and each dies in one line.
- Real 7-term decompositions at $h=6$ with denominator 8 and positive coefficients are exactly classes A and B.
- **Not reached:** real 7-term decompositions with negative coefficients or denominator 16, and complex $E(5)$, $E(6)$. For complex $s=5$ at $n=6$ I reduced to $\rho\in\{2,3\}$ only: $\rho\le1$ dies by S4575 and $\rho=4$ by Lemma 2.2(a) of `attacks/round39-fullsupport/L08-note.md`. Coefficients need not be real there, so I stopped.
- The span $V_A$ contains only its seven phases, so re-basing does nothing: $\lambda^*(V_A)=0.0993\ldots$, the least root of $\nu^3-26\nu^2+156\nu-108$ over 8. Then $s/\lambda^*=70.5$ against true peak 64.

## 4. Constraints on families (S4570, S4574)

- **S4570.** Lemma 53.2.3 holds with no pm-independence and for all $h$: $2^{\lceil h/2\rceil-1}\mid k$ and $m\ge\frac23(1-2^{-h})2^{\lceil h/2\rceil}$. The proof is weight divisibility only. Form with integer coefficients: $\gcd(n_j)=1$ gives $2^{\lceil h/2\rceil}\mid N$.
- **S4574.** Every $(6,11,8)$ map is nine rank-2 forms on a spread of the elliptic quadric plus a doubled bent. There is no $(8,m,8)$ map with $m\le12$. So $E_{\rm cw}(8)\ge14$, equal to the tensor bound.
- Least $m$ at extremal $h$: $1,3,6,\ge13$ for $h=2,4,6,8$. So the ratio $m/2^{h/2}$ goes $\frac12,\frac34,\frac34,\ge\frac{13}{16}$, and the gain of class A does not repeat at $h=8$.

## 5. Exponent (S4577)

- Hand lower bound: $\sigma\ge6/\log_27>2.137$. The $p=8,16$ data give only $2.01$, $2.008$. $p=7$ is the best known. To improve: $A(8)>85$, $A(16)>376$, or $E(8)\le13$, $E(9)\le18$, $E(10)\le25$, $E(12)\le48$.
- Class upper bound: tensor products of constant-weight maps have $h/\log_2s<2.22$.
- $E(h)\le2^{0.4h}$ is **undecided**. It would have to be outside that class, have $\max|n_j|\ge2^{0.1h}$, and have $h\ge7$ if real. At complex $h=6$ only $E(5)=E(6)=5$ would do.

So the Dicke line survives in every class I can control, with room $2.22<2.5$. This is a class statement, not a theorem about all decompositions.

## 6. What failed, and where

- **Infinite family.** Not found. The block recipe with $r$ blocks and $g$ value bits forces $g=2$, $r\le3$ (note, end of Section 4).
- **Kestenband generalisation.** For $q=2^{c'}$, the set $\{\mathcal N(x)\in\mathbb F_q\}\subset\mathbb F_{q^6}$ is a Kestenband arc, the triangle at $q=2$. The norm-form half exists. The missing piece for $q\ge4$ is a second decomposition of its indicator overlapping a twist of the first. Heuristically, three quadrics vanishing on a large common zero set lie in the norm group, so no exchange exists. Not proved.
- **Tensor exchange.** Choosing different decompositions on the cosets of $\langle\psi^{(1)},\psi^{(2)}\rangle$ gives 49 terms at $h=12$, no better than the tensor. Only this assignment scheme was checked.
- **General lower bound on non-L functions.** Fourier capacity counts allow about $\sqrt a$ non-L functions serving $a$ type-L ones, so counting alone gives no better constant than $\frac23$. The $h=8$ proof uses restriction and the mod 64 structure, which I could not push to general $h$.
- **S0137(a).** Not addressed.

## 7. Next step

1. **$(10,m,16)$ with $m\le24$.** This is the first open constant-weight case that would improve $\sigma$. Repeat the restriction argument: classify $(8,m-1,16)$, then $(6,m-2,16)$.
2. **Weighted maps at $h=8$.** $\sum_jn_jf_j=$ const off 0 with small $n_j$, $s\le13$. Real tensors live here, so this is the real test of whether $6/\log_27$ can be beaten.
3. **Complex $E(5)\ge6$.** Needs the case $\rho\in\{2,3\}$ with non-real $c$.
4. **Close the real classification at $h=6$:** the denominator-16 and negative patterns with 7 terms.

## Corrections to pass on

- S0039 and route 53 say the data suggest $E(5)=7$. S4575 proves this for real phases.
- S4524 and the close-out of round 39 list the real rank at $n=5$ as open. It is 7.
- Route 53's phrase "second, inequivalent-looking solution" may be class B. Its logs are gone, so I could not confirm it.
