# auto-S43620-symmetric-esr

## Claim

[[S43620]] (Conj ESR). Let $\theta=\log_2(1/\cos^2\frac\pi8)$ and $\delta_m=2^{-cm/2-1}$. ESR says there are $\epsilon>0$ and $c<\theta$ with $\chi_{\delta_m}(T^{\otimes m})>m^{2+\epsilon}$ for large $m$.
- Priority normal, but it is a live open card.
- The goal implies it ([[S43622]]); FLR ([[S42132]]) implies it ([[S43621]]).
- No attempt is recorded on the card itself.

Agent C, run 30, 2026-12-03. Reserved ids: S44300-S44339, above the blocks of PRs 127 and 129-134; the highest is S44260-S44299, of PR 134.

**Why this card.**
- The attempts recorded one reduction away (FLR descent, the EXT_gamma routes) are blind to the target vector. They argue about lists or about rank-extent for all vectors, and they stall at the $\gamma=\frac12$ / S40641 barrier.
- ESR is about vectors within $2^{-cm/2}$ of $T^{\otimes m}$ only. So it may use the symmetries of $T^{\otimes m}$: qubit permutations $S_m$, and on each qubit the Clifford fixing $|T\rangle$.
- At this error, the stabilizer fidelity of a close vector $v$ is at most about $2^{-cm}$. The extent argument then gives only $k\gtrsim m^2$ at $\gamma=\frac12$. A gain must come from structure specific to $T^{\otimes m}$.

## Method

**Hypothesis (exploratory, to be tested).** The symmetry of $T^{\otimes m}$ lets the descent of S42132 (#02-descent) pick its Pauli from a symmetric family. The S40641-type lists, which have no heavy Pauli, cannot be close to $T^{\otimes m}$ without paying in fidelity.

Steps:
1. Average over the symmetry group $G$. If $\|v-T^{\otimes m}\|\le\delta$, then $\|\bar v-T^{\otimes m}\|\le\delta$, where $\bar v=\frac1{|G|}\sum_g gv$. Find what survives of the rank and the list structure: a $G$-orbit of a list, and its weight on the symmetric subspace, where only 18 stabilizer rays are symmetric (round 15).
2. Test against S40641: is a list without heavy Paulis far from $T^{\otimes m}$ at mass $1-2^{-cm}$?
3. If neither step gives a bound, record a barrier or the attempt line.

Goal mechanism: ESR is a consequence of S41800, not a step towards it (S43622). This claim aims at a weaker statement that may be provable unconditionally, together with a T-specific tool that could transfer to FLR ([[S42132]]), which feeds S43620 and, through the fidelity routes, the goal.

## Log

- 2026-12-03 run 30: claimed.
- 2026-12-03 run 30: #01-symmetrization.
  - Averaging the vector over $G$ loses the rank.
  - The symmetric projection certifies only $m+1$.
  - Next: the averaged projector $A=\frac1{|G|}\sum_gP_{gV}$ on the Dicke basis.
- 2026-12-03 run 31: the averaged projector was dropped. Every $G$-invariant positive operator is allowed, and $|T\rangle\langle T|^{\otimes m}$ is one, so data invariant under $G$ alone certifies nothing. The new method is a descent with a moving target (#02-near-one-descent and #03-near-one-remarks):
  - Conjecture NEAR1 (S44300, stated): lists that capture $\frac34$ of a Pauli-projected $T^{\otimes m}$ have a Pauli fixing $m^{1+\epsilon}$ terms at mass cost $\frac14$.
  - Reduction S44301 (proved): NEAR1 implies ESR.
  - One fresh-context referee was started on S44301.
- 2026-12-03 run 31: the referee found S44301 Correct (`referees.md`), so it is now refereed. Its observation that NEAR1 needs $c_0<\theta$ was added to #03. S43620 stays open, reduced to NEAR1. The attempt lines are recorded.

# 01-symmetrization

## 01 What averaging over the symmetries of T^m keeps

Notation:
- $v=\sum_{i\le k}a_is_i$ with $\|v-T^{\otimes m}\|\le\delta=\delta_m$, and $V=\mathrm{span}(s_i)$.
- $G=S_m\ltimes\langle SX\rangle^{m}$ acts on $m$ qubits. $SX$ fixes $|0\rangle+e^{i\pi/4}|1\rangle$ up to phase: $SX(|0\rangle+\zeta|1\rangle)=\zeta|0\rangle+i|1\rangle=\zeta(|0\rangle+\zeta|1\rangle)$. Modulo phases it has order 2, since $(SX)^2=iI$.

### 1. Averaging the vector loses the rank

$\bar v=\frac1{|G|}\sum_g\lambda_g\,gv$ (with the phases $\lambda_g$ that fix $T^{\otimes m}$) is again within $\delta$, but its rank is up to $k|G|$. Averaging is a contraction for the distance and not for the rank. So the averaged vector is not a candidate; what survives is the family of $|G|$ lists $gL$, all of whose spans capture at least $1-\delta^2$.

### 2. Projection onto the symmetric subspace is empty

$P_{\rm Sym}v=\sum_ia_iP_{\rm Sym}s_i$ is within $\delta$ of $T^{\otimes m}$. But the $P_{\rm Sym}s_i$ are not stabilizer states, and $m+1$ of them already span $\mathrm{Sym}$; for example, the projections of $|0\rangle^{\otimes w}|{+}\rangle^{\otimes m-w}$ have nonzero top Dicke coefficient in $w$ and are triangular in the Dicke basis. So the symmetric projection certifies only rank $m+1$. This is consistent with round 15 (only 18 symmetric stabilizer rays).

### 3. What is left: the averaged projector

$A=\frac1{|G|}\sum_gP_{gV}$ commutes with $G$ and satisfies:
- $\mathrm{tr}A=k$;
- $\langle T^{\otimes m}|A|T^{\otimes m}\rangle\ge1-\delta^2$.

Its restriction to the isotypic component of the trivial representation of $S_m$ (that is, $\mathrm{Sym}$) has trace at most $k$ and must nearly fix $T^{\otimes m}$. This is a constraint on lists only through the diagonal Dicke weights $\sum_g\|P_{\rm Sym}gs\|^2$, which again do not see stabilizer structure beyond the weight $|x|\bmod4$.

**Status.** Steps 1-2 are dead ends, recorded so that nobody repeats them. Step 3 is open: next run, compute $\langle D_w|A|D_{w'}\rangle$ for lists of the S40641 type and for product lists, and check whether near-fixing of $T^{\otimes m}$ by an operator of trace $m^{2+\epsilon}$ forces anything.

# 02-near-one-descent

## 02 Descent near capture one: NEAR1 implies ESR

### Notation

- $v=|T\rangle^{\otimes m}$ and $\theta=\log_2(1/\cos^2\frac\pi8)$.
- A *list* is a finite sequence of normalised stabilizer states on $m$ qubits, with span $V$.
- For a signed Pauli $g$ (Hermitian, $g^2=I$), $Q_g=\frac{I-g}2$, and $f_g(L)$ is the number of terms $s\in L$ with $gs=s$.
- A *projected target* is a vector $x=Q_{g_j}\cdots Q_{g_1}v$ with $j\ge0$ and arbitrary signed Paulis $g_t$.
- For any vector $x$: $\|Q_gx\|^2=\langle x|Q_g|x\rangle=\frac12(\|x\|^2-\langle x|g|x\rangle)$, which is real.

**Conjecture NEAR1$(\epsilon,c_0)$ (S44300).** There is $m_0$ such that for every $m\ge m_0$ the following holds. Let $x$ be a projected target with $\|x\|^2\ge2^{-c_0m}$, and let $L$ be a list of at most $m^{2+\epsilon}$ stabilizer states whose span $V$ satisfies $\|x-P_Vx\|^2\le\frac14\|x\|^2$. Then there is a signed Pauli $g$ with
- $f_g(L)\ge m^{1+\epsilon}$, and
- $\langle x|g|x\rangle\le\frac12\|x\|^2$.

### Lemma A (projected list)

Let $L$ be a list with span $V$ and $g$ a signed Pauli. For each $s\in L$ with $gs\ne s$, the vector $Q_gs$ is a nonzero multiple of a stabilizer state. These states form a list $Q_gL$ with $|L|-f_g(L)$ terms, and its span is $Q_gV$.

*Proof.* Let $S(s)$ be the signed stabilizer group of $s$. There are three cases.
- If $g\in S(s)$, then $Q_gs=0$; these are the $f_g(L)$ removed terms.
- If $-g\in S(s)$, then $Q_gs=s$.
- Otherwise $\langle s|g|s\rangle=0$, and $\sqrt2\,Q_gs$ is the stabilizer state of the group generated by $-g$ and the elements of $S(s)$ that commute with $g$.

The span of the $Q_gs$ is $Q_gV$, because $Q_g$ is linear. (This is Lemma 1 of the proof of [[S43381]], `attacks/auto-S4581-multi-cluster-iteration/README.md#01-code-form`.) $\square$

### Lemma B (the error does not grow)

For every vector $x$, span $V$ and signed Pauli $g$: $\|Q_gx-P_{Q_gV}Q_gx\|\le\|x-P_Vx\|$.

*Proof.* $Q_gP_Vx$ lies in $Q_gV$, so the distance from $Q_gx$ to $Q_gV$ is at most $\|Q_g(x-P_Vx)\|\le\|x-P_Vx\|$, since $\|Q_g\|\le1$. $\square$

### Theorem (S44301: NEAR1 implies ESR)

Suppose NEAR1$(\epsilon,c_0)$ holds. Then for every $0<c\le c_0$, every $0<\epsilon'<\epsilon$ and all sufficiently large $m$,
$$\chi_{\delta_m}(T^{\otimes m})>m^{2+\epsilon'},\qquad\delta_m=2^{-cm/2-1}.$$
Taking $c=\min(c_0,\theta/2)<\theta$ gives Conjecture ESR ([[S43620]]).

*Proof.* Take $m\ge m_0$ large enough that $(\frac{cm}2-1)m^{1+\epsilon}>m^{2+\epsilon'}$.

Suppose $L_0$ is a list of at most $m^{2+\epsilon'}$ terms with $\|v-P_{V_0}v\|^2\le e:=\delta_m^2=2^{-cm-2}$. Put $x_0=v$ and $J=\lfloor cm/2\rfloor$.

*Claim.* For $0\le j\le J$ there are a projected target $x_j$ and a list $L_j$ such that:
- (i) $\|x_j\|^2\ge4^{-j}$;
- (ii) $\|x_j-P_{V_j}x_j\|^2\le e$;
- (iii) $|L_j|\le|L_0|-jm^{1+\epsilon}$.

$j=0$ holds, since $\|v\|=1$.

Inductive step from $j<J$. We have $2j\le cm$, so by (i) and (ii):
- $\|x_j\|^2\ge2^{-cm}\ge2^{-c_0m}$;
- $e=2^{-cm-2}\le\frac14\|x_j\|^2$.

Also $|L_j|\le|L_0|\le m^{2+\epsilon}$. So NEAR1 applies to $(x_j,L_j)$ and gives $g$ with $f_g(L_j)\ge m^{1+\epsilon}$ and $\langle x_j|g|x_j\rangle\le\frac12\|x_j\|^2$. Put $x_{j+1}=Q_gx_j$ and $L_{j+1}=Q_gL_j$. Then:
- (i): $\|x_{j+1}\|^2=\frac12(\|x_j\|^2-\langle x_j|g|x_j\rangle)\ge\frac14\|x_j\|^2\ge4^{-(j+1)}$;
- (ii): by Lemma B;
- (iii): by Lemma A.

At $j=J$, (i) and (ii) give $\|x_J-P_{V_J}x_J\|^2\le e\le\frac14\|x_J\|^2<\|x_J\|^2$. So $V_J\neq0$ and $L_J$ is nonempty. Then (iii) gives
$$|L_0|\ge1+Jm^{1+\epsilon}>(\tfrac{cm}2-1)m^{1+\epsilon}>m^{2+\epsilon'},$$
a contradiction. Hence no list of at most $m^{2+\epsilon'}$ terms comes within $\delta_m$ of $v$. By the definition of $\chi_\delta$ ([[S0040]]), this is the bound. $\square$

# 03-near-one-remarks

## 03 Remarks on NEAR1

1. **Why the ESR scale allows a long descent.** In the induction of [[S43381]] (MC), the target is the fixed vector $v$, and each step must keep a $2^{-C}$ share of the list's own capture. That share depends on the list, which is why MC is as strong as the capture bound LOWCAP (PR 134). Here the target moves with the list ($x_{j+1}=Q_gx_j$), and Lemma B keeps the absolute error at most $\delta_m^2$. So the mass cost $\|Q_gx\|^2/\|x\|^2$ is a property of $x$ and $g$ alone. Halving is affordable for $\frac{cm}2$ steps, because the relative error $2^{-cm}/\|x_j\|^2$ stays below $\frac14$. At constant error $\delta$ the same descent stops after $O(\log\frac1\delta)$ steps. That is the reason this route reaches ESR and not the goal.

2. **NEAR1 at its smallest lists.** Since $f_g(L)\le|L|$, NEAR1 implies that no list of fewer than $m^{1+\epsilon}$ terms captures $\frac34$ of a projected target of mass at least $2^{-c_0m}$. Single terms cannot do so when $c_0<\theta$. By Lemma A applied to $Q_{g_1}\cdots Q_{g_j}s$, $|\langle s|x\rangle|\le\cos^m\frac\pi8$ for every stabilizer state $s$. So the fidelity of $x/\|x\|$ with a stabilizer state is at most $2^{-(\theta-c_0)m}$. For $x=v$, the Sinha-Lovitz bound $\chi_{1/2}(T^{\otimes m})=\Omega(m^2/\log m)$ covers every list of fewer than $m^{1+\epsilon}$ terms. For projected targets in general, this part of NEAR1 is open. NEAR1 can hold only with $c_0<\theta$; this observation is due to the referee. With $g_i=-X_i$ for every qubit $i$, the target $x=\langle+|T\rangle^m|{+}\rangle^{\otimes m}$ has mass $2^{-\theta m}$ and is captured exactly by one term.

3. **What NEAR1 avoids.** The lists with no heavy Pauli that stopped earlier descents are the compressed chain [[S40641]] and the lists of S4544 (Limit). On these, the descent of the S42132 attempt (#02-descent) and the dual-witness attempt on [[S39565]] stalled. The dual-witness notes found that the compressed chain's span has a Toeplitz stabilizer basis with Gram matrix bounded below. With the frame bound, its capture of $v$ is then at most polynomial times $\cos^{2m}\frac\pi8$. So that list does not meet the hypothesis of NEAR1 at $x=v$. Whether some list with no heavy Pauli captures $\frac34$ of a projected target is the content of NEAR1. No such list is known.

4. **Status.** NEAR1 is stated, not proved. With the reduction S44301, a heavy-Pauli statement restricted to lists that nearly contain a Pauli-projected $T^{\otimes m}$ is enough for ESR. It is not enough for the goal (Remark 1).
