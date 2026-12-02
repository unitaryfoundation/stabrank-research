# auto-S4584: referee chi(cat_8) = 6

Agent E (one of five parallel agents), started 2026-12-02. Card ids reserved: S42216 to S42239
(the rest of agent E's block S42200 to S42239), for a corrected successor if needed.

## Card

S4584 (theorem, proved): $\chi(\mathrm{cat}_8)=6$. The proof is two lines: monotonicity
$\chi(\mathrm{cat}_7)\le\chi(\mathrm{cat}_8)$ with [[S0012]] ($\chi(\mathrm{cat}_7)=6$), and QPG gluing
$\chi(\mathrm{cat}_8)\le\chi(\mathrm{cat}_6)\chi(\mathrm{cat}_4)\le3\cdot2$ ([[S0007]]). Its `proofs` pointer
`writeup/tclass/note.tex` is no longer on disk, so the card has no proof file in the repository.

## Why this card

It is in "Proved, awaiting a referee", it is T-native (with [[S0016]] it gives $\chi(T^{\otimes8})\ge7$),
and its dependencies S0012 and S0007 are refereed, so one referee settles it.

## Method

Write the argument out in full, with the conventions of [[S0002]], in `README.md#01-proof-s4584`; a fresh
referee then checks it against S0002, S0007 and S0012.

## Log

- 2026-12-02 run 6: claimed. Proof written out in `README.md#01-proof-s4584`. It includes an explicit
  decomposition $c_4=(|00\rangle+i|11\rangle)^{\otimes2}+i(|01\rangle+|10\rangle)^{\otimes2}$, so $\chi(\mathrm{cat}_4)\le2$ needs
  no CCZ equivalence. A fresh referee has started.
- 2026-12-02 run 6: `referees.md#02-referee-s4584`, verdict Correct (one wording remark on F1, recorded in the
  card's History). S4584 set to `refereed`, and its `proofs` now point at `README.md#01-proof-s4584`.

# 01-proof-s4584

## Proof of S4584: $\chi(\mathrm{cat}_8)=6$

Written out by agent E on 2026-12-02 from the two-line argument on the card (the tclass note it cites
is no longer in the repository). Convention of [[S0002]]: unnormalised
$$c_m:=\sum_{x\in\mathbb F_2^m,\ |x|\text{ even}} i^{|x|/2}|x\rangle,\qquad |\mathrm{cat}_m\rangle=c_m/\|c_m\|.$$
Stabilizer rank is scale invariant, so we work with $c_m$.

### Two facts about stabilizer states

**(F1)** For a stabilizer state $s$ on qubits $Q\cup\{p\}$ and $b\in\{0,1\}$, $(I_Q\otimes\langle b|_p)\,s$ is a
stabilizer state on $Q$ or $0$. Proof: by Dehaene–De Moor, $s\propto\sum_{x\in A}i^{\ell(x)}(-1)^{q(x)}|x\rangle$ with
$A$ affine, $\ell$ linear, $q$ quadratic. Fixing $x_p=b$ intersects $A$ with an affine hyperplane, giving
the empty set (result $0$) or an affine subspace $A'$; dropping the coordinate $x_p$ is an injective
affine map on $A'$, and $\ell,q$ restricted to $A'$ and pulled back remain linear and quadratic (up to
constants, absorbed in the scalar). So the result is a stabilizer state or $0$.

**(F2)** For stabilizer states $s$ on $Q\cup\{p\}$, $s'$ on $\{q\}\cup Q'$ and a two-qubit stabilizer state
$\varphi$ on $\{p,q\}$, $(\langle\varphi|_{pq}\otimes I)(s\otimes s')$ is a stabilizer state on $Q\cup Q'$ or $0$.
Proof: $s\otimes s'$ is a stabilizer state. Take a two-qubit Clifford $U$ with $U|00\rangle=|\varphi\rangle$, so
$\langle\varphi|=\langle00|U^\dagger$; $U^\dagger_{pq}(s\otimes s')$ is a stabilizer state, and two applications of (F1)
finish.

### Lower bound: $\chi(c_8)\ge\chi(c_7)=6$

Apply $I\otimes\langle0|$ to the last qubit of $c_m$ ($m\ge2$): the strings with $x_m=0$ survive, with
$|x|=|x'|$ for $x=(x',0)$, so the result is $\sum_{x'\in\mathbb F_2^{m-1},|x'|\text{ even}}i^{|x'|/2}|x'\rangle=c_{m-1}$.
If $c_m=\sum_{j=1}^r a_js_j$ with stabilizer $s_j$, then $c_{m-1}=\sum_j a_j(I\otimes\langle0|)s_j$ and each term is
a stabilizer state or $0$ by (F1); so $\chi(c_{m-1})\le\chi(c_m)$. At $m=8$ with [[S0012]]
($\chi(\mathrm{cat}_7)=6$): $\chi(c_8)\ge6$.

### Upper bound: $\chi(c_8)\le\chi(c_6)\chi(c_4)\le3\cdot2$

**Gluing.** Let $m,m'\ge2$, put $c_m$ on qubits $1..m$ and $c_{m'}$ on qubits $m+1..m+m'$, and contract
qubits $p=m$, $q=m+1$ with $\langle\varphi|=\langle00|-i\langle11|$, the bra of $c_2=|00\rangle+i|11\rangle$ (a stabilizer state).
Write $x=(x',a)$, $y=(b,y')$. The $\langle00|$ part keeps $a=b=0$, i.e. $x',y'$ both even, with amplitude
$i^{|x'|/2}i^{|y'|/2}=i^{(|x'|+|y'|)/2}$. The $-i\langle11|$ part keeps $a=b=1$, i.e. $x',y'$ both odd, with amplitude
$-i\cdot i^{(|x'|+1)/2}i^{(|y'|+1)/2}=-i\cdot i\cdot i^{(|x'|+|y'|)/2}=i^{(|x'|+|y'|)/2}$. Together: every
$z=(x',y')\in\mathbb F_2^{m+m'-2}$ of even weight appears exactly once (both parts even or both odd), with
amplitude $i^{|z|/2}$. So the contraction maps $c_m\otimes c_{m'}$ to $c_{m+m'-2}$ exactly.

If $c_m=\sum_{j\le r}a_js_j$ and $c_{m'}=\sum_{k\le r'}b_ks'_k$, then
$c_{m+m'-2}=\sum_{j,k}a_jb_k\,\langle\varphi|_{pq}(s_j\otimes s'_k)$, and each term is a stabilizer state or $0$ by (F2).
Hence $\chi(c_{m+m'-2})\le\chi(c_m)\,\chi(c_{m'})$.

**$\chi(c_4)\le2$**, explicitly:
$$c_4=|0000\rangle+i\!\!\sum_{|x|=2}\!|x\rangle-|1111\rangle=(|00\rangle+i|11\rangle)^{\otimes2}+i\,(|01\rangle+|10\rangle)^{\otimes2}.$$
Check: $(|00\rangle+i|11\rangle)^{\otimes2}=|0000\rangle+i|0011\rangle+i|1100\rangle-|1111\rangle$ and
$i(|01\rangle+|10\rangle)^{\otimes2}=i(|0101\rangle+|0110\rangle+|1001\rangle+|1010\rangle)$; the six weight-2 strings appear
once each with coefficient $i$. Both terms are products of two-qubit stabilizer states.

With $m=6$, $m'=4$ and [[S0007]] ($\chi(\mathrm{cat}_6)\le3$): $\chi(c_8)\le3\cdot2=6$.

### Conclusion

$6\le\chi(\mathrm{cat}_8)\le6$. The only computational input is [[S0012]] (lower bound); the upper bound
is explicit given the three-term decomposition of $\mathrm{cat}_6$ in [[S0007]].
