# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 03-referee-s47660

### Referee report: S47660 (multi-scale Friedrichs floor)

Referee: fresh-context agent, 2026-12-09. No computation; no shell.

#### Verdict

**Correct with minor fixes.** The Lemma and Steps 1-4 prove the Statement exactly as written. The
fixes concern the Size paragraph, the Example and the Description only; none touches the Statement.

#### What I read

- The card S47660 (Statement, Description) and `README.md#02-proof-multiscale`.
- The Statements of [[S46460]] and [[S46461]] (as quoted in `dossier-S46463.md`).
- S47580 and S47581: the theorems and proofs in `attacks/auto-S46463-intermediate-states/README.md`
  (sections `02-proof-peak-uncertainty`, `03-proof-intermediate-floor`) and the earlier referee
  report `referees.md`. I could not open the S47580 card file itself (no shell to find its slug,
  and the INDEX on this branch predates it). I took its Statement to be the Theorem of `02-proof`:
  for $g=\sum_{j=1}^Nc_jg_j$, $N\ge1$, each $g_j$ a stabilizer function on a flat of dimension
  $\ge d$, $\max_x|g(x)|^2\le2^{\Lambda(N)+6-d}\|g\|^2$ (proved with $<$). The coordinator should
  confirm the card says the same.
- $\Lambda$ of [[S36660]]: $\Lambda(N)=8+\log_2N+12\sqrt{s_N\log_2(2s_N)}$,
  $s_N=N2^{1+\sqrt{2\log_2(16N)}}$, increasing in $N$.

#### Checks

##### 1. Notation

- Statement $S^\sigma_i=\bigcup_{j\in G_1\cup\dots\cup G_{i-1}}A_\sigma(s_j)$ is the proof's
  $S_{G_{<i}}$; $m^\sigma_i$ is $m_{\ge i}$; $\tau^\sigma_i$, $\rho^\sigma_i$ and $\theta_M$ agree
  symbol for symbol (the proof writes $m^\sigma_{\ge i}$ in $\theta_M$). $\tau_1=0$ in both.
- $K_r=\{|x|\le r\}\cup\{|x|\ge n-r\}=B_r\cup(\mathbf 1+B_r)$, as in [[S46460]]. Since $r<n/6$
  the halves are disjoint, $|K_r|=2\binom n{\le r}$, $\epsilon_0=|K_r|2^{-n/2}$.
- The support of a stabilizer state in a Pauli product basis is a flat (it is the computational
  support of $C_\sigma s$), so $\ell_\sigma$ is well defined. The labelling of $|x\rangle_\sigma$
  is the one of [[S46460]]; the argument never uses more than that $K_r$ and $A_\sigma$ are taken
  in the same labelling. Correct.

##### 2. Lemma

- $A=x_0+W$, $\dim W=\ell$. In a reduced echelon basis of $W$ the pivot coordinates $I$ carry the
  identity matrix, so $W\to\mathbb F_2^I$, $w\mapsto w_I$, is a bijection, hence so is
  $A\to\mathbb F_2^I$, $a\mapsto a_I$ (a translate of it).
- $\mathrm{wt}(a)\ge\mathrm{wt}(a_I)$, so $A\cap B_r$ injects into
  $\{y\in\mathbb F_2^\ell:\mathrm{wt}(y)\le r\}$, of size $\sum_{i\le\min(r,\ell)}\binom\ell i=V(\ell,r)$.
- $\mathbf 1+A$ is a flat of the same dimension and $A\cap(\mathbf 1+B_r)=\mathbf 1+((\mathbf 1+A)\cap B_r)$.
  Union bound: $|A\cap K_r|\le2V(\ell,r)$. Edge case $\ell=0$: $V(0,r)=1$, fine. Correct.

##### 3. Step 1

- As in S47581 Step 1, $g_j(x)=\langle x|_\sigma s_j\rangle$ is a scalar times a phase function on
  the flat $A_\sigma(s_j)$; the scalar goes into the coefficient. So $g_{\ge i}$ is a combination of
  $|G_{\ge i}|\ge1$ stabilizer functions on flats of dimension $\ge m_{\ge i}$.
- Padding: S47580 allows arbitrary complex coefficients, zero included, and a repeated $g_j$ is
  still a stabilizer function on a flat of dimension $\ge m_{\ge i}$. Adding $k-|G_{\ge i}|$ copies
  with coefficient $0$ changes neither $g_{\ge i}$ nor $\|g_{\ge i}\|$. So S47580 with $N=k$,
  $d=m_{\ge i}$ applies. Legitimate. (Equivalently: apply it with $N=|G_{\ge i}|$ and use that
  $\Lambda$ is increasing.) $g_{\ge i}=0$ is trivial. Correct.

##### 4. Step 2

- For $j\in G_{<i}$, $g_j$ vanishes off $A_\sigma(s_j)\subseteq S_{G_{<i}}$, so
  $g-g_{\ge i}=\sum_{j\in G_{<i}}\alpha_jg_j$ vanishes off $S_{G_{<i}}$.
- Split $\|g_{\ge i}\|^2$ over $S_{G_{<i}}$ and its complement. On $S_{G_{<i}}$ use Step 1 pointwise:
  $\le|S_{G_{<i}}|2^{\Lambda(k)+6-m_{\ge i}}\|g_{\ge i}\|^2=\tau_i\|g_{\ge i}\|^2$. Off it,
  $g_{\ge i}=g$ and the sum is $\le\|g\|^2$.
- With $\tau_i<1$ (hypothesis), $\|g_{\ge i}\|^2\le\|g\|^2/(1-\tau_i)$; $\|g\|=\|a\|$ since
  $\{|x\rangle_\sigma\}$ is orthonormal. Correct.

##### 5. Step 3

- $g$ vanishes off $S=\bigcup_jA_\sigma(s_j)$. The sets $D_i=S_{G_i}\setminus S_{G_{<i}}$ are pairwise
  disjoint ($D_i\subseteq S_{G_{<i'}}$ for $i<i'$) and cover $S$ (take the least $i$ with
  $x\in S_{G_i}$). So they partition $S$.
- On $D_i$, $x\notin S_{G_{<i}}$, so $g(x)=g_{\ge i}(x)$ by Step 2.
- $\|P_{H^\sigma_r}a\|^2=\sum_{x\in K_r}|\langle x|_\sigma a\rangle|^2=\sum_{x\in K_r}|g(x)|^2$, and
  points of $K_r\setminus S$ contribute $0$. So the sum is $\sum_i\sum_{x\in K_r\cap D_i}|g_{\ge i}(x)|^2$.
- Count: $|K_r\cap D_i|\le|K_r|$ trivially, and $\le\sum_{j\in G_i}|K_r\cap A_\sigma(s_j)|
  \le2\sum_{j\in G_i}V(\ell_\sigma(s_j),r)$ by the Lemma. So $|K_r\cap D_i|\le\rho_i$.
- Charge: each term is $\le2^{\Lambda(k)+6-m_{\ge i}}\|g_{\ge i}\|^2\le2^{\Lambda(k)+6-m_{\ge i}}
  \|a\|^2/(1-\tau_i)$ by Steps 1 and 2. Summing gives the displayed bound. Correct.

##### 6. Step 4 and Remark

- The three-basis step of S47581 (Step 2 there) uses only $\epsilon_0<\frac12$, mutual unbiasedness
  and $|K_r|2^{-n/2}=\epsilon_0$; it takes any bounds on $\|P_{H^\sigma_r}a\|^2$ as input. So
  $\|P_{U_r}a\|^2\le(1-2\epsilon_0)^{-1}\sum_\sigma\|P_{H^\sigma_r}a\|^2\le\theta_M\|a\|^2$.
- Floor: if $\theta_M<1$, $a\in U_r\cap V$ gives $\|a\|^2\le\theta_M\|a\|^2$, so $a=0$. Then
  $B'=V$ in [[S46461]] (with $A=U_r$, $B=V$) and $\|P_{U_r^\perp}b\|^2\ge1-\theta_M$ for unit
  $b\in V$, which is $\mu(U_r,V)\ge1-\theta_M$. Correct.
- Remark: with $p_\sigma=1$, $\tau_1=0$, $\rho_1\le|K_r|$ and $m_{\ge1}=\min_j\ell_\sigma(s_j)\ge m$,
  so each basis term is $\le|K_r|2^{\Lambda+6-m}$ and $\theta_M\le\theta_I$. Correct.

##### 7. Size paragraph

- $\Lambda(k)=o(n)$ for $k\le n^{2-\epsilon}$: $s_k=k^{1+o(1)}$, so $\Lambda(k)=k^{1/2+o(1)}
  \le n^{1-\epsilon/2+o(1)}$. Also $\log_2k=o(n)$, and $\epsilon_0\le2^{(h(1/30)-1/2)n+1}\to0$, so
  $(1-2\epsilon_0)^{-1}=O(1)$ and the hypothesis $\epsilon_0<\frac12$ holds for large $n$.
- $V(\ell,r)\le V(L,r)$ for $\ell\le L$ (termwise), and $V(L,r)\le2^{Lh(r/L)}$ for $r\le L/2$
  (standard entropy bound; $r=0$ gives $1\le1$). $|K_r|=2\binom n{\le r}\le2^{h(1/30)n+1}$ for
  $r\le n/30$ since $h$ increases on $[0,\frac12]$.
- Item 1: $|K_r|2^{\Lambda+6-m_\sigma}\le2^{h(1/30)n+1+\Lambda+6-(h(1/30)+\gamma)n}=2^{-\gamma n+o(n)}$.
- Item 2: every $G_2$ dimension is $\ge m_2\ge L_1+\gamma n>m_1$, so $m_{\ge1}\ge m_1$ (equality
  only if $m_1$ is attained; "$\ge$" is all that is used) and $m_{\ge2}\ge m_2$.
  - $|S_{G_1}|\le|G_1|2^{L_1}\le k2^{L_1}$, so $\tau_2\le k2^{L_1+\Lambda+6-m_2}\le2^{-\gamma n+o(n)}$,
    in particular $\tau_2<1$ for large $n$.
  - $G_1$: $\tau_1=0$, $\rho_1\le2kV(L_1,r)\le2k2^{L_1h(r/L_1)}\le2k2^{m_1-\gamma n}$ (uses
    $L_1\ge2r$), times $2^{\Lambda+6-m_1}$: $2^{-\gamma n+o(n)}$.
  - $G_2$: $\rho_2\le|K_r|$, as in item 1, divided by $1-\tau_2=1-o(1)$.
- Six terms at most, each $2^{-\gamma n+o(n)}$: $\theta_M\le2^{-\gamma n+o(n)}$, floor
  $1-2^{-\Omega(n)}$. Correct, but the proof writes "$\theta_M=$"; it is an upper bound (fix 1).

##### 8. Example

- A product with $a_\sigma$ qubits in $\sigma$-eigenstates: each such qubit fixes one bit of the
  $\sigma$-label, each other qubit is in an eigenstate of a Pauli unbiased with $\sigma$ and leaves
  its bit free. So $A_\sigma$ is a subcube and $\ell_\sigma=n-a_\sigma$. Correct.
- Type $A=(0.9n,0.05n,0.05n)$: $\ell_Z=0.1n$, $\ell_X=\ell_Y=0.95n$. Type $B$: $\ell_\sigma=\frac23n$.
- $Z$, item 2 with $m_1=L_1=0.1n$: $L_1\ge2r$ needs $r\le0.05n$, true for $r\le n/30$;
  $r/L_1\le\frac13$, and $h(\frac13)=\log_23-\frac23=0.918296\ldots$, so
  $L_1h(r/L_1)\le0.0918296n\le0.092n=m_1-0.008n$. True, with margin $1.7\cdot10^{-4}n$.
  $m_2=\frac23n\ge0.108n$ and $\ge(0.210843+0.008)n$. True.
- $X$, $Y$: all dimensions $\ge\frac23n\ge(h(1/30)+\gamma)n$ for any $\gamma\le0.455$. Item 1 holds.
- So $\theta_M\le2^{-0.008n+o(n)}$ for every $r\le n/30$, for lists containing both types.
- Gap: "any list of the two types" includes lists of type $A$ only. Then in $Z$ there is no
  nonempty $G_2$, item 2 does not apply as written, and item 1 fails ($0.1n<h(1/30)n$). The bound
  still holds: one group, $\tau_1=0$, $\rho_1\le2k2^{L_1h(r/L_1)}$, i.e. the $G_1$ computation of
  item 2. But the Size paragraph should list this case (fix 2). Lists of type $B$ only: item 1.
- Numbers: $h(1/30)=0.210843\ldots$; $h(1/20)=0.286397\ldots$, $\frac23h(\frac1{20})=0.19093\ldots$,
  so "$0.19n>0.1n$" is right.
- "Neither S47581 nor a single-window count covers this list" holds at $r=n/30$, not for every
  $r\le n/30$: S47581 needs $|K_r|<2^{0.1n-o(n)}$, i.e. $h(r/n)<0.1$, which holds for
  $r/n\lesssim0.0130$ ($h(0.013)=0.1001$). Since FF needs every $r\le n/30$, the comparison is
  right in substance; the wording should say "at $r=n/30$" (fix 3).

#### Required fixes

None touches the Statement.

1. Proof, Size paragraph ("Then $\theta_M=2^{-\gamma n+o(n)}$") and card Description ("Then
   $\theta_M=2^{-\gamma n+o(n)}$"): write $\theta_M\le2^{-\gamma n+o(n)}$. Also "$m_{\ge1}=m_1$" in
   item 2 should read $m_{\ge1}\ge m_1$ unless $m_1$ is defined as the least $G_1$ dimension.
2. Proof, Size paragraph: add the one-group window case (one group with dimensions in
   $[m_1,L_1]$, $L_1\ge2r$, $L_1h(r/L_1)\le m_1-\gamma n$: term $\le2k2^{L_1h(r/L_1)}2^{\Lambda+6-m_1}
   \le2^{-\gamma n+o(n)}$), or restrict the Example (proof and Description) to lists that contain
   both types. As written, a list of type-$A$ products only is claimed but not covered by items 1-2.
3. Proof, Example, last bullet: "Neither [[S47581]] nor a single-window count covers this list"
   should say "at $r=n/30$" (S47581 covers it for $r\le0.0129n$).

#### Remarks (optional)

- The coordinator should check that the S47580 card's Statement matches the Theorem in
  `README.md#02-proof-peak-uncertainty` as I assumed (any $N\ge1$, arbitrary coefficients, flats of
  dimension $\ge d$). The padding in Step 1 needs nothing more; if the card had required nonzero
  coefficients, use $N=|G_{\ge i}|$ and monotonicity of $\Lambda$ instead.
- The $Z$-window margin in the Example is thin ($0.0918296n$ against $0.092n$). It is correct; a
  sentence giving $h(1/3)=\log_23-\frac23$ would let a reader check it at once.
- Step 3's first inequality could be stated as the union bound over $j\in G_i$ explicitly; the
  proof leaves it to "By the Lemma".
