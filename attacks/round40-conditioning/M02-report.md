# M02 report: the target is special (flat states and T)

Round 40, line M02, 2026-10-31. Proofs: `M02-note.md`. Cards: `cards-M02/`, S4550 to S4556, all `status: proved`.

## Verdict

**No superquadratic bound. The line's hope is answered: a block does cost a bounded number of qubits for $T$, and that gives only a better constant.** The factor $2$ per block of S2301 is not what stops the recursion at $T$. What stops it is (depth at most $n$) times (guaranteed block at most $n/\log t$), and flatness touches neither.

## Proved

With $F=\cos^2(\pi/8)$, $\beta=\log_2(1/F)=0.2284$, $L=\log_2(2t)$.

- **S4550, code mass.** A stabilizer group of rank $\ell$ captures at most $F^\ell$ of $T^{\otimes n}$, and of any $\phi^{\otimes n}$ with its own $F_\phi$. So a code of dimension $2^k$ has mass at most $F^{n-k}$, against $2^kF^n$ from fidelity. Tight on product codes. Short induction on the last qubit.
- **S4551, the tree on $T$.** $A_j=(X_j+Y_j)/\sqrt2$ is a Clifford fixing $T^{\otimes n}$. If $g$ has a letter $Z$ then $P_gv$ and $Q_gv$ are Clifford images, so $v_+$ has rank at most $t-r$ too, and the term $D$ of S2301 disappears. If every nonidentity element of $A$ has a letter $Z$ on a set $J$, then $\|P_Hv\|^2\le2^{-a}F^{\mathrm{rk}H-2|J|}$ for all $H\supseteq A$, and $F^{-(n-2|J|)}\le\Xi(P_Av)\le F^{-n}$. So a covered generator costs at most two qubits, a factor $F^{-2}=1.373$ against $2$. Tight at $Z_1Z_2$.
- **S4552, chain theorem.** If $V$ is spanned by $t$ stabilizer states and $\pi=\|P_VT^{\otimes n}\|^2$, $J=\beta n-2L-2-\log_2(1/\pi)\ge0$, then $t\ge J^2/(8\beta L)$. So $\chi_\delta(T^{\otimes n})\log_2(2\chi_\delta)\ge(\frac\beta8-o(1))n^2$, exact and robust. S4391 gives $\frac{\beta^2}8$. The gain is $1/\beta=4.38$. Every generator costs one bit of mass, that is $4.38$ qubits of budget.
- **S4553.** A block fixed by a Pauli of weight $w$ gives $\chi(T^{\otimes(n-w)})\le t-q$, the child being $T^{\otimes(n-w)}$ exactly. By S0011, no term of a six-term decomposition of $T^{\otimes6}$ has a pure qubit.
- **S4554, anatomy.** Every product of Pauli projections is $cU\Pi$ with $U$ Clifford and $\Pi$ one code projector; anticommuting steps kill nothing; at most $n$ steps matter. The certificate barrier S4455 extends to $T$: there are lists of size $\frac23n^2+2n+3$ to which no stabilizer state is orthogonal.
- **S4555.** A chain of quadratic phases connected at overlap $\frac12$, of any length $t\le2^{n-4}$, in which no Pauli fixes more than $\frac89(n+1+\log_2t)+1$ terms. So overlap data cannot give a popular Pauli.
- **S4556.** Along a whole chain the geometric mean cost is at least $1/F=1.17$, so cost $1+o(1)$ is false there. On even blocks $\langle X^{B_i}\rangle$ the conditional mass of a one-dimensional code gains exactly $\frac2{1+2^{-m/2}}$ per generator, while the true extent cost is between $1$ and that factor.

## What actually happens on a flat target

- At the root, $\mathbb E_{g\in H}\|Q_gv\|^2\approx\frac12$, and $v=Pv+\mathbb E_g(v-gv)$ repeats the same $v$ in every child. The telescoped children $P_{g_1}\cdots P_{g_{j-1}}Q_{g_j}v$ have mass $2^{-j}$ exactly on $Z$-covered groups, so only $O(1)$ of them matter.
- Mass of the projected target falls by one bit per generator, and in the worst chains that is exact (S4556).
- Extent does not fall by one bit: the primal expansion in the $2^n$ optimal product states gives $\Xi(P_Av)\le\Xi(v)$ on covered chains and on even blocks. The lower bound is the problem. Fidelity is a poor proxy, and on covered chains $\Xi$ is pinched between $F^{2|J|}F^{-n}$ and $F^{-n}$.

## Failed, and exactly where

1. **"Bounded qubits per block implies $n^{2+\epsilon}$" is false.** With depth at most $n$ (S4554) and guaranteed block $1+\frac{n-j}{2L}$ at depth $j$ (a cluster certified at threshold $(2t)^{-1}$ in a proper code), any chain outputs at most $n+\frac{n(n+1)}{4L}$, even at cost $1$. S4552 is within a factor $8.8$ of this. S2301 read as "$\gamma=1+\epsilon$ gives $n^2/(\epsilon L)$" is wrong at $T$: the depth it needs exceeds $n$.
2. **Cost $1+o(1)$.** Not proved for one generator, false on average along a whole chain.
3. **Conditional code lemma.** $\|P_Hv\|^2\le F^{\mathrm{rk}H-\mathrm{rk}A}\|P_Av\|^2$ is false, at $A=\langle-X_1X_2\rangle$, $H=\langle A,Z_1Z_2\rangle$. It holds in the form S4551 only for $Z$-covered $A$.
4. **Keeping chains covered.** A cluster group with no letter $Z$ is diagonal in one frame $\sigma\in\{X,Y\}^n$, and there the sign cannot be controlled: the product of two good generators is bad.
5. **The fold $v=v_++A_jv_+$.** It makes $g$ maximally popular at the price of a factor $2$ in length, as in S3601. No lower bound comes from it.

Where flatness helps and where not: it controls mass, so it fixes the cost per generator. Block size comes from S2300 merging, whose cost $2L$ bits per term does not see the target.

## Tests

$t=1,2$, product codes, all Bell groups at $n=2$, $Z_1Z_2$, $n=3$ cat, exact values S0005, S0010, S0011. Zero target excluded by $\pi>0$. The gadget S4532 does not apply: its target is a stabilizer state, $F_\phi=1$, $\beta=0$.

## Next step

The requirement along a chain is multiplicative: for $n^{2+\epsilon}$ the rank must fall by a fraction $(2+\epsilon)\frac{\ln n}n$ per step, a block of $n^{1+\epsilon}\log n$ at rank $n^{2+\epsilon}$. The one place the cap can break is a *multi-cluster generator*: at depth $j$ a generator kills every term fixed by an element of a coset of size $2^j$, while S2300 certifies one cluster. So: for a list with $T^{\otimes n}$ in its span, find an isotropic group of rank at most $n$ meeting the groups of many more than $n$ clusters with the right signs. This needs linear dependencies among cluster representatives, and it meets a sign obstruction: three elements with product $I$ cannot all be negated. S4555 and S4554(4) show the hypothesis on the span must enter here.
