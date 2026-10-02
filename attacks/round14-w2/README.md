# Round 14: the $w=2$ fold buys nothing (2026-09-18)

**Question.** Round 13 closed the Pauli-pair ($w=1$) route for $b\le6$ ($\nu(T^{\otimes7})=6$). Is the framework too narrow?
Fold with two magic bras: a *$w=2$ unit* on $m$ qubits is $(\bra{TT}\otimes I)s$, $s\in\mathrm{Stab}_{m+2}$, and
$\nu_2(\psi)=\min\{\chi(B):(\bra{TT}\otimes I)B\propto\psi\}$. A stabilizer state read as a map sends stabilizer states to
stabilizer states, so $\chi(T^{\otimes(n+m-2)})\le\nu_2(T^{\otimes m})\,\chi(T^{\otimes n})$ and
$\alpha\le\log_2\nu_2(T^{\otimes m})/(m-2)$ (QPG Theorem 4 with $k=2$ and an arbitrary $B$; a non-product 2-qubit bra is not
available from $T^{\otimes n}$, and Cliffords on the contracted qubits are absorbed in $s$, so $\bra{TT}$ is the general case).
Trivially $\nu_2(T^{\otimes m})\le\nu(T^{\otimes(m-1)})$ ($T\otimes$ a $w=1$ unit is a $w=2$ unit), and products of two $w=1$
lifts give nothing new. Targets that would beat $\log_23/4$: $\nu_2(T^{\otimes5})\le2$ ($1/3$), $\nu_2(T^{\otimes6})\le2$ ($1/4$),
$\nu_2(T^{\otimes7})\le3$ ($0.317$), $\nu_2(T^{\otimes8})\le5$ ($0.387$).

**Tools** (`w2.py`). (a) Exact unit test: $u=\bra{TT}s$ is fixed by $G=\{Q: I\otimes Q\in\mathrm{Stab}(s)\}$, $\dim G\ge m-2$, so
$u=C(\ket{0^j}\otimes\phi)$ with $\phi$ on $\le2$ qubits and $u$ is a unit iff $\phi$ is; the $w=2$ units on 1 and 2 qubits are
tabulated from $\mathrm{Stab}_3$, $\mathrm{Stab}_4$ (66 and 3300 rays). (b) Unit projection as in round 13: for $(Q,\sigma)\in G$,
$\Pi_{-\sigma Q}$ kills the unit and maps every other $w=2$ unit to a $w=2$ unit or $0$; hence $\nu_2(A)\le k$ needs a signed
abelian subgroup of dimension $m-2$ inside $\{(Q,\sigma):\nu_2(\Pi_{-\sigma Q}A)\le k-1\}$ (`nec`, recursive, exact at $k=1$).

**Results** (`logs/`).

| $m$ | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|
| $\nu_2(T^{\otimes m})$ | 1 | 2 | 2 | **3** | **3** | $\in[4,6]$ |
| $\nu(T^{\otimes(m-1)})$ | 1 | 2 | 2 | 3 | 3 | $[5,6]$ |

* $T^{\otimes5}$, $T^{\otimes6}$: no Pauli projection is a $w=2$ unit at all (cheap set empty, 25 and 33 classes) — $\nu_2\le2$ FALSE.
* $T^{\otimes7}$: for all 42 classes $\nu_2(A_Q)\le2$ fails already at the necessary condition (cheap set empty, 227 s) —
  $\nu_2(T^{\otimes7})\le3$ FALSE.
* Controls: 120 random $w=2$ units accepted, random vectors and generic 2-unit sums rejected, planted 2-unit vectors pass
  `nec`; at the same depth as the $T^{\otimes7}$ run the chain **accepts** the known-true $\nu_2(T^{\otimes5})\le3$ and
  $\nu_2(T^{\otimes6})\le3$ ($=\mathrm{cat}_6\otimes\Phi$; cheap classes $ZZ$, $Z^{\otimes4}$, $XX$, $X^{\otimes4}$ types, 360 signed
  Paulis), so the empty cheap sets are not an artefact.

**Conclusion.** Through $m=6$ the second bra gains exactly nothing ($\nu_2(T^{\otimes m})=\nu(T^{\otimes(m-1)})$), and the first three
beating targets are refuted, none of them closely (empty cheap sets). The only target left in reach of the trivial bound is
$\nu_2(T^{\otimes8})\le5$ (trivial bound $\nu(T^{\otimes7})=6$), a 4-level chain on 8 qubits — C++ and hours, with no sign in the data
that the fold ever separates from $w=1$. Together with round 13: the uniform-lift/unit technique is exhausted for the exponent.
Natural conjecture: $\nu_w(T^{\otimes m})=\nu(T^{\otimes(m-w+1)})$.
