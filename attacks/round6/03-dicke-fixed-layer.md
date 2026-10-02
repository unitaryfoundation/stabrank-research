# R3 — Dicke states at a fixed layer $D^n_k$ (round 6, 12 Sept 2026)

**Summary.** Five new theorems, no breakthrough. (1) *Rationality bound* (Thm A): $\chi(\psi)$ is at
least the number of entries of $\psi$ that are $\mathbb{Q}(i)$-linearly independent; hence for generic (and for
explicit height-separated integer) weights $\chi(\sum_{\lvert x\rvert=k}\alpha_x\delta_x)=\binom nk$ exactly —
sub-target (i) is settled, but by transcendence, not stabilizer geometry, and it says nothing at equal
weights. (2) *Cap* (Prop. B): the moving-frame projection–separation recursion can never output more
than $n+1$, for any support and any weights ($n$ projections along $X_1,\dots,X_n$ collapse all Pauli
classes); at layer $k$ it is pinned to $[n-k+1,n+1]$. (3) $F(D^n_k)=\Theta_k(\binom nk^{-1})$ for **all**
$k$, with $F\binom nk=2^{\Theta(k)}$ (Prop. C1 + D4) — discharges round 5's Sketch F2 and shows higher
layers are a *worse* test than $k=2$ for improving $\delta_r$. (4) A uniform top-layer matching lemma
$\chi\ge(\nu_k-1)/(k+1)$ on the radius-$k$ ball (Lemma M; $=\nu/3$ at $k=2$, matching round 4) and
$\lvert H_k(\psi)\rvert\le c_k\chi^k$ (Thm C), giving the Mehraban–Tahmasbi-type relation
$F\ge\lambda/(c_k\chi^k)$ for top-heavy ball states, plus the clean $\chi(D^n_k)\ge\lceil(n-k+1)/2\rceil$
for every $k$ (restrict $k-1$ coordinates to $1$: the link is $W_{n-k+1}$). The general ball case needs
one open lemma (L1: $\nu(H_j)=O_k(\chi)$ for lower layers $j<k$). (5) *Negative for (iv)*: the
$\mathbb{F}_2$ shadow, which was exactly tight for $W_n$, is capped at $n/2$ at **every** layer — the pairing
subspace $V=\langle e_1+e_2,\dots,e_{n-1}+e_n\rangle$ satisfies $D_V\mathbf 1_{\Lambda_k}=0$ — so
$\rho_2(\mathbf 1_{\{\lvert x\rvert=2\}})$ is conjecturally $\Theta(n)$ and gives no evidence for
$\chi(D^n_2)=\Theta(n^2)$. Also: $c^\ast_k=\lim\chi(D^n_k)/\binom nk$ exists (Steiner tilings),
$c^\ast_k\le2^{-1.24k}$, every known small exact value is the mod-$4$ sieve ($\chi(D^n_k)\le2$ for
$n\le k+3$), and $\mathrm{sfc}(D^n_k)=O(k^2\log n)$.

## (0) Target and notation

$\Lambda_k:=\{x\in\mathbb{F}_2^n:\lvert x\rvert=k\}$, $D^n_k=\sum_{x\in\Lambda_k}\delta_x$, $N_k:=\binom nk$.
$\chi$ = exact stabilizer rank, $F$ = max squared fidelity with a stabilizer state (normalised),
$\rho_2(f)$ = least $r$ with $f=\sum_{t\le r}\mathbf 1_{A_t}$ over $\mathbb{F}_2$, $A_t$ affine.
A stabilizer state is, up to one global scalar, a vector with entries in $\{0,\pm1,\pm i\}$
supported on an affine subspace ("$\mathbb{Z}[i]$-normalised form").

## (i) Generic weights at level $k$ — SOLVED, but the answer reframes the question

### Theorem A (rationality bound). **Proved.**
For every $\psi\in\mathbb{C}^{2^n}$,
$$\chi(\psi)\ \ge\ \mathrm{rk}_{\mathbb{Q}(i)}(\psi)\ :=\ 2^n-\dim_{\mathbb{Q}(i)}\{w\in\mathbb{Q}(i)^{2^n}\ :\ \textstyle\sum_x w_x\psi(x)=0\},$$
i.e. $\chi(\psi)$ is at least the number of entries of $\psi$ that are linearly independent over
$\mathbb{Q}(i)$ (the codimension of the rational annihilator of $\psi$).

*Proof.* Let $\psi=\sum_{j\le r}c_js_j$, $r=\chi(\psi)$. Normalise each $s_j$ so that its entries lie
in $\{0,\pm1,\pm i\}\subset\mathbb{Z}[i]$ (absorb $2^{-d_j/2}$ and the global phase into $c_j$); this is possible
because a stabilizer state is $2^{-d/2}i^{\ell(x)}(-1)^{q(x)}\mathbf 1_A(x)$. Let $M\in\mathbb{Z}[i]^{r\times 2^n}$
have rows $s_j$, so $\psi=c^{\mathsf T}M$. For a matrix over the subfield $\mathbb{Q}(i)\subset\mathbb{C}$ the rank is
field-independent, hence $\mathrm{row}_{\mathbb{C}}(M)=\mathrm{row}_{\mathbb{Q}(i)}(M)\otimes_{\mathbb{Q}(i)}\mathbb{C}$, and
$\mathrm{row}_{\mathbb{Q}(i)}(M)^{\perp}$ (annihilator inside $\mathbb{Q}(i)^{2^n}$) has dimension $2^n-\rho$ with
$\rho=\mathrm{rank}(M)\le r$. Every $w$ in that annihilator kills $\mathrm{row}_{\mathbb{C}}(M)\ni\psi$. Hence the
rational annihilator of $\psi$ has dimension $\ge 2^n-\rho$, i.e. $\mathrm{rk}_{\mathbb{Q}(i)}(\psi)\le\rho\le r$. $\square$

### Corollary A1 (generic weights on any support). **Proved.**
Let $T\subseteq\mathbb{F}_2^n$ and let $(\alpha_x)_{x\in T}$ be linearly independent over $\mathbb{Q}(i)$
(e.g. algebraically independent reals). Then
$$\chi\Big(\sum_{x\in T}\alpha_x\delta_x\Big)=\lvert T\rvert .$$
Upper bound: point masses. Lower bound: Theorem A. In particular, for the $k$-th layer,
$$\boxed{\ \chi\Big(\sum_{\lvert x\rvert=k}\alpha_x\delta_x\Big)=\binom nk\ }\qquad\text{for generic }\alpha .$$

### Corollary A2 (explicit integer weights). **Proved.**
Let $N=\lvert T\rvert$, fix a bijection $\sigma:T\to\{1,\dots,N\}$ and put $\alpha_x=2^{M\sigma(x)}$ with
$M>(1+\tfrac N2)\log_2N$. Then $\chi(\sum_{x\in T}\alpha_x\delta_x)=N$.

*Proof.* In the proof of Theorem A, if $r<N$ then $\rho=\mathrm{rank}(M_T)<N$ and the kernel of
$M_T\in\{0,\pm1,\pm i\}^{r\times N}$ contains a nonzero vector whose entries are (up to sign) the
$\rho\times\rho$ minors of a $\rho\times(\rho+1)$ full-rank submatrix, padded with zeros: so there is
$0\ne w\in\mathbb{Z}[i]^N$ with $\sum_xw_x\alpha_x=0$ and, by Hadamard, $\lVert w\rVert_\infty\le\rho^{\rho/2}\le N^{N/2}$.
Let $x_0$ maximise $\sigma$ on $\mathrm{supp}(w)$. Then $\lvert w_{x_0}\alpha_{x_0}\rvert\ge2^{M\sigma(x_0)}$ while
$\lvert\sum_{x\ne x_0}w_x\alpha_x\rvert\le N\cdot N^{N/2}\cdot2^{M(\sigma(x_0)-1)}<2^{M\sigma(x_0)}$, a contradiction. $\square$

So for $T=\Lambda_k$ there are **explicit positive integer** weights (bit-length $O(N_k^2\log N_k)$) with
$\chi=\binom nk$: the first explicit $\Omega(n^k)$ exact-rank lower bound — but see the warning below.

### Warning / reframing. **Proved.**
Theorem A is a *rationality* (transcendence) obstruction, not a stabilizer-geometric one. It is the
effective form of the trivial fact that the $r$-term states form a finite union of $r$-dimensional
$\mathbb{Q}(i)$-subspaces, so a Haar-generic vector has $\chi=2^n$. Consequences:
1. It proves $\chi=\binom nk$ at layer $k$ but says **nothing** about $D^n_k$ (all weights $1$,
   $\mathrm{rk}_{\mathbb{Q}(i)}=1$), nor about any weighting by roots of unity, nor about $\lvert T\rvert$-independent
   bounded-height weights. It is capped by the *arithmetic* of the coefficients.
2. It subsumes and strengthens round-4's Theorem 3 in the conclusion ($\lvert T\rvert$ rather than $n$)
   but has a strictly stronger hypothesis: round 4 only forbids *vanishing $\{\pm1,\pm i\}$-combinations*,
   which distinct powers of $2$ satisfy with $M=1$, whereas Theorem A/A2 needs height separation.
   The genuinely interesting regime is exactly the gap: **$\{\pm1,\pm i\}$-generic but low height**.
3. Therefore the "main prize'' as literally posed is won cheaply, and the real content of sub-target (i)
   is the low-height regime. Proposition B says the projection method cannot reach it.

### Proposition B (the moving-frame projection–separation cap: $n+1$, for every support and every weighting). **Proved** (as a statement about the method).

Setup (round-4 Theorem 2). Write $\psi=\sum_{x\in T}\alpha_xX^x\lvert0^n\rangle$, a Pauli sum over the
$X$-type labels $p_x=(x,0)$ with frame $L_{s_0}=L_Z$. After projections $\Pi_{\epsilon_1Q_1},\dots,\Pi_{\epsilon_tQ_t}$
with $Q_j=W_{(a_j,b_j)}$ the state is again a Pauli sum over the stabilizer state $s_t$, two labels
$p,p'$ index the same basis vector of the frame $L_{s_t}$ iff $p+p'\in L_{s_t}$, and
$L_{s_t}\subseteq L_Z+\langle q_1,\dots,q_t\rangle$; hence $x+x'\in V_t:=\langle a_1,\dots,a_t\rangle$, $\dim V_t\le t$.
Therefore
$$\lvert\mathrm{supp}_{L_{s_t}}\psi_t\rvert\ \le\ \lvert\pi_{V_t}(T)\rvert ,\qquad \pi_V:\mathbb{F}_2^n\to\mathbb{F}_2^n/V,$$
and, whatever the weights, the recursion
$\chi(\psi_t)\ge\min(\lvert\mathrm{supp}_{L_{s_t}}\psi_t\rvert,\,1+\chi(\psi_{t+1}))$ unrolls to at most
$$\min_{0\le t\le n}\big(t+N_T(t)\big),\qquad N_T(t):=\min_{\dim V=t}\lvert\pi_V(T)\rvert .$$
Taking $Q_j=X_j$ for $j=1,\dots,n$ (each legitimate: $X_j\notin L_{s_{j-1}}=\langle X_1..X_{j-1},Z_j..Z_n\rangle$)
gives $V_n=\mathbb{F}_2^n$, one class, and $\psi_n=(\sum_x\pm\alpha_x)\lvert+\rangle^{\otimes n}$. Hence
$$\text{the recursion can never output more than } n+1 .$$
**This is a support-free, weight-free strengthening of round-4's Theorem 4 (the Bell-pair cap).**
It applies verbatim to $D^n_k$, to weighted layers, and to $W_m\otimes W_m$.

### Proposition B1 (what the method does give at layer $k$). **Proved.**
$N_{\Lambda_k}(t)\ge\binom{n-t}k$: put $V$ in reduced echelon form with pivot set $S$, $\lvert S\rvert=t$;
if $x,y\in\Lambda_k$ are supported off $S$ and $x+y\in V$ then $(x+y)\lvert_S=0$, so $x=y$; thus $\pi_V$
is injective on the $\binom{n-t}k$ points of $\Lambda_k$ supported off $S$. Consequently
$$\min_t\big(t+N_{\Lambda_k}(t)\big)\ \ge\ \min_t\Big(t+\binom{n-t}k\Big)=n-k+1 ,$$
the minimum being at $t=n-k$. So for **any** weighting of $\Lambda_k$ with no class cancellation
(e.g. $\{\pm1,\pm i\}$-generic weights in round 4's sense) the method yields $\chi\ge n-k+1$ and,
by Proposition B, never more than $n+1$. For $k=1$ this reproduces round 4's Theorem 3 ($\chi\ge n$).
**Verdict on (i): the $\binom nk$ truth for high-height weights is invisible to projection–separation;
the method is pinned to $[n-k+1,\,n+1]$ at every layer.**

## (ii) Degree-$k$ fidelity–rank

### Proposition C1 ($F(D^n_k)=\Theta_k(n^{-k})$ for all $k$). **Proved** — discharges round 5's Sketch F2.
$$\binom nk^{-1}\ \le\ F(D^n_k)\ \le\ c_k\binom nk^{-1},\qquad
c_k:=\max_{d\ge0}2^{-d}\Big(2^k\sum_{j\le k}\binom dj\Big)^2=2^{O(k)} .$$
*Proof.* Lower bound: test $s=\delta_x$, $\lvert x\rvert=k$. Upper bound: a stabilizer state $s$ has affine
support $A$, $\dim A=d$, unimodular entries, $\lVert s\rVert^2=2^d$, and $\lVert D^n_k\rVert^2=\binom nk$, so
$F\le\binom nk^{-1}\max_d 2^{-d}m_k(d)^2$ with $m_k(d):=\max_{\dim A=d}\lvert A\cap\Lambda_k\rvert$.
*Bound on $m_k(d)$:* let $P=A\cap\Lambda_k\ne\emptyset$, fix $x_0\in P$ and let $U=\mathrm{span}(P+x_0)$,
$\dim U\le d$; take an echelon basis of $U$ with pivot set $\Pi$, $\lvert\Pi\rvert=\dim U$, so that $v\in U$ is
determined by $v\lvert_\Pi$. For $x\in P$ and $v=x+x_0$ we have $\mathrm{supp}(v)\subseteq\mathrm{supp}(x)\cup\mathrm{supp}(x_0)$,
hence $v\lvert_\Pi$ is determined by $v\lvert_{\Pi\cap\mathrm{supp}(x_0)}$ ($\le2^k$ choices, $\lvert\mathrm{supp}(x_0)\rvert=k$)
and by $\mathrm{supp}(v)\cap\Pi\setminus\mathrm{supp}(x_0)\subseteq\mathrm{supp}(x)\setminus\mathrm{supp}(x_0)$, a set of size $\le k$
inside $\Pi$ ($\le\sum_{j\le k}\binom dj$ choices). So $m_k(d)\le2^k\sum_{j\le k}\binom dj$. $\square$
(Asymptotics of the constant: the max is at $d\approx2k/\ln2$ and $c_k\le2^{5.1k+o(k)}$. Sanity check
$k=2$: the bound gives $c_2\le154$; round 4's exact value is $225/32=7.03$, so the shape is right and the
constant is lossy only by a $k$-dependent factor — irrelevant for $\Theta_k$.)

**Consequence.** Let $\delta_r:=\inf\{F(\psi):\chi(\psi)\le r\}$; the strong (linear) form of the
Mehraban–Tahmasbi conjecture is $\delta_r\ge c/r$, consistent with the known $\delta_r\le9/(8r)$.
Proposition C1 gives $\delta_{\chi(D^n_k)}\le c_k\binom nk^{-1}$, hence
$$\text{linear Conjecture H}\ \Longrightarrow\ \chi(D^n_k)\ \ge\ (c/c_k)\binom nk=\Omega_k(n^k)\quad\text{for every fixed }k,$$
and conversely **a proof of $\chi(D^n_k)=o(n^k)$ for a single fixed $k$ refutes it**. (For the weak form
$\delta_r\ge r^{-C}$ one needs $\chi(D^n_k)\ge(\binom nk/c_k)^{1/C}$.) So every fixed layer is a test of
Conjecture H of exactly the same strength as $k=2$, and the layers with larger $k$ have more room for
cheap upper bounds (sieves, Steiner tilings, complement symmetrisation), which makes them the *better*
place to look for a refutation — see (iii).

### The radius-$k$ ball class
$\mathcal B_k^n:=\{\psi=\sum_{\lvert x\rvert\le k}c_x\delta_x\}$ (equivalently $\psi=p(P_1,\dots,P_n)\lvert s\rangle$
for a degree-$\le k$ polynomial in commuting Paulis; the class is Clifford- and permutation-invariant and
closed under the restrictions $x_p=0$ and $x_p=1$, the latter dropping $k$ by one). Write
$H_j(\psi)=\{x\in\mathrm{supp}\,\psi:\lvert x\rvert=j\}$, viewed as a $j$-uniform hypergraph on $[n]$,
$\nu_j=\nu(H_j)$ its matching number, $\mathrm{link}_\psi(S)=\{x\setminus S: x\in\mathrm{supp}\,\psi,\ x\supseteq S\}$.

### Lemma M (top-layer matching lemma). **Proved.**
For every $\psi\in\mathcal B_k^n$, $\ \chi(\psi)\ \ge\ \dfrac{\nu_k(\psi)-1}{k+1}$.

*Proof.* Projection–separation with $L_0=L_Z$: $\chi(\psi)\ge\min(\lvert\mathrm{supp}\,\psi\rvert,1+\chi(\Pi_{\epsilon Q}\psi))$,
$Q=W_{(a,b)}$, $a\ne0$. $\mathcal B_k$ is permutation-invariant, so assume $a_n=1$, $a=(\bar a,1)$. Writing
$\psi_0(y)=\psi(y,0)$, $\psi_1(y)=\psi(y,1)$ on $\mathbb{F}_2^{n-1}$,
$$(\Pi_{\epsilon Q}\psi)\lvert_{x_n=0}(y)=\tfrac12\big(\psi_0(y)+\epsilon\,\theta(y)\,\psi_1(y+\bar a)\big),
\qquad\lvert\theta(y)\rvert=1 .$$
$\mathrm{supp}\,\psi_1\subseteq\{\lvert y\rvert\le k-1\}$, so the second ("translate") term lives on
$B:=\{y:\lvert y+\bar a\rvert\le k-1\}$.
*Case $\lvert\bar a\rvert\ge k$.* Choose $R\subseteq\mathrm{supp}(\bar a)$, $\lvert R\rvert=k$, and restrict $x_p=0$ for $p\in R$.
A point $y$ with $y\lvert_R=0$ has $\lvert y+\bar a\rvert\ge\lvert R\rvert=k$, so the translate term dies completely.
*Case $\lvert\bar a\rvert\le k-1$.* Restrict $x_p=0$ for $p\in R:=\mathrm{supp}(\bar a)$; the surviving translate
lies in $\{\lvert y\rvert\le k-1-\lvert\bar a\rvert\}\subseteq\{\lvert y\rvert\le k-1\}$.
In **both** cases the surviving translate has weight $\le k-1$, hence **does not meet layer $k$**: the new
state $\psi'$ lies in $\mathcal B_k^{n-1-\lvert R\rvert}$ and $H_k(\psi')=\{y\in H_k(\psi):n\notin y,\ y\cap R=\emptyset\}$,
with coefficients unchanged up to unimodular factors — no cancellation in the top layer. Deleting the
$\le1+\lvert R\rvert\le k+1$ vertices $\{n\}\cup R$ destroys at most $k+1$ edges of a maximum matching of
$H_k(\psi)$ (matching edges are pairwise disjoint), so $\nu_k(\psi')\ge\nu_k(\psi)-(k+1)$. Also
$\lvert\mathrm{supp}\,\psi\rvert\ge\lvert H_k(\psi)\rvert\ge\nu_k(\psi)$. Unrolling the recursion $U$ times with
$U=\lfloor(\nu_k-1)/(k+1)\rfloor$ (so that $\nu_k(\psi_u)\ge1$, i.e. $\psi_u\ne0$, for all $u\le U$):
$$\chi(\psi)\ \ge\ \min\Big(\min_{u<U}\big(u+\nu_k(\psi_u)\big),\ U+1\Big)
\ \ge\ \min\Big(\nu_k-Uk,\ U+1\Big)\ \ge\ \frac{\nu_k-1}{k+1}. \qquad\square$$
**Check $k=2$:** $\nu/3$, exactly round 4's route-D3 R3 constant (their four cases lose $1,2,2,3\le k+1$
matching edges). The proof above is shorter and uniform in $k$.

### Theorem C (top-layer count on the radius-$k$ ball). **Proved.**
There are constants $c_k\le k!\,(k+2)!$ such that for all $\psi\in\mathcal B_k^n$ with $\chi=\chi(\psi)\ge1$,
$$\lvert H_k(\psi)\rvert\ \le\ c_k\,\chi^k .$$
*Proof (induction on $k$).* $k=1$: $\mathcal B_1$ is exactly the weighted class $\gamma\delta_0+\sum\alpha_i\delta_{e_i}$
of the W-state paper, where $\chi\ge\lceil\lvert H_1\rvert/2\rceil$; take $c_1=2$.
$k\ge2$: let $M$ be a maximum matching of $H_k$; $V(M)$ ($\lvert V(M)\rvert=k\nu_k$) is a vertex cover, so
$\lvert H_k\rvert\le\sum_{y\in V(M)}\lvert\mathrm{link}_{H_k}(y)\rvert$. For each vertex $y$, restricting $x_y=1$ gives
$\psi\lvert_{x_y=1}\in\mathcal B_{k-1}^{n-1}$ with $\chi(\psi\lvert_{x_y=1})\le\chi$ and
$H_{k-1}(\psi\lvert_{x_y=1})=\mathrm{link}_{H_k}(y)$, so the inductive hypothesis gives
$\lvert\mathrm{link}_{H_k}(y)\rvert\le c_{k-1}\chi^{k-1}$. With Lemma M, $\nu_k\le(k+1)\chi+1\le(k+2)\chi$:
$$\lvert H_k\rvert\ \le\ k\nu_k\cdot c_{k-1}\chi^{k-1}\ \le\ k(k+2)c_{k-1}\,\chi^k .\qquad\square$$

### Corollary C2 (fidelity–rank on top-heavy ball states). **Proved.**
If $\psi\in\mathcal B_k^n$ and the top layer carries a fraction $\lambda$ of the $\ell_2$ mass
($\lVert\psi_k\rVert^2\ge\lambda\lVert\psi\rVert^2$) then
$$F(\psi)\ \ge\ \frac{\lambda}{c_k\,\chi(\psi)^k}.$$
*Proof.* Take $s=\delta_{x}$ with $x\in H_k$ maximising $\lvert c_x\rvert$; then
$F\ge\lvert c_x\rvert^2/\lVert\psi\rVert^2\ge\lambda/\lvert H_k\rvert$, and apply Theorem C. $\square$
This is a Mehraban–Tahmasbi-type polynomial fidelity–rank theorem on a natural degree-$k$ class
containing every fixed-layer Dicke state ($\lambda=1$), and it reduces to round 4's $F\ge1/(15\chi^2)$
shape at $k=2$ (with a worse constant but no restriction to the radius-2 ball's lower layers).

### Corollary C3 (linear lower bound at every layer). **Proved** (two ways).
$$\chi(D^n_k)\ \ge\ \lceil(n-k+1)/2\rceil\quad\text{for every fixed }k .$$
*Direct proof:* pick a $(k-1)$-set $S$ and restrict $x_p=1$ for $p\in S$ (restriction to an affine
subspace never increases $\chi$). The surviving points of $\Lambda_k$ are exactly $S\cup\{p\}$,
$p\notin S$, so the restricted state is $W_{n-k+1}$ and $\chi\ge\lceil(n-k+1)/2\rceil$ by the W theorem.
The same works for arbitrary nonzero weights on $\Lambda_k$ (weighted W theorem). Theorem C gives the
weaker $\chi\ge(\binom nk/c_k)^{1/k}$. *This appears to be the first linear lower bound for $k\ge3$;
it is also the exact analogue of the $k=2$ record $\lceil(n-1)/2\rceil$.*

### Where (ii) breaks: the lower layers. **Open Lemma L1.**
Corollary C2 needs the top layer to carry a constant fraction of the mass. For a general
$\psi\in\mathcal B_k$ one needs $\lvert H_j(\psi)\rvert\le c_k\chi^k$ for **every** $j\le k$, and the induction of
Theorem C does not reach $j<k$: Lemma M's no-cancellation step used precisely that the surviving
translate has weight $\le k-1$ and therefore misses layer $k$. For $j\le k-1-\lvert\bar a\rvert$ the translate
*does* meet layer $j$ and an adversary can cancel an entire matching of $H_j$ in one projection
(e.g. $\psi=\sum_i\delta_{e_i}-\theta\sum_i\delta_{e_i+e_n}$ is a $\mp$-eigenvector of $Z^bX_n$, so one
projection annihilates it). Two equivalent clean formulations of the missing input:
- **L1a (all-layer matching):** $\nu(H_j(\psi))=O_k(\chi(\psi))$ for every $j\le k$, $\psi\in\mathcal B_k$.
- **L1b (touched vertices):** if $\psi\in\mathcal B_k$ touches $v$ coordinates (i.e. $\bigcup\mathrm{supp}\,\psi$ has
  $v$ elements) then $v=O_k(\chi(\psi))$. L1b alone gives $F\ge1/(2vc_{k-1}\chi^{k-1})$ by the
  restriction $\lVert\psi\lvert_{x_y=1}\rVert^2$ averaging argument, hence $F\ge1/(c'_k\chi^k)$ on all of $\mathcal B_k$.
Both are **Proved for $k\le2$** (round 4: $\chi\ge\max(n'/2,\nu/3,\Delta/2)$ and
$v\le2\nu(\Delta+1)=O(\chi^2)$, which gives $F\ge\Omega(\chi^{-3})$ on all of $\mathcal B_2$ by the L1b route,
weaker than round 4's $\chi^{-2}$ but by a route that generalises). **Label: Conjecture** for $k\ge3$.

## (iii) Upper bounds, the constant $c^\ast_k$, and what higher layers can buy

### Proposition D1 (Steiner tiling; $c^\ast_k$ exists). **Proved** (Rödl nibble / Keevash standard).
Normalise $c^\ast_k:=\lim_n\chi(D^n_k)/\binom nk$ (for $k=2$ this is twice round 4's $c^\ast$).
If the $k$-subsets of $[n]$ are partitioned into blocks, each block being all $k$-subsets of an $s$-set
(a Steiner system $S(k,s,n)$), then $\Lambda_k$ is the disjoint union of those blocks and
$$D^n_k=\sum_{B}D^{B}_k\otimes\delta_{0_{\bar B}}\ \Longrightarrow\ \chi(D^n_k)\le\frac{\binom nk}{\binom sk}\chi(D^s_k).$$
With a Rödl packing plus $o(n^k)$ leftover single points ($\chi=1$ each) this holds asymptotically for
every $s$, and $n$ itself is an admissible $s$, so
$$c^\ast_k=\inf_s\frac{\chi(D^s_k)}{\binom sk}\quad\text{exists; the asymptotics of every fixed layer is a finite question.}$$

### Proposition D2 (the mod-4 sieve explains all small exact values). **Proved.**
$\mathbf 1_{\{\lvert x\rvert\equiv c\ (4)\}}$ has stabilizer rank $\le2$ (round 5: $\pm$ combination of the two
symmetric stabilizer states built from $i^{e_1}(-1)^{e_2}$, $e_j(x)=\binom{\lvert x\rvert}j\bmod2$). If
$n\le k+3$ then $\{ \lvert x\rvert\equiv k\ (4)\}\cap\{0,\dots,n\}=\{k\}$, so
$$\chi(D^n_k)\le2\qquad\text{whenever } n\le k+3 .$$
Checks against the known table: $\chi(D^4_2)=\chi(D^5_2)=2$ ($n\le5$), $\chi(D^6_2)=3$ ($6>5$, sieve fails),
$\chi(D^6_3)=2$ ($6\le6$), $\chi(D^8_4)=3$ ($8>7$). **Every small exact value in rounds 4–5 is the sieve.**
Complement symmetrisation gives $\chi(D^n_j)=\chi(D^n_{n-j})$ outright ($X^{\otimes n}$ is Clifford), so
also $\chi(D^n_k)\le2$ when $n\le(n-k)+3$, i.e. $k\le3$; combining, $\chi(D^n_k)\le4$ for $n\le k+7$
(sieve, then complement the tail layer $k+4$, which is then within $3$ of the top). Hence
$$c^\ast_k\ \le\ \frac{2}{\binom{k+3}{3}}\quad\text{and}\quad c^\ast_k\le\frac{4}{\binom{k+7}{7}} .$$

### Proposition D3 ($c^\ast_k$ is exponentially small in $k$). **Proved** (given round 5's $S(9)\le24$).
$\chi(D^s_k)\le S(m)^{s/m}$ for $m\mid s$ (round 5 W3). Optimising $s=\sigma k$ with $S(9)\le24$
($\log_2S(9)/9=0.5094$) and $\binom{\sigma k}k=2^{\sigma kH(1/\sigma)+o(k)}$:
$$c^\ast_k\le\min_\sigma 2^{k\sigma(0.5094-H(1/\sigma))+o(k)}=2^{-1.24k+o(k)}\qquad(\sigma\approx3.4).$$
So the layer constants decay exponentially — but $c^\ast_k>0$ for each fixed $k$ is untouched, and
$\inf_s\chi(D^s_k)/\binom sk=0$ for fixed $k$ has **no** supporting evidence: the only upper bounds that
beat the trivial one are exponential in $s$ ($S(m)^{s/m}$) or come from finitely many small tiles.
**Conjecture: $c^\ast_k>0$ for every $k$** (equivalently, Conjecture H holds on each fixed layer).

### Proposition D4 (higher layers are the wrong place to improve $\delta_r$). **Proved / Conjecture.**
Taking $A$ = the weight-parity coset of an $m$-set (dimension $m-1$) with the symmetric phase
$i^{e_1}(-1)^{e_2}$ — constant on $\Lambda_k\cap A$ because it depends only on $\lvert x\rvert\bmod4$ —
gives $F(D^n_k)\binom nk\ge\max_m\binom mk^22^{-(m-1)}=2^{3.05k+o(k)}$ ($m\approx2.885k$), while
Proposition C1 gives $\le2^{5.1k+o(k)}$. So $F(D^n_k)\binom nk=2^{\Theta(k)}$ and
$$\delta_{\chi(D^n_k)}\ \le\ F(D^n_k)\ =\ \frac{2^{\Theta(k)}c^\ast_k}{\chi(D^n_k)} .$$
$D^n_k$ therefore beats the record $\delta_r\le9/(8r)$ only if $c^\ast_k<9/(8\cdot2^{\Theta(k)})$, i.e. only if
the tiling constant is *much* smaller than the $2^{-1.24k}$ we can prove. If $c^\ast_k=2^{-\Theta(k)}$ with
the exponent from D3, higher layers are **worse** than $W_n$ by a factor $2^{\Omega(k)}$. (Matches round
4's finding at $k=2$: $D_2$ gives worse $\delta_k$ than $W_{2k}$.)

## (iv) The $\mathbb{F}_2$ shadow $\rho_2$ and $\mathrm{sfc}$

### The shadow machinery (re-derived). **Proved.**
If $a\notin\vec A$ (direction space of the affine $A$) then $A$ and $A+a$ are disjoint and
$D_a\mathbf 1_A:=\mathbf 1_A+\mathbf 1_{A+a}=\mathbf 1_{A+\langle a\rangle}$ is again a *single* affine indicator, while
$D_a\mathbf 1_A=0$ if $a\in\vec A$. So the $\mathbb{F}_2$-derivative is the exact shadow of a Pauli projector:
$$\rho_2(f)\ \ge\ \min\big(\lvert\mathrm{supp}f\rvert,\ 1+\min_{a\ne0}\rho_2(D_af)\big),$$
and unrolling along a flag $V_1\subset V_2\subset\cdots$, $\rho_2(f)\ge\min_t\big(t+\lvert\mathrm{supp}\,D_{V_t}f\rvert\big)$,
where $D_Vf(x)=\sum_{v\in V}f(x+v)$ is $V$-periodic; $\mathrm{supp}\,D_Vf$ is the union of the $V$-cosets meeting
$\mathrm{supp}f$ **oddly**. This reproduces $\rho_2(\mathbf 1_{E_n})=\lceil n/2\rceil$ (Prop. 5.3 of the paper): a
$V$-coset can contain $\lvert I_j\rvert$ of the $e_i$ with $\sum_j(\lvert I_j\rvert-1)\le\dim V$ (the difference
spaces sit on disjoint coordinate blocks, so their sum is direct), so with $\dim V=t$ at least $n-2t$
cosets are singletons, hence odd, giving $\min_t(t+2^t(n-2t))\ge\lceil n/2\rceil$.

### Theorem E (the shadow method caps at $n/2$ at **every** layer). **Proved.**
Let $T_k(n):=\min\{\dim V:\ D_V\mathbf 1_{\Lambda_k}=0\}$; the recursion above can never output more than
$T_k(n)$ (follow a flag inside such a $V$: at $t=T_k$ the support is empty). Then
$$T_k(n)\ \le\ n/2\quad\text{for every fixed }k\ \text{(all $n$ even, for $k$ odd; and $\binom{n/2}{k/2}$ even for $k$ even).}$$
*Proof.* Let $n$ be even, $v_p=e_{2p-1}+e_{2p}$ and $V=\langle v_1,\dots,v_{n/2}\rangle$, $\dim V=n/2$.
Classify $x$ by its trace on the pairs: $t_0,t_1,t_2$ pairs met in $0,1,2$ points, $\lvert x\rvert=t_1+2t_2$.
Adding $v_p$ leaves the weight unchanged if pair $p$ is of type 1 (it swaps the two elements) and shifts
it by $\pm2$ for types $0\leftrightarrow2$. Hence
$$\lvert(x+V)\cap\Lambda_k\rvert=2^{t_1}\sum_j\binom{t_0}j\binom{t_2}j=2^{t_1}\binom{t_0+t_2}{t_2}.$$
This is even whenever $t_1\ge1$. If $k$ is odd then $t_1\equiv k\ (2)$ is odd for every $x\in\Lambda_k$, so
all classes are even. If $k$ is even the only classes with $t_1=0$ are the $x$ that are unions of $k/2$
pairs, of size $\binom{n/2}{k/2}$, even under the stated congruence (for $k=2$: $4\mid n$). $\square$

**Consequence.** The $\mathbb{F}_2$ shadow — which was *exactly tight* for $W_n$ — is capped at $n/2$ for every
fixed layer, **the same $n/2$ cap that round 4's Theorem 4 and Proposition B impose on
projection–separation for $\chi$**. The two barriers coincide layer by layer. So (iv) cannot decide
$\Theta(n^2)$ vs $O(n)$ by the tight method, and:
- **Proved:** $\rho_2(\mathbf 1_{\Lambda_2})\ge\lceil(n-1)/2\rceil-1$ (restrict to $x_1=1$: the trace is
  $\mathbf 1_{\{\lvert y\rvert=1\}}=\mathbf 1_{E_{n-1}}+\delta_0$, and $\rho_2$ is monotone under restriction to affine
  subspaces and subadditive, $\rho_2(\delta_0)=1$).
- **Proved:** $\rho_2(\mathbf 1_{\{\lvert x\rvert\equiv2\ (4)\}})\le\lfloor n/2\rfloor+1$: it equals $(1+e_1)e_2$ with
  $e_j(x)=\binom{\lvert x\rvert}j$, $e_2$ a quadratic form of symplectic rank $\le n$, so
  $e_2=\sum_{i\le\lfloor n/2\rfloor}u_iv_i+\ell$ with $u_i,v_i,\ell$ linear, and each
  $(1+e_1)u_iv_i$ is a product of three affine forms, i.e. one affine indicator.
- **Conjecture: $\rho_2(\mathbf 1_{\Lambda_2})=\Theta(n)$, not $\Theta(n^2)$.** Evidence: the $n/2$-dimensional
  $V$ above; the mod-$4$ layer is already $O(n)$; and no lower-bound method in sight passes $n$.
  This *removes* the hoped-for "strong evidence for $\chi(D^n_2)=\Theta(n^2)$" from the $\mathbb{F}_2$ shadow —
  if anything the shadow now points the other way.

### Proposition F ($\mathrm{sfc}$, the ceiling of coefficient-blind methods). **Proved.**
$\mathrm{sfc}(D^n_k)=O(k^2\log n)$. Take a $k$-cover-free family $B_1,\dots,B_r\subseteq[n]$, $r=O(k^2\log n)$
(Kautz–Singleton), and the stabilizer states $s_i=\mathbf 1_{\{x:\ x\lvert_{B_i}=0\}}$ (coordinate subspaces).
From the bits $b_i=s_i(x)$ form $\hat S=\{j:\ \forall i,\ j\in B_i\Rightarrow b_i=0\}$; then
$\hat S\supseteq\mathrm{supp}(x)$ always and $\hat S=\mathrm{supp}(x)$ when $\lvert x\rvert\le k$, so
$\mathbf 1_{\Lambda_k}(x)=\mathbf 1[\lvert\hat S\rvert=k]$ is a function of $b_1,\dots,b_r$. Hence any lower-bound
method that is blind to the coefficients (i.e. bounds $\chi$ by a quantity monotone under
"$\psi$ is a function of $r$ stabilizer states") cannot prove more than $O(k^2\log n)$ for $D^n_k$.

## (v) Precise open lemmas
1. **L1a/L1b** (§ii): all-layer matching $\nu(H_j)=O_k(\chi)$, or equivalently touched vertices
   $v=O_k(\chi)$, for $\psi\in\mathcal B_k$. Proved for $k\le2$. This is the *only* missing input for
   $F\ge1/(c_k\chi^k)$ on the whole radius-$k$ ball. **Worth a dedicated route.**
2. **$c^\ast_k>0$** for one fixed $k\ge2$: equivalent to Conjecture H on the layer-$k$ family
   (Prop. C1 + D1). Equivalently: no finite tile $D^s_k$ with $\chi(D^s_k)/\binom sk$ arbitrarily small.
3. **$\rho_2(\mathbf 1_{\Lambda_2})$: $\Theta(n)$ or $\Theta(n^2)$?** Now Conjectured $\Theta(n)$; an explicit
   $O(n)$-term $\mathbb{F}_2$ decomposition would settle it and would be mild evidence *against*
   $\chi(D^n_2)=\Theta(n^2)$. The missing piece is $\rho_2$ of the tail $\mathbf 1_{\{\lvert x\rvert\equiv2(4),\lvert x\rvert\ge6\}}$.
4. **Low-height generic weights** (§i): is $\chi(\sum_{\lvert x\rvert=k}2^{\sigma(x)}\delta_x)=\binom nk$ for the
   *small* weights $2^{1},2^2,\dots$ (bit-length $O(N)$ rather than $O(N^2\log N)$)? Theorem A2 needs
   gaps $\ge\frac N2\log_2N$; Hadamard is presumably very lossy for $\{0,\pm1,\pm i\}$ matrices whose
   rows are stabilizer states supported on affine subspaces.

## (vi) Verdict
Sub-target (i) is **settled** (Theorem A/A1/A2: exactly $\binom nk$ for generic weights, with explicit
integer weights) but the answer is a rationality obstruction, not stabilizer geometry, and Proposition B
shows the projection method is pinned to $[n-k+1,n+1]$ for *every* support and *every* weighting — so
this prize was not where the difficulty is. Sub-target (ii) produced three real theorems:
$F(D^n_k)=\Theta_k(n^{-k})$ for all $k$ (discharging round 5's Sketch), a uniform-in-$k$ top-layer
matching lemma $\chi\ge(\nu_k-1)/(k+1)$ (which specialises to round 4's $\nu/3$), and
$\lvert H_k\rvert\le c_k\chi^k$, giving a Mehraban–Tahmasbi-type theorem $F\ge\lambda/(c_k\chi^k)$ on
top-heavy radius-$k$ ball states — full generality waits on L1. Sub-target (iii): $c^\ast_k$ exists,
is $\le2^{-1.24k}$, and every known small exact value of $\chi(D^n_k)$ is the mod-$4$ sieve
($\chi\le2$ for $n\le k+3$); higher layers are a *worse* place to improve $\delta_r$ than $W_n$ unless
$c^\ast_k$ is far below what tilings give. Sub-target (iv) is **negative for the programme**: the
$\mathbb{F}_2$ shadow, tight for $W_n$, is capped at $n/2$ at every layer by an explicit $n/2$-dimensional
$V$ with $D_V\mathbf 1_{\Lambda_k}=0$ (verified numerically for $(n,k)=(8,2),(12,2),(8,3),(10,3),(8,4),(10,5)$,
and correctly failing for $(6,2)$ and $(12,4)$), so $\rho_2(\mathbf 1_{\Lambda_2})$ is probably $\Theta(n)$ and
gives no support for $\chi(D^n_2)=\Theta(n^2)$. Coefficient-blind methods cap at $\mathrm{sfc}=O(k^2\log n)$.
**Net: fixed layers $k\ge3$ behave exactly like $k=2$ and add no new leverage; the decisive quantity
remains $\chi(W_m\otimes W_m)$ / $c^\ast_2$.**
