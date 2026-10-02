# Round 16 verification A: routes 09, 03/10, 05 (adversarial referee)

Started 2026-09-19. Hand verification only (no computation). Items:

1. Route 09: $\chi(T^{\otimes n})\ge\chi(\mathrm{cat}_n)+1$, hence $\chi(T^{\otimes7})\ge7$; identity $\chi(T^{\otimes n})=\chi(\mathrm{cat}_n+\lambda D_n)$ for $\lambda\notin\mathbb Q(i)$.
2. Route 03 Thm 5.1 / route 10 Thm C2: excess reduction $\chi(\psi_C)\ge\min(\chi(\mathrm{cat}_{d+2}),\chi(T^{\otimes d}))$; corollary for $\mathrm{cat}_6\otimes\mathrm{cat}_4$, $\mathrm{cat}_5\otimes\mathrm{cat}_5$.
3. Route 05: $\ket{CCZ}\cong\mathrm{cat}_4$, $\ket{CS}\cong\mathrm{cat}_3$ under Cliffords.

## 2026-09-19, entry 1: item 1 (route 09, $\chi(T^{\otimes n})\ge\chi(\mathrm{cat}_n)+1$)

Checked line by line.

- **Decomposition $T^{\otimes n}=C_n+\omega D_n$.** Even $w$: $\omega^w=i^{w/2}$; odd $w$: $\omega^w=\omega\cdot i^{(w-1)/2}$. So $C_n=\sum_{\mathrm{even}}i^{\lvert x\rvert/2}\ket x$ is exactly the brief's (unnormalised) $\mathrm{cat}_n$, and $C_n,D_n\in\mathbb Z[i]^{2^n}$. Normalisation irrelevant ($\chi$ is scale invariant).
- **$\mathbb Q(i)$-rationality.** Every stabilizer state is a scalar times a vector in $\{0,\pm1,\pm i\}^{2^n}$ (support affine, amplitude $i^{\ell}(-1)^q$). So $W=\mathrm{span}_{\mathbb C}(s_j)$ with $s_j\in\mathbb K^{2^n}$, $\mathbb K=\mathbb Q(i)$; then $W=V\otimes_{\mathbb K}\mathbb C$ with $V=\mathrm{span}_{\mathbb K}(s_j)$, and $W=\ker M$ for $M$ whose rows are a $\mathbb K$-basis of $V^{\perp}$ (dimension count: $\dim_{\mathbb C}\ker M=N-\dim_{\mathbb K}V^\perp=\dim W$). $T^{\otimes n}\in W$ gives $MC_n+\omega MD_n=0$ with $MC_n,MD_n\in\mathbb K^{\,\cdot}$; since $\omega\notin\mathbb K$ ($[\mathbb Q(\omega):\mathbb Q]=4$), $MC_n=MD_n=0$. **Correct.** The coefficient-field remark (Cramer on a nonsingular minor of the independent $\hat s_j$) is also correct but is not needed for the theorem.
- **Parity projection.** $\Pi_+=\tfrac12(1+Z^{\otimes n})$: for a stabilizer state $s$, either $\pm Z^{\otimes n}\in\mathrm{Stab}(s)$ ($\Pi_+s\in\{s,0\}$) or $Z^{\otimes n}$ anticommutes with some stabilizer ($\Pi_+s$ is a stabilizer state of norm $1/\sqrt2$). So $\Pi_+W$ is stabilizer-spanned, contains $\Pi_+C_n=C_n$, hence $\dim\Pi_+W\ge\chi(\mathrm{cat}_n)$. $D_n\ne0$ is odd-supported, $D_n\in W\cap\ker\Pi_+$. Rank–nullity: $\chi(T^{\otimes n})=\dim W\ge\chi(\mathrm{cat}_n)+1$. **Correct.**
- **Sanity:** $n=1,2,3$ give $2,2,3$ (tight); $n=4,5,6$ give $3,4,4\le4,6,6$. No contradiction with any known value.
- **$D_n=X_1S_1^\dagger C_n$:** $(X_1S_1^\dagger C)(y)=(-i)^{1-y_1}C(y\oplus e_1)$; odd $y$, $y_1=0$: $(-i)\,i^{(\lvert y\rvert+1)/2}=i^{(\lvert y\rvert-1)/2}$; $y_1=1$: $i^{(\lvert y\rvert-1)/2}$. Correct.
- **$\chi(C_n+\lambda D_n)=\chi(T^{\otimes n})$ for $\lambda\notin\mathbb K$:** $\{1,\lambda\}$ is $\mathbb K$-independent iff $\lambda\notin\mathbb K$, so any stabilizer-spanned $W\ni C_n+\lambda D_n$ contains $C_n,D_n$, hence $T^{\otimes n}$; and conversely. Both inequalities, so equality. **Correct** (note it holds for every $\lambda\in\mathbb C\setminus\mathbb Q(i)$, including transcendental $\lambda$).
- **$\chi(T^{\otimes7})\ge7$** rests on $\chi(\mathrm{cat}_7)=6$, which is computer-assisted (note, Thm cat7), as the route says. Given that value the deduction is valid.

Attempted breaks (all fail): (a) could the optimal $W$ fail to contain $D_n$ if the decomposition has dependent terms? No, the argument is about the span. (b) Could $\Pi_+W$ contain $\mathrm{cat}_n$ in a smaller stabilizer-spanned space? $\chi(\mathrm{cat}_n)$ is by definition the minimum over all stabilizer-spanned spaces containing it, so no. (c) Is $\omega\in\mathbb Q(i)$ possible? No. 

**Verdict item 1: CORRECT, confidence 97% (the $n=7$ corollary conditional on the computer value $\chi(\mathrm{cat}_7)=6$).**

## 2026-09-19, entry 2: item 2 (route 03 Thm 5.1, route 10 Thm C2)

Notation: $C\subseteq\mathbb F_2^m$, $\dim C=n$, $L=C^\perp$, $k=m-n$, $d=m-2k=2n-m$, $v=e_i+e_j$, $H=\{x:x_i=x_j\}$, $\pi$ = deletion of coordinates $i,j$.

**Contraction (route 10 Lemma C1 = route 03 M2).** $(\bra{00}-i\bra{11})_{ij}\psi_C$: the $x_i=x_j=0$ part gives $\omega^{\lvert\pi x\rvert}$, the $x_i=x_j=1$ part gives $(-i)\omega^{\lvert\pi x\rvert+2}=\omega^{\lvert\pi x\rvert}$. So the output is $\sum_{x\in C\cap H}\omega^{\lvert\pi x\rvert}\ket{\pi x}$. $\ker(\pi\vert_{C\cap H})\subseteq\{0,v\}$, and $v\in C\cap H$ iff $v\in C$; fibres have constant size, so the output is $1$ or $2$ times $\psi_{C'}$, $C'=\pi(C\cap H)$, never $0$ (the $x=0$ term). A stabilizer bra on a subset of qubits sends stabilizer states to stabilizer states or $0$, so $\chi(\psi_{C'})\le\chi(\psi_C)$. **Correct.**

**Bookkeeping (re-derived).** $\dim(C\cap H)=n$ if $v\in L$, else $n-1$; $\dim C'=\dim(C\cap H)-[v\in C]$; $k'=m-2-\dim C'$; $d'=m-2-2k'$. The four cases give $d'=d,\ d+2,\ d,\ d-2$ for ($v\notin L,v\notin C$), ($v\in L,v\notin C$), ($v\in L\cap C$), ($v\in C\setminus L$). Matches route 10's table. Only $v\in C\setminus L$ loses excess.

**Existence of a good pair when $k\ge2$.** If $e_i+e_j\in C$ for all $i\ne j$ then $C\supseteq E_m$ (even-weight code, $\dim m-1$), so $k\le1$. Hence $k\ge2$ gives $v\notin C$, and contracting it keeps or raises $d$ and lowers $k$ by $1$ or $2$. **Correct.** (Route 03 additionally asks $v\notin L$; after its M0/M1 cleanup $L$ has no weight-$\le2$ words, so this is automatic. Route 10 does not need it: the case $v\in L$, $v\notin C$ gives $d+2$.)

**Route 03 M0/M1 checked.** M0: zero column, $\psi_C=\psi_{C'}\otimes\ket0$, $d\to d+1$. M1, $x_i=x_j$ on $C$: pair phase $\omega^{2x_i}=i^{x_i}$, removed by $S_i^\dagger$; $\mathrm{CNOT}_{i\to j}$ zeroes $j$. Subcase $x_i$ a linear function of the other coordinates: reset $i$, $d\to d+2$. Otherwise two codewords agree off $\{i,j\}$ and differ at $i$ (hence also at $j$), so $v\in C$ and $C=C_1\oplus\langle v\rangle$ with $C_1=\{x\in C:x_i=0\}$ supported off $\{i,j\}$; $\psi_C=\psi_{C_1}\otimes(\ket{00}+i\ket{11})$, $d$ unchanged. **Correct.**

**End cases.** $k=0$: $T^{\otimes m'}$, $m'=d'\ge d$; $\bra0T\rangle=1$ gives monotonicity $\chi(T^{\otimes d})\le\chi(T^{\otimes m'})$. $k=1$, $L=\langle l\rangle$: $C=l^\perp=E_{\lvert l\rvert}\oplus\mathbb F_2^{m'-\lvert l\rvert}$, state $\mathrm{cat}_{\lvert l\rvert}\otimes T^{\otimes(m'-\lvert l\rvert)}$. If $\lvert l\rvert=m'$: $\mathrm{cat}_{m'}$, $m'=d'+2\ge d+2\ge3$, and $\bra0_m\mathrm{cat}_m=\mathrm{cat}_{m-1}$ gives $c_{d+2}\le c_{m'}$. If $\lvert l\rvert<m'$: $i\in\mathrm{supp}\,l$, $j\notin$; $l\cdot v=1$ so $v\notin C$, and $v\ne l$ so $v\notin L$; contraction gives $k=0$, $T^{\otimes(m'-2)}$, $m'-2=d'$. This also covers $\lvert l\rvert\in\{1,2\}$ in route 10 (no cleanup there): valid, just lossy. **Correct.**

Attempted breaks: (a) a contraction that gives $0$ — impossible, the zero codeword survives; (b) $d$ decreasing — only if $v\in C$, which the rule excludes; (c) termination — $m$ drops by 2 each step; (d) tightness examples $\mathrm{cat}_{g+2}$ and $(\ket{00}+i\ket{11})\otimes T^{\otimes g}$ (gain $g$, $k=1$) — correct.

**Corollary.** $\mathrm{cat}_6\otimes\mathrm{cat}_4$: $L=\langle1^60^4,0^61^4\rangle$, $m=10$, $k=2$, $d=6$; $\mathrm{cat}_5\otimes\mathrm{cat}_5$: same parameters. Bound $\min(c_8,\chi(T^{\otimes6}))=6$. Direct check: $\langle\mathrm{cat}_2\rvert$ on qubit $a$ of the first and $b$ of the second gives $\sum\omega^{\lvert x'\rvert+\lvert y'\rvert}$ over $(x',y')$ with $\lvert x'\rvert\equiv x_a=y_b\equiv\lvert y'\rvert$, i.e. exactly all pairs of even total weight, each once: $\mathrm{cat}_{a+b-2}=\mathrm{cat}_8$. So $\chi\ge c_8=6$. **Correct**, conditional on the computer-assisted $c_8=6$ ($c_7=6$, $\chi(T^{\otimes5})=\chi(T^{\otimes6})=6$ for the general corollaries).

**Verdict item 2: CORRECT, confidence 95%** (both write-ups; the only external inputs are the computer-assisted exact values).

## 2026-09-19, entry 3: item 3 (route 05, $\ket{CCZ}\cong\mathrm{cat}_4$, $\ket{CS}\cong\mathrm{cat}_3$)

**The naive diagonal picture indeed fails.** In the gadget coordinates $y\in\mathbb F_2^3$, $x_4=y_1\oplus y_2\oplus y_3$, $\mathrm{cat}_4\cong\sum_y\omega^{\lvert y\rvert+[y_1\oplus y_2\oplus y_3]}\ket y$ has weight values $1,i,i,-1$, i.e. $i^{f}$ with $f=e_1-e_2+2e_3\pmod4$, so it is $S^{\otimes3}\,\mathrm{CS}^\dagger_{12}\mathrm{CS}^\dagger_{13}\mathrm{CS}^\dagger_{23}\,\mathrm{CCZ}\ket{+++}$: three non-Clifford $\mathrm{CS}^\dagger$ factors. Route 05 does **not** use this presentation; it uses a different affine chart of $E_4$ plus a non-diagonal single-qubit Clifford.

**CCZ, checked amplitude by amplitude.** Chart $z(a,b,t)=(t,\ a\oplus t\oplus1,\ b\oplus t\oplus1,\ a\oplus b\oplus t)$: linear part injective, coordinate sum $\equiv0$, so it is an affine bijection $\mathbb F_2^3\to E_4$. With $\omega^{-u}=\omega^{-1}\omega^{u\oplus1}$ for $u\in\{0,1\}$,
$$\omega^{\lvert z\rvert}=i\cdot\omega^{g},\qquad g=t-(a\oplus t)-(b\oplus t)+(a\oplus b\oplus t)=ab(4t-2).$$
Spot checks: $(1,1,1)$: $z=1111$, $\omega^4=-1=i\cdot\omega^2$; $(1,1,0)$: $z=0000$, $1=i\cdot\omega^{-2}$; $(0,0,0)$: $z=0110$, $i=i\cdot1$; $(1,0,0)$: $z=0011$, $i=i\cdot 1$. So (CNOT/X circuit $U_A$ realising $z\mapsto(a,b,t,0)$) $U_A\,\mathrm{cat}_4=i\,\Phi\otimes\ket0$ with $\Phi=\sum\omega^{ab(4t-2)}\ket{abt}=\sum(-i)^{ab}(-1)^{abt}\ket{abt}=\mathrm{CS}^\dagger_{ab}\ket{CCZ}$.

The one non-Clifford-looking step: $\mathrm{CS}^\dagger_{ab}\ket{CCZ}$ is a local Clifford image of $\ket{CCZ}$. Write $\ket{CCZ}=\sum_{ab}\ket{ab}\otimes(\ket0+(-1)^{ab}\ket1)$. The single-qubit Clifford $V=HS^\dagger H=\tfrac12\begin{pmatrix}1-i&1+i\\1+i&1-i\end{pmatrix}$ satisfies $V\ket+=\ket+$, $V\ket-=-i\ket-$. Hence
$$V_t\ket{CCZ}=\sum_{ab}(-i)^{ab}\ket{ab}\otimes(\ket0+(-1)^{ab}\ket1)=\mathrm{CS}^\dagger_{ab}\ket{CCZ}.$$
(This is the same as route 05's "$S_tH_t\Phi=H_t\ket{CCZ}$".) Therefore
$$\ket{CCZ}\otimes\ket0\ =\ -i\,(HSH)_t\,U_A\,\mathrm{cat}_4,$$
an explicit Clifford (CNOTs, $X$'s, one $HSH$ on $t$). **Correct.** Consistent with $\chi(CCZ)=\chi(\mathrm{cat}_4)=2$ and with the fact that CS-count is chart dependent (three $\mathrm{CS}^\dagger$ in the symmetric chart vs one in this chart, related by a Clifford that is not diagonal-plus-CNOT only).

**CS.** $\mathrm{cat}_3$ after $\mathrm{CNOT}_{1\to3}\mathrm{CNOT}_{2\to3}$: $(\ket{00}+i\ket{01}+i\ket{10}+i\ket{11})\otimes\ket0$, amplitude $i^{a+b-ab}$. Apply $S^\dagger\otimes S^\dagger$ and $CZ$: $i^{a+b-ab}(-i)^{a+b}(-1)^{ab}=(-i)^{ab}(-1)^{ab}=i^{ab}$, i.e. $\ket{CS}$. Here a *diagonal* Clifford suffices (the pattern $1,i,i,i$ vs $1,1,1,i$ differ by $i^{a+b}(-1)^{ab}$, quadratic). Route 05's $X\otimes X$ remark is unnecessary but its final $CZ$ remark is the correct reason. **Correct.**

**Verdict item 3: CORRECT, confidence 97%.** Explicit Cliffords: $\ket{CS}\otimes\ket0=CZ\,(S^\dagger\otimes S^\dagger\otimes I)\,\mathrm{CNOT}_{2\to3}\mathrm{CNOT}_{1\to3}\,\mathrm{cat}_3$; $\ket{CCZ}\otimes\ket0\propto(HSH)_t\,U_A\,\mathrm{cat}_4$ with $U_A$ the CNOT/X circuit of the chart $z(a,b,t)$ above.

## Summary verdict

| item | claim | verdict | confidence |
|---|---|---|---|
| 1 | $\chi(T^{\otimes n})\ge\chi(\mathrm{cat}_n)+1$; $\chi(T^{\otimes n})=\chi(\mathrm{cat}_n+\lambda D_n)$, $\lambda\notin\mathbb Q(i)$; $\chi(T^{\otimes7})\ge7$ | CORRECT (the $n=7$ value uses computer $c_7=6$) | 97% |
| 2 | code states: $\chi\ge\min(c_{d+2},\chi(T^{\otimes d}))$; $\mathrm{cat}_6\otimes\mathrm{cat}_4$, $\mathrm{cat}_5\otimes\mathrm{cat}_5$ have $\chi\ge6$ | CORRECT (uses computer $c_8=6$ etc.) | 95% |
| 3 | $\ket{CCZ}\cong\mathrm{cat}_4$, $\ket{CS}\cong\mathrm{cat}_3$ | CORRECT; CCZ needs the non-diagonal $HSH$ on one qubit | 97% |

No breaks found.
