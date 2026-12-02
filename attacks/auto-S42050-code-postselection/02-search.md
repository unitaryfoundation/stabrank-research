# Search results and consequences

Proof file for [[S42781]], using the normal form and spectrum test of `01-normal-form.md` ([[S42780]]). $\mathcal S_{17}$ is the set of the 5 stabilizer and 12 $T$-type values, as in [[S42053]].

## 1. Runs

All runs went through `scripts/run_capped.py --gib 2`, and each peaked below 0.05 GiB. In the table, "codes" counts the signed codes up to the symmetry of Section 3 of `01-normal-form.md`, and $k=m-l$.

| $m$ | $k$ | $l$ | codes | classes $\{a,b,c\}$ found |
|---|---|---|---|---|
| 2 | 1 | 1 | 10 | stab, $T$-type, $(0,\tfrac19,\tfrac89)$, $(\tfrac14,\tfrac14,\tfrac12)$ |
| 3 | 1 | 2 | 18 | $T$-type |
| 3 | 2 | 1 | 392 | stab, $T$-type, 12 further classes |
| 4 | 1 | 3 | 28 | $T$-type |
| 4 | 2 | 2 | 1400 | stab, $T$-type, $(0,\tfrac19,\tfrac89)$, $(\tfrac14,\tfrac14,\tfrac12)$ |
| 5 | 1 | 4 | 40 | $T$-type |
| 5 | 2 | 3 | 4040 | $T$-type |
| 6 | 1 | 5 | 54 | $T$-type |
| 6 | 2 | 4 | 10200 | $T$-type |
| 7 | 1 | 6 | 70 | $T$-type |
| 7 | 2 | 5 | 23352 | $T$-type |
| 8 | 1 | 7 | 88 | $T$-type |
| 8 | 2 | 6 | 49572 | $T$-type |

**Controls against the brute force of [[S42053]].** The two classes found at $(m,l)=(2,1)$ each have an orbit of 24 values under the 48 symmetries of Corollary 2.2. Together they are exactly the 48 values with $m_1=2$ listed in S42053 part 2:
- $(0,\tfrac19,\tfrac89)$ contains $3\pm2\sqrt2$, $2^{\pm1/2}$ and $(2\sqrt2\pm i)/3$, each with $i^s$;
- $(\tfrac14,\tfrac14,\tfrac12)$ contains $(1\pm i)(1\pm2^{-1/2})$, $\sqrt2\pm i$ and $(\sqrt2\pm i)/3$.

At $(3,1)$ the 12 further classes have orbit sizes 24 (eight classes) and 48 (four classes), which add up to $192+192=384$. That is the brute-force count of values with $m_1\le3$ outside $\mathcal S_{17}$. At $(3,2)$ and $(4,2)$ the results agree with S42053 parts 1 and 3. The test is only a necessary condition, so these controls check two things: it misses no class that exists, and it reports no spurious class in those cases.

## 2. Consequences

**Proposition 2.1.** For every $\lambda\notin\mathcal S_{17}$:
- $m_3(\lambda)\ge6$;
- $m_4(\lambda)\ge7$;
- $m_5(\lambda)\ge8$;
- $m_6(\lambda)\ge9$;
- $m_7(\lambda)\ge9$.

*Proof.* Fix $l\in\{3,\dots,7\}$ and suppose $m_l(\lambda)\le m$. By Theorem 1.3 of `01-normal-form.md` some code with $k=m-l$ generators produces $P_\lambda^{\otimes l}$. By Corollary 2.2 its logical spectrum is the product spectrum of $\{a,b,c\}$. The table lists every such class for $k=1$ (all $l\le7$) and $k=2$ (all $l\le6$), and for $l\ge3$ the only class is $T$-type. For $k=0$ the only output is $T^{\otimes l}$ itself, again $T$-type. So $m-l\ge3$ for $l\le6$ and $m-l\ge2$ for $l=7$. The values in $\mathcal S_{17}$ are exactly those with class stab or $T$-type (Corollary 2.2). $\square$

**Corollary 2.2.** No $\lambda\notin\mathcal S_{17}$ has $m_l(\lambda)/l<1.6415$ for any $l\le4$. Also $m_l(\lambda)\ge2l$ for $l\le3$, and $m_l(\lambda)/l\ge\tfrac32$ for $l\le6$.

*Proof.* Combine Proposition 2.1 with S42053 part 1 ($m_2\ge4$) and S42053 part 2 ($m_1\ge2$), and check $6/3=2$, $7/4=1.75$, $8/5=1.6$ and $9/6=1.5$. $\square$

## 3. What this does to S42050, and what is left

$k\le2$ never produces a product of non-$T$-type states with $l\ge3$. At $l\le2$ the only products are the trivial ones: copies prepared independently in parallel, as $(4,2)$ shows. No amortisation appears at any block length tested. To reach rate $<1.6415$ at $l=5$ one needs $k=3$ at $m=8$, and at $l=6$ one needs $k=3$ at $m=9$. With 36 column classes, the enumeration has $\binom{43}{8}\approx1.5\cdot10^8$ multisets before the $GL_3(\mathbb F_2)$ reduction, which is too many for this Python script. The orbits of signed $k=3$ codes under the symmetry number only about $2\cdot10^4$ for $m=8$ (the isotropic count $2.1\cdot10^{11}$ divided by $2^8\,8!$), so an orderly enumeration would make it feasible.

The evidence motivates question [[S42782]]: is $r(\lambda)\ge2$ for every $\lambda\notin\mathcal S_{17}$? A yes answers [[S42050]] in the negative, because [[S42049]] needs hundreds of values with rate in $(1,1.6415)$. It would close the Vandermonde route [[S42047]] to [[S41810]].

None of this moves [[S41800]] or [[S41810]].
