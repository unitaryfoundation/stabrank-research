# Line 05: AND case of the exponent

Status: DONE (2026-11-23). No bound beyond $\Omega(n^2/\log n)$. Proved: the AND case is equivalent to the full-support support-uncertainty exponent (S39560); pinned restriction (S39561) and its tower-step form (S39567); conversion barrier (S39562); twisted-translation lemma (S39563); EXT$_\gamma\Rightarrow$[[S0023]] (S39566). Open: AND$_{2+\epsilon}$ (S39564), EXT$_\gamma$ (S39565). Ids S39560–S39567 used; next free S39568. Pure reasoning; no ledger edits.

## 0 Inputs read

Read in full: `00-brief.md`; ledger cards [[S2300]]–[[S2303]], [[S2306]], [[S2320]], [[S0023]], [[S0039]], [[S0067]], [[S4454]], [[S4455]], [[S4460]], statement of [[S2385]], [[S38251]], [[S38330]]; `writeup/qup2.tex`; `attacks/round51-restriction/21-fs-zero-state.md` and its referee `26-referee-10.md`; `attacks/round39-fullsupport/README.md`; `attacks/round59-bk-star/README.md`. INDEX rows read (titles only): S0001–S0108, S0150–S0179, S2280–S2542, S3964–S3966, S4394–S4565, S37741–S38097, S38982–S39330.

Not read: L-notes of round 39, round 51 files other than 21 and 26 (so cards S9000–S9081 are known only through those two files), `attacks/round23-capture/REPORT.md` (route 48b, the "sharp bootstrapping" of [[S0067]] is known only from that card's Description), `attacks/round31-argon/*`. No file under `writeup/dicke-proxy/` or `attacks/dicke-program/` was opened.

Notation. $\mathrm{fs}(n):=\mathrm{fs}(|0^n\rangle)$ with $\mathbb Z_4$-phases ($=Q(n)$ of round 39/51, $=E(n)$ of [[S0039]]; $\mathrm{fs}(0):=1$). A *phase on an affine space $A$* is a function that is a $\mathbb Z_4$-quadratic phase $i^{a(x)}$ times a nonzero constant in affine coordinates of $A$. $E'(w,\tau)$: least number of stabilizer states on $w$ qubits, each with support of codimension $\le\tau$, whose span contains $|0^w\rangle$ (round 51, S9004; $E'(w,0)=\mathrm{fs}(w)$, $E'(w,\tau)=E(w,w-\tau)$ of S9006). $E_\infty(d)=\lim_wE(w,d)$, nondecreasing in $d$, $\lceil d/2\rceil+1\le E_\infty(d)\le\mathrm{fs}(d)$ (S9005, S9006). $c_Q:=\lim_N\log_2\mathrm{fs}(N)/N=\inf_N\log_2\mathrm{fs}(N)/N\in[0,\frac{\log_27}6]$ (Fekete: $\mathrm{fs}(a+b)\le\mathrm{fs}(a)\mathrm{fs}(b)$ by tensoring; [[S4532]]). AND$_\alpha$: $\mathrm{fs}(n)\ge cn^\alpha$ for some $c>0$ and all $n\ge1$ (known: $\mathrm{fs}(n)\ge n^2/(32\log_2(2n))$, [[S3444]]; so AND$_\alpha$ for every $\alpha<2$).

## 1 Claims

Summary: no bound beyond $\Omega(n^2/\log n)$. The AND case is not a special case of the full-support exponent but all of it (1.1); the Sinha–Lovitz route never uses exactness and stops at the fidelity-$\frac12$ problem (1.2); the square root is the triangular sum of a linear-in-budget certificate (1.3). For W towers the AND case transfers through supports (1.6, 1.8), but no polynomial conversion to full-support terms exists unless $c_Q=0$ (1.7). For [[S0023]] the missing half is extent, not support (1.9).

### 1.1 The point target is universal for support uncertainty (PROVED; card S39560)

**Theorem.** Let $A$ be an affine space over $\mathbb F_2$ of dimension $d$, and $g\ne0$ a combination of $K$ phases on $A$, $S=\mathrm{supp}\,g$. Then $\mathrm{fs}(w)\le K$ for every integer $0\le w\le d-\log_2|S|$. Put $w^*(K)=\max\{w:\mathrm{fs}(w)\le K\}$ and $U(K)=\sup\log_2(2^d/|\mathrm{supp}\,g|)$ over all $d$ and all such $g$. Then $w^*(K)\le U(K)<w^*(K)+1$. Hence for $\gamma>0$: [$U(K)\le CK^\gamma$ for all $K$] $\iff$ [$\mathrm{fs}(n)\ge cn^{1/\gamma}$ for all $n\ge1$].

*Proof.* Translate so that some $x_0\in S$ is $0$; $A$ becomes a linear space. Put $T=S\setminus\{0\}$. A nonzero vector lies in a fraction $(2^w-1)/(2^d-1)$ of the $w$-dimensional subspaces, so some $W$ of dimension $w$ misses $T$ once $(|S|-1)(2^w-1)<2^d-1$. For $w\le d-\log_2|S|$ the left side is at most $(|S|-1)(2^d/|S|-1)=2^d-2^d/|S|-|S|+1<2^d-1$ (as $2^d/|S|+|S|>2$ unless $|S|=1,d=0$, where $w=0$ is trivial). On $W$, $g|_W=g(0)\delta_0^W$, and each phase restricts to a phase on $W$ ([[S2303]] setting; S9000(1)). Dividing by $g(0)\ne0$ gives $\delta_0\in\mathrm{span}$ of $\le K$ phases on $\mathbb F_2^w$. For the two-sided bound: $\delta_0^{(w^*)}\otimes1$ on $\mathbb F_2^d$ has $\log_2(2^d/|S|)=w^*$ and $\mathrm{fs}(w^*)\le K$ phases; and if some $g$ had $\log_2(2^d/|S|)\ge w^*+1$, the first part with $w=w^*+1$ contradicts maximality. Equivalence: if $\mathrm{fs}(n)\ge cn^{1/\gamma}$ then $w^*(K)\le(K/c)^\gamma$, so $U(K)<(K/c)^\gamma+1$; if $U(K)\le CK^\gamma$, take $K=\mathrm{fs}(n)$: $n\le w^*(K)\le U(K)\le C\,\mathrm{fs}(n)^\gamma$. $\square$

Reading. The brief's "needed" statement $|\mathrm{supp}|\ge2^n/2^{O(s^\gamma)}$ for full-support $\mathbb Z_4$-phase sums (§1, absolute form, any domain) is *exactly* $\mathrm{fs}(n)\ge cn^{1/\gamma}$. No structure of the sum (skeleton, product, near-magic) can make the support form easier than the AND case once the terms are full-support phases: any small-support sum contains, after restriction, a decomposition of a point. Special structure can only help through the *terms* (not full-support, see 1.6–1.8) or through the *count* (line 02). Search: not found among the cards read ([[S2303]], [[S2385]], [[S0039]], [[S0067]], round 39 titles); [[S0067]] has the peak analogue (1.2).

### 1.2 Peak form: Sinha–Lovitz never uses exactness (PROVED; no new card, this is [[S0067]]'s bootstrapping in another normalisation)

Let $\mathrm{fs}_\eta(w)$ be the least number of phases on $\mathbb F_2^w$ whose span $V$ has $K_V(0)\ge\eta2^w$ ([[S4460]]; equivalently $\|P_V\delta_0\|^2\ge\eta\|\delta_0\|^2$), and $\kappa^*(K)=\sup K_V(x)$ over spans of $K$ phases. Then:
- (a) $\log_2\kappa^*(K)\in[w_{1/2}(K)-1,\,w_{1/2}(K)+1)$ with $w_{1/2}(K)=\max\{w:\mathrm{fs}_{1/2}(w)\le K\}$.
- (b) $\mathrm{fs}_{1/2}(w-\lceil\log_2(1/\eta)\rceil-1)\le\mathrm{fs}_\eta(w)\le\mathrm{fs}(w)$, and $\mathrm{fs}_{1/2}$ is nondecreasing.
- (c) Consequently every inequality $K_V(x)\le F(\#\text{phases})$ valid for all spans (the form of [[S2303]](2), S3421, S4394, [[S4494]], [[S2385]]; the descent S9004 reproduces S3444's peak-type intermediate with the same constant, referee 26 §S9004) proves at most $\mathrm{fs}(n)\ge\mathrm{fs}_{1/2}(n+1)$.

*Proof.* (a, b) Take $g\in V$ with $|g(0)|^2=\kappa\,\mathbb E|g|^2$, $w=\lfloor\log_2\kappa\rfloor\le d$ ([[S4460]](e)). Averaging over $w$-dimensional $W$: $\mathbb E_W\sum_{y\in W\setminus0}|g(y)|^2=\frac{2^w-1}{2^d-1}\sum_{x\ne0}|g(x)|^2\le2^w\mathbb E|g|^2$, so some $W$ has $\mathbb E_{y\in W}|g(y)|^2\le2^{-w}|g(0)|^2(1+2^w/\kappa)$, i.e. $K_{V|_W}(0)\ge2^w/(1+2^w/\kappa)\ge2^{w-1}$. The same computation with $\kappa=\eta2^w$ gives (b), and with a hyperplane gives monotonicity. Lower end of (a): a span realising $\mathrm{fs}_{1/2}(w_{1/2})$. (c): $F(\mathrm{fs}_{1/2}(n+1))\ge\kappa^*(\mathrm{fs}_{1/2}(n+1))\ge2^n$. $\square$

Reading. Exactness ($K_V(0)=2^n$ rather than $\ge2^{n-1}$) is invisible to the whole norm toolbox. So "the Sinha–Lovitz loss at support 1" has two layers: what the dynamic program loses against the true $\kappa^*$ (1.3), and what $\kappa^*$ loses against exactness, i.e. the gap $\mathrm{fs}_{1/2}$ vs $\mathrm{fs}$. Nothing is known about the second gap: no construction of a cheap fidelity-$\frac12$ point is known (best $\kappa^*(7)\ge64$, [[S4532]], so $\log_2\kappa^*(K)\ge2.137\log_2K$ by tensoring), and the arguments that do use exactness (witnesses, certificates, Warning fibres) are proved only linear ($\lceil n/2\rceil+1$, [[S4518]]) and capped at order $n^2$ (1.3); every superlinear bound comes from norms, which do not use it. OPEN: is $\mathrm{fs}_{1/2}(n)\ge\mathrm{fs}(n)^{\Omega(1)}$? A "no" would cap every peak argument; a "yes" is not needed for anything below.

### 1.3 Where the square root sits at support 1 (PROVED as arithmetic; reading SKETCH; no card)

Use the $\delta_0$-native form of the engine, the chain $E'(m,\tau)\ge E'(m-1,\tau+1)+r$ of S9004 (one Pauli $Q$ with nonzero $X$-part fixing $r$ members; target stays a point; *budget* $b=m-\tau$, the Lagrangian distance between members and target). Each step lowers $b$ by 1 or 2, so a chain from $b=n$ has at most $n$ steps. The three losses separate:
1. **Certificate cost.** A set of $r$ members is certified to share a non-diagonal stabilizer only through a code $C_H\ni$ members with $\dim C_H<2^b$. Pairwise merging at overlap threshold $\eta$ certifies $\dim C_H\le\eta^{-2(r-1)}$, i.e. $r\le1+b/(2\log_2(1/\eta))$; [[S2300]] needs $\eta=(2s)^{-1}$ (the terminal near-orthogonality has up to $s$ clusters). This is the $\log s$.
2. **Linear certificate $\Rightarrow$ quadratic total.** If at budget $b$ at most $b/c$ members are certified ($c$ bits per member, any $c>0$), the chain removes at most $\sum_{b\le n}b/c=n(n+1)/(2c)$ members. So even a lossless merging lemma ($c=O(1)$) stops at order $n^2$: the square root of [[S2301]] is this triangular sum, not the factor $2$ (or $4$) of the recurrence. Beyond $n^2$ needs, at a positive fraction of budgets $b$, one Pauli fixing $\ge b\,n^{\epsilon}$ members, i.e. many members in a code of dimension $2^{o(r)}$: the coherent-cluster regime of S9008/S9081 (round 51), which no overlap-based clustering can certify (each merge pays $\ge\log_2(1/\eta)$ bits).
3. **Exactness.** Unused (1.2).

Coefficient-free alternatives are capped at order $n^2$ by counting: stabilizer certificates and pure Pauli elimination $\frac23n^2+2n+3$ ([[S4455]]), single witnesses $0.64n^2$ (S4517), Gauss covers $\le0.66n^2$ (S4476); Warning fibres (qup2, fibre lemma) and orthogonal-phase witnesses ([[S4518]]) are linear. So at support 1 every known tool has a proved ceiling of order $n^2$ except the norm engine, whose ceiling is $\mathrm{fs}_{1/2}$ (unknown).

### 1.4 Derivatives: the twisted-translation recursion (PROVED, coefficient-free; card S39563)

**Lemma.** Let $\delta_0=\sum_{j=1}^sc_j\phi_j$ on $\mathbb F_2^n$, all $c_j\ne0$, $\phi_j$ phases. Fix $y\ne0$, a phase $\phi_*$, and $(Pf)(x)=\phi_*(x)\overline{\phi_*(x+y)}f(x+y)$. Then $P\phi_j=\epsilon_j\chi_{z_j}\phi_j$ with $\epsilon_j\in\mu_4$, $z_j\in\mathbb F_2^n$, $\chi_z(x)=(-1)^{z\cdot x}$. Let $M=\{j:(\epsilon_j,z_j)\ne(1,0)\}$ (moved terms). For every $\lambda$ with $\lambda\cdot y=1$:
$$\mathrm{fs}(n-1)\ \le\ |M|+|\{j\in M:\ z_j\notin\{0,\lambda\}\}|.$$
(1) Hence $|M|\ge\mathrm{fs}(n-1)/2$ for every twisted translation. (2) If $s=\mathrm{fs}(n)$, the number of fixed terms is at most $\mathrm{fs}(n)-\mathrm{fs}(n-1)+\min_{\lambda\cdot y=1}|\{j\in M:z_j\notin\{0,\lambda\}\}|$.

*Proof.* With $\psi_j=\phi_j\bar\phi_*$ (a phase of class $C_j$), $P\phi_j/\phi_j=\psi_j(x+y)/\psi_j(x)=\frac{\psi_j(y)}{\psi_j(0)}(-1)^{(C_jy)\cdot x}$ by the class rule; so $\epsilon_j=\psi_j(y)/\psi_j(0)$, $z_j=C_jy$. Next $P\delta_0=\omega\delta_y$ with $|\omega|=1$, so $(1-P)\delta_0=\delta_0-\omega\delta_y=\sum_{j\in M}c_j(1-\epsilon_j\chi_{z_j})\phi_j$. Restrict to $H=\ker\lambda$, which contains $0$ but not $y$: the left side becomes $\delta_0^H$. For $j\in M$ with $z_j\in\{0,\lambda\}$, $\chi_{z_j}\equiv1$ on $H$ and the term is the single phase $(1-\epsilon_j)\phi_j|_H$ (possibly $0$); other moved terms give two phases. (2): fixed $=s-|M|$. $\square$

Reading. (1) is the coefficient-free, recursive form of [[S4454]](3) (which gives $|M|\log_2(4|M|)\ge(n-1)^2/32$ through norms): every Pauli with nonzero $X$-part moves half of $\mathrm{fs}(n-1)$ terms, so "popular Paulis" are bounded by the size itself. (2) is the AND analogue of stall rigidity: at a step with small increment $\mathrm{fs}(n)-\mathrm{fs}(n-1)$, a Pauli can fix many terms only if it moves as many with twists $z_j$ spread outside every pair $\{0,\lambda\}$. Neither gives a count beyond what is known: iterating (1) only returns $s\ge\mathrm{fs}(n-1)$. The derivative stays inside full-support phases (unlike S9004's $(1-Q)/2$, which leaves them), but pays a factor up to $2$ per moved term; this factor is the full-support version of the "2" in [[S2301]], and it is tight on the tower ($y=e_1$, $\phi_*=1$: $M$ = half the terms, all with $z_j=e_2\notin\{0,\lambda\}$ for every admissible $\lambda$).

### 1.5 Tensor structure (PROVED facts; no progress; no card)

$\mathrm{fs}$ is submultiplicative ($c_Q$ exists), $\kappa^*$ is supermultiplicative ([[S4451]]), $\mathrm{fs}(1)=\mathrm{fs}(2)$, $\mathrm{fs}(3)=\mathrm{fs}(4)$ ([[S4522]]). So there is no per-qubit growth law (blocks of size 1 stall at $n=1,3$; compare $\chi(T^{\otimes2})=\chi(T)$); the unit is a pair, and $\mathrm{fs}(n)\ge n^{2+\epsilon}$ needs average pair increments $\mathrm{fs}(n)-\mathrm{fs}(n-2)\ge(4+2\epsilon)\mathrm{fs}(n-2)/n$. A uniform pair law $\mathrm{fs}(\delta_0^{(2)}\otimes\Psi)\ge(1+\eta)\mathrm{fs}(\Psi)$ for all $\Psi$ would give $c_Q\ge\frac12\log_2(1+\eta)>0$, the exponential conjecture itself; its capped form at $\Psi=\delta_0^{(n)}$ is the increment statement verbatim (restatement, the $\delta_0$ twin of [[S39264]]). Kernel descent (S9000) only rewrites increments. I found no tensor argument with content.

### 1.6 Pinned restriction: the AND case for stabilizer terms (PROVED; card S39561)

**Theorem.** Let $f=\sum_{k=1}^Kc_ks_k$ on $\mathbb F_2^N$ with stabilizer states $s_k$, $A$ an affine subspace of dimension $d$ with $S:=\mathrm{supp}f\cap A\ne\emptyset$, and $\tau\ge0$ such that every $s_k$ not vanishing on $A$ has $\dim(\mathrm{supp}\,s_k\cap A)\ge d-\tau$. Then $K\ge E'(w,\tau)$ for every integer $w$ with $\tau<w\le d-\log_2|S|$. For $\tau=0$: $K\ge\mathrm{fs}(w)$.

*Proof.* As in 1.1 choose $x_0\in S$ and a $w$-dimensional affine $D\ni x_0$ in $A$ with $D\cap S=\{x_0\}$. The restriction of a stabilizer amplitude function $c\,\mathbf 1_{a+U}\,i^{\ell}(-1)^q$ to $D$ is zero or of the same form on $D$, with support $\mathrm{supp}\,s_k\cap D$; when nonempty this is an affine subspace of $D$ of dimension $\ge(d-\tau)+w-d=w-\tau$ (two affine subspaces of $A$ that meet). An affine bijection $D\to\mathbb F_2^w$, $x_0\mapsto0$, is a Clifford (CNOT and $X$) preserving support dimensions. So $|0^w\rangle$ lies in the span of at most $K$ stabilizer states of support codimension $\le\tau$. $\square$

Applications. (i) $W_m^{\otimes J}$: terms of an optimal decomposition are odd on every block (by [[S0316]] each term is an eigenvector of every block parity $Z^{\otimes C_i}$; an even term is killed by $\frac12(1-Z^{\otimes C_i})$, which fixes the target, contradicting optimality), so $A=O^J$, $d=(m-1)J$, $|S|=m^J$, $w=\lfloor(m-1-\log_2m)J\rfloor$. If all terms have support codimension $\le\tau$ in $O^J$: $\chi(W_m^{\otimes J})\ge E'(w,\tau)\ge E_\infty(w-\tau)$. (ii) Full-support terms: $\tau=0$, the brief's absolute form, $K\ge\mathrm{fs}(\lfloor(m-1-\log_2m)J\rfloor)$. (iii) One tower step: see 1.8. So the AND case does transfer to W towers, through *supports* and with no loss in the count; the loss is in the dimension, $\tau$ per term, exactly as in the descent S9004 (budget $b=m-\tau$). The quantity to control is the largest support codimension, not $K_{\rm eff}/K$.

### 1.7 Barrier: no polynomial conversion to full-support terms unless $c_Q=0$ (PROVED; card S39562)

**Proposition.** (1) For $m\ge2$, $J\ge1$, every representation of $W_m^{\otimes J}|_{O^J}$ as a combination of $K'$ phases on $O^J$ has $K'\ge\mathrm{fs}(\lfloor(m-1-\log_2m)J\rfloor)$. (2) If for infinitely many $m$ there are $J=J(m)\ge1$ and such a representation with $K'\le m^\theta\chi(W_m^{\otimes J})$ ($\theta$ fixed), then $c_Q=0$. (3) If $E_\infty(d)\ge2^{cd}$ for all $d$ (some $c>0$), then for $m\ge2$, $J\ge1$ every optimal decomposition of $W_m^{\otimes J}$ has a term whose support has dimension at most $\lceil J\log_2m\rceil+\frac Jc\log_2\lceil m/2\rceil$, against $\dim O^J=(m-1)J$.

*Proof.* (1) is 1.1 with $A=O^J$. (2): $\chi(W_m^{\otimes J})\le\lceil m/2\rceil^J$ ([[S0030]], submultiplicativity), so $\mathrm{fs}(w)\le m^\theta\lceil m/2\rceil^J$ with $w=\lfloor(m-1-\log_2m)J\rfloor\ge mJ/4$ for $m\ge8$; hence $c_Q\le\log_2\mathrm{fs}(w)/w\le4(\theta+J)\log_2m/(mJ)\to0$. (3): if every term has support dimension $\ge d_0>\lceil J\log_2m\rceil=N-w$ ($N=(m-1)J$), 1.6 with $\tau=N-d_0<w$ gives $\lceil m/2\rceil^J\ge E_\infty(d_0-\lceil J\log_2m\rceil)\ge2^{c(d_0-\lceil J\log_2m\rceil)}$. $\square$

Reading. Line 02's question "is $K_{\rm eff}/K$ bounded or polynomial" has a forced answer: a polynomial conversion at any heights for infinitely many $m$ would make $\mathrm{fs}$ subexponential, refuting the $\mathbb Z_4$ form of the quadratic uncertainty conjecture of Filmus et al. and Williams (qup2 §3). Under that conjecture $K_{\rm eff}/K\ge2^{c_Q(m-1-\log_2m)J}/\lceil m/2\rceil^J$, exponential in $m$; under its $E$-form, optimal W-tower decompositions always contain terms of dimension $O(J\log m)$, so no support-uncertainty argument can treat all terms as near-full. Hence "AND case $\times$ polynomial conversion" is not a viable split of the goal: the conversion statement alone already asserts that $\delta_0$ is cheap. The usable form is 1.6 with a bound on $\tau$, applied where the terms are fat (1.8), and (3) says where they cannot all be.

### 1.8 One tower step: the twist is what blocks the transfer (PROVED theorem, card S39567; readings SKETCH)

**Theorem.** Let $C$ be a block of $m\ge2$ qubits, $\Psi\ne0$ on $R$, and $W_m\otimes\Psi=\sum_{t\in T}c_tt$ with stabilizer states $t$ odd on $C$, in the normal form of [[S38330]] ($C$-projection $P_t\subseteq O_C$, twist rank $r_t$). Let $b$ be a stabilizer bra on $R$ with $\langle b|\Psi\rangle\ne0$ (e.g. $\langle r_0|$ with $\Psi(r_0)\ne0$). If every $t$ with $\langle b|_Rt\ne0$ has $\mathrm{codim}_{O_C}P_t+r_t\le\tau<w:=\lfloor m-1-\log_2m\rfloor$, then $|T|\ge E'(w,\tau)\ge E_\infty(w-\tau)$. In the notation of [[S38251]], $\mathrm{codim}_{O_C}P_t\le m-n_t$.

*Proof.* $\langle b|_R(W_m\otimes\Psi)=\langle b|\Psi\rangle W_m$. By [[S38330]](b), $\langle b|_Rt$ is zero or a stabilizer state on $C$ supported on $P_t\cap\tau_t^{-1}(\Lambda)$ for an affine flat $\Lambda$; the image $I_t$ of $\tau_t$ has dimension $r_t$, so a nonempty $\tau_t^{-1}(\Lambda\cap I_t)$ has codimension $\le r_t$ in $P_t$. $P_t$ contains the odd part of $\mathbb F_2^{S_t}$ ([[S39220]]), of dimension $n_t-1$. Apply 1.6 with $A=O_C$, $d=m-1$, $|S|=m$. $\square$

Consequences.
- (a) PROVED, NORM-BASED (via S9006/[[S4494]]): if all such terms have $(m-n_t)+r_t\le\eta m$, then $|T|\ge c\,((1-\eta)m)^2/\log m$. So a stall ($|T|<(1+\delta)\chi(\Psi)$) whose decomposition has fat slices sits at $\chi(\Psi)\gtrsim m^2/\log m$, far above the proved growth range $m^{4/3}$ ([[S39260]]).
- (b) PROVED: with $E_\infty(d)\ge cd^{2+\epsilon}$ (the $E$-form of the AND case) fat slices give $|T|\ge c'm^{2+\epsilon}$ for $\eta<1$ fixed and large $m$: no fat-slice stall in the window, i.e. TG$'$ for fat-slice decompositions.
- (c) What stalls actually give ([[S38251]](e)): $n_t\ge(1-\eta)m$ for all but $17\Delta/\eta$ terms, and $2^{r_t}\ge(1-\eta)^2/(\eta+\frac1m)$, a *lower* bound on the twist. So the hypothesis fails twice: a $\delta/\eta$ fraction of terms may be thin (their slices can be 2-point, as in [[S0030]]), and the twist rank is unbounded above. Slices of twisted terms are thin even when $P_t$ is near-full. SKETCH: the transfer of the AND case to a tower step is exactly as hard as bounding $\max_t[(m-n_t)+r_t]$ over all terms of some optimal decomposition.
- (d) PROVED (contrapositive of the theorem), barrier reading SKETCH: if $E_\infty(d)\ge2^{cd}$, every decomposition with $|T|<2^{c(w-\tau)}$ has, for every admissible $b$, a term with $(m-n_t)+r_t>\tau$. At tower heights $j=O(\log m)$, $|T|\le\lceil m/2\rceil^{j+1}=2^{O(\log^2m)}$, so every optimal decomposition has a term with $(m-n_t)+r_t\ge m-O(\log^2m)$: thin or maximally twisted. Then (a), (b) are vacuous there, and "stall decompositions have fat slices" is equivalent to "there is no stall" (the [[S38721]] phenomenon again). A skeleton uncertainty principle must therefore handle a set of thin or highly twisted terms directly; restriction to a point cannot. Restricting $C$ to the common complete set of $\Theta(1/\delta)$ units ([[S39222]], referee 19) makes those terms full there, but 1.6 then certifies only $E'(O(1/\delta),\cdot)=\mathrm{poly}(1/\delta)$, useless at constant $\delta$.

### 1.9 What more [[S0023]] needs: the extent half (reduction PROVED, cards S39565, S39566; independence reading SKETCH)

Let $\mathcal S_{\rm opt}(k)=\sup\{\xi(v)/\|v\|^2:\ v\ne0,\ \chi(v)\le k\}$ over all $n$ ([[S2301]] proves $\mathcal S_{\rm opt}(k)\le2^{12\sqrt{k\log_2(2k)}}$). **EXT$_\gamma$** (S39565): there are $\gamma<\frac12$ and $C$ with $\log_2\mathcal S_{\rm opt}(k)\le Ck^\gamma$ for all $k$. **Reduction** (S39566): EXT$_\gamma$ gives $\chi(T^{\otimes n})\ge(n\log_2\xi(T)/C)^{1/\gamma}$, $\xi(T)=4-2\sqrt2$, hence [[S0023]]. Proof: $\xi$ is multiplicative on products of single-qubit states (Bravyi, Browne, Calpin, Campbell, Gosset, Howard, Quantum 3 (2019) 181), so $n\log_2\xi(T)=\log_2\xi(T^{\otimes n})\le C\chi(T^{\otimes n})^\gamma$. The exponent exceeds 2 as soon as $\gamma<\frac12$. A robust version should follow through the argument of [[S2305]] (SKETCH, not checked).

Relation to the AND case.
- By [[S2306]](1) every $k$-term span is Clifford-equivalent to a subspace of a span of $2k-1$ full-support phase states, and $\xi$ is Clifford-invariant; so EXT$_\gamma$ is a statement about vectors $|g\rangle$, $g$ a combination of $r\le2k-1$ phases, exactly the objects of the AND case.
- For such $g$, $\Lambda_C(\mathrm{diag}\,g)$ dominates both the peak ratio $\|g\|_\infty^2/\mathbb E|g|^2$ (used by [[S2303]](2), the AND case) and the extent $\xi(|g\rangle)/\|g\|^2$ (used by [[S2306]](2), whose proof only lifts to diagonal operators in the span of the $D_j$). So a *diagonal* Clifford rank–norm bound $\Lambda_C(\mathrm{diag}\,g)^2\le2^{Cr^\gamma}\mathbb E|g|^2$ would give both AND$_{1/\gamma}$ and EXT$_\gamma$; this is the common root (PROVED as a combination of the two cited proofs).
- The two halves are pure in the two test targets: $g=\delta_0$ has $\xi(|0^n\rangle)=1$ and peak ratio $2^n$; $g=\zeta_8^{|x|}$ ($T^{\otimes n}$, $r\le3\cdot2^{n/2-1}$ by [[S4527]]) has peak ratio $1$ and $\xi=\xi(T)^n$. SKETCH: an argument special to $\delta_0$ (support, restriction, Warning, the point structure) controls only the peak half and says nothing about $T$; no implication between AND$_{1/\gamma}$ and EXT$_\gamma$ in either direction is known, and none should be expected from point-specific tools.

So the exact answer to "what more is needed": the AND case at any exponent does not reach [[S0023]] by any known route. The only full-support statement that does is EXT$_\gamma$ (equivalently the extent half of the diagonal Clifford rank–norm bound); the only W-tower route is 1.6 with a bound on term codimension, which 1.7(3)/1.8(d) show is unavailable at tower heights unless $\delta_0$ is subexponentially cheap.

### 1.10 Cards

All cards are in `cards-05/` in the format of `ledger/TEMPLATE.md`:
- S39560 (theorem, proved), 1.1
- S39561 (theorem, proved), 1.6
- S39562 (proposition, proved), 1.7
- S39563 (lemma, proved), 1.4
- S39564 (conjecture, stated), section 2(A)
- S39565 (conjecture, stated), 1.9 and section 2(B)
- S39566 (reduction, proved; assumes S39565, concludes [[S0023]]), 1.9
- S39567 (theorem, proved), 1.8

The proofs that use round 51's $E'$, $E_\infty$ and the descent S9004 rely on `attacks/round51-restriction/21-fs-zero-state.md` (refereed in `26-referee-10.md`); those round-51 cards are not in the ledger.

## 2 Obstruction

**(A) The exponent itself.** The smallest open statement is **AND$_{2+\epsilon}$** (card S39564): $\mathrm{fs}(|0^n\rangle)\ge cn^{2+\epsilon}$. Restatement check.
- Equivalent, by 1.1, to the support-form uncertainty $|\mathrm{supp}\,g|\ge2^{d}/2^{CK^{1/(2+\epsilon)}}$ for every combination of $K$ phases on every affine space; so it *is* the brief's absolute SUP for full-support terms (line 01 may card the same statement; the coordinator should merge).
- Implied by [[S0067]] at exponent $<\frac12$ (peak form, $=\mathrm{fs}_{1/2}$ by 1.2), which is what every norm argument would prove; the converse is open (1.2).
- Not implied by anything carded; not a restatement of [[S0023]], [[S38253]], [[S38721]], [[S39264]], S38411 or [[S39024]] (it involves no W or T state). S9081 (round 51, coherent clusters) and the dense-cluster descent of 1.3 are sufficient forms of it, each an increment law and so restatement-level.
- It does **not** finish [[S0023]] by any known route (B, C).

**(B) The finishing statement from this line.** **EXT$_\gamma$** (card S39565): $\log_2\mathcal S_{\rm opt}(k)\le Ck^\gamma$ with $\gamma<\frac12$; reduction S39566 gives [[S0023]]. Restatement check.
- Base-uniform, hence stronger than [[S0023]] (consistent with [[S39264]]: base-uniform growth is goal strength).
- By [[S2306]] equivalent to its restriction to spans of full-support phase states, so it lives in the same world as the AND case, but it is the *extent* half of the diagonal Clifford rank–norm bound, while the AND case is the *peak* half (1.9). Not implied by AND$_{2+\epsilon}$ by any known argument; not equivalent to [[S0067]].
- Known lower bounds on $\mathcal S_{\rm opt}$ are polynomial ($\mathcal S_{\rm opt}(k)\ge k^{0.576}$ from $T^{\otimes n}$ and [[S0006]]; round 51 reports $k^{1.415}$, not in the ledger), so EXT$_\gamma$ is not refuted.

**(C) Why the AND case does not reach the W tower (barriers, PROVED).**
- Full-support conversion: polynomial loss forces $c_Q=0$ (S39562(2)). So "AND$_{2+\epsilon}$ + line-02 conversion" is not a split of the goal unless the $\mathbb Z_4$ quadratic uncertainty conjecture is false.
- Support codimension: the transfer that does work (S39561, S39567) needs every term of some optimal decomposition to have small $(m-n_t)+r_t$; under the exponential $E$-form this fails at every tower height $O(\log m)$ (S39562(3), 1.8(d)), and the stall structure of [[S38251]] forces twists rather than excluding them.
- So a skeleton uncertainty principle that beats $m^2$ must treat thin or highly twisted terms directly. Restricting to a point, which is what the AND case does, discards exactly those terms.

**What would change the picture.**
- A proof that $E_\infty(d)\le2^{o(d)}$ (or $\mathrm{fs}(n)\le2^{o(n)}$) would reopen the conversion and fat-slice routes.
- A construction with $\mathrm{fs}_{1/2}(n)=O(n^2)$ would close every norm route to AND$_{2+\epsilon}$ (1.2(c)).

Neither is in reach of pure reasoning here.

## Hand-back

Line 05, `attacks/round60-skeleton-uncertainty/05-and-exponent.md`. Cards S39560–S39567 in `cards-05/`; S39568–S39599 unused. No bound beyond $\mathrm{fs}(|0^n\rangle)=\Omega(n^2/\log n)$.

Proved, with each card file in `cards-05/`:
- `S39560-point-target-universal-for-support-uncertainty-of-phase-sums.md`. The support form of quadratic uncertainty for full-support phase sums is exactly $\mathrm{fs}(|0^n\rangle)$, up to one bit. So the brief's "needed" SUP$_\gamma$ (any domain) $\iff$ $\mathrm{fs}(n)\ge cn^{1/\gamma}$: the AND case is all of the exponent, not a special case.
- `S39561-pinned-restriction-stabilizer-decompositions-bound-by-transverse-point-rank.md`. Terms of support codimension $\le\tau$ in a domain $A$ force $K\ge E'(\lfloor\dim A-\log_2|S|\rfloor,\tau)$. The AND case transfers to any target through supports, with no loss in count.
- `S39562-conversion-barrier-polynomial-full-support-conversion-of-W-towers-forces-subexponential-point-rank.md`. A full-support conversion of $W_m^{\otimes J}$ with $K_{\rm eff}\le m^\theta\chi$ (infinitely many $m$) forces $c_Q=0$, refuting the $\mathbb Z_4$ QUP conjecture. Under an exponential $E$-form, every optimal W-tower decomposition has a term of dimension $O(J\log m)$.
- `S39563-twisted-translation-recursion-every-pauli-moves-half-of-fs-n-minus-1-terms.md` (derivatives). Every Pauli moves $\ge\mathrm{fs}(n-1)/2$ terms. Coefficient-free, but no new count.
- `S39566-EXT-gamma-implies-superquadratic-chi-T-n.md`. EXT$_\gamma$ $\Rightarrow$ [[S0023]].
- `S39567-tower-step-slice-transfer-near-full-low-twist-terms-force-E-prime-many-terms.md`. At a tower step, $\max_t[(m-n_t)+r_t]\le\tau$ gives $|T|\ge E'(m-1-\log_2m,\tau)$. Fat slices would put stalls above $m^2/\log m$ (NORM-BASED), and above the window under $E$-AND$_{2+\epsilon}$. The twist $r_t$ forced by [[S38251]](e) is what blocks this.

Open:
- `S39564-Conj-AND-superquadratic-full-support-rank-of-the-point.md` (AND$_{2+\epsilon}$; may duplicate a line-01 SUP card).
- `S39565-Conj-EXT-gamma-rank-extent-exponent-below-one-half.md` (EXT$_\gamma$). This is the finishing statement from this line.

Where the Sinha–Lovitz loss sits at support 1:
- Exactness is never used: every span-uniform peak bound stops at $\mathrm{fs}_{1/2}$ ([[S0067]] bootstrapping).
- The square root is the triangular sum of a certificate that is linear in the Lagrangian budget. Lossless merging would still give only order $n^2$. Beyond that needs $\gg b$ members in one code of dimension $2^b$ (S9081).
- Coefficient-free tools are capped at order $n^2$ ([[S4455]], S4517, S4476).

What more [[S0023]] needs: the extent half (EXT$_\gamma$). AND is the peak half: $\delta_0$ has $\xi=1$ and $T^{\otimes n}$ has peak 1. No implication between the two halves is known.

Does AND transfer to W towers through line 02? Only via supports (S39561/S39567), not via polynomial conversion (S39562). A skeleton SUP must handle thin or twisted terms directly.
