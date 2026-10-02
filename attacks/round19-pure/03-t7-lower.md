# Route 03: $\chi(T^{\otimes7})\ge8$ by hand?

Round 19, pure math, no computation. Started 2026-09-19.

Conventions as in `attacks/round18-pure/00-brief.md`:
- $C_n=\mathrm{cat}_n$ and $D_n$, with $T^{\otimes n}=C_n+\omega D_n$.
- $c_n=\chi(C_n)$ and $\chi(n)=\chi(T^{\otimes n})$.
- The **pencil points** are $p^{(n)}_\lambda=C_n+\lambda D_n$, with $p_\infty=D_n$, and $\pi_n(\lambda):=\chi(p^{(n)}_\lambda)$.
- **Labels** follow route 12: for a decomposition $T^{\otimes n}=\sum_jc_js_j$ with $s_j$ normalised to $\mathbb Q(i)$ entries and $c_j=a_j+\omega b_j$, the label is $\lambda_j=-a_j/b_j\in\mathbb P^1(\mathbb Q(i))$.
- **Stabilizer points** are the six labels $\{0,\infty,\pm1,\pm i\}$. Every other label is **exotic**.

**Plan.**
1. Test the two routes in the prompt: (C7) of round-18 route 06, and "prove $R^*_7\ge7$" with the pencil theorem of route 12.
2. Look for a smaller finite statement that implies $\chi(T^{\otimes7})\ge8$.
3. Try to prove that statement by hand.

## Entry 1 (2026-09-19): the pencil route as stated is void

**Remark 1.1 (Proved).** $R^*_7\le c_8=6$. So the pencil theorem gives at most $\chi(T^{\otimes7})\ge\min(2c_7,1+R^*_7)=7$ at $n=7$.

*Proof.* Route 12 (pencil = contractions of $\mathrm{cat}_{n+1}$) shows that for $\lambda\in\mu_4$, $p^{(7)}_\lambda$ is an $X$- or $Y$-eigenbra contraction of $\mathrm{cat}_8$, so $\chi\le c_8=6$. $\square$

So "$R^*_7\ge7$" is false, and only the **exotic** part of the pencil can help. The rest of this report shows that the exotic part really is where $\chi(T^{\otimes7})=7$ must live.

## Entry 2 (2026-09-19): a 7-term $T^{\otimes7}$ needs an exotic label

**Lemma 2.1 (lower bound for every pencil point, Proved).** $\pi_n(\lambda)\ge c_n$ for every $\lambda\in\mathbb P^1(\mathbb C)$.

*Proof.* $\Pi_{+Z^{\otimes n}}p_\lambda=C_n$ (or $\Pi_-$ gives $D_n$ when $\lambda=\infty$), and a Pauli projection does not raise rank. $\square$

**Lemma 2.2 (upper bound for every pencil point, Proved).** $\pi_n(\lambda)\le\chi(n)-m_\lambda$ for every $\lambda$. Here $m_\lambda$ is the number of terms carrying label $\lambda$ in any optimal decomposition. In particular $\pi_n(\lambda)\le\chi(n)$ for all $\lambda\in\mathbb C$.

*Proof.* The span $W$ of an optimal decomposition contains $C_n$ and $D_n$ (Galois span lemma), and hence the whole pencil. Route 12 Lemma 1.1 gives the refinement with $m_\lambda$. $\square$

This yields exact values of the exotic pencil at small $n$: $\pi_1=2$ ($\ket0+\lambda\ket1$ is not a stabilizer state) and $\pi_2=2$ (route 12). For $\pi_3$, see Corollary 3.3.

**Theorem 2.3 (distinct labels, and an exotic label exists; Proved given $c_7=6$).** In any 7-term decomposition of $T^{\otimes7}$, the seven labels are pairwise distinct, and at least one of them is exotic.

*Proof.* By route 12 Lemma 1.1 and Lemma 2.1, $7\ge m_\lambda+\pi_7(\lambda)\ge m_\lambda+6$ for every $\lambda$. So $m_\lambda\le1$, and seven distinct points of $\mathbb P^1(\mathbb Q(i))$ cannot all lie in the six stabilizer points. $\square$

This recovers route 06 Thm 1.2(d): at most one $a_j=0$ and at most one $b_j=0$, so both relations have support $\ge6$. It also explains why $n=3$, which sits at the same extreme $\chi=c_n+1$, is harmless there: it needs only $3\le6$ distinct labels, and route 12 shows that the actual labels are $\pm1,i$. **At $n=7$ the obstruction is simply $7>6$.**

In the reformulation of route 12 ($\chi(T^{\otimes n})$ is the least number of terms $\varphi_j\otimes s_j$ summing to $\mathrm{cat}_{n+1}$), Theorem 2.3 says that a 7-term $\mathrm{cat}_8=\sum\varphi_j\otimes s_j$ has pairwise non-parallel $\varphi_j$, and that at least one $\varphi_j$ is a non-stabilizer qubit state with $\mathbb Q(i)$ ratio.

**Corollary 2.4 (Proved).** If $\chi(T^{\otimes7})=7$, then some exotic $\lambda$ has $\pi_7(\lambda)=6$. The six terms other than the exotic one then give, with one coefficient vector $\beta$ for both sectors,
$$C_7=\sum\beta_ke_k,\qquad\lambda D_7=\sum\beta_k\mu_kP_ke_k .$$
Both of these are optimal, and $\mu_k\in\mu_4$, with $P_k$ anticommuting with $Z^{\otimes7}$.

So the round-18 statement (C7) can be replaced by

> **(E7)** $\chi(C_7+\lambda D_7)\ge7$ for every exotic $\lambda\in\mathbb Q(i)$.

## Entry 3 (2026-09-19): projection bound and descent for pencil points; reduction to 5 qubits

**Lemma 3.1 (pencil projection bound, Proved).** Let $n\ge3$, $\lambda\in\mathbb C$, and $Q\notin\{I,Z^{\otimes n}\}$. Then
$$\chi(\Pi_{\sigma Q}p^{(n)}_\lambda)\ge\pi_{n-2}(\lambda).$$
For $Q=Z^{\otimes n}$ the two projections are $C_n$ and $\lambda D_n$.

*Proof.* Write $p^{(n)}_\lambda=\bra{\varphi_\lambda}_0\mathrm{cat}_{n+1}$ (route 12), and let $Q$ act on qubits $1..n$ with $Q_0=I$. Route 05 Cor 2.7 and route 07 Lemma K' give gadgets on two sites $j,k\ne0$:
- If $Q_j\ne Q_k$, use the singlet bra on $j,k$.
- If $Q$ is $X^{\otimes n}$ or $Y^{\otimes n}$ on the qubits $1..n$, use $\bra{00}$ on two $X$ (resp. $Y$) sites.

Either gadget maps $\Pi_{\sigma Q}\mathrm{cat}_{n+1}$ to a nonzero multiple of $V\,\mathrm{cat}_{n-1}$, where $V$ is a Clifford that acts trivially on qubit 0. For the $\mathrm{cat}^o$ output, write $\mathrm{cat}^o=iX_aS_a^\dagger\mathrm{cat}$ with $a\ne0$, which is possible because $n-1\ge2$. Because $V$ acts trivially on qubit 0, the gadget commutes with $\bra{\varphi_\lambda}_0$, so the image of $\Pi_{\sigma Q}p^{(n)}_\lambda$ is a nonzero multiple of $V\,p^{(n-2)}_\lambda$. Stabilizer bras and Cliffords do not raise rank. $\square$

(Corollary: $\pi_n(\lambda)\ge\pi_{n-2}(\lambda)+1$. Kill any term with a check $\ne Z^{\otimes n}$.)

**Lemma 3.2 (descent transports labels, Proved).** Let $T^{\otimes n}=\sum_{i\le r}c_is_i$ with $r=\chi(n)$. Suppose $s_k$ has a check $\sigma Q\notin\{\pm Z^{\otimes n}\}$ and $\chi(n-2)=r-1$. Then the descent map $\Gamma_Q$ (route 05 Thm 3.1) turns the other $r-1$ terms into an optimal decomposition of $T^{\otimes(n-2)}$. In it, term $i$ has label $\lambda_i$ or $i/\lambda_i$, with the same choice for all $i$. In particular:
- distinct labels stay distinct;
- exotic labels stay exotic;
- stabilizer labels stay stabilizer.

*Proof.*
1. $\Gamma_Q=s^{-1}R$ with $R$ a $\mathbb Q(i)$-rational stabilizer map, and $RT^{\otimes n}=s\,T^{\otimes(n-2)}$.
2. The scalar $s$ is either in $\mathbb Q(i)$ or in $\omega\mathbb Q(i)$. For the singlet it is $\tfrac\sigma2\det(Q_jT,Q_kT)$, and the six determinants are:

   | $\{Q_j,Q_k\}$ | $\{I,X\}$ | $\{I,Y\}$ | $\{X,Z\}$ | $\{Y,Z\}$ | $\{I,Z\}$ | $\{X,Y\}$ |
   |---|---|---|---|---|---|---|
   | $\det(Q_jT,Q_kT)$ | $1-i$ | $i-1$ | $-1-i$ | $-1-i$ | $-2\omega$ | $2i\omega$ |

   For the $\bra{00}$ gadget, $s=1$ and $U^{-1}\propto I-\sigma iQ_r$ is rational.
3. Write $Rs_i=\rho_it_i$ with $\rho_i\in\mathbb Q(i)$ and $t_i$ normalised. Then $T^{\otimes(n-2)}=\sum_i(c_i\rho_i/s)\,t_i$. The $t_i$ are independent, since otherwise $\chi(n-2)<r-1$. None of them is $0$, for the same reason.
4. If $s\in\mathbb Q(i)$, the label is unchanged.
5. If $s\in\omega\mathbb Q(i)$, use $c_i/\omega=b_i-ia_i\omega$. The new label is $i/\lambda_i$.
6. Both maps $\lambda\mapsto\lambda$ and $\lambda\mapsto i/\lambda$ are bijections of $\mathbb P^1(\mathbb Q(i))$ that fix the set of six stabilizer points. $\square$

**Theorem 3.3 (reduction to $T^{\otimes5}$, Proved given $c_7=6$ and $\chi(5)=6$).** If $\chi(T^{\otimes7})=7$, then there is an optimal (6-term) decomposition of $T^{\otimes5}$ whose six labels are pairwise distinct and include an exotic label $\mu$. Consequently $\pi_5(\mu)\le5$.

*Proof.*
1. By Theorem 2.3 some term $j$ has an exotic label. Pick any $k\ne j$.
2. $Z^{\otimes7}\notin\pm L_k$ (route 06 Thm 1.2(b)), so every nontrivial check of $s_k$ qualifies. Since $\chi(5)=6=7-1$, Lemma 3.2 applies and gives the decomposition, with term $j$ still exotic.
3. Route 12 Lemma 1.1 then gives $6\ge1+\pi_5(\mu)$. $\square$

**Corollary 3.4 (the new sufficient conditions, Proved).** Each of the following implies $\chi(T^{\otimes7})\ge8$. Each is implied by the one before it.
- **(E5)** $\chi(C_5+\mu D_5)=6$ for every exotic $\mu\in\mathbb Q(i)$. (The value $6$ is also the upper bound, $\pi_5\le\chi(5)$.)
- **(E5′)** No optimal decomposition of $T^{\otimes5}$ has an exotic label.
- **(E5″)** No optimal decomposition of $T^{\otimes5}$ has six pairwise distinct labels one of which is exotic.

These are **5-qubit** statements ($D=32$) about $T^{\otimes5}$ or a single rational pencil point. Round-18 route 06's (C7) was a 7-qubit classification of optimal $\mathrm{cat}_7$ spaces. (E5′) can be read off any complete list of optimal $T^{\otimes5}$ subspaces: compute $c_j=a_j+\omega b_j$ and check that every $-a_j/b_j$ lies in $\{0,\infty,\pm1,\pm i\}$. That is a "not run" computation. I did not run it.

**Corollary 3.5 (exact small values, Proved).** For exotic $\lambda$:
- $\pi_1=\pi_2=2$;
- $\pi_3=3$: at least $\pi_1+1$ by Lemma 3.1, at most $\chi(3)$ by Lemma 2.2;
- $4\le\pi_5\le6$;
- $6\le\pi_7\le\chi(7)$.

The data fit **Conjecture X**: $\chi(C_n+\lambda D_n)=\chi(T^{\otimes n})$ for every exotic $\lambda\in\mathbb Q(i)$. Exact agreement holds at $n=1,2,3$. By contrast, stabilizer-point labels cost only $c_n$ or $c_{n+1}$. At $n=5$, Conjecture X is (E5).

## Entry 4 (2026-09-19): attempts on (E5) by hand, and the $\ge9$ question

**4.1 (Heuristic, negative).** Every hand tool gives only $\pi_5\ge4$:
- Lemma 3.1 with $\pi_3=3$ gives $4$.
- Lemma 2.1 gives $c_5=3$.
- There is no Galois splitting, because $p_\mu$ is $\mathbb Q(i)$-rational.

A 5-term $p^{(5)}_\mu$ must satisfy sign separation (no two terms share a signed check $\ne Z^{\otimes5}$, since $5-2<\pi_3$). It must also have both parity sectors optimal ($C_5$ and $\mu D_5$ with the same coefficients). That is the same kind of rigidity as $\chi(T^{\otimes5})\ge5$. No hand proof of $\chi(T^{\otimes5})\ge5$ exists either (hand bounds give $4$). So **(E5) is as hard as a hand proof of $\chi(T^{\otimes5})=6$.** The meta-obstruction of route 06 §2.3 moves down two qubits but does not disappear. $\pi_5\ge5$ would need the same kind of lifting data.

**4.2 The $\ge9$ question (Proved, negative for this method).** Grant Conjecture X at $n=5$ and $n=7$. Then an 8-term $T^{\otimes7}$ has only stabilizer labels, each with $m_\lambda\le8-6=2$. The six-bra count (route 12) is $5r\ge2c_7+4c'_7=36$, and $r=8$ passes it. So labels alone stop at $8$. Round 18's B1–B7 survivors are not touched.

## Verdict

**What is proved:**
- Remark 1.1: the coordinator's alternative "$R^*_7\ge7$" is **false** ($R^*_7\le c_8=6$).
- Theorem 2.3: a 7-term $T^{\otimes7}$ has seven pairwise distinct labels, and at least one of them is **exotic**, since $7>6$ stabilizer points.
- Lemma 3.1: pencil projection bound $\chi(\Pi_{\sigma Q}p^{(n)}_\lambda)\ge\pi_{n-2}(\lambda)$ for every $Q\ne Z^{\otimes n}$ and every $\lambda\in\mathbb C$.
- Lemma 3.2: descent transports labels by $\lambda$ or $i/\lambda$.
- Theorem 3.3: **$\chi(T^{\otimes7})=7$ forces an optimal $T^{\otimes5}$ decomposition with an exotic label.** So $\chi(T^{\otimes7})\ge8$ follows from the 5-qubit statement (E5′), which is weaker than (E5): $\chi(C_5+\mu D_5)=6$ for exotic $\mu$. This replaces the 7-qubit (C7).
- $\pi_3(\text{exotic})=3$ exactly, and Conjecture X is new.

**What is not achieved:** $\chi(T^{\otimes7})\ge8$ itself. (E5) is as hard as $\chi(T^{\otimes5})\ge5$ by hand, which is open. The $\ge9$ bound cannot come from labels (4.2).

**Suggested check (not run):** run the label test (E5′) on the $T^{\otimes5}$ rank-6 enumeration data, if a complete list exists.

**Confidence:** Remark 1.1, Theorem 2.3, Lemma 3.1 and Lemma 3.2: 90%. Theorem 3.3: 88%. (E5) true: 70%. Exponent impact: none.
