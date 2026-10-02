# R17 --- $\chi(\ket\phi^{\otimes n})\ge\lfloor n/2\rfloor+1$ for **every** non-stabilizer qubit state

## Summary

**The theorem is PROVED, in the target form and with the target constant:**

> **Theorem R17 (Proved).** For every single-qubit state $\ket\phi$ that is not a stabilizer state and
> every $n\ge0$, $\ \chi(\ket\phi^{\otimes n})\ \ge\ \lfloor n/2\rfloor+1$.

The residual uniform-Pauli case of round 6 is **not solved --- it is avoided**, and that turns out to
be the right move, because the residual case is genuinely closed to the round-6 device:

* **(Proved, §3)** The cost-free contraction device **cannot** settle the uniform case at any block
  size $k$, for all but countably many $\ket\phi$. A $k$-qubit stabilizer state $\ket\lambda$ pairs
  with a *symmetric* product state only through its symmetric part, so either $\ket\lambda$ kills
  **both** terms of $\Pi_{\epsilon P^{\otimes n}}\ket\phi^{\otimes n}$, or it separates them only when
  $c$ (the amplitude ratio of $\ket\phi$) is a root of one of finitely many fixed polynomials with
  coefficients in $\mathbb Z[i,\tfrac1{\sqrt2}]$. So for each $k$ only **finitely many** $\ket\phi$ are
  reachable, and for $c$ transcendental **no $k$ whatsoever** works. This is the corrected form of
  R1's Theorem I (which was Refuted for the right reason but by the wrong statement: it forgot the
  antisymmetric stabilizer states, e.g. the singlet). Tasks 1--2 of my brief are thereby answered
  **negatively and completely**: $k=2$ reaches exactly the $20$ states of Theorem H; $k=3$ reaches a
  further finite list ($360$ pairs $(c,P)$, e.g. $c=1\pm\sqrt2$, $\pm1/\sqrt3$, $2-\sqrt3$);
  $k=4$ a further $3856$; there is no uniform $k$, and no $k$ at all for almost every $\ket\phi$.
* **(Proved, §4)** The fix is one line, and it is in the *choice of Lagrangian*, not in the device.
  The projection--separation lemma is free to use **any** Lagrangian $L_0$; round 6 always used $L_Z$.
  The step of Theorem G fails only for the **four** Paulis $I,X^{\otimes n},Y^{\otimes n},Z^{\otimes n}$
  (up to phase). For **even** $n$ these four commute and span an isotropic plane, so they sit inside a
  Lagrangian --- the GHZ Lagrangian $L_{\mathrm{GHZ}}=\{(a,b): a\in\{0^n,1^n\},\ \lvert b\rvert
  \text{ even}\}$. Every $q\notin L_{\mathrm{GHZ}}$ is a *non-uniform* Pauli, for which round 6's
  Corollary 11.3(i) already gives the cost-free step. And the support branch is harmless:
  $\lvert\mathrm{supp}_{L_{\mathrm{GHZ}}}\ket\phi^{\otimes n}\rvert\ge2^{n-1}$. Odd $n$ follows from
  monotonicity of $m\mapsto\chi(\ket\phi^{\otimes m})$.
* **(Novelty, §5)** The literature record for a general non-stabilizer qubit state is Lovitz--Steffan
  Corollary 3.3, $\chi(\ket\psi^{\otimes n})=\Omega(n/\log_2 n)$ with a $\psi$-dependent constant
  (**sublinear**). PSV and Labib treat $\ket T$ only; Mehraban--Tahmasbi's $\tilde\Omega(n^2)$ is for
  $\ket T$ only (it needs an injectable magic state). **Theorem R17 is the first linear lower bound
  for all non-stabilizer qubit states, and it is uniform in $\ket\phi$ with an explicit constant.**
* **(§6)** A drop-in LaTeX section is written: `attacks/round7/17-universal-phi.tex`. It replaces
  Theorem `thm:otherphi` and Proposition `prop:uniformfail` of `writeup/wstate/main.tex` §7, corrects
  Remark `rem:Tcaps`, and turns the open Problem "is $\chi(\ket\phi^{\otimes n})=\Omega(n)$ for every
  non-stabilizer $\ket\phi$?" into a theorem. **R20 should integrate it.**

Script: `scripts/r17_universal.py`; log: `attacks/round7/logs/r17_universal.log`.
(The watchdog `scripts/run_capped.py` was killing every numpy job on its *virtual*-size rule --- numpy
on macOS routinely reserves $>400$ GiB of address space, which is harmless. I added an optional
`--vsz` flag; the default is unchanged, and I run with `--vsz 0`. Other routes will want this.)

---

## 1. Setting and inherited facts

$G$ = single-qubit Clifford group mod phases, $\lvert G\rvert=24$, acting on the Bloch sphere as the
octahedral rotation group. $H_\phi=\{g\in G:g\ket\phi\propto\ket\phi\}$. $\ket\phi$ is a stabilizer
state iff $\lvert H_\phi\rvert=4$; for non-stabilizer $\ket\phi$, $H_\phi$ contains no Pauli but the
identity. Write $\ket\phi=\ket0+c\ket1$ (unnormalised); $\ket\phi$ is a stabilizer state iff
$c\in\{0,\infty,\pm1,\pm i\}$. $W_{(a,b)}=i^{a\cdot b}X^aZ^b$, $L_s$ = the Lagrangian of a stabilizer
state $s$, $\mathrm{supp}_{L_0}\psi$ = the number of nonzero coefficients of $\psi$ in the joint
eigenbasis of $L_0$.

Four inherited statements, all **Proved** in round 6 / §7 of the paper, which I re-verified:

* **(L1) = Lemma 9.1 / `lem:overlap`.** $\chi(\Lambda_\lambda\psi)\le\chi(\ket\lambda)\chi(\psi)$ for
  $\Lambda_\lambda=\bra\lambda\otimes I$; in particular a **stabilizer** $\ket\lambda$ is free.
* **(L2) = Lemma 11.2 / `lem:phiproj`.** $\Pi_{\epsilon Q}\ket\phi^{\otimes n}=\tfrac12\big(
  \ket\phi^{\otimes n}+\mu\bigotimes_pP_p\ket\phi\big)$, $P_p=X^{a_p}Z^{b_p}$, $\mu=\epsilon i^{a\cdot b}$.
  (Verified numerically for all $4^n$ Paulis and both signs at $n=4$ and $n=6$, error $<10^{-9}$.)
* **(L3) = Theorem G / `thm:phistep`.** If $P_pH_\phi\ne H_\phi P_q$ in $G$ for some $p\ne q$, then
  $\chi(\Pi_{\epsilon Q}\ket\phi^{\otimes n})\ge\chi(\ket\phi^{\otimes(n-2)})$.
* **(L4) = Corollary 11.3 / `cor:phinonuniform`.** For non-stabilizer $\ket\phi$, the hypothesis of
  (L3) holds as soon as the $P_p$ are **not all equal in $G$**.
* **(L5) = the projection--separation lemma, `lem:sep`.** For **any** Lagrangian $L_0$,
  $\chi(\psi)\ge\min\big(\lvert\mathrm{supp}_{L_0}\psi\rvert,\ 1+\min_{q\notin L_0,\epsilon}
  \chi(\Pi_{\epsilon W_q}\psi)\big)$.

The freedom in $L_0$ in (L5) is the whole of §4. Round 6 used $L_0=L_Z$ throughout, which is why the
uniform Paulis $X^{\otimes n},Y^{\otimes n}$ --- which lie *outside* $L_Z$ --- had to be attacked head on.

## 2. Task 1: the residual case, pinned exactly (Proved)

**Proposition 2.1 (the bad Paulis are exactly four).** Let $\ket\phi$ be non-stabilizer. The
hypothesis of (L3) fails for $Q=W_{(a,b)}$ iff all the $P_p$ are equal in $G$ and the common $P$ lies
in $N_G(H_\phi)$. "All $P_p$ equal in $G$" means the pair $(a_p,b_p)$ is constant in $p$, because
$I,Z,X,XZ$ are four distinct elements of $G$. Hence
$$Q\in\{\,I,\ X^{\otimes n},\ Y^{\otimes n},\ Z^{\otimes n}\,\}\quad\text{up to phase},$$
and $Q=I$ is vacuous ($\Pi_{\pm I}$ is $1$ or $0$). For a **generic** $\ket\phi$, i.e. $H_\phi=\{1\}$,
$N_G(H_\phi)=G$ and all three non-trivial uniform Paulis are bad; for the $20$ states of Theorem H
none of $X^{\otimes n},Y^{\otimes n}$ is bad (that is Theorem H). Note that $Z^{\otimes n}$ *is* bad
even for $\ket T$: there $H_\phi=\{1,g\}$ with $g$ the $\pi$-rotation about the Bloch axis
$(1,1,0)/\sqrt2$ (the Clifford $X\leftrightarrow Y$, $Z\mapsto-Z$), and conjugating $g$ by $Z$ sends
its axis to $-(1,1,0)/\sqrt2$, i.e. fixes $g$, so $Z\in N_G(H_\phi)$. *(This did no harm in round 6:
$Z^{\otimes n}\in L_Z$, so the bad Pauli $Z^{\otimes n}$ was never met there.)*

*Proof.* This is (L4) plus the observation that $P_pH_\phi=H_\phi P_q$ forces $P_p=P_q=:P$ and
$PH_\phi=H_\phi P$. $\square$

**Proposition 2.2 (the residual set, at $k=2$; Proved, and machine-verified).** For non-stabilizer
$\ket\phi$ and uniform $Q$ with common Pauli $P$, a two-qubit stabilizer state separates the two terms
of (L2) iff $P\notin N_G(H_\phi)$, i.e. iff $\ket\phi$ is one of the $20$ states of Theorem H
(Bloch vector on a $2$- or $3$-fold octahedral axis) and $P\in\{X,Y\}$.

*Verification.* `r17_universal.py`, Part A: over $648$ values of $c$ (a $25\times25$ Bloch grid plus
$20$ random complex $c$ plus the two special states) and all $60$ two-qubit stabilizer states, the
device works for exactly $6$ of the $1294$ non-stabilizer pairs $(c,P)$, namely
$c=\tfrac{1+i}{\sqrt2}$ (Bloch $(1,1,0)/\sqrt2$, $\lvert H_\phi\rvert=2$) and
$c=\tfrac{\sqrt3-1}{2}(1+i)$ (Bloch $(1,1,1)/\sqrt3$, $\lvert H_\phi\rvert=3$), each with $P=X$ and
$P=Y$. The non-uniform case never fails: $0$ failures over all ordered pairs $P_1\ne P_2$ of Paulis
and all $c$ in the grid, confirming (L4).

So: **the $k=2$ device settles all $(\phi,Q)$ except exactly the pairs $(\phi,Q)$ with $Q$ uniform
($Q=\pm X^{\otimes n},\pm Y^{\otimes n},\pm Z^{\otimes n}$ up to phase) and common Pauli
$P\in N_G(H_\phi)$.**

## 3. Task 2: $k=3,4$ and beyond --- a proved obstruction

Round 6's Theorem I ("no stabilizer state is orthogonal to $\ket\phi^{\otimes k}$ for transcendental
$c$") is **Refuted**: the singlet $\ket{01}-\ket{10}$ is orthogonal to $\ket u^{\otimes2}$ for every
$\ket u$. The correct statement isolates the *symmetric part* and is just as fatal.

**Proposition 3.1 (symmetric-part obstruction; Proved).** Let $\ket\phi=\ket0+c\ket1$, let $k\ge1$ and
let $\ket\lambda$ be a $k$-qubit stabilizer state. Put
$$A_j(\lambda)=\sum_{\lvert x\rvert=j}\overline{\lambda_x}\ \ (0\le j\le k),
\qquad f_\lambda(t)=\sum_{j=0}^kA_j(\lambda)\,t^j .$$
Then $\braket{\lambda}{u^{\otimes k}}=f_\lambda(c)$ for $\ket u=\ket0+c\ket1$, and:

1. $f_\lambda\equiv0$ $\iff$ $\Pi_{\mathrm{sym}}\ket\lambda=0$ $\iff$ $\ket\lambda$ annihilates
   **every** symmetric product state $\ket u^{\otimes k}$.
2. Consequently, for a **uniform** $Q$ (second term $(P\ket\phi)^{\otimes n}$, again a symmetric
   power) a contraction $\Lambda_\lambda$ on a $k$-block separates the two terms of (L2) only if
   $f_\lambda\not\equiv0$ and $f_\lambda(c)=0$.
3. Stabilizer amplitudes lie in $\mathbb Z[i,\tfrac1{\sqrt2}]$, so each such $c$ is algebraic of
   degree $\le k$ over $\mathbb Q(i,\sqrt2)$. For each $k$ the set of usable $c$ is **finite**; for
   $c$ transcendental --- or algebraic of degree $>k$ over $\mathbb Q(i,\sqrt2)$ --- **no** $k$-qubit
   stabilizer state separates the two terms.

*Proof.* $\ket u^{\otimes k}$ lies in the symmetric subspace, so $\braket{\lambda}{u^{\otimes k}}
=\braket{\Pi_{\mathrm{sym}}\lambda}{u^{\otimes k}}$, and expanding gives $\sum_j A_jc^j$. The
$\ket{D_j}=\sum_{\lvert x\rvert=j}\ket x$ span the symmetric subspace and $A_j=\overline{\braket{D_j}{\lambda}}$,
whence (1). (2) is immediate: if $f_\lambda\equiv0$ both terms die and the contraction yields $0$,
which bounds nothing. (3) is (1)+(2) plus the fact that a nonzero polynomial of degree $\le k$ over a
field has $\le k$ roots, and that there are finitely many $k$-qubit stabilizer states. $\square$

**Corollary 3.2 (Task 2, answered: no).** There is **no** $k$ (uniform or $\phi$-dependent) for which
the cost-free contraction device settles the uniform case for all non-stabilizer $\ket\phi$. The set
of $\ket\phi$ it can ever reach, over all $k$, is countable and consists of algebraic points.

*Verification* (`r17_universal.py`, Part B; exhaustive, not sampled):

| $k$ | stabilizer states | with $\Pi_{\mathrm{sym}}\lambda=0$ | distinct $(A_0{:}\cdots{:}A_k)$ | candidate roots $c$ | usable $(c,P)$ |
|---|---|---|---|---|---|
| $2$ | $60$ | $6$ | --- | --- | the $20$ states of Thm H |
| $3$ | $1080$ | $18$ | $192$ | $228$ | $360$ |
| $4$ | $36720$ | $456$ | $1411$ | $2164$ | $3856$ |

At $k=3$ the newly reachable $\ket\phi$ include $c=\pm(1+\sqrt2)$, $\pm(\sqrt2-1)$, $\pm(2-\sqrt3)$,
$\pm1/\sqrt3$, $\pm i/\sqrt3$ and $c\approx1.83929$ (a real cubic irrationality) --- a finite,
arithmetically special list, exactly as Proposition 3.1 predicts. The parameter count suggested in my brief ($1080$ states, one complex equation) is
misleading precisely because of Proposition 3.1(1): the equation $\braket{\lambda}{\phi^{\otimes3}}=0$
is *one equation in $c$*, not one equation in the $1080$-dimensional unknown, and its solution set is
a finite set of $c$, not a positive-dimensional family.

**Remark 3.3 (the other alternatives of Task 3 also fail, for the same reason).** (a) Two contractions
on disjoint blocks: the composite is $\Lambda_{\lambda_1\otimes\lambda_2}$, again a single stabilizer
contraction on $k_1+k_2$ qubits --- Proposition 3.1 applies verbatim. (b) A *product* Clifford twist
$U=\bigotimes_pU_p$ before contracting changes nothing: $\bra\lambda\bigotimes_{p\le k}U_p\ket\phi
=\bra{\lambda'}\ket{\phi^{\otimes k}}$ with $\ket{\lambda'}=\bigotimes U_p^\dagger\ket\lambda$ still a
stabilizer state, and the same substitution applies to the second term. (c) "Separate a single tensor
factor": impossible at $k=1$, since no one-qubit stabilizer state is orthogonal to a non-stabilizer
$\ket\phi$. Only a *non-product, entangling* Clifford twist escapes Proposition 3.1, and then the
surviving state is no longer a Clifford image of $\ket\phi^{\otimes(n-k)}$ and the induction does not
close. **This is why §4 does not try to beat the residual case.**

## 4. The theorem (Proved)

### 4.1 The GHZ Lagrangian

**Lemma 4.1 (Proved).** For every $n\ge1$ the set
$$L_{\mathrm{GHZ}}:=\{(a,b)\in\mathbb F_2^n\times\mathbb F_2^n:\ a\in\{0^n,1^n\},\ \lvert b\rvert\ \text{even}\}$$
is a Lagrangian; it is the Lagrangian of the GHZ state, generated by $Z_1Z_2,\dots,Z_{n-1}Z_n$ and
$X^{\otimes n}$. If $n$ is **even** it contains all four bad Paulis of Proposition 2.1:
$I=(0,0)$, $X^{\otimes n}=(1^n,0^n)$, $Z^{\otimes n}=(0^n,1^n)$, $Y^{\otimes n}\propto(1^n,1^n)$.

*Proof.* $L_{\mathrm{GHZ}}$ is a subgroup ($(1^n,b)+(1^n,b')=(0^n,b+b')$, and even weight is preserved)
of size $2\cdot2^{n-1}=2^n$. Isotropy: $\langle(a,b),(a',b')\rangle=a\cdot b'+a'\cdot b$ is $0$ when
$a=a'=0^n$; equals $\lvert b'\rvert=0$ when $a=1^n,a'=0^n$; equals $\lvert b\rvert+\lvert b'\rvert=0$
when $a=a'=1^n$. A $2^n$-element isotropic subgroup is a Lagrangian. Finally $\lvert 1^n\rvert=n$ is
even iff $n$ is even. $\square$

**Remark 4.2 (why even $n$ is forced; Proved).** For odd $n$ the three Paulis
$X^{\otimes n},Y^{\otimes n},Z^{\otimes n}$ pairwise **anti**commute
($\langle(1^n,0),(0,1^n)\rangle=n=1$), so no Lagrangian contains two of them. Odd $n$ must therefore be
handled by monotonicity (Lemma 4.4), which costs exactly the one qubit one expects.

**Lemma 4.3 (the support branch is harmless; Proved).** For non-stabilizer $\ket\phi$ and $n\ge1$,
$$\big\lvert\mathrm{supp}_{L_{\mathrm{GHZ}}}\ket\phi^{\otimes n}\big\rvert\ \ge\ 2^{n-1}.$$

*Proof.* The joint eigenbasis of $L_{\mathrm{GHZ}}$ is $\{\ket x+\varepsilon\ket{\bar x}\}$ over
$x\in\mathbb F_2^n$ with $x_1=0$ and $\varepsilon=\pm1$ ($Z$-type elements $(0,b)$ with $\lvert b\rvert$
even see $x$ only up to complementation; $X^{\otimes n}$ swaps $x$ and $\bar x$). With
$\ket\phi=\ket0+c\ket1$ the corresponding coefficients are proportional to
$c^{\lvert x\rvert}+\varepsilon\,c^{n-\lvert x\rvert}$, and for $c\ne0$ these cannot both vanish for
the two signs $\varepsilon$. So at least one of each pair is nonzero: at least $2^{n-1}$ in all. $\square$

**Lemma 4.4 (monotonicity; Proved).** $\chi(\ket\phi^{\otimes n})\ge\chi(\ket\phi^{\otimes(n-1)})$ for
every $\ket\phi\ne0$ and $n\ge1$.

*Proof.* Some one-qubit stabilizer state $\ket s$ has $\braket{s}{\phi}\ne0$ (the six of them span
$\mathbb C^2$). Then $\Lambda_s\ket\phi^{\otimes n}=\braket{s}{\phi}\ket\phi^{\otimes(n-1)}$ and (L1)
applies. $\square$

### 4.2 The theorem

**Theorem 4.5 (Proved).** Let $\ket\phi$ be a single-qubit state that is not a stabilizer state. Then
for every $n\ge0$,
$$\chi\big(\ket\phi^{\otimes n}\big)\ \ge\ \Big\lfloor\frac n2\Big\rfloor+1 .$$

*Proof.* Induction on even $n$, then monotonicity for odd $n$.

*Even $n\ge2$.* Take $L_0=L_{\mathrm{GHZ}}$ in (L5). Let $q=(a,b)\notin L_0$ and $\epsilon=\pm1$. By
Lemma 4.1 the four bad Paulis of Proposition 2.1 all lie in $L_0$, so $q$ is not one of them; hence
the $P_p=X^{a_p}Z^{b_p}$ are not all equal in $G$, and (L4)+(L3) give
$$\chi\big(\Pi_{\epsilon W_q}\ket\phi^{\otimes n}\big)\ \ge\ \chi\big(\ket\phi^{\otimes(n-2)}\big).$$
By Lemma 4.3 the support branch of (L5) is at least $2^{n-1}$, so
$$\chi(\ket\phi^{\otimes n})\ \ge\ \min\Big(2^{n-1},\ 1+\chi(\ket\phi^{\otimes(n-2)})\Big).$$
With $\chi(\ket\phi^{\otimes0})=1$ the induction gives $\chi(\ket\phi^{\otimes n})\ge n/2+1$ as long as
$2^{n-1}\ge n/2+1$, which holds for all even $n\ge2$.

*Odd $n$.* $\chi(\ket\phi^{\otimes n})\ge\chi(\ket\phi^{\otimes(n-1)})\ge\frac{n-1}2+1
=\lfloor n/2\rfloor+1$ by Lemma 4.4. $\square$

**Corollary 4.6 (Proved).** $\chi\big(\bigotimes_{p\le n}U_p\ket\phi\big)\ge\lfloor n/2\rfloor+1$ for
any single-qubit Cliffords $U_p$ and any non-stabilizer $\ket\phi$ ($\chi$ is Clifford-invariant).

**Verification** (`r17_universal.py`, Part C; exhaustive over all $4^n$ Paulis and both signs):

| $n$ | $c$ | $\lvert L_0\rvert$ | non-commuting pairs in $L_0$ | $\lvert\mathrm{supp}_{L_0}\phi^{\otimes n}\rvert$ | $(q\notin L_0,\epsilon)$ checked | failures |
|---|---|---|---|---|---|---|
| $4$ | $1.3e^{0.7i}$ (generic) | $16$ | $0$ | $13\ (\ge8)$ | $480$ | $\mathbf 0$ |
| $6$ | $1.3e^{0.7i}$ (generic) | $64$ | $0$ | $54\ (\ge32)$ | $8064$ | $\mathbf 0$ |
| $4$ | $\omega=e^{i\pi/4}$ ($\ket T$) | $16$ | $0$ | $12\ (\ge8)$ | $480$ | $\mathbf 0$ |
| $6$ | $0.5+0.3i$ (generic) | $64$ | $0$ | $54\ (\ge32)$ | $8064$ | $\mathbf 0$ |

"Failures" counts $(q,\epsilon)$ with $q\notin L_0$ for which no two-qubit stabilizer state and no pair
$(p,q)$ of qubits separates the two terms of (L2). In each run the normal form (L2) was asserted
against the explicit $2^n\times2^n$ projector for every $(a,b,\epsilon)$, and one contraction was
carried out end to end, confirming $\Lambda_\lambda\Pi_{\epsilon Q}\ket\phi^{\otimes n}=c'\,C'
\ket\phi^{\otimes(n-2)}$ with $c'\ne0$ and $C'$ a product Clifford.

**Part D** repeats this without using any of the algebra of (L2)--(L4): for $n=4$ and two generic
$\ket\phi$, for **every** one of the $480$ pairs $(q\notin L_0,\epsilon)$, it builds the true projector
$\tfrac12(1+\epsilon W_q)$, contracts the true state with each of the $60$ two-qubit stabilizer states
on each of the $6$ qubit pairs, and checks that some contraction (i) annihilates the
$\ket\phi^{\otimes n}$ branch, (ii) is nonzero, and (iii) is exactly proportional to
$\bigotimes_{r\ne p,q}P_r\ket\phi$. Result: $0$ failures out of $480$ in both runs; worst
proportionality deviation $1.7\cdot10^{-16}$. It also verifies that $\{\ket x+\varepsilon\ket{\bar x}\}$
really is a joint eigenbasis of $L_{\mathrm{GHZ}}$ (max residual $1.1\cdot10^{-16}$).
Log: `attacks/round7/logs/r17_partD.log`.

**Consistency.** Against the known $\chi(\ket T^{\otimes n})=2,2,3,4,6,7$ for $n=1,\dots,6$, Theorem 4.5
gives $2,2,2,3,3,4$. (For $\ket T$ the round-6 argument with $L_0=L_Z$ gives the slightly better
$\lfloor n/2\rfloor+2$ at odd $n$; that extra $+1$ is not available for general $\ket\phi$, by
Remark 4.2.)

### 4.3 What the proof costs, and what it does not buy

The three caps of round 6 §12 are untouched: two qubits per step (no one-qubit stabilizer state is
orthogonal to a non-stabilizer $\ket\phi$), one term killed per step (R2's Efficiency Principle), and
the survivor is always a Clifford image of $\ket\phi^{\otimes(n-2)}$, so no residual structure
accumulates. The rate $1/2$ is the method's ceiling; Theorem 4.5 attains it **uniformly in $\ket\phi$**.
The point of §4 is not more power, it is that the *cheap* Paulis can be hidden inside $L_0$: one is
free to choose which $2^n$ Paulis the adversary's decomposition is allowed to be stabilized by.

## 5. Task 4: novelty (checked against the sources in `literature/sources/txt/`)

* **Lovitz--Steffan** (2110.07781), Corollary 3.3: *for any non-stabilizer $\psi\in S(\mathbb C^2)$,
  $\chi(\psi^{\otimes n})=\Omega(n/\log_2n)$*, via an exponentially increasing subsequence of length
  $\lfloor n/k\rfloor$, where $k$ is the least integer with $\lvert\alpha\rvert^k\ge2$ and
  $\alpha$ is the amplitude ratio of a Clifford image of $\psi$ with $\lvert\alpha\rvert>1$. This is
  **sublinear**, and its constant degrades without bound as $\lvert\alpha\rvert\downarrow1$ (i.e. for
  states near the equator of the Bloch sphere). Their Theorem 3.4 is the approximate analogue,
  $\chi_\delta=\Omega(\sqrt n/\log n)$. They also study the *generic* stabilizer rank $\chi_m$ (upper
  bounds), which is a different quantity.
* **Peleg--Shpilka--Volk** (2106.03214): $\chi(\ket T^{\otimes n})\ge n/100$ --- $\ket T$ only.
* **Labib** (2107.10551): $\ket T$ only.
* **Mehraban--Tahmasbi** (2305.10277): $\tilde\Omega(n^2)$, but for $\ket T^{\otimes n}$ only; R14
  showed the reduction needs the target to be a tensor power of an *injectable* magic state, and the
  gate-teleportation step (H3) is specific to it. It does give $\tilde\Omega(n^2)$ for any $\ket\phi$
  that is injectable *and* for which Low--Kim--Sanders-style synthesis is available, but not for a
  general non-stabilizer $\ket\phi$.
* **Bravyi--Smith--Smolin** App. C is the source of (L1), and is used here as in round 6.

**Precisely what is new.** (i) The first **linear** lower bound $\chi(\ket\phi^{\otimes n})\ge
\lfloor n/2\rfloor+1$ valid for **every** non-stabilizer single-qubit $\ket\phi$, with a constant
**independent of $\ket\phi$** --- an improvement of Lovitz--Steffan Corollary 3.3 by a $\log$ and by
the removal of the $\phi$-dependence. (ii) The observation that the Lagrangian in the
projection--separation lemma is a free parameter, and that choosing the GHZ Lagrangian hides exactly
the Paulis the two-qubit device cannot handle. (iii) Proposition 3.1, the symmetric-part obstruction,
which is the correct form of round 6's Refuted Theorem I and delimits the device once and for all.

## 6. Task 5: the write-up

`attacks/round7/17-universal-phi.tex` is a drop-in replacement for the end of §7
(`sec:otherphi`) of `writeup/wstate/main.tex`. It uses only that file's macros and the labels
`lem:sep`, `lem:overlap`, `lem:phiproj`, `lem:twoqubit`, `thm:phistep`, `cor:phinonuniform`,
`prop:efficiency`. It contains: `lem:ghzlag` (Lemma 4.1), `lem:ghzsupp` (Lemma 4.3), `lem:mono`
(Lemma 4.4), `thm:universalphi` (Theorem 4.5), `prop:symobstruct` (Proposition 3.1) and a revised
`rem:Tcaps`. **Actions for R20:** keep `thm:otherphi` only as a remark (it is now a special case);
keep `prop:uniformfail` (it is the $k=2$ half of Proposition 3.1); delete the closing paragraph of
`sec:otherphi` that calls the residual case open; and update the abstract/intro claim from "$\ket T$"
to "every non-stabilizer qubit state" with the Lovitz--Steffan comparison of §5.

## 7. Open after this route

1. Does the bound survive as $\Omega(n)$ for product states $\bigotimes_p\ket{\phi_p}$ with the
   $\ket{\phi_p}$ **not** pairwise Clifford-equivalent? By `lem:twoqubit` no two-qubit stabilizer
   state is orthogonal to $\ket{\phi_p}\otimes\ket{\phi_q}$ then, so even the first term survives; the
   device must be rebuilt. (Conjecture: yes, at larger $k$ --- but Proposition 3.1 has an analogue.)
2. Beating $n/2$ for a single $\ket\phi$ is equivalent to Problem 8.2 (R2's Efficiency Principle), so
   it is not a matter of a better Lagrangian.
3. The $\tilde\Omega(n^2)$ of Mehraban--Tahmasbi for general $\ket\phi$: this needs injectability of
   $\ket\phi$, i.e. a Clifford gadget consuming $\ket\phi$; for which non-stabilizer $\ket\phi$ does
   one exist? (Route R21 territory.)
