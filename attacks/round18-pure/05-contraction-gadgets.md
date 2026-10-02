# Route 05: Clifford-ratio contraction gadgets

Started 2026-09-19. Pure math, no computation.

**Plan.**
1. Classify $k$-qubit stabilizer bras $\beta$ and Paulis $P$ with $\langle\beta\vert P\vert T^{\otimes k}\rangle/\langle\beta\vert T^{\otimes k}\rangle\in\{\pm1,\pm i\}$, and more generally the contractions $\langle\beta\rvert_S\,\Pi\,T^{\otimes n}$ that are stabilizer maps applied to $T^{\otimes(n-k)}$.
2. Inverse gadgets: $T^{\otimes n}=G(T^{\otimes(n-k)}\otimes\text{resource})$.
3. Use them either for a recursion (sum of $3^{-d_j/4}<1$) or for a lower bound lemma (strengthen Lemma 3.2 at the exceptions).

## Entry 1 (2026-09-19): single-site ratio table and the definition of a gadget

**Setup.** For a $k$-qubit stabilizer bra $\beta$ on a site set $S$ and a Hermitian Pauli $Q=Q_r\otimes P$ ($P$ on $S$), write $\Pi_{\sigma Q}=\tfrac12(I+\sigma Q)$ and $T^{\otimes n}=T^{\otimes(n-k)}\otimes T^{\otimes S}$. Then (Proved, one line)
$$\bra\beta_S\,\Pi_{\sigma Q}T^{\otimes n}=\tfrac12\Big(\langle\beta\vert T^{\otimes k}\rangle\,I+\sigma\,\langle\beta\vert P\vert T^{\otimes k}\rangle\,Q_r\Big)T^{\otimes(n-k)} .$$
With $r=\langle\beta\vert P\vert T^{\otimes k}\rangle/\langle\beta\vert T^{\otimes k}\rangle\in\mathbb C\cup\{\infty\}$, the operator $I+\sigma rQ_r$ is
- a multiple of a **Clifford** iff $r\in\{0,\pm i,\infty\}$ ($I\pm iQ_r=\sqrt2e^{\pm i\pi Q_r/4}$; $r=\infty$ means the $I$ part is killed and the output is the Pauli image $Q_rT^{\otimes(n-k)}$);
- a multiple of a **projector** iff $r=\pm1$;
- otherwise $I+cQ_r$ with $\lvert1+c\rvert\ne\lvert1-c\rvert$ or a non-Clifford rotation: no control.

Call $(\beta,P)$ a **Clifford gadget** if $r\in\{\pm i,\infty\}$ (the case $r=0$ is useless: it ignores $Q$). A Clifford gadget on $k$ sites gives $\chi(\Pi_{\sigma Q}T^{\otimes n})\ge\chi(T^{\otimes(n-k)})$ for both signs.

**Single-qubit ratios (Proved, by direct evaluation).** Useful rewriting: $XT=\omega(\ket0+\bar\omega\ket1)$, $ZT=\ket0-\omega\ket1$, $YT=\bar\omega(\ket0+\omega^3\ket1)$. Put $t=\tan\frac\pi8=\sqrt2-1$. With unnormalised bras $\bra\pm=\bra0\pm\bra1$, $\bra{\pm i}=\bra0\mp i\bra1$ (bras of $\ket0\pm i\ket1$), the ratio $\rho(p,P)=\langle p\vert P\vert T\rangle/\langle p\vert T\rangle$ is:

| $p$ | $Z$ | $X$ | $Y$ |
|---|---|---|---|
| $0$ | $1$ | $\omega$ | $\bar\omega$ |
| $1$ | $-1$ | $\bar\omega$ | $\omega$ |
| $+$ | $-it$ | $1$ | $t$ |
| $-$ | $i/t$ | $-1$ | $1/t$ |
| $+i$ | $it$ | $t$ | $1$ |
| $-i$ | $-i/t$ | $1/t$ | $-1$ |

(Checks: $\langle+\vert Z\vert T\rangle/\langle+\vert T\rangle=\frac{1-\omega}{1+\omega}=-i\tan\frac\pi8$; $\langle-i\vert X\vert T\rangle/\langle-i\vert T\rangle=\frac{\omega+i}{1+i\omega}=\frac{\omega(1+\omega)}{1+\omega^3}=1/t$; the $K$-symmetry $K\ket\pm\propto\ket{\pm i}$, $KXK=Y$, $KZK=-Z$ maps rows $\pm$ to rows $\pm i$ with $X\leftrightarrow Y$, $Z\to-Z$, consistent.) $\langle p\vert T\rangle\ne0$ and $\langle p\vert P\vert T\rangle\ne0$ always. **No single-site ratio lies in $\{0,\pm i,\infty\}$**, so there are no 1-qubit Clifford gadgets.

**Product bras on two sites.** The ratio is $\rho(p_j,P_j)\rho(p_k,P_k)$. It is $\pm i$ exactly in these cases:
- $XX$: $\bra{00}$ ($\omega^2=i$), $\bra{11}$ ($-i$). This is README Lemma 3.1.
- $YY$: $\bra{00}$, $\bra{11}$. $XY$, $YX$: $\bra{01}$, $\bra{10}$ ($\omega\cdot\omega=i$).
- $ZX$: $\bra{+}\otimes\bra{-i}$ ($-it\cdot t^{-1}=-i$), $\bra-\otimes\bra{+i}$, $\bra{+i}\otimes\bra{-i}$, $\bra{-i}\otimes\bra{+i}$. Similarly $ZY$ with $\bra\pm\otimes\bra\mp$.
- $ZZ$: never (all products are real).

Direct check of the new one: $\langle{+}{,}{-i}\vert T^{\otimes2}\rangle=(1+\omega)(1+\omega^3)=\omega+\omega^3=\sqrt2\,i$, and $\langle{+}{,}{-i}\vert Z\otimes X\vert T^{\otimes2}\rangle=(1-\omega)(\omega+i)=\omega+i-\omega^2-i\omega=\omega-\omega^3=\sqrt2$. Ratio $\sqrt2/(\sqrt2 i)=-i$. **So the README remark after Lemma 3.1 ("for $Z$-type or mixed site pairs every stabilizer bra gives a ratio that is not unimodular or $\pm1$") is false for mixed pairs**; it is true for $ZZ$ (entry 2).

## Entry 2 (2026-09-19): the singlet gadget and the sharp Pauli-projection theorem

**Lemma 2.1 (bras orthogonal to $T^{\otimes2}$, Proved).** Up to scalars, the only 2-qubit stabilizer states orthogonal to $T^{\otimes2}$ are the singlet $\ket{\Psi^-}=\ket{01}-\ket{10}$ and $\ket\Gamma=\ket{00}-i\ket{11}$. Their stabilizer groups (mod sign) are $\Delta_\Psi=\{II,XX,YY,ZZ\}$ and $\Delta_\Gamma=\{II,ZZ,XY,YX\}$, and for a 2-qubit Pauli $P$ one has $\langle\beta\vert P\vert T^{\otimes2}\rangle=0$ iff $P\in\Delta_\beta$.

*Proof.* $\langle\beta\vert T^{\otimes2}\rangle=\langle\beta\vert\mathrm{cat}_2\rangle+\omega\langle\beta\vert\Psi^+\rangle$ with both brackets in $\mathbb Q(i)$ (up to the scalar of $\beta$), so orthogonality means $\beta\perp\mathrm{cat}_2=\ket{00}+i\ket{11}$ and $\beta\perp\Psi^+$, i.e. $\beta\in\mathrm{span}(\ket{00}-i\ket{11},\ket{01}-\ket{10})$. A stabilizer state in this span with both components nonzero has amplitudes $(1,\lambda,-\lambda,-i)$ on $00,01,10,11$; the stabilizer test needs $f(11)f(00)/(f(01)f(10))=\pm1$, but it is $-i/(-\lambda^2)=\pm i$. For the second claim: $\Psi^-$ is antisymmetric and $(P_j\otimes P_k)T^{\otimes2}=P_jT\otimes P_kT$, so $\langle\Psi^-\vert P_jT\otimes P_kT\rangle=\det(P_jT,P_kT)$, which vanishes iff $P_kT\propto P_jT$ iff $P_jP_k\propto I$ (no non-identity Pauli has $T$ as eigenvector). For $\Gamma$: $\langle\Gamma\vert P\vert T^{\otimes2}\rangle=\rho(0,P_j)\rho(0,P_k)-\rho(1,P_j)\rho(1,P_k)$ from the table; it vanishes exactly for $II,ZZ,XY,YX$ (e.g. $XX$: $i-(-i)\ne0$; $ZI$: $1-(-1)\ne0$; $XY$: $1-1=0$). $\square$

**Lemma 2.2 (singlet gadget, Proved).** Let $Q$ be a Hermitian Pauli on $n$ qubits and $j\ne k$ two sites with $Q_j\ne Q_k$ (one of them may be $I$). Then
$$\bra{\Psi^-}_{jk}\,\Pi_{\sigma Q}T^{\otimes n}=\tfrac\sigma2\det(Q_jT,Q_kT)\;Q_r\,T^{\otimes(n-2)},\qquad\det(Q_jT,Q_kT)\ne0 .$$
So $\chi(\Pi_{\sigma Q}T^{\otimes n})\ge\chi(T^{\otimes(n-2)})$ for both signs, and the output is even a **Pauli** image.

*Proof.* $\bra{\Psi^-}(T\otimes T)=0$ kills the $I$ part; the $Q$ part is $Q_rT^{\otimes(n-2)}\otimes Q_jT\otimes Q_kT$, contracted as in 2.1. $\square$

This contains route 20's Lemma R ($Q_j\ne I=Q_k$) with a one-line proof, and the mixed pairs $ZX$, $ZY$, $XY$.

**Lemma 2.3 ($ZZ$-type sets carry no Clifford gadget, Proved).** Let $P=Z^{\otimes S}$ on $k=\lvert S\rvert\ge1$ sites. For every $k$-qubit stabilizer bra $\beta$ the ratio $\langle\beta\vert P\vert T^{\otimes k}\rangle/\langle\beta\vert T^{\otimes k}\rangle$ is $\pm1$, or both brackets vanish.

*Proof.* $Z^{\otimes k}T^{\otimes k}=\mathrm{cat}_k-\omega D_k$. With $a=\langle\beta\vert\mathrm{cat}_k\rangle$, $b=\langle\beta\vert D_k\rangle\in\mathbb Q(i)$ (after scaling $\beta$), $r\in\mu_4\cup\{0\}$ with $a-\omega b=r(a+\omega b)$ splits over $\mathbb Q(i)\oplus\omega\mathbb Q(i)$ into $(1-r)a=0=(1+r)b$, so $r=\pm1$ unless $a=b=0$. The case $r=\infty$ likewise forces $a=b=0$. $\square$

So a full-weight $Z^{\otimes n}$ check is the unique obstruction, as it must be: a Clifford gadget for $Z^{\otimes n}$ would give $\chi(\mathrm{cat}_n)\ge\chi(T^{\otimes(n-k)})$, and $c_6=3<\chi(4)=4$.

**Theorem 2.4 (sharp Pauli-projection bound, Proved).** For $n\ge2$ and every signed Pauli $\sigma Q$ with $Q\notin\{I,Z^{\otimes n}\}$,
$$\chi(\Pi_{\sigma Q}T^{\otimes n})\ \ge\ \chi(T^{\otimes(n-2)}) .$$
For $Q=Z^{\otimes n}$ the projections are $\mathrm{cat}_n$ and $\omega D_n$, of rank $c_n$.

*Proof.* If two sites have different letters ($I$ included), use Lemma 2.2. Otherwise all sites carry the same letter and $Q\in\{X^{\otimes n},Y^{\otimes n},Z^{\otimes n}\}$. For $X^{\otimes n}$ and $Y^{\otimes n}$ contract two sites with $\bra{00}$ (ratio $\omega^2=i$ resp. $\bar\omega^2=-i$), which is README Lemma 3.1. $\square$

This **removes the second exception of README Lemma 3.2** (full weight with one $X/Y$ site: it has a $Z$-site and an $X$-site, so the singlet or the $\bra{+}\otimes\bra{-i}$ gadget applies). At $n=6$: every signed $Q\ne\pm Z^{\otimes6}$ gives rank $\ge4$, and $\pm Z^{\otimes6}$ gives $3$.

**Theorem 2.5 (complement bound with one check, Proved).** Let $T^{\otimes n}=A+B$, $n\ge2$.
1. If $A$ is fixed by a signed Pauli $\sigma Q$ with $Q\notin\{I,Z^{\otimes n}\}$, then $\chi(B)\ge\chi(T^{\otimes(n-2)})$.
2. If the only signed Paulis fixing $A$ are $\pm Z^{\otimes n}$ (so $A$ lies in one parity sector), then $\chi(B)\ge c_n\ge\tfrac12\chi(T^{\otimes n})$.

*Proof.* $\Pi_{-\sigma Q}T^{\otimes n}=\Pi_{-\sigma Q}B$ and Pauli projections do not raise $\chi$; apply 2.4. In case 2 the other sector of $T^{\otimes n}$ is $\mathrm{cat}_n$ or $\omega D_n$; the last inequality is QPG's $\chi(T^{\otimes n})\le2c_n$. $\square$

**Corollary 2.6 (heterogeneous identities, Proved).** In $T^{\otimes n}=\sum_jF_j(T^{\otimes m_j})$, every term satisfies
$$\sum_{i\ne j}\chi(T^{\otimes m_i})\ \ge\ \min\big(\chi(T^{\otimes(n-2)}),\,c_n\big),$$
and the minimum can be replaced by $\chi(T^{\otimes(n-2)})$ unless $d_j=1$ and the single ancilla check of $F_j$ is $\pm Z^{\otimes n}$. (Every image $F_j(T^{\otimes m_j})$ with $m_j<n$ is fixed by at least one nontrivial signed Pauli; if $d_j\ge2$ it is fixed by a group of rank $\ge2$, which contains an element other than $\pm Z^{\otimes n}$.)

Compared to README Cor 3.4 the only change is that $d=1$ terms whose ancilla check is a full-weight single-$X$ Pauli are now also bound by $\chi(n-2)$. Heuristic consequence: a $d=1$ term is viable only as "$F(T^{\otimes(n-1)})$ inside one parity sector", and then its complement is at least $c_n\ge\chi(n)/2$; if $\chi(m)\approx C\mu^m$ at the recursion's own rate $\mu\le3^{1/4}$, the complement of a $d=1$ term has relative weight $1-\mu^{-1}\le0.24<\tfrac12$, a contradiction. **So every sub-QPG recursion uses only terms with $d_j\ge2$, and by README's heuristic, $d_j\ge4$** (Heuristic; rigorous at each fixed $n$ via the counting test).

**Corollary 2.7 (the cat analogue, Proved).** For $m\ge2$ and $Q\notin\{I,Z^{\otimes m}\}$: $\chi(\Pi_{\sigma Q}\mathrm{cat}_m)\ge c_{m-2}$ for both signs.

*Proof.* $\mathrm{cat}_m$ is symmetric, so $\bra{\Psi^-}_{jk}\mathrm{cat}_m=0$. For $Q_j\ne Q_k$ write $\mathrm{cat}_m=\mathrm{cat}_{m-2}\otimes\mathrm{cat}_2-i\,\mathrm{cat}^o_{m-2}\otimes\mathrm{cat}^o_2$ (block split on $\{j,k\}$, note eq. blocksplit), $\mathrm{cat}_2=\ket{00}+i\ket{11}$, $\mathrm{cat}^o_2=i\Psi^+$. Then
$\bra{\Psi^-}_{jk}Q\,\mathrm{cat}_m=\alpha\,Q_r\mathrm{cat}_{m-2}-i\beta\,Q_r\mathrm{cat}^o_{m-2}$ with $\alpha=\langle\Psi^-\vert P\vert\mathrm{cat}_2\rangle$, $\beta=\langle\Psi^-\vert P\vert\mathrm{cat}^o_2\rangle$, $P=Q_j\otimes Q_k$. $\Psi^-$ lives in the odd sector. If $P$ has an $X/Y$ letter at exactly one of $j,k$ it swaps sectors: $\beta=0$ and $\alpha\ne0$ because $P\mathrm{cat}_2$ is not symmetric (checked for the 8 such $P$ with $Q_j\ne Q_k$, e.g. $XI\,\mathrm{cat}_2=\ket{10}+i\ket{01}$). Otherwise $P$ preserves sectors: $\alpha=0$ and $\beta\ne0$ iff $P\Psi^+\not\propto\Psi^+$, which holds for $ZI,IZ,XY,YX$ ($ZI\Psi^+=\Psi^-$, $XY\Psi^+=i\Psi^-$) and fails only for $ZZ,XX,YY$. So exactly one of $\alpha,\beta$ is nonzero and the output is a Clifford image of $\mathrm{cat}_{m-2}$ ($\mathrm{cat}^o=iX_1S_1^\dagger\mathrm{cat}$). If all letters agree, $Q\in\{X^{\otimes m},Y^{\otimes m}\}$ and $\bra{00}_{jk}\Pi_{\sigma X^{\otimes m}}\mathrm{cat}_m=\tfrac12(I+\sigma iX^{\otimes(m-2)})\mathrm{cat}_{m-2}$, Clifford. $\square$

This replaces the three-type case analysis of note Lemma catproj and makes Lemma typefree unnecessary: every stabilizer state on $m\ge2$ qubits has a stabilizer $\ne\pm Z^{\otimes m}$, so Theorem catstep ($c_m\ge c_{m-2}+1$) follows in one line. Likewise Cor twostep ($\chi(n)\ge\chi(n-2)+1$) needs no weight argument.

## Entry 3 (2026-09-19): descent. The gadget turns an identity at $n$ into one at $n-2$, and this kills three of the four $n=6$ survivors by hand

The complement bound only uses $\chi$ of the gadget output. But the gadget is a **stabilizer map** $\Gamma_Q:=c^{-1}U^{-1}\bra{\beta}_{jk}\Pi_{-\sigma Q}$ with $\Gamma_QT^{\otimes n}=T^{\otimes(n-2)}$ (Theorem 2.4: $\beta=\Psi^-$ or $\bra{00}$, $U$ a Pauli or $e^{\pm i\pi Q_r/4}$, $c\ne0$). So it can be applied to the whole identity, and the identity keeps its shape.

**Theorem 3.1 (descent, Proved).** Let $T^{\otimes n}=\sum_{j=1}^kF_j(T^{\otimes m_j})$ with stabilizer maps $F_j$ and savings $d_j=n-m_j\ge1$. Suppose some term $j$ is fixed by a signed Pauli $\sigma Q$ with $Q\notin\{I,Z^{\otimes n}\}$. This always holds if $d_j\ge2$. Then
$$T^{\otimes(n-2)}=\sum_{i\ne j}F'_i(T^{\otimes m_i}),\qquad F'_i=\Gamma_Q\circ F_i\ \text{ stabilizer maps (possibly }0).$$
So the pattern $\{d_i\}_{i\ne j}$, with every saving lowered by $2$, occurs at size $n-2$ with the same input sizes $m_i$.

*Proof.* $\Pi_{-\sigma Q}F_j(T^{\otimes m_j})=0$. Apply $\Gamma_Q$ to both sides. A composition of stabilizer maps (Pauli projector, stabilizer contraction, Clifford) is a stabilizer map or $0$. If $d_j\ge2$, the normal form gives at least $d_j\ge2$ independent signed Paulis fixing the range of $F_j$, and at most one element of that group is $\pm Z^{\otimes n}$. $\square$

**Lemma 3.2 (base, Proved).** No identity has one term: $T^{\otimes n}\ne F(T^{\otimes m})$ for $m<n$. *Proof.* The range of $F$ is fixed by a nontrivial signed Pauli $P$. But $\lvert\langle T^{\otimes n}\vert P\vert T^{\otimes n}\rangle\rvert=\prod_i\lvert\langle T\vert P_i\vert T\rangle\rvert<1$ for $P\ne I$, since $\lvert\langle T\vert X\vert T\rangle\rvert=\lvert\langle T\vert Y\vert T\rangle\rvert=1/\sqrt2$ (normalised) and $\langle T\vert Z\vert T\rangle=0$. $\square$

**Theorem 3.3 (descent kill criterion, Proved).** Sort the savings $d_{(1)}\le\dots\le d_{(k)}$. If
$$d_{(t)}\ge2t\quad(1\le t\le k-1)\qquad\text{and}\qquad d_{(k)}\ge2k-1,$$
then the pattern occurs at **no** $n$.

*Proof.* Induction on $k$. For $k=1$ this is Lemma 3.2. For $k\ge2$ we have $d_{(1)}\ge2$, so we can descend on the term with the smallest saving. The new savings $d_{(t+1)}-2$ ($t=1..k-1$) satisfy the criterion for $k-1$ terms: $d_{(t+1)}-2\ge2t$ and $d_{(k)}-2\ge2(k-1)-1$. They are all $\ge1$, so the new terms are images of strictly smaller powers. Terms with $F'_i=0$ are dropped. Dropping terms preserves the criterion, because order statistics can only go up. If every term is dropped we get $T^{\otimes(n-2)}=0$. $\square$

**Kills.**

| pattern at $n=6$ | criterion check | status |
|---|---|---|
| $\{4,5,5\}$ ($\alpha\approx0.342$) | $4\ge2,\ 5\ge4,\ 5\ge5$ | **killed**: $\to\{3,3\}$ at $4$ $\to\{1\}$ at $2$ |
| $\{4,4,5\}$ ($0.368$) | $4\ge2,\ 4\ge4,\ 5\ge5$ | **killed** |
| $\{3,5,5\}$ ($0.376$) | $3\ge2,\ 5\ge4,\ 5\ge5$ | **killed** |
| $\{4,5,6,6\}$ ($0.385$) | $6\ge7$ fails | survives: every descent lands on a pattern that exists (see below) |

Also re-killed, now uniformly for all $n$: $\{2,4\}$, $\{2,6,6\}$, $\{3,4,6\}$, $\{3,5,6\}$ and $\{5,5,5\}$.

**Hand proofs of computer results.**
- Units have saving $n-1$ and stabilizer rays have saving $n$. For $k$ units at size $n$ the criterion holds iff $n-1\ge2k-1$. Hence $\nu(T^{\otimes n})\ge\lfloor n/2\rfloor+1$. In particular **$\nu(T^{\otimes4})\ge3$ and $\nu(T^{\otimes6})\ge4$ by hand**: $T^{\otimes4}$ is not two Pauli pairs and $T^{\otimes6}$ is not three. This is note Theorem nopairs, which was computer-assisted there.
- Sanity checks. QPG's $\{4,4,4\}$ gives $4\ge5$, which fails, so it survives, as it must. $\nu(T^{\otimes5})=3$ (three units, $d=4$) survives. $\{2,2\}$ survives ($T^{\otimes2}=\mathrm{cat}_2+\omega\Psi^+$).

**$\{4,5,6,6\}$ is not decided by descent.**
- Descending on the $4$ gives $\{3,4,4\}$ at size 4.
- Descending on the $5$ gives $\{2,4,4\}$ at 4. Descending on a $6$ gives $\{2,3,4\}$ at 4.

All of these exist. For example $T^{\otimes4}=T^{\otimes2}\otimes\mathrm{cat}_2+\omega T^{\otimes2}\otimes\Psi^+$ is $\{2,2\}$. Expanding the second factor gives $\{2,4,4\}$. The identity
$$T^{\otimes2}=\big[\mathrm{cat}_2+\omega\,X_1\mathrm{cat}_2\big]+\omega(1-i)\ket{01}\qquad(\text{check: }X_1\mathrm{cat}_2=\ket{10}+i\ket{01})$$
is a $\{1,2\}$ pattern at size 2. Substituting it into $T^{\otimes2}\otimes\Psi^+$ gives $\{2,3,4\}$ at 4.

Correction, made while writing: I have **not** verified that $\{3,4,4\}$ exists at size 4, i.e. $T^{\otimes4}=(\text{one Pauli pair})+s+s'$. Its own descents ($\{2,2\}$ and $\{1,2\}$ at 2) exist, so descent does not kill it. But if it is impossible, then descending $\{4,5,6,6\}$ on its $d=4$ term kills that pattern too.

**Decisive finite question:** does one of the 449 optimal decompositions of $T^{\otimes4}$ (note, Table counts) contain two terms $a$, $Pa$ ($P$ Pauli) whose coefficients have ratio in $\omega\{\pm1,\pm i\}$? If none does, all four $n=6$ survivors are dead. Until this is checked, $\{4,5,6,6\}$ ($\alpha\approx0.385$) is the **only** open winning pattern at $n=6$.

**What the criterion says about rates (Proved, then arithmetic).** For a uniform pattern $\{d^k\}$ the criterion kills iff $d\ge2k-1$. A uniform recursion must therefore have $k\ge d/2+1$ terms, with rate $\log_2(d/2+1)/d$:

| $d$ | $4$ | $5$ | $6$ | $8$ |
|---|---|---|---|---|
| rate | $\log_23/4$ (QPG, on the boundary) | $0.400$ | $1/3$ | $0.290$ |

So QPG is exactly extremal at $d=4$. The criterion is not a barrier for $d\ge6$: $\{6,6,6,6\}$, i.e. $\chi(n)\le4\chi(n-6)$, survives. The live targets ($\nu(T^{\otimes7})\le5$, $\nu(T^{\otimes8})\le6$) all survive the criterion.

## Entry 4 (2026-09-19): multi-check gadgets, resource yield, inverse gadgets (mostly negative)

**4.1 Two-check contractions on two sites are never Clifford.** Let $G=\langle a,b\rangle$ be a rank-2 commuting signed group. Contract $\Pi_GT^{\otimes n}$ on two sites $j,k$ with a stabilizer bra $\beta$. The output is $MT^{\otimes(n-2)}$ with $M=\tfrac14\sum_{g\in G}s_g\langle\beta\vert g_{jk}\vert T^{\otimes2}\rangle\,g_r$.
- (Proved) If $\beta\perp T^{\otimes2}$ ($\beta=\Psi^-$ or $\Gamma$), the elements with $g_{jk}\in\Delta_\beta=\mathrm{Stab}(\beta)$ drop out. The rest form a coset $gK$. Since $\langle\beta\vert g_{jk}k_{jk}\vert T^{\otimes2}\rangle=\pm\langle\beta\vert g_{jk}\vert T^{\otimes2}\rangle$ for $k_{jk}\in\mathrm{Stab}(\beta)$, we get $M\propto g_r\,\Pi_{\pm k_r}$: a Pauli times a **projector**.
- (Proved) If the restriction $H=\langle a_{jk},b_{jk}\rangle$ is isotropic of rank 2, $M$ is diagonal in the joint eigenbasis of $(a_r,b_r)$, with eigenvalues $\langle\beta\vert h\rangle\langle h\vert T^{\otimes2}\rangle$ over the stabilizer basis $\{h\}$ of $H$. A stabilizer bra has flat moduli on its support in any stabilizer basis. So $M$ can be unitary only if $\lvert\langle h\vert T^{\otimes2}\rangle\rvert$ is constant on the basis.
  - Product bases: only $Z\otimes Z$ passes. The phases are then $\bar\beta_x\omega^{\lvert x\rvert}$, which is a $T\otimes T$ gate (gate teleportation) and not Clifford.
  - Maximally entangled bases: constant modulus forces $\lvert\langle\bar T\vert P\vert w\rangle\rvert^2=\tfrac12$ for all four $P$, with $w$ a $T$-type state. That forces $a_ib_i=0$ for the Bloch vectors, which is impossible for two $T$-type vectors.
- (Checked in three cases, Conjecture in general) Non-isotropic $H$ gives ratios $\pm i$ where a real ratio is needed, so again a projector.

**Reading:** two sites absorb exactly one check. Clifford gadgets are single-check objects, and a rank-$g$ projection costs $2g$ sites to reach $\mathrm{Clifford}\cdot T^{\otimes(n-2g)}$. Nothing beyond Theorem 2.4 comes from multi-check contractions.

**4.2 Resource yield (Proved).** Suppose $G(T^{\otimes a}\otimes R)=T^{\otimes(a+k)}$ with $G$ a stabilizer map, $k\ge2$ and $\chi(R)=r$. Decompose $R=\sum s_i$. The terms $G(T^{\otimes N}\otimes s_i)$ are images of $T^{\otimes N}$ with saving $k$, so Theorem 2.5 gives
$$(r-1)\,\chi(N)\ \ge\ \chi(N+k-2)\qquad\text{for all }N\ge a .$$
For $r=2$ and $k\ge3$ this forces $\chi(N+1)\le\chi(N)$ for all $N\ge a$, contradicting $\chi(N+2)\ge\chi(N)+1$. **So a rank-2 resource yields at most 2 $T$ states** (tight: $T^{\otimes2}$). For $r\ge3$ the inequality needs exponential lower bounds on $\chi$ to say anything; with growth rate $\lambda$ it reads $k\le2+\log_\lambda(r-1)$.

**4.3 Inverse gadgets.** The gadget $\Gamma_Q$ is not injective on the $\sigma$-eigenspace of $Q$: it discards the $\Psi^+$ (odd) sector of the contracted pair. Explicitly, for $Q=Q_rX_jX_k$,
$$\Pi_{\sigma Q}T^{\otimes n}=\tfrac1{\sqrt2}e^{i\sigma\pi Q_r/4}\big(T^{\otimes(n-2)}\otimes\ket{00}+\sigma Q_rT^{\otimes(n-2)}\otimes\ket{11}\big)+\omega\,\Pi_{\sigma Q_r}T^{\otimes(n-2)}\otimes\Psi^+ .$$
The first bracket is a Clifford image of $T^{\otimes(n-2)}\otimes\Phi^+$. Summing over $\sigma$ just returns $T^{\otimes2}=\mathrm{cat}_2+\omega\Psi^+$. Reversing any single-check gadget gives only $\{2,2\}$-type identities (rate $1/2$). More generally, $T^{\otimes n}=G(T^{\otimes(n-k)}\otimes R)$ with $R$ cheap is exactly the resource-yield problem of 4.2, and route 03's code-state theorem already covers the $Z$-diagonal resources. **No new upper-bound identity was found** (Heuristic that none exists at 2 sites; Proved that reversing single-check gadgets only gives $\{2,2\}$).

## Small computations that would settle what is left

1. Among the 449 optimal decompositions of $T^{\otimes4}$, is there one with two terms $a$, $Pa$ ($P$ Pauli) whose coefficient ratio lies in $\omega\{\pm1,\pm i\}$? That is, is $\{3,4,4\}$ possible at size 4? If not, $\{4,5,6,6\}$ is dead and **all** winning patterns at $n=6$ are dead.
2. Non-isotropic case of 4.1 (a finite check over 2-qubit bras).

## Verdict

- **Best outcome: Theorem 3.3, the descent kill criterion (Proved, 90%).** The Clifford gadget is a stabilizer map $\Gamma_Q$ with $\Gamma_QT^{\otimes n}=T^{\otimes(n-2)}$ that kills any term fixed by $\sigma Q$. So an identity $T^{\otimes n}=\sum_jF_j(T^{\otimes m_j})$ descends to one at $n-2$ with that term removed and all savings lowered by 2. Iterating down to a single term, which is impossible because $T^{\otimes n}$ is no Pauli eigenvector, gives: a pattern is impossible at every $n$ if its sorted savings satisfy $d_{(t)}\ge2t$ ($t<k$) and $d_{(k)}\ge2k-1$.
  - Kills $\{4,5,5\}$, $\{4,4,5\}$ and $\{3,5,5\}$: three of the four README survivors.
  - Re-proves by hand the computer results $\nu(T^{\otimes4})=3$ and $\nu(T^{\otimes6})\ge4$, and gives $\nu(T^{\otimes n})\ge\lfloor n/2\rfloor+1$.
  - QPG's $\{4,4,4\}$ sits exactly on the boundary of the criterion.
  - The last survivor $\{4,5,6,6\}$ is decided by one lookup (item 1 above).
- **Theorem 2.4 (Proved, 95%).** $\chi(\Pi_{\sigma Q}T^{\otimes n})\ge\chi(n-2)$ for **every** $Q\notin\{I,Z^{\otimes n}\}$. This removes README Lemma 3.2's second exception, via the new singlet gadget $\bra{\Psi^-}_{jk}\Pi_{\sigma Q}T^{\otimes n}\propto Q_rT^{\otimes(n-2)}$ whenever $Q_j\ne Q_k$. Theorem 2.5 is the complement bound with a single check. Cor 2.7 is the cat analogue, which gives one-line proofs of note Lemma repair and Theorem catstep.
- **Classification (Proved).** On $\ge2$ sites, a Clifford gadget exists iff the restricted Pauli is not $Z^{\otimes S}$ (Galois obstruction). There are none on 1 site. Two sites carry at most one check (4.1).
- **Correction to README.** The remark after Lemma 3.1 is false for mixed pairs: $\langle{+}{,}{-i}\vert ZX\vert T^{\otimes2}\rangle/\langle{+}{,}{-i}\vert T^{\otimes2}\rangle=-i$.
- **Negative.** No new upper-bound identity. Reversing gadgets only gives $\{2,2\}$. A rank-2 resource yields at most 2 $T$ states (Proved).
- **Confidence that any of this beats $\alpha$: 0%.** The criterion allows rate $1/3$ patterns such as $\{6,6,6,6\}$, so it is a pruning tool, not a barrier.
