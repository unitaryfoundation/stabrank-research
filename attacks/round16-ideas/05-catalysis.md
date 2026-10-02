# Route 05: other resources and postselected conversion

Plan.
1. Set up the monotone: postselected stabilizer operations (PSO) do not increase $\chi$. Rate transfer $\alpha\le\beta/c$.
2. Exact PSO conversions between $\ket{CCZ}$, $\ket{CS}$, $\ket T$ (and catalysis); best ratio $c$.
3. Hand bounds on $\chi(\ket{CCZ}^{\otimes k})$; check whether $\chi(CCZ^{\otimes 2})=3$ and relation to QPG.
4. Look for an obstruction: a PSO-monotone rate that $T$ already saturates relative to these resources.

## Progress

### 2026-09-19, step 1: CCZ and CS are cat states (Proved)

**Lemma 1 (Proved).** $\ket{CCZ}$ is Clifford-equivalent to $\mathrm{cat}_4$, and $\ket{CS}$ is Clifford-equivalent to $\mathrm{cat}_3$.

*Proof.* Gadget form of $\mathrm{cat}_m$: with $x_m=x_1\oplus\dots\oplus x_{m-1}$ (a CNOT cascade decouples qubit $m$), $\mathrm{cat}_m\cong\sum_{y\in\mathbb F_2^{m-1}}\omega^{\lvert y\rvert+(y_1\oplus\dots\oplus y_{m-1})}\ket y$.

$m=3$: amplitudes $\omega^{y_1+y_2+(y_1\oplus y_2)}$ are $1,i,i,i$ on $00,01,10,11$, i.e. $i^{y_1}i^{y_2}(-i)^{y_1y_2}=(S\otimes S)\,CS^\dagger\ket{++}$. Now $CS^\dagger\ket{++}=\overline{\ket{CS}}$ and $X\otimes X$ maps $\ket{CS}=\sum i^{ab}\ket{ab}$ to $\sum i^{\bar a\bar b}\ket{ab}=\sum i^{1-a-b+ab}\ket{ab}$, which is $\ket{CS}$ up to the Clifford $S^\dagger\otimes S^\dagger$ and a scalar; complex conjugation of the full amplitude pattern is not needed since $(-i)^{ab}=i^{ab}(-1)^{ab}$ and $(-1)^{ab}$ is $CZ$. Hence $\mathrm{cat}_3\cong\ket{CS}$.

$m=4$: on variables $(a,b,t)$ take the four parities $t,\ a\oplus t,\ b\oplus t,\ a\oplus b\oplus t$ with signs $+,-,-,+$:
$$g=t-(a\oplus t)-(b\oplus t)+(a\oplus b\oplus t).$$
Case check: $ab=00$: $t-t-t+t=0$; $ab=10$: $t-(1-t)-t+(1-t)=0$; $ab=01$: $0$ by symmetry; $ab=11$: $t-(1-t)-(1-t)+t=4t-2$. Hence $g=ab(4t-2)$ and $\omega^g=(-1)^{abt}(-i)^{ab}$, i.e. $\sum\omega^g\ket{abt}=CS^\dagger_{ab}\ket{CCZ}$ (unnormalised $\ket{CCZ}=\sum(-1)^{abt}\ket{abt}$). Apply $H_t$: $\sum_{ab}(-i)^{ab}\ket{a,b,ab}$; now $(-i)^{ab}=(-i)^{t}$ on the support, removed by $S_t$. So $S_tH_t\sum\omega^g\ket{abt}=\sum_{ab}\ket{a,b,ab}=H_t\ket{CCZ}$. On the other side, $\omega^{-u}=\omega^{-1}\omega^{u\oplus1}$, so $\omega^g\propto\omega^{\lvert z\rvert}$ with $z=(t,\,a\oplus t\oplus1,\,b\oplus t\oplus1,\,a\oplus b\oplus t)$, an injective affine map $\mathbb F_2^3\to\mathbb F_2^4$ whose image is $\{z:\sum z_i=0\}$ (the coordinate sum is $4t+2a+2b+2\equiv0$). So $\sum\omega^g\ket{abt}$ is $\mathrm{cat}_4$ after X's and CNOTs. $\square$

(This is Jones' 4-T AND gadget; it says $\chi(\ket{CCZ})=\chi(\mathrm{cat}_4)=2$, consistent.)

**Consequence.** $\ket{CCZ}^{\otimes k}\cong\mathrm{cat}_4^{\otimes k}$, which is the QPG code state with $L=\langle1111\rangle^{\oplus k}$, $m=4k$, $\dim L=k$, $m-2k=2k$. So "$CCZ$ + catalysis" is literally QPG Thm 4 on a product code, rate $\log_2\chi(CCZ^{\otimes k})/(2k)$.

### 2026-09-19, step 2: Gidney–Fowler is the code-state catalysis (Proved)

**Lemma 2 (Proved).** Let $\Psi_G=\sum_{y\in\mathbb F_2^d}\omega^{\lvert Gy\rvert}\ket y$, $G\in\mathbb F_2^{m\times d}$ of rank $d$ with rows $\ell_1,\dots,\ell_m$ ($m-d=k$). Then $\Psi_G\otimes T^{\otimes k}\to T^{\otimes(m-k)}$ by one Clifford-plus-Z-projection step, so $\chi(T^{\otimes(m-k)})\le\chi(\Psi_G)\cdot\chi(T^{\otimes k})$, net yield $m-2k=2d-m$ T's per copy.

*Proof.* Pick an information set $I$, $\lvert I\rvert=d$, so $\{\ell_i\}_{i\in I}$ is a basis; let $J$ be the other $k$ rows. For each $j\in J$ attach a fresh $T$ with variable $s_j$ and project onto the affine subspace $s_j=\ell_j(y)$ (Pauli $Z$-parity projection, stabilizer bra). The phase becomes $\prod_{i\in I}\omega^{\ell_i}\prod_{j\in J}\omega^{2\ell_j}$; each $\omega^{2\ell}=i^{\ell}$ is a Clifford phase ($i^{u\oplus v}=i^ui^v(-1)^{uv}$, inductively). Removing it and changing variables to $z_i=\ell_i(y)$, $i\in I$, leaves $T^{\otimes d}$. Net gain $d-k$. (With the other outcome $s_j=\ell_j\oplus1$ the pair gives $\omega^{u}\omega^{u\oplus1}=\omega$, constant, also fine, so the step is even deterministic.) $\square$

With $G$ = the 4-row gadget matrix of Lemma 1 ($d=3,k=1$) this is exactly $\ket{CCZ}\otimes\ket T\to\ket T^{\otimes3}$. With amortised catalyst: $\chi(T^{\otimes(2k+1)})\le2\chi(CCZ^{\otimes k})$.

**Answer to the "coincidence" (Proved).** It is the same mechanism. Moreover by gluing $\mathrm{cat}_4\otimes\mathrm{cat}_4\to\mathrm{cat}_6$ (one $\langle\mathrm{cat}_2\rvert$ contraction), $\chi(CCZ^{\otimes2})\ge\chi(\mathrm{cat}_6)=3$, and $\chi(CCZ^{\otimes2})\le4$. More generally chain-gluing gives $\chi(\mathrm{cat}_{2k+2})\le\chi(CCZ^{\otimes k})$, so **the CCZ route can never be better than the cat route with the same yield**: a CCZ family with $\beta<2\cdot0.3963$ would force $\chi(\mathrm{cat}_{2k+2})\le2^{\beta k}$, i.e. the cat route itself beats QPG. Resources "CCZ", "CS", "cubic phase states" do not open a new door *as long as the yield is the code-state yield $2d-m$*.

**Reduction (Proved).** Every diagonal third-level phase state $\sum_y\omega^{P(y)}\ket y$, $P=\sum_\ell c_\ell\,\ell(y)$ with $c_\ell\in\mathbb Z_8$ (this includes all cubic $(-1)^{f}$, $CCZ$/$CS$ products, degree-$\le3$ hypergraph states) is diagonal-Clifford-equivalent to $\Psi_G$ with rows = the parities with odd $c_\ell$ (even $c_\ell$ give $i^{\ell}$ or $(-1)^\ell$, Clifford; $\omega^{c\ell}=\omega^{\ell}i^{(c-1)\ell/2}$ for odd $c$). So the whole prompt's resource list is the code-state family, possibly in a non-minimal presentation (e.g. $4abc$ with 7 gadgets has $2d-m=-1$; the non-diagonal Clifford $H_t$ is what brings it to 4 gadgets).

So the only way conversion could help is a **yield larger than $2d-m$**. Next step: what does the literature/monotones say about the yield of $CCZ\to T$ under *postselected* operations.

### 2026-09-19, step 3: literature check (Beverland–Campbell–Howard–Kliuchnikov, arXiv:1904.01124, in `literature/sources/txt/`)

- Stabilizer nullity $\nu$ (number of qubits minus $\log_2$ of stabilizer group size) is additive and monotone under postselected stabilizer operations (PSO). $\nu(T)=1$, $\nu(CCZ)=3$, $\nu(CS)=2$. Hence yield $\le3$ T per CCZ.
- Their dyadic monotone $\mu_2(\psi)=\max_P[-v(\langle P\rangle)]$ ($v$ = 2-adic valuation, extended to $\mathbb Q(\sqrt2)$ with $v(\sqrt2)=\tfrac12$) has $\mu_2(T)=\tfrac12$, $\mu_2(CCZ)=1$, $\mu_2(CS)=1$ and gives yield $\le2$ per CCZ, **but only for measurements of outcome probability exactly $1/2$**; they exhibit (App. A.10) an example where two postselected Pauli measurements increase $\mu_2$. So for our free-postselection setting the literature gap is $2\le y_{CCZ}\le3$.
- Their canonical form (Thm A.7, proved there): if $\psi_{in}$, $\psi_{out}$ have trivial stabilizer groups and $\psi_{in}\to\psi_{out}$ by PSO, then $\psi_{out}\otimes\ket S\propto C\,M_{P_1}\cdots M_{P_{k'}}\psi_{in}$ with commuting Paulis $P_i$, $k'=\nu(\psi_{in})-\nu(\psi_{out})$, $C$ Clifford.

Why it matters: with $\beta_{CCZ}\le1$ (trivial), a yield $y>1/0.3963=2.523$ T per CCZ, would give $\alpha\le1/y<0.3963$. So the window $2.523<y\le3$ is not excluded by known monotones.

### 2026-09-19, step 4: a 2-adic yield bound valid for arbitrary postselection (Proved, modulo Thm A.7 of BCHK)

Setting: $\psi_{in}=\ket{CCZ}^{\otimes k}\otimes\ket T^{\otimes j}$ (normalised; trivial stabilizer, $\nu=3k+j$), target $\ket T^{\otimes n}$, yield $y=n-j$. By Thm A.7, $\ket T^{\otimes n}\otimes\ket S\propto C\,\Pi_G\psi_{in}$ with $\Pi_G=2^{-k'}\sum_{g\in G}g$, $G$ an abelian signed Pauli group of order $2^{k'}$, $k'=3k-y$.

Notation: $\mu(\psi)=\max\{-v(\langle P\rangle_\psi):\langle P\rangle_\psi\ne0\}$ (normalised expectations). For $\psi_{in}$ all expectations are $0$ or $\pm2^{-a-b/2}$ ($a\le k$ from CCZ factors of value $\pm\tfrac12$, $b\le j$ from T factors of value $\pm2^{-1/2}$), so $\mu(\psi_{in})=k+j/2$. Put $x:=\sum_{g\in G}\langle g\rangle_{\psi_{in}}=2^{k'}p$, $p=\lVert\Pi_G\psi_{in}\rVert^2$.

**Lemma 3 (Proved).** $n\le2\mu(\psi_{in})+2v(x)$, i.e. $y\le2k+2v(x)$.

*Proof.* Let $R=C^\dagger(X^{\otimes n}\otimes I)C$. Since $\langle\Pi_G\psi\rvert R\lvert\Pi_G\psi\rangle=p\cdot\langle T^{\otimes n}\rvert X^{\otimes n}\lvert T^{\otimes n}\rangle=\pm p\,2^{-n/2}\ne0$, $R$ commutes with $G$ (otherwise $\Pi_GR\Pi_G=0$), so this equals $\langle\psi\rvert R\Pi_G\lvert\psi\rangle=2^{-k'}\sum_g\langle Rg\rangle$. Thus $2^{-n/2}x=\pm\sum_g\langle Rg\rangle$, and by the ultrametric inequality $v(\text{RHS})\ge-\mu(\psi_{in})$. So $-n/2+v(x)\ge-\mu(\psi_{in})$. $\square$

**Lemma 4 (Proved).** $v(x)\le k'+\tfrac12\log_2(pp')\le k'$, where $p'$ is the success probability of the same $\Pi_G$ on the Galois conjugate $\psi'_{in}=\ket{CCZ}^{\otimes k}\otimes(Z\ket T)^{\otimes j}$.

*Proof.* $x\in\mathbb Z[1/\sqrt2]$ (sums of products of $\pm\tfrac12$, $\pm2^{-1/2}$). The automorphism $\sigma:\sqrt2\mapsto-\sqrt2$ sends each T-expectation $\langle X\rangle=\langle Y\rangle=2^{-1/2}$ to $-2^{-1/2}$, which are the expectations of $Z\ket T$; CCZ expectations are rational. So $\sigma(x)=2^{k'}p'\in(0,2^{k'}]$ ($\sigma(x)\ne0$ as $x\ne0$). $N=x\sigma(x)\in\mathbb Z[\tfrac12]$, $0<N\le4^{k'}pp'$; writing $N=2^e\cdot\text{odd}$ gives $2^e\le N$, so $e\le2k'+\log_2(pp')$, and $v(x)=e/2$ since $v\circ\sigma=v$ (2 is totally ramified). $\square$

**Corollary 5 (Proved).** For every PSO conversion $\ket{CCZ}^{\otimes k}\otimes\ket T^{\otimes j}\to\ket T^{\otimes(j+y)}$: $y\le2k+2k'=2k+2(3k-y)$, hence
$$y\le\tfrac83k.$$
Moreover (i) $k'=0$ is impossible for $k\ge1$: a Clifford equivalence would preserve the number of Paulis with $\lvert\langle P\rangle\rvert=2^{-1/2}$, which is $2j$ for $\psi_{in}$ (the CCZ part must be the identity, since CCZ expectations are $1$ only at $I$ and otherwise $0,\pm\tfrac12$) and $2(j+3k)$ for $T^{\otimes(j+3k)}$. (ii) $k'=1$: $x=1+\langle P\rangle$ with $\langle P\rangle=0$ or $v(\langle P\rangle)<0$, so $v(x)\le0$ and $y\le2k$. Consequences: one CCZ yields at most 2 T (any catalysts); two CCZ yield at most 4 (cases $k'=0,1$ excluded); first undecided case is $k=3$, $y=7$, $k'=2$, which needs $v(x)\ge\tfrac12$.

**Interpretation.** Gidney–Fowler has $p=2^{-k'}$, $x=1$, $v(x)=0$. Yield above 2 per CCZ requires a *2-adically anomalous* success probability, $v(2^{k'}p)$ growing linearly in $k$. Threshold to beat QPG with the trivial $\beta=1$: $y>2.523k$, i.e. $v(x)>0.26k$ and $k'<0.477k$; the 2-adic cap allows $y$ up to $2.667k$, so the window is **not closed**.

### 2026-09-19, step 5: adding the fidelity bound closes the $\beta=1$ window (Proved, modulo cited theorems)

**Lemma 6 (Proved).** In the setting of step 4, $p\le\xi(T)^{y}\,(9/16)^{k}$ and the same for $p'$.

*Proof.* Let $\tau=C^\dagger(\ket T^{\otimes n}\otimes\ket S)$, normalised, so $\Pi_G\psi_{in}=\sqrt p\,\tau$ up to phase. As $\tau\in\mathrm{range}(\Pi_G)$, $\langle\tau\vert\psi_{in}\rangle=\langle\tau\vert\Pi_G\psi_{in}\rangle=\sqrt p$. Write $\ket T^{\otimes n}=\sum_ic_is_i$ with $\sum_i\lvert c_i\rvert\le\xi(T)^{n/2}$ (product of optimal single-qubit decompositions; no multiplicativity needed in this direction). Then $\sqrt p\le\sum_i\lvert c_i\rvert\,\lvert\langle C^\dagger(s_i\otimes S)\vert\psi_{in}\rangle\rvert\le\xi(T)^{n/2}F(\psi_{in})^{1/2}$, with $F$ the stabilizer fidelity. $F$ is multiplicative on products of $\le3$-qubit states (Bravyi–Browne–Calpin–Campbell–Gosset–Howard, cited in BCHK Lemma 2.7), $F(CCZ)=9/16$, $F(T)=\cos^2(\pi/8)=1/\xi(T)$, $\xi(T)=4-2\sqrt2$. So $p\le\xi(T)^{n}(9/16)^k\xi(T)^{-j}$. For $p'$: the automorphism $\sigma$ of $\mathbb Q(\zeta_8)$ with $\omega\mapsto\omega^5=-\omega$ fixes $i$ and Pauli entries, sends $H\mapsto-H$ (Cliffords to Cliffords), fixes CCZ and sends $\ket T$ to $Z\ket T$; applying $\sigma$ entrywise to $\Pi_G\psi_{in}\propto C^\dagger(T^{\otimes n}\otimes S)$ gives the same statement for $\psi'_{in}$ with $p'=\sigma(p)$, and the same bound. $\square$

**Theorem 7 (Proved, modulo BCHK Thm A.7 and multiplicativity of $F$ for $\le3$-qubit factors).** Every postselected stabilizer conversion $\ket{CCZ}^{\otimes k}\otimes\ket T^{\otimes j}\to\ket T^{\otimes(j+y)}$ has
$$y\le\frac{8-2\gamma}{3-2\lambda}\,k\approx2.4930\,k,\qquad\lambda=\log_2(4-2\sqrt2)\approx0.22845,\quad\gamma=\log_2\tfrac{16}9\approx0.83007.$$
*Proof.* Lemma 3: $y\le2k+2v(x)$. Lemma 4 + Lemma 6: $v(x)\le k'+\tfrac12\log_2(pp')\le(3k-y)+\lambda y-\gamma k$. Substitute: $y\le8k-2y+2\lambda y-2\gamma k$. Arithmetic: $(8-1.66015)/(3-0.45690)=6.33985/2.54310=2.4930$. $\square$

**Sanity check (Proved).** The same argument for resource $\psi$ with $(\mu,\nu,\gamma_\psi=\log_2 1/F(\psi))$ gives yield $\le(2\mu+2\nu-2\gamma_\psi)/(3-2\lambda)$ per copy. For $\psi=T$: $(1+2-2\lambda)/(3-2\lambda)=1$, exactly tight.

**Consequence for the exponent.** Via CCZ, $\alpha\le\beta_{CCZ}/y$ with $y\le2.4930$. Since $1/0.396241=2.5237>2.4930$, **the trivial rank bound $\beta_{CCZ}\le1$ can never beat QPG through any postselected catalytic conversion**, however clever. Beating QPG through CCZ needs $\beta_{CCZ}<0.396241\cdot2.4930=0.9878$, i.e. a genuinely sub-$2^k$ decomposition of $\ket{CCZ}^{\otimes k}$, and then:
- with non-anomalous conversions ($v(x)=o(k)$, which includes every protocol all of whose projections have probability $1/2$, and all diagonal/restriction protocols on the phase-polynomial form, where $x=1$): $y\le2$, so one needs $\beta<0.7925$, and then chain gluing $\chi(\mathrm{cat}_{2k+2})\le\chi(CCZ^{\otimes k})$ shows the plain cat route already beats QPG. **Conversion adds nothing.**
- with anomalous conversions: need $0.7925\le\beta<0.9878$ *and* $y>\beta/0.3962$, i.e. linear 2-adic excess $v(2^{k'}p)$. No such conversion is known; its existence is open.

*Scope of Theorem 7 and of the sanity formula.* Needs: the resource has trivial stabilizer group, all Pauli expectations in $\mathbb Q(\sqrt2)$ (entries in $\mathbb Q(\zeta_8)$), $F$ multiplicative on the input and equal on the Galois conjugate. Catalysts: $T$-states, or any fixed product of $\le3$-qubit catalysts with entries in $\mathbb Q(\zeta_8)$ (the catalyst adds $O(1)$ to every inequality: use $R=C^\dagger(X^{\otimes n}\otimes P_c)C$ with $P_c$ attaining $\mu(c)$). It covers single PSO maps; decompositions $T^{\otimes n}=\sum_i\Phi_i(\psi)$ with several branches are the $\nu_w$ framework of route 07, not covered.

### 2026-09-19, step 6: exact conversion table (task 1)

| conversion | cost / yield | status |
|---|---|---|
| $T^{\otimes3}\to CS$ | 3 T: $\mathrm{cat}_3=\Pi_{\mathrm{even}}T^{\otimes3}$ and Lemma 1 | Proved; optimal single-shot, since 2 would be a Clifford equivalence $T^{\otimes2}\cong CS$ (nullity), impossible: $T^{\otimes2}$ has 4 Paulis with $\lvert\langle P\rangle\rvert=2^{-1/2}$, $CS$ has only rational expectations |
| $T^{\otimes4}\to CCZ$ | 4 T: $\mathrm{cat}_4=\Pi_{\mathrm{even}}T^{\otimes4}$ and Lemma 1 (a one-line proof of Jones' count) | Proved; 3 is impossible even with $T$-catalysts, by the same irrationality count |
| $CS\otimes T\to T^{\otimes2}$ | yield 1 per CS | Proved (Lemma 2 with $\mathrm{cat}_3$) |
| $CS$ yield upper bound | $\le(2+4-2\log_2 1.6)/(3-2\lambda)\approx1.826$ ($F(CS)=10/16$, $\mu=1$, $\nu=2$) | Proved modulo the same citations |
| $CCZ\otimes T\to T^{\otimes3}$ | yield 2 per CCZ | Proved (Lemma 2, Gidney–Fowler) |
| $CCZ$ yield upper bound | exactly 2 for $k=1$; $\le4$ for $k=2$; $\le2.4930k$ asymptotically; $\le2k$ for protocols with $v(2^{k'}p)=0$ | Proved (Cor. 5, Thm 7) |

$\chi(CCZ^{\otimes2})$: $3\le\chi\le4$ (lower bound by gluing to $\mathrm{cat}_6$). Not decided by hand. Either value is harmless: $3$ gives exactly QPG's rate by the same mechanism, $4$ gives nothing.

### 2026-09-19, step 7: task 3 (other resources)

By the Reduction in step 2, every cubic phase state, CCZ/CS product and degree-$\le3$ hypergraph state is a QPG code state up to Clifford, and Lemma 2 is QPG Thm 4. So "resource + catalysis" is the code-state programme with the code-state yield $2d-m$, *unless* an anomalous conversion exists. The general bound (Thm 7 argument) caps the yield of any such resource at $(2\mu+2\nu-2\gamma_\psi)/(3-2\lambda)$ per copy; for this to matter one must beat both the rank of the resource and the anomaly barrier. I found no resource family where the natural rank rate beats its conversion cost: for all the listed families the natural rank bound is either the trivial product bound (CCZ: $\beta=1<2.4930\cdot0.3962$ fails, see Thm 7; CS: $\beta\le1$, yield $\le1.826$, rate $\ge0.548$) or goes through cat gluing.

## Verdict

**Best outcome: a no-go for the conversion route (Proved, modulo cited published theorems).**

1. $\ket{CCZ}\cong\mathrm{cat}_4$ and $\ket{CS}\cong\mathrm{cat}_3$ (Clifford-equivalent); all listed resources are QPG code states; Gidney–Fowler catalysis is exactly QPG's code-state mechanism. The "$\chi(CCZ^{\otimes2})=3\Rightarrow\log_23/4$" coincidence is the same mechanism ($\mathrm{cat}_4\otimes\mathrm{cat}_4\to\mathrm{cat}_6$ by gluing). Confidence 95%.
2. New yield bound valid under *arbitrary postselection*: $CCZ^{\otimes k}\otimes T^{\otimes j}\to T^{\otimes(j+y)}$ forces $y\le2.4930k$ (2-adic valuation of $2^{k'}p$ + Galois norm + stabilizer fidelity), below the $2.5237k$ needed to beat QPG with the trivial $\chi(CCZ^{\otimes k})\le2^k$. For non-anomalous protocols $y\le2k$, and then any gain would already come from the cat route. Confidence the bound is correct: 85% (main risks: citation hypotheses of BCHK Thm A.7 and of multiplicativity of $F$).
3. Remaining loophole (open): a sub-$2^k$ decomposition of $CCZ^{\otimes k}$ with $0.7925\le\beta<0.9878$ *combined with* a 2-adically anomalous conversion of yield $>\beta/0.3962$. I rate this unlikely (below 10%).

Small computation that would settle more: exact $\chi(CCZ^{\otimes2})$; whether any canonical 2-projection PSO on $CCZ^{\otimes3}\otimes T^{\otimes j}$ gives $v(x)\ge\tfrac12$ (the first case $y=7$ not excluded).
