# Block partition certificates for SA_T (cards S42045, S42046)

Notation. $|T\rangle=(|0\rangle+\omega|1\rangle)/\sqrt2$, $\omega=e^{i\pi/4}$, $F=\cos^2(\pi/8)$, $\xi=1/F$, $\kappa=3-2\sqrt2$ (so $\xi=1+\kappa$). A *$b$-letter* is a $b$-qubit stabilizer state $a$ with $\langle T^{\otimes b}|a\rangle\ne0$; $k(a,c)=\langle a|c\rangle/(\overline{\langle T|a\rangle}\,\langle T|c\rangle)$ (here $T$ means $T^{\otimes b}$), $\Xi=\xi^b$; $k(a,a)=1/|\langle T|a\rangle|^2\ge\Xi$. For a finite set $L$ and a set partition $P$ of $L$, $E_P(a,c)=1$ if $a,c$ lie in the same class of $P$, else $0$. $E_P\succeq0$ (block diagonal of all-ones blocks).

**Definition.** $L$ admits a *partition certificate* if there are weights $w_P\ge0$ with $\sum_Pw_P=\Xi$ and $k|_{L\times L}\succeq M_L:=\sum_Pw_PE_P$.

(With only $P\in\{\text{one class},\text{singletons}\}$ this is the condition $k\succeq qJ+(\Xi-q)I$ of the sector method of S41670/S42043.)

## Theorem 1 (S42045, part 1)

Let $n=bm$, let $L_1,\dots,L_m$ be sets of $b$-letters, each admitting a partition certificate, and let $\mathcal A\subseteq L_1\times\dots\times L_m$ be a set of $R$ words $A$, $x_A=A_1\otimes\dots\otimes A_m$. Then for $W=\mathrm{span}\{x_A\}$,
$$\mathrm{cap}_W(T^{\otimes n})\le F^n\Big(\mathbb E\,\tfrac1{N}\Big)^{-1}\le R\,F^n ,$$
where $\mathbb E$ is over independent random partitions $P_j$ of $L_j$ with $\Pr[P_j=P]=w^{(j)}_P/\Xi$, and $N$ is the number of classes of $\mathcal A$ under $A\sim B\iff A_j\sim_{P_j}B_j\ \forall j$.

Proof. $\langle T|x_A\rangle=\prod_j\langle T|A_j\rangle\ne0$. Put $\tilde x_A=x_A/\langle T|x_A\rangle$; then $\langle T|\tilde x_A\rangle=1$ and $\langle\tilde x_A|\tilde x_B\rangle=K_{AB}:=\prod_jk(A_j,B_j)$. Every $\psi\in W$ is $\psi=\sum_Av_A\tilde x_A$, with $\langle T|\psi\rangle=\sum_Av_A$ and $\|\psi\|^2=v^*Kv$, so
$$\mathrm{cap}_W=\sup_{\psi\in W\setminus0}\frac{|\langle T|\psi\rangle|^2}{\|\psi\|^2}=\sup_{v:\,v^*Kv>0}\frac{|\sum_Av_A|^2}{v^*Kv}.\qquad(\ast)$$

If $X\succeq Y\succeq0$ and $U\succeq V\succeq0$ then $X\circ U-Y\circ V=X\circ(U-V)+(X-Y)\circ V\succeq0$ (Schur). Apply this on $L_1\times\dots\times L_m$ to $k_j\succeq M_{L_j}\succeq0$ and restrict to $\mathcal A$ (a principal submatrix):
$$K\succeq\sum_{P_1,\dots,P_m}\Big(\prod_jw^{(j)}_{P_j}\Big)E_{(P_j)},\qquad E_{(P_j)}(A,B)=\prod_jE_{P_j}(A_j,B_j),$$
and $E_{(P_j)}$ is the same-class matrix of the product relation, $v^*E_{(P_j)}v=\sum_{\text{classes }c}|\sum_{A\in c}v_A|^2\ge|\sum_Av_A|^2/N$ (Cauchy-Schwarz over the $N\le R$ classes). Since $\sum\prod w=\Xi^m=\xi^n$,
$v^*Kv\ge\xi^n\,\mathbb E[1/N]\,|\sum v_A|^2$, and $(\ast)$ gives the claim; $N\le R$ gives $RF^n$. If $v^*Kv=0$ the same inequality forces $\sum v_A=0$, so such $v$ are harmless. $\square$

## Proposition 2 (S42045, part 2): a certificate with an entangled letter

$b=2$. Let $\beta=(|00\rangle+i|11\rangle)/\sqrt2$ and $L_\beta=\{a,b,c,\beta\}$ with $a=|{+}{+}\rangle$, $b=|{+i}\rangle|{+}\rangle$, $c=|{+i}\rangle|{+i}\rangle$. Then $L_\beta$ admits a partition certificate.

Values (each checked by hand below). One qubit: $k(+,+)=k(+i,+i)=\xi$, $k(+,+i)=1-\kappa$ (real: $\langle+|{+i}\rangle=\omega/\sqrt2$, $\overline{\langle T|+\rangle}\langle T|{+i}\rangle=((1+\omega)/2)^2=\omega(2+\sqrt2)/4$, ratio $2/(1+\sqrt2)=2\sqrt2-2=1-\kappa$). Hence $k(a,b)=k(b,c)=\xi(1-\kappa)$, $k(a,c)=(1-\kappa)^2$, $k(a,a)=k(b,b)=k(c,c)=\Xi=\xi^2$.
$\langle T^{\otimes2}|\beta\rangle=\frac1{2\sqrt2}(1+\bar\omega^2i)=\frac1{\sqrt2}$, so $k(\beta,\beta)=2$. $\langle a|\beta\rangle=\frac{1+i}{2\sqrt2}=\frac\omega2$ and $\overline{\langle T|a\rangle}=\overline{\langle T|+\rangle}^{\,2}=((1+\omega)/2)^2=\omega\frac{2+\sqrt2}4$ (as $\langle T|+\rangle=(1+\bar\omega)/2$), so $k(a,\beta)=\frac{\omega/2}{\omega\frac{2+\sqrt2}4\cdot\frac1{\sqrt2}}=\frac{2\sqrt2}{2+\sqrt2}=1-\kappa$. Same for $c$ ($\langle c|\beta\rangle=\bar\omega/2$, $\overline{\langle T|{+i}\rangle}^2=((1+\bar\omega)/2)^2=\bar\omega\frac{2+\sqrt2}4$). For $b$: $\langle b|\beta\rangle=\frac{1}{2\sqrt2}(1+(-i)i)=\frac1{\sqrt2}$, $\overline{\langle T|{+i}\rangle}\,\overline{\langle T|+\rangle}=|1+\omega|^2/4=\frac{2+\sqrt2}4$, so $k(b,\beta)=\frac4{2+\sqrt2}=\xi$.

All off-diagonal values are real. Put $d=\Xi-k$ off the diagonal, using $\Xi=(1+\kappa)^2$:
$d(a,b)=d(b,c)=2\kappa\xi$, $d(a,c)=4\kappa$, $d(a,\beta)=d(c,\beta)=\kappa(3+\kappa)$, $d(b,\beta)=\kappa\xi$.
Cut weights (a two-class partition $S|S^c$ separates exactly the pairs across it):
$w(\{a\}|\cdot)=2\kappa$, $w(\{c\}|\cdot)=2\kappa$, $w(\{a,c\}|\{b,\beta\})=\kappa^2$, $w(\{\beta\}|\cdot)=\kappa$, $w(\{b\}|\cdot)=\kappa^2$.
Check: $d(a,b)=2\kappa+\kappa^2+\kappa^2=2\kappa\xi$; $d(a,c)=4\kappa$; $d(b,c)=2\kappa+\kappa^2+\kappa^2$; $d(a,\beta)=2\kappa+\kappa^2+\kappa=\kappa(3+\kappa)$; same for $c$; $d(b,\beta)=\kappa+\kappa^2=\kappa\xi$. Total $5\kappa+2\kappa^2\approx0.917<\Xi\approx1.373$; put the rest $\Xi-5\kappa-2\kappa^2$ on the one-class partition. Then $M(x,y)=\Xi-d(x,y)=k(x,y)$ for $x\ne y$, $M(x,x)=\Xi$, and $k-M=\mathrm{diag}(0,0,0,2-\Xi)\succeq0$. $\square$

Corollary. SA_T holds for every span of words $A_1\otimes\dots\otimes A_m$ with each $A_j$ in $L_\beta$ (or in any image of $L_\beta$ under a symmetry of $T^{\otimes2}$, e.g. swapping the two qubits). These spans contain entangled stabilizer states (Bell pairs on any set of blocks) and are not covered by S41670, S42043, S41819 or S42041.

## Proposition 3 (S42046): no letter joins the four top letters

Let $U$ be the four top 2-qubit letters $\{|{+}\rangle,|{+i}\rangle\}^{\otimes2}$. For every 2-letter $e\notin U$, $U\cup\{e\}$ admits no partition certificate.

Reduction (exact). $k(u,u)=\Xi$ for $u\in U$, and $M(u,u)=\Xi$, so the $u$-row of $k-M\succeq0$ vanishes: $M(x,y)=k(x,y)$ for every pair with $x\ne y$ in $U\cup\{e\}$ (each such pair contains a top letter). Hence a certificate exists iff (i) all off-diagonal $k$ are real and (ii) $d=\Xi-k$ is a nonnegative combination of partition semimetrics $[x\not\sim_Py]$ of total weight $\le\Xi$; (ii) requires the triangle inequality for $d$.
For $e=\beta$: with $b=|{+i}\rangle|{+}\rangle$, $b'=|{+}\rangle|{+i}\rangle$, $d(b,b')=\Xi-(1-\kappa)^2=4\kappa$ and $d(b,\beta)=d(b',\beta)=\kappa\xi$ (as above, by the qubit swap), and $4\kappa>2\kappa(1+\kappa)$. For $e=(|01\rangle+|10\rangle)/\sqrt2$ the failing pair is $(|{+}{+}\rangle,|{+i}{+i}\rangle)$ instead of $(b,b')$ (referee, `03-referee-S42046.md`). The other 52 letters: `top_plus_one.py` (each fails (i) or the triangle inequality; the LP is only reached by sets that pass both).
It also lists which subsets of $U$ each letter can join; the two Bell letters join exactly 11 subsets each, including three-element ones such as $L_\beta\setminus\{\beta\}$.

Meaning. Within any 2-qubit block, a partition certificate covers the full top set or entangled letters, never both. The obstruction of S42044 part 1 (three letters on a qubit) persists at block size 2; it is the triangle inequality of the separation semimetric.
