# Referee report on S41000

Card: `ledger/cards/S41000-universal-noncode-multi-cluster-elimination-barrier-frobenius-extent-and-sqrt-two-floor.md`
Proof sources: `attacks/round62-dicke-beyond-32-25/13-noncode-clifford-elimination-and-fid.md` Section 1.2 (Theorem 2), `attacks/round62-dicke-beyond-32-25/16-referee-13.md` Section 2.2.
Cards taken as given: S0001, S2301, S39690, S40761, S40880.

Conventions used throughout: $M=2^n$; $\Lambda_S(v)=\min\{\sum_j|c_j| : v=\sum_j c_j\sigma_j,\ \sigma_j\in\mathrm{Stab}_n\}$ (normalized stabilizer states), $F_S(u)=\max_{\sigma}|\langle\sigma|u\rangle|^2$; "cost" of an identity is $\max_{s\in\mathrm{Stab}_n}S(s)^2$ with $S(s)=\sum_\alpha|\lambda_\alpha|\,\|M_\alpha s\|$; expectations over $s$ are uniform over the finite set $\mathrm{Stab}_n$ (a 3-design, so the 2-design moments below hold).

## 1. Summary

(a), (b)(1) (both inequalities), (b)(2), and the first sentence of (c) are proved exactly as stated; I re-derived every step. The "In particular" sentence of (c) is not proved as written: its $(1-o(1))$ factors silently need $\delta=o(1)$, which is not a hypothesis anywhere in the Statement, and its parenthetical "(so cost $<4$ is impossible)" does not follow from a floor that is always strictly below $4$. Under the Statement's own quantifiers (any $A$ with $\delta<1$) that sentence is false; a two-line counterexample is in Section 4.

## 2. Clause (a): Frobenius-extent law

1. Duality. If $Av=\sum_j c_j\sigma_j$ with $\sum|c_j|=\Lambda_S(Av)$, then $|\langle u|Av\rangle|\le\sum_j|c_j||\langle u|\sigma_j\rangle|\le\Lambda_S(Av)\sqrt{F_S(u)}$. Hence $\|A^\dagger u\|=\sup_{\|v\|=1}|\langle u|Av\rangle|\le\sqrt{D_{\mathrm{abs}}F_S(u)}$. Correct.
2. $n\le5$. $\|Av\|\le\Lambda_S(Av)$ by the triangle inequality, so $\|A\|_{\mathrm{op}}^2\le D_{\mathrm{abs}}$ and $\|A\|_F^2\le 2^n D_{\mathrm{abs}}$; $2^n\le n^2+4n$ holds for $n=1,\dots,5$ ($2\le5$, $4\le12$, $8\le21$, $16\le32$, $32\le45$) and fails at $n=6$ ($64>60$), which is why the Haar step is needed. Correct.
3. Haar average. $\mathbb E_u\|A^\dagger u\|^2=\mathrm{Tr}(AA^\dagger)/M=\|A\|_F^2/M$. Correct.
4. Tail. $|\langle\sigma|u\rangle|^2\sim\mathrm{Beta}(1,M-1)$, $\Pr[\ge t]=(1-t)^{M-1}\le e^{-(M-1)t}$; union bound over $|\mathrm{Stab}_n|$ rays; $\int_0^1\Pr[F_S\ge t]dt\le t_0+|\mathrm{Stab}_n|e^{-(M-1)t_0}/(M-1)=t_0+1/(M-1)$ with $t_0=\ln|\mathrm{Stab}_n|/(M-1)$. (If $t_0\ge1$ the bound is trivially true anyway.) Correct.
5. Count. $|\mathrm{Stab}_n|=2^n\prod_{j=1}^n(2^j+1)=2^{(n^2+3n)/2}\prod_j(1+2^{-j})$ and $\prod_{j\ge1}(1+2^{-j})\approx2.384<4$. Correct.
6. Arithmetic for $n\ge6$. $M\,\mathbb E F_S\le\frac{M}{M-1}(\frac{n^2+3n+4}{2}\ln2+1)$; $\frac{\ln 2}{2}\cdot\frac{64}{63}=0.35207<0.353$, $\frac{64}{63}<1.016$, giving $<0.353n^2+1.059n+2.428<n^2+4n$ (the difference $0.64n^2+2.94n-2.43$ is positive for $n\ge1$). Correct.

Clause (a) is proved. ($D_{\mathrm{abs}}<\infty$ always holds, by finiteness of $\mathrm{Stab}_n$ and compactness, so the hypothesis is harmless.)

## 3. Clause (b)

Common step. $|\mathrm{Tr}A|=|\langle I,A\rangle_F|\le\sqrt M\|A\|_F=\delta M$, so $|\mathrm{Tr}(I-A)|\ge(1-\delta)M>0$, and $\sum_\alpha|\lambda_\alpha||\mathrm{Tr}M_\alpha|\ge|\mathrm{Tr}(I-A)|$. Correct. The parenthetical $\delta\le\sqrt{(n^2+4n)D_{\mathrm{abs}}/2^n}$ is (a) divided by $2^n$. Correct.

Parenthetical example of $W$. By S40761(a) (taken as given), every stabilizer code orthogonal to $m\le2d_{\max}+1$ phases of $\Phi$ has codimension $\ge\lceil m/2\rceil$; and $\lceil m/2\rceil\le d_{\max}+1<n$ because S40761(a) assumes $n>(2d_{\max}+1)(\log_2 s+d_{\max})+4$. Also $\dim W\le m<n<2^n$, so $W$ is proper. Correct. (Cosmetic: "$W=\mathrm{span}(I)$" uses $I$ for a set of phases in the same sentence as the identity operator $I$.)

### 3.1 (b)(1), first inequality

Application of S40880. Its hypothesis ($M_\alpha$ sends every stabilizer state to $0$ or a multiple of a stabilizer state, $n=m$) is exactly the hypothesis of (b)(1). Two cases:
- rank $\ge2$: $M_\alpha=c\,W_\alpha\Pi_{\mathcal K_\alpha}$, $W_\alpha$ isometric on the stabilizer code $\mathcal K_\alpha$. Since $W_\alpha$ is injective on $\mathcal K_\alpha$, $M_\alpha|_W=0$ gives $\Pi_{\mathcal K_\alpha}W=0$, i.e. $\mathcal K_\alpha\perp W$, so $R_\alpha=\dim\mathcal K_\alpha\le2^{n-d_*}=R$. With $X=\|\Pi_{\mathcal K_\alpha}s\|$: $\mathbb EX^2=R_\alpha/M$, $\mathbb EX^4=R_\alpha(R_\alpha+1)/(M(M+1))$; Hölder $(\mathbb EX^2)^3\le(\mathbb EX)^2\mathbb EX^4$ gives $(\mathbb EX)^2\ge R_\alpha^2(M+1)/(M^2(R_\alpha+1))\ge R_\alpha^2/(M(R_\alpha+1))$. And $|\mathrm{Tr}M_\alpha|\le c\|W_\alpha\Pi_{\mathcal K_\alpha}\|_1=cR_\alpha$. So $\mathbb E\|M_\alpha s\|\ge|\mathrm{Tr}M_\alpha|/\sqrt{M(R+1)}$. Correct.
- rank $1$: $M_\alpha=|a\rangle\langle b|$ (no code structure, and $\mathrm{span}(b)$ need not be a stabilizer code, but the 2-design moments hold for any vector). $X=|\langle b|s\rangle|$: $\mathbb EX^2=\|b\|^2/M$, $\mathbb EX^4=2\|b\|^4/(M(M+1))$, so $(\mathbb EX)^2\ge\|b\|^2(M+1)/(2M^2)\ge\|b\|^2/(2M)$, and $\mathbb E\|M_\alpha s\|\ge\|a\|\|b\|/\sqrt{2M}\ge|\langle b|a\rangle|/\sqrt{2M}=|\mathrm{Tr}M_\alpha|/\sqrt{2M}$. This is $\ge|\mathrm{Tr}M_\alpha|/\sqrt{M(R+1)}$ exactly when $R\ge1$, i.e. $d_*\le n$: the hypothesis $d_*\in[0,n]$ added by referee 16 is used here and is sufficient. Correct.
- $M_\alpha=0$ contributes nothing.

Summing: $\mathbb ES\ge(1-\delta)M/\sqrt{M(R+1)}$, and $\max_s S^2\ge(\mathbb ES)^2\ge(1-\delta)^2M/(2^{n-d_*}+1)=\frac{(1-\delta)^2}{1+2^{d_*-n}}2^{d_*}$. Correct; $d_*$ may be real, nothing needs it to be an integer.

### 3.2 (b)(1), residual-normalized inequality

$Y(s)=\|(I-A)s\|^2$, $\mathbb EY=\|I-A\|_F^2/M\le(1+\delta)^2$ (1-design and $\|I-A\|_F\le(1+\delta)\sqrt M$). If $Y(s)=0$ then $s\in\ker(I-A)\subseteq\bigcap\ker M_\alpha$, so $S(s)=0$. Cauchy-Schwarz: $\mathbb ES=\mathbb E[(S/\sqrt Y)\sqrt Y\,\mathbf 1_{Y>0}]\le\sqrt{\mathbb E[(S^2/Y)\mathbf 1_{Y>0}]}\sqrt{\mathbb EY}$. Since $\mathbb ES>0$, the event $Y>0$ has positive probability, and $\max_{Y(s)>0}S^2/Y\ge\mathbb E[(S^2/Y)\mathbf 1_{Y>0}]\ge(\mathbb ES)^2/\mathbb EY$. Gives exactly the stated constant $\frac{(1-\delta)^2}{(1+\delta)^2(1+2^{d_*-n})}2^{d_*}$. Correct.

### 3.3 (b)(2)

$H=M_\alpha^\dagger M_\alpha$ with eigenvalues $a_i^2$. $\mathbb EX^2=\|a\|_2^2/M$, $\mathbb EX^4=((\mathrm{Tr}H)^2+\mathrm{Tr}H^2)/(M(M+1))=(\|a\|_2^4+\|a\|_4^4)/(M(M+1))\le2\|a\|_2^4/(M(M+1))$. Hölder gives $\mathbb EX\ge\sqrt{(M+1)/(2M^2)}\|a\|_2$; $\|a\|_2\ge\|a\|_1/\sqrt{R_\alpha}\ge|\mathrm{Tr}M_\alpha|/\sqrt R$. Summing and squaring: $(1-\delta)^2M^2(M+1)/(2RM^2)=\frac{(1-\delta)^2}{2}(1+2^{-n})2^{d_*}$. Correct. ($W$ plays no role; "rank at most $R$" with $R$ non-integer means rank $\le\lfloor R\rfloor$, harmless.)

## 4. Clause (c)

### 4.1 First sentence (codimension bound): correct

For a stabilizer code $\mathcal K$ with group $G$ ($|G|=2^d$, $-I\notin G$) and a stabilizer state $\phi$ with group $H$: $\|\Pi_{\mathcal K}\phi\|^2=\mathbb E_{g\in G}\langle\phi|g|\phi\rangle$, and $\langle\phi|g|\phi\rangle=\pm1$ if $\pm g\in H$, else $0$. On the subgroup $G'=\{g\in G:\overline g\in\overline H\}$ the map $g\mapsto\langle\phi|g|\phi\rangle$ is a $\pm1$ character, so $\Pi_{\mathcal K}\phi=0$ iff that character is nontrivial iff some $g\in G$ has $g\phi=-\phi$; then $g\ne I$ and $0\ne\overline g\in\overline H$. With $\overline{H_i}\cap\overline{H_j}=\{0\}$, the elements $g_i$ chosen for distinct $i$ are distinct, so $m\le|G\setminus\{I\}|=2^d-1$ and $d\ge\lceil\log_2(m+1)\rceil$. Correct.

### 4.2 "In particular" sentence: not proved as written, false under the stated quantifiers

What (b)(1) actually gives at $m=4$:
- pairwise-GP 4-tuples, $n\ge3$, $d_*=3$: cost $\ge\frac{(1-\delta)^2}{1+2^{3-n}}\cdot8$;
- generic 4-tuples of S40761(a), $d_*=2$: cost $\ge\frac{(1-\delta)^2}{1+2^{2-n}}\cdot4$.
These are $(1-o(1))8$ and $(1-o(1))4$ only if $\delta\to0$ as well as $n\to\infty$. Nothing in the Statement assumes $\delta=o(1)$: (b) allows any $A$ with $\delta<1$, and the remark $\delta\le\sqrt{(n^2+4n)D_{\mathrm{abs}}/2^n}$ puts no bound on $D_{\mathrm{abs}}$.

Moreover the parenthetical "(so cost $<4$ is impossible)" does not follow even when $\delta\to0$. In (b), $\sum_\alpha\lambda_\alpha M_\alpha$ kills $W$, so $A|_W=\mathrm{id}_W$ and $\|A\|_F^2\ge\dim W\ge1$; hence $\delta\ge2^{-n/2}>0$ and the floor $\frac{(1-\delta)^2}{1+2^{2-n}}4$ is strictly below $4$ for every admissible identity. A floor below $4$ cannot exclude cost below $4$. (That the gap is real in the analogous single-state case: for $m=1$, $W=\mathbb C\phi$, $A=|\phi\rangle\langle\phi|$, the Sinha-Lovitz identity $I-A=\frac2M\sum_{g\in H\setminus\{I\}}Q_g$ has stabilizer-preserving terms killing $W$ and, by a direct count over $|\overline{H_s}\cap\overline H|=2^j$, cost exactly $(\sqrt2-(2\sqrt2-2)/M)^2<2=2^{d_*}$. So "cost $<2^{d_*}$ is impossible" is false at $m=1$; whether it fails at $m=4$ for the S40761(a) tuples is not settled by anything in the proof.)

Counterexample to the sentence as literally quantified. Let $n$ be large enough for S40761(a) with $d_{\max}\ge2$, $W=\mathrm{span}$ of 4 phases of $\Phi$ ($\dim W=:w\le4$), $P_W$ its projector, and $\epsilon:=1/M$. Put
$$A:=I-\epsilon(I-P_W),\qquad M_\sigma:=|\sigma\rangle\langle\sigma|(I-P_W),\qquad \lambda_\sigma:=\epsilon\,\frac{M}{|\mathrm{Stab}_n|}\quad(\sigma\in\mathrm{Stab}_n).$$
By the 1-design identity $\frac{M}{|\mathrm{Stab}_n|}\sum_\sigma|\sigma\rangle\langle\sigma|=I$, $\sum_\sigma\lambda_\sigma M_\sigma=\epsilon(I-P_W)=I-A$. Each $M_\sigma$ has range $\subseteq\mathbb C\sigma$ (stabilizer-preserving) and $M_\sigma|_W=0$. $\|A\|_F^2=w+(1-\epsilon)^2(M-w)<M$, so $\delta<1$. For every $s$, $S(s)=\frac{\epsilon M}{|\mathrm{Stab}_n|}\sum_\sigma|\langle\sigma|(I-P_W)s\rangle|\le\epsilon M\,\|(I-P_W)s\|\le1$. So cost $\le1<4$, although every hypothesis of (b)(1) holds with $d_*=2$. The same scaling (with a pairwise-GP 4-tuple, $n\ge3$) gives cost $\le1<(1-o(1))8$. The residual-normalized version is not contradicted (there $\delta\approx1$ makes the floor tiny), consistent with (b) itself being correct.

## 5. What is proved, and the repair

Proved exactly: (a); (b)(1) both inequalities (the $d_*\le n$ hypothesis is used, and suffices, at the rank-1 step); (b)(2); (c) first sentence; and, for (c)'s application, the explicit bounds cost $\ge\frac{(1-\delta)^2}{1+2^{3-n}}8$ (pairwise-GP 4-tuples, $n\ge3$) and cost $\ge\frac{(1-\delta)^2}{1+2^{2-n}}4$ (S40761(a) 4-tuples).

Not proved, and false under the stated quantifiers: the "In particular" sentence of (c), namely "cost at least $(1-o(1))8$" and "floor cost at $(1-o(1))4$ (so cost $<4$ is impossible)", since $\delta$ is only assumed $<1$. Suggested successor statement: replace that sentence by the two explicit bounds above, adding "hence $(1-o(1))8$, resp. $(1-o(1))4$, whenever $\delta=o(1)$ (e.g. $D_{\mathrm{abs}}=2^{o(n)}$ via (a)) as $n\to\infty$", and delete "(so cost $<4$ is impossible)" or weaken it to "no family with $\delta\to0$ has cost $\le4-\epsilon$ for fixed $\epsilon>0$". Clauses (a) and (b) can be carried over verbatim. Cited cards are used within their hypotheses (S40880 for (b)(1); S40761(a) for the examples of $W$; S39690 only for the 2-design moment method, which I re-derived directly). Cosmetic: rename the phase set $I$ in "$W=\mathrm{span}(I)$".

Verdict: Wrong — the "In particular" sentence of (c) fails: for $W$ spanned by 4 phases of S40761(a) ($d_*=2$), $A=I-2^{-n}(I-P_W)$ ($\delta<1$) and $M_\sigma=|\sigma\rangle\langle\sigma|(I-P_W)$ with $\lambda_\sigma=1/|\mathrm{Stab}_n|$ satisfy all hypotheses of (b)(1) with cost $\le1<4$; (a), (b) and the first sentence of (c) are correct.
