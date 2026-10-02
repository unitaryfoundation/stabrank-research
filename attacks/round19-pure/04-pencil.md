# Route 04: the Galois pencil ($R^*_n$, Conjecture 3.2, hand proofs at $n=6,8$)

Round 19, 2026-09-19. Pure hand work, no computation (see `00-brief.md`).

Notation as in round 18 route 12: $C_n=\mathrm{cat}_n$, $D_n$, $p^{(n)}_\lambda=C_n+\lambda D_n$, $R^*_n=\min_{\lambda\in\mathbb Q(i)^\times}\chi(p^{(n)}_\lambda)$, $c_m=\chi(\mathrm{cat}_m)$. Pencil theorem: $\chi(T^{\otimes n})\ge\min(2c_n,1+R^*_n)$.

## Plan

1. Identify the pencil points as one-qubit contractions of $\mathrm{cat}_{n+1}$ and get lower bounds on $\chi(p_\lambda)$ from cat structure (Theorem L, Lemma K'', Theorem S).
2. $n=6$: prove $R^*_6\ge5$ (enough for $\chi(T^{\otimes6})\ge6$), or find the obstruction.
3. General even $n$; then $n=8$: $\chi(T^{\otimes8})\ge\min(12,1+R^*_8)$.

## Log

- 2026-09-19: file created.

### 2026-09-19, entry 1: the $\mu_4$ pencil points cost exactly $c_{n+1}$, and $\chi(T^{\otimes n})\ge c_{n+1}$

Write $F_n(\lambda)=\chi(p^{(n)}_\lambda)$ for $\lambda\in\mathbb P^1(\mathbb Q(i))$ ($F_n(0)=F_n(\infty)=c_n$). Symmetries (route 12): $F_n(\lambda)=F_n(-\lambda)=F_n(i/\lambda)=F_n(i\bar\lambda)$. Call $\lambda$ **exotic** if $\lambda\notin\{0,\infty\}\cup\mu_4$, and put $F^{\rm ex}_n=\min_{\lambda\ \mathrm{exotic}}F_n(\lambda)$.

**Lemma 1.1 ($\mu_4$ points, Proved).** $F_n(\lambda)=c_{n+1}$ for every $\lambda\in\mu_4$.

*Proof.* $\le$: route 12 (contraction of $\mathrm{cat}_{n+1}$ by a stabilizer bra). $\ge$: $p_i=C_n+iD_n=\sum_yi^{\lceil\lvert y\rvert/2\rceil}\ket y=g_n$ is round 16 route 23's parity-picture state, and $g_n\otimes\ket0$ is a CNOT image of $\mathrm{cat}_{n+1}$ (append the parity bit). So $F_n(i)=c_{n+1}$. Equivalently, without CNOTs: $\mathrm{cat}_{n+1}=\ket0C_n+i\ket1D_n=\Pi_{+Z^{\otimes(n+1)}}\big(\ket{+i}\otimes p_1\big)$ with $\ket{+i}=\ket0+i\ket1$, so any $r$-term decomposition of $p_1$ gives one of $\mathrm{cat}_{n+1}$ ($\ket{+i}\otimes s$ is stabilizer and the parity projection keeps stabilizer states or kills them). All of $\mu_4$ is one symmetry orbit. $\square$

So route 12's "$c'_n\le c_{n+1}$" is an equality, and **Conjecture 3.2 is equivalent to $F^{\rm ex}_n\ge c_{n+1}$ for even $n$** (it holds at the six stabilizer points by Lemma 1.1). Route 12's six-bra bound becomes $5r\ge2c_n+4c_{n+1}$ for stabilizer-labelled decompositions.

**Theorem 1.2 (Proved).** For all $n\ge1$,
$$\chi(T^{\otimes n})\ \ge\ c_{n+1}.$$
*Proof.* Galois span lemma (round 18, Lemma 2.1): $\chi(T^{\otimes n})\ge\chi(u)$ for every $u\in\mathrm{span}_{\mathbb C}(C_n,D_n)$. Take $u=g_n=p_i$ and use Lemma 1.1. $\square$

Checks against known values ($c_{n+1}$ vs $\chi(T^{\otimes n})$): $n=1..7$: $1\le2$, $2\le2$, $2\le3$, $3\le4$, $3\le6$, $6\le6$ (tight), $6\le\chi(T^{\otimes7})$. Compare route 09's $\chi(T^{\otimes n})\ge c_n+1$: Theorem 1.2 is stronger exactly when $c_{n+1}\ge c_n+2$, i.e. at the even $n$ where the cat sequence jumps ($n=6$: $6$ vs $4$). Note it is **tight at $n=6$**, and with the computer value $c_7=6$ it re-derives $\chi(T^{\otimes6})\ge6$ in one line.

**Corollary 1.3 (Proved).**
1. $\chi(T^{\otimes8})\ge c_9$ and $\chi(T^{\otimes10})\ge c_{11}$. In particular **$c_9=9$ (Conjecture G at $m=5$) implies $\chi(T^{\otimes8})\ge9$**, and $\chi(T^{\otimes8})\le8$ implies $c_9\le8$ for *every* decomposition (route 12 Cor 1.5 needed all labels to be stabilizer points).
2. Sandwich: $\max(c_n+1,c_{n+1})\le\chi(T^{\otimes n})\le2c_n$.
3. Refined pencil theorem: in an $r$-term decomposition of $T^{\otimes n}$, either there is no generic label and $r\ge2c_n$; or some label is in $\mu_4$ and $r\ge1+c_{n+1}$; or some label is exotic, with $r\ge m_\lambda+F_n(\lambda)$. Hence
$$\chi(T^{\otimes n})\ \ge\ \min\big(2c_n,\ 1+c_{n+1},\ 1+F^{\rm ex}_n\big),\qquad \chi(T^{\otimes n})\ge c_{n+1}.$$

**Remark (why this is not circular with sharing at $n=3$).** At $n=3$: $c_4=2$, $2c_3=4$, $1+c_4=3=\chi(T^{\otimes3})$, consistent with the $\mu_4$-labelled 3-term decomposition. At $n=7$: $1+c_8=7$, and $\chi(T^{\otimes7})\le9$; nothing new.

### 2026-09-19, entry 2: Theorem L for the whole pencil, $F_n(\lambda)\ge F_{n-2}(\lambda)+1$

**Lemma 2.1 (Proved).** Every stabilizer state on $n\ge3$ qubits has a signed stabilizer $\sigma Q$ with either $Q=Z^b$, $b\notin\{0,1^n\}$, or $Q$ of $X$-weight $\ge2$ (at least two sites carrying $X$ or $Y$).
*Proof.* Lagrangian $L$, $X$-part map $\pi$. If $\ker\pi\not\subseteq\{0,1^n\}$ we are done. Otherwise $\dim\pi(L)\ge n-1\ge2$, and a subspace of $\mathbb F_2^n$ of dimension $\ge2$ contains a vector of weight $\ge2$ (if $u\ne v$ both have weight 1, $u+v$ has weight 2). $\square$ (This is route 23's Lemma V without the anticommuting class.)

**Lemma 2.2 (projections of pencil points, Proved).** Let $n\ge3$, $\lambda\in\mathbb C$, and $\sigma Q$ as in 2.1 (on qubits $1..n$). Then $\chi(\Pi_{\sigma Q}p^{(n)}_\lambda)\ge F_{n-2}(\lambda)$.
*Proof.* Work in $\mathrm{cat}_{n+1}$ on qubits $0..n$, with $p^{(n)}_\lambda=\langle\phi\rvert_0\mathrm{cat}_{n+1}$, $\langle\phi\rvert=\bra0-i\lambda\bra1$. Since $Q$ acts trivially on qubit $0$, $\Pi_{\sigma Q}p_\lambda=\langle\phi\rvert_0\Pi_{\sigma Q}\mathrm{cat}_{n+1}$.
- $Q=Z_A$, $\emptyset\ne A\subsetneq[n]$, $R=[n]\setminus A\ne\emptyset$: route 23 K(2) gives $\Pi_{\pm Z_A}\mathrm{cat}_{n+1}\in\{\mathrm{cat}_A\otimes\mathrm{cat}_{R\cup0},\ -i\,\mathrm{cat}^o_A\otimes\mathrm{cat}^o_{R\cup0}\}$. Contract $a\in A$, $b\in R$ with $\langle\mathrm{cat}_2\rvert$ (preceded by $(S_aX_aS_bX_b)^{-1}$ in the odd case). The result is $\mathrm{cat}_{n-1}$ on a set containing $0$, and then $\langle\phi\rvert_0$ gives $p^{(n-2)}_\lambda$. The bra on $\{a,b\}$ commutes with $\langle\phi\rvert_0$.
- $X$-weight $\ge2$ at sites $j,k\in[n]$: route 07 Lemma K' gives a stabilizer bra on $\{j,k\}$ that maps $\Pi_{\sigma Q}\mathrm{cat}_{n+1}$ to $\tfrac12(I\pm iQ_r)\mathrm{cat}_{n-1}$ or $\tfrac12(I\pm iQ_r)\mathrm{cat}^o_{n-1}$ on $\{0\}\cup r$. Here $Q_r$ acts as $I$ on qubit $0$, and $\mathrm{cat}^o_{n-1}=S_cX_c\mathrm{cat}_{n-1}$ for some $c\in r$ ($r\ne\emptyset$ as $n\ge3$). Applying $\langle\phi\rvert_0$ gives a Clifford image of $p^{(n-2)}_\lambda$.
Stabilizer bras do not raise rank. $\square$

**Theorem 2.3 (pencil Theorem L, Proved).** For $n\ge3$ and every $\lambda\in\mathbb C\cup\{\infty\}$: $F_n(\lambda)\ge F_{n-2}(\lambda)+1$.
*Proof.* Optimal decomposition of $p_\lambda$, term $s_1$, check $\sigma Q$ of $s_1$ from 2.1. $\Pi_{-\sigma Q}$ kills $s_1$ and keeps the others stabilizer or $0$. So $F_n-1\ge F_{n-2}$ by 2.2. $\square$

Special cases: $\lambda=0$ is Theorem L ($c_n\ge c_{n-2}+1$); $\lambda\in\mu_4$ is Theorem L one step up (Lemma 1.1); $\lambda=\omega$ is route 20's $\chi(T^{\otimes n})\ge\chi(T^{\otimes(n-2)})+1$. So all three are one statement about the pencil.

**Base values (Proved).** $F_1(\lambda)=1$ iff $\lambda\in\{0,\infty\}\cup\mu_4$, else $2$. $F_2(\lambda)=2$ for all $\lambda\in\mathbb Q(i)^\times$ (route 12). Hence for exotic $\lambda$:
$$F_3\ge3,\quad F_4\ge3,\quad F_5\ge4,\quad F_6\ge4,\qquad F_{2j}\ge j+1,\ F_{2j+1}\ge j+2 .$$
**Corollary 2.4.** $F_4(\lambda)\ge F_2(\lambda)+1=3$ for all $\lambda\in\mathbb Q(i)^\times$. This is route 12's Theorem 3.1 (hence the hand proof of $\chi(T^{\otimes4})=4$) in two lines. The quartic-monomial argument there is not needed.

### 2026-09-19, entry 3: the exotic point $1+i$ is the bad-sign $XX$ projection of $\mathrm{cat}_{n+2}$; $F^{\rm ex}_4=3$

**Twisted cats (Proved).** Put $h^{(n)}_\rho=\ket0C_n+\rho\ket1D_n$ ($h_i=\mathrm{cat}_{n+1}$). Then $\chi(h_\rho)=F_n(\rho)$: $\le$ because $h_\rho=\Pi_{+Z^{\otimes(n+1)}}(\ket+\otimes p_\rho)$, and $\ge$ because $\bra+_0h_\rho=p_\rho$. Also $F_n(\lambda)=F_n(i\lambda)$, since $\Pi_++i\Pi_-$ is $\bar\omega e^{i\pi Z^{\otimes n}/4}$, a Clifford. So $F_n$ is constant on the orbits of $\langle\lambda\mapsto i\lambda,\ \lambda\mapsto i/\lambda,\ \lambda\mapsto i\bar\lambda\rangle$.

**Proposition 3.1 (Proved).** For $n\ge1$:
$$\chi(\Pi_{-X_1X_2}\mathrm{cat}_{n+2})=c_n,\qquad\chi(\Pi_{+X_1X_2}\mathrm{cat}_{n+2})=F_n(1+i).$$
*Proof.* $\mathrm{cat}_{n+2}=C_2\otimes C_n+i\Psi^+\otimes D_n$, $X_1X_2C_2=\ket{11}+i\ket{00}$, $X_1X_2\Psi^+=\Psi^+$. So $\Pi_{-XX}\mathrm{cat}_{n+2}=\tfrac{1-i}2\Phi^-\otimes C_n$ and $\Pi_{+XX}\mathrm{cat}_{n+2}=\tfrac{1+i}2\Phi^+\otimes C_n+i\Psi^+\otimes D_n$. A CNOT $1\to2$ maps $\Phi^+,\Psi^+$ to $\ket+\ket0,\ket+\ket1$ (times $\sqrt2$), giving $\ket+\otimes\tfrac{1+i}2\,h_\rho$ with $\rho=2i/(1+i)=1+i$. $\square$

(The $XY$ case gives $\rho=(i-1)/2$, which is in the same orbit: $i/\rho=1-i$.)

**Consequences (Proved).**
1. $F_n(1+i)\le c_{n+2}$. With $F_4\ge3$: **$F_4(1+i)=3=c_5$.** So $F^{\rm ex}_4=3$. The exotic point $1+i$ is as cheap as the $\mu_4$ points at $n=4$. Conjecture 3.2 survives at $n=4$ ($R^*_4=3=c_5$), but my hoped-for lemma "$F^{\rm ex}_4\ge4$", which would give $F^{\rm ex}_6\ge5$ via Theorem 2.3, is **false**.
2. Also $F_2(1+i)=2$, $F_3(1+i)=3$ ($\le c_5$, $\ge F_1+1$). At odd $n=3$ the exotic point costs more than the $\mu_4$ points ($c_4=2$). For even $n$, Conjecture 3.2 plus pairing predicts $F_n(1+i)=c_{n+1}=c_{n+2}$.
3. **Cat vocabulary.** Route 07's Cor K'' gives $\ge c_{m-2}$ for every $X$-weight-2 check. Proposition 3.1 splits this by sign: for the bare checks $\pm P_aP_b$, one sign gives exactly $c_{m-2}$ and the other gives exactly $F_{m-2}(1+i)$. At $m=7$: $F_5(1+i)\ge F_3(1+i)+1=4$. So **in a 4-term decomposition of $\mathrm{cat}_7$ no term is stabilized by $-X_aX_b$** (nor by the corresponding bad-sign $YY$, $XY$ checks). This is the first hand-proved "expensive" class for $\mathrm{cat}_7$ beyond $Z^{\otimes7}$-anticommuting ones. It does not finish $c_7\ge5$: e.g. $\ket{0^7}$ has only $Z$-type checks, and those need $\chi(\mathrm{cat}_3\otimes\mathrm{cat}_4)\ge4$, which I could not prove by hand.

### 2026-09-19, entry 4: what this means at $n=6$ and $n=8$

**$n=6$ (Proved reductions).** Corollary 1.3(3) gives $\chi(T^{\otimes6})\ge\min(6,\,1+c_7,\,1+F^{\rm ex}_6)$. By hand, $c_7\ge4$ (Theorem L) and $F^{\rm ex}_6\ge4$ (Theorem 2.3), so the pencil gives $\ge5$, no better than route 20. Precisely:
1. $c_7\ge5$ and $F^{\rm ex}_6\ge5$ together give $\chi(T^{\otimes6})=6$ by hand.
2. **The pencil route cannot avoid $c_7\ge5$.** A 5-term $T^{\otimes6}$ with a $\mu_4$ label of multiplicity 1 is not excluded by the pencil unless $F_6(i)=c_7\ge5$. So any pencil proof of $\chi(T^{\otimes6})=6$ contains a hand proof of $c_7\ge5$. Conversely, Theorem 1.2 shows that a hand proof of $c_7=6$ alone gives $\chi(T^{\otimes6})\ge6$, with no exotic analysis at all.
3. The exotic half cannot come from Theorem 2.3 alone, because $F_4(1+i)=3$ (entry 3). At the orbit of $1+i$ the question is $F_6(1+i)=\chi(\Pi_{+XX}\mathrm{cat}_8)\ge5$, which is again a cat vocabulary question (the answer lies in $[4,6]$).

So **no hand proof of $\chi(T^{\otimes6})=6$**. The obstruction is exactly the step $c_7\ge5$, the same two-level lifting that route 23 flagged ("$c_7=6$ against the recursion's 4").

**$n=8$ (Proved).**
- Unconditional hand bound from the pencil: $\chi(T^{\otimes8})\ge\min(12,1+c_9,1+F^{\rm ex}_8)$, with $c_9\ge7$ (uses computer $c_7$) and $F^{\rm ex}_8\ge\max(c_8,F^{\rm ex}_6+1)=6$. That gives $\ge7$. Nothing new.
- **Conditional: $c_9=9\Rightarrow\chi(T^{\otimes8})\ge9$** (Theorem 1.2), and $c_9\ge8\Rightarrow\chi(T^{\otimes8})\ge8$. So Conjecture P at $n=8$ ($=12$) is squeezed between $c_9$ and $2c_8$: $c_9\le\chi(T^{\otimes8})\le12$.
- Also $\chi(T^{\otimes n})\ge F_n(1+i)=\chi(\Pi_{+XX}\mathrm{cat}_{n+2})$ (Galois span plus Prop 3.1). At $n=8$: $\chi(T^{\otimes8})\ge\chi(\Pi_{+XX}\mathrm{cat}_{10})$. If the bad-sign projection of $\mathrm{cat}_{10}$ has full rank $c_{10}$, then $\chi(T^{\otimes8})\ge c_{10}$.
- Target side: $\chi(T^{\otimes8})\le8$ forces $c_9\le8$ with no hypothesis on labels. That strengthens route 12's Cor 1.5 and route 07's Cor S1, which needed stabilizer labels.

**Counterexample hunt for Conjecture 3.2 (Heuristic).** The only exotic points I can price are the orbit of $1+i$ (Prop 3.1). There $F_n(1+i)\le c_{n+2}$, which equals $c_{n+1}$ under pairing for even $n$. So $1+i$ can never be *cheaper* than $c_{n+1}$ by this upper bound. A counterexample would need an exotic $\lambda$ outside the orbits $\mu_4$ and $1+i$ with $F_n(\lambda)<c_{n+1}$. For odd $n$ the exotic points are strictly more expensive ($F_3(1+i)=3>c_4$). I found no mechanism that makes exotic points cheap. I estimate Conjecture 3.2 at 70%.

## Verdict

**Proved (confidence 92%):**
1. **$F_n(\lambda)=c_{n+1}$ exactly on $\mu_4$** (parity picture), so Conjecture 3.2 is exactly a statement about exotic labels.
2. **$\chi(T^{\otimes n})\ge c_{n+1}$ for all $n$** (Galois span lemma plus parity picture; tight at $n=6$). Hence $c_9=9\Rightarrow\chi(T^{\otimes8})\ge9$, and $\chi(T^{\otimes8})\le8\Rightarrow c_9\le8$ unconditionally.
3. **Pencil Theorem L: $F_n(\lambda)\ge F_{n-2}(\lambda)+1$ for every $\lambda$.** This unifies Theorem L for cats, route 20's $T$ recursion and route 12's $R^*_4\ge3$, which now has a 2-line proof.
4. **$\chi(\Pi_{\pm XX}\mathrm{cat}_{n+2})\in\{c_n,F_n(1+i)\}$**, so $F^{\rm ex}_4=3$. This gives the first hand-proved expensive check class for a 4-term $\mathrm{cat}_7$ (bad-sign $XX$).

**Not achieved:** a hand proof of $\chi(T^{\otimes6})=6$ or of $\chi(T^{\otimes8})\ge8$. Any pencil proof at $n=6$ must contain a hand proof of $c_7\ge5$, and that is the real bottleneck. No counterexample to Conjecture 3.2 either.

**Exponent:** unchanged (0%).

**Small computations that would settle things (not run):** $\chi(\mathrm{cat}_3\otimes\mathrm{cat}_4)$, $F_5(1+i)$ and $F_6(1+i)$ (these decide the $c_7\ge5$ vocabulary by hand); $F_6(\lambda)$ for a few exotic $\lambda$ outside the $1+i$ orbit (tests Conjecture 3.2).
