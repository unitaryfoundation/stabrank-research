# Round 59, line 11: beyond the mod-4 wall (weight $\ge5$ vanishing)

Status: DONE. No gain law beyond the $2^{-r}$ scale; TG$'$, PBIL, CG not proved in any regime of the window. PROVED: (i) termwise data are weight-3 data: a term complete on a unit set is determined there by its slices at weights 1 and 3, so the weight-$\ge5$ vanishing can enter a proof only through legality of maps or the coefficient vector (S39020); (ii) weight-5 maps that are good for $W_m\otimes\Psi$ and annihilate or collapse $f_4\otimes\Psi$, a gain law $|T|-g\ge\frac19\sum2^{-r_t}-\frac{5|T|}m$ whose proof uses the weight-5 vanishing, and the barrier that kill counts through such maps stay at the $2^{-r}$ scale (S39021); (iii) a mass law in every stabilizer basis of $R$, whose per-fibre factor is 2 at weights $\le4$, $\iota_5\to\infty$ at weight 5 and $\lceil m/2\rceil$ with all weights; single-frame stalls force a sparse stabilizer basis for $\Psi$ (S39022); (iv) NORM-BASED, via S37700 and referee 08's R1: the relaxed step grows when $\chi(\Psi)\le r^{4/3-\eta}$, so at $j=1$ with cutoff $m^{3/4+\eta}$ (S39023). OPEN: CG$_\theta$, polynomial cutoff (S39024), weaker than CG, with CG$_\theta\Rightarrow$TG$'$ (S39025) and CG$\Rightarrow$CG$_\theta$ (S39026). Calibration as corrected by referee 08 (mod-4 wall = calibration, not obstruction).

## 0 Inputs read

Briefs `00-brief-wave2.md`, `00-brief.md`, `README.md`; `02-entangled-regime.md` in full; cards `cards-02/S38641`, `S38642`, `S38643`, `S38645`, `S38646`; `cards-05/S38761`; `08-referee-02.md` (still a skeleton, no verdicts); `09-imitation-rank.md` (skeleton only); round 58 `01-near-full-rigidity.md` in full and `08-referee-03.md` §0-§1.3; `01-linear-merge-law.md` §1.0-§2 (S38600-S38614); `ledger/TEMPLATE.md`. After the coordinator's update: `08-referee-02.md` in full (verdicts on S38640-S38647; R1 $\rho_r(m;\Psi)\ge\chi(W_r\otimes\Psi)$, R2 $\chi(f_4)=2$, R4 $\iota_5(m)\to\infty$; S38850, S38851 supersede S38641, S38643); `03-choice-of-decomposition.md` lines 1-40; round 57 `README.md` (S37700 as recorded there). No Bash, no code, no numerics beyond hand arithmetic, nothing 2-adic.

## 1 Claims

### 1.0 Setting, and the calibration after referee 08

Notation of line 02 §1.0 and S38642: $C$ a block of $m$ qubits, $R$ the rest, $W=W_m=\sum_i|e_i\rangle$, $E$ the units, $O$ the odd coset, $\Phi=W\otimes\Psi$, $g=\chi(\Psi)$; $T$ a finite set of stabilizer states with $\Theta=\sum_tc_tt$; $K=|T|$, $\Delta=K-g$. Per term: $P_t$, $S_t$, $n_t$, slices $t_x=\langle x|_Ct$, normal form $t_x=\kappa_ti^{a_t(x)}U_t|\tau_t(x)\rangle$ (S38330), $r_t$ its entanglement across $C|R$. For $i\in C$ and $L\subseteq C\setminus i$, $x(L)=e_i+\sum_{l\in L}(e_i+e_l)$; $|x(L)|=|L|$ ($|L|$ odd) or $|L|+1$ ($|L|$ even). By parity projection (S38850(a)) we may take every $P_t\subseteq O$. $\rho_r(m;\Psi)$ and $\iota_r(m)$ as in S38646. $f_4=\sum_{|x|\equiv1(4)}|x\rangle$.

**Calibration (coordinator's update, referee 08 §1.6-1.7; used, not re-proved).**
- $\chi(f_4)=2$ and $\chi(W_3\otimes\Psi)\le\chi(W_4\otimes\Psi)\le\chi(f_4\otimes\Psi)\le2\chi(\Psi)$ (R2). So growth under $f_4$ follows from growth under $W_3$ ($\lambda(3)>\frac12$ at $j=1$, open, predicted by S0339).
- (R1) $\rho_r(m;\Psi)\ge\chi(W_r\otimes\Psi)$ for $m\ge r$; hence capped TG$_3\Rightarrow$TG$_{r}\Rightarrow$CG$_r\Rightarrow$TG$'$.
- (R4) $\iota_5(m)\to\infty$ (Ramsey rate); $\iota_3=\iota_4=2$.
- RB (S38332) reads the vanishing at all weights (an explicit bra kills $f_4$ but not $W_m$).

So the mod-4 wall is a calibration: an argument that reads $\Phi$ only at weights $\le4$ proves CG$_4$, hence growth under $f_4$, which is open even at $j=1$ but not known false. The test for this line is therefore not "weight-$\le4$ arguments must fail" but: **what does the vanishing at weights $\ge5$ add, and through which channel can it enter a proof?** §1.1 answers the second question exactly; §1.2-1.4 quantify the first in each channel; §1.5 records the attempts at a gain law.

### 1.1 Termwise data are weight-3 data (S39020) — PROVED

**Lemma 1 (cube lemma).** Let $v\ne0$ be a vector on $R$, and for $l=1,2,3$ let $O_l,O'_l$ be scalar multiples of Pauli operators with $[O_l,O_k]=[O'_l,O'_k]=0$, and $b,b'\in\mathbb F_2^{\binom{[3]}2}$. Put $G(M)=(-1)^{B(M)}O_Mv$ and $G'(M)=(-1)^{B'(M)}O'_Mv$ for $M\subseteq[3]$ ($O_M=\prod_{l\in M}O_l$, $B(M)=\sum_{\{l,k\}\subseteq M}b_{lk}$). If $G(M)=G'(M)$ for all $|M|\le2$, then $G([3])=G'([3])$.

*Proof.* From $M=\{l\}$: $O'_lv=O_lv$, so $g_l:=O_l^{-1}O'_l$ is a scalar times a Pauli with $g_lv=v$, and $O'_l=O_lg_l$. For $l\ne k$ write $g_lO_k=\varepsilon_{lk}O_kg_l$, $\varepsilon_{lk}=\pm1$. From $M=\{l,k\}$, $l<k$: $O'_lO'_kv=O_lg_lO_kg_kv=\varepsilon_{lk}O_lO_kv$, and $O_lO_kv\ne0$, so $(-1)^{b'_{lk}}\varepsilon_{lk}=(-1)^{b_{lk}}$. Then
$$O'_1O'_2O'_3v=O_1g_1O_2g_2O_3g_3v=\varepsilon_{23}\,O_1g_1O_2O_3v=\varepsilon_{12}\varepsilon_{13}\varepsilon_{23}\,O_1O_2O_3v,$$
so $G'([3])=(-1)^{\sum b'_{lk}}\prod\varepsilon_{lk}\,O_{[3]}v=(-1)^{\sum b_{lk}}O_{[3]}v=G([3])$. $\square$

**Theorem 2 (termwise weight-3 determinacy).** Let $t,t'$ be stabilizer states on $C\cup R$ with $P_t,P_{t'}\subseteq O$, $I\subseteq S_t\cap S_{t'}$ and $i\in I$. If $t_x=t'_x$ for the $1+(|I|-1)+\binom{|I|-1}2$ points $x\in\{e_i\}\cup\{e_l\}_{l\in I\setminus i}\cup\{e_i+e_l+e_k\}_{l\ne k\in I\setminus i}$ (weights 1 and 3), then $R_It=R_It'$, i.e. $t_x=t'_x$ for every $x\in O_I$.

*Proof.* By S38642 (with $L_0=I\setminus i$), $t_{x(L)}=(-1)^{B_t(L)}O^t_L\,t_{e_i}$ with commuting $O^t_l=i^{\lambda_l}Q_l$, and the same for $t'$ with the same base vector $u=t_{e_i}=t'_{e_i}$. The listed points are the $x(L)$ with $|L|\le2$, and $\{x(L):L\subseteq I\setminus i\}=O_I$. Induction on $|L|$: for $|L|\ge3$ pick $l_1,l_2,l_3\in L$, $L'=L\setminus\{l_1,l_2,l_3\}$, $v=t_{x(L')}=t'_{x(L')}$ (induction; $v\ne0$ since $x(L')\in P_t$). For $M\subseteq\{l_1,l_2,l_3\}$, $t_{x(L'\cup M)}=(-1)^{B_t(M)}\prod_{l\in M}\big((-1)^{\beta_l}O^t_l\big)v$ with $\beta_l=\sum_{k\in L'}b^t_{lk}$, and likewise for $t'$. These are cube representations as in Lemma 1, equal at $|M|\le2$ by induction, hence equal at $M=\{l_1,l_2,l_3\}$. $\square$

**Corollary 3 (the three channels).** Let $T$ be a decomposition of $\Theta$ and $I\subseteq C$ with $I\subseteq S_t$ for all $t$ in a subfamily $T_I$. For every linear map $F$ with $F=F\circ R_I$, the vectors $Ft$ ($t\in T_I$) are functions of the weight-$\le3$ slices of $t$ on $I$. Hence kill sets, merges, the dimension of $\mathrm{span}\{Ft\}$, the entanglement of $R_It$ across $I|R$, frames and twist classes on $T_I$ are determined by weight-$\le3$ data. The vanishing of $\Phi$ at weights $\ge5$ can enter an argument only through
- **(A) legality**: which admissible maps $F$ are rank-preserving for $\Phi$ (e.g. $F\Phi=\Psi$ versus $F(f_4\otimes\Psi)=0$), and
- **(B) the coefficient channel**: which vectors $c$ (equivalently, which stabilizer spans) satisfy $\sum_tc_tt_x=W(x)\Psi$ at $|x|\ge5$. Here each $t_x$ with $|x|\ge5$ is the *multiplicative extension* $(-1)^{B_t(L)}O^t_Lt_{e_i}$ of the term's weight-$\le3$ data, so the weight-5 identity on a 5-set is a degree-4 consistency condition on those data, linear in $c$.

*Proof.* Theorem 2, and $F$ factors through $R_I$. $\square$

**Reading.** (1) Every *termwise* consequence of a stall that round 58 and wave 1 found (near-fullness, entanglement $r_t$, twist incoherence, unkillability of fully twisted terms) is a statement about weight-$\le3$ data; this is why all of them hold verbatim for $\rho_3$-families. (2) A stall span $V=\mathrm{span}\,T$ is determined (on the complete part) by weight-$\le3$ data; the W-specific information is *whether $\Phi\in V$*, not anything about $V$'s generators. (3) For near-full terms Theorem 2 applies on a uniform $l$-set $I$ to all but $l\Delta$ terms in expectation (S38850(c)). (4) Theorem 2 is sharp in the weight: the weight-1 slices alone do not determine $t$ (a CZ network $\mathrm{diag}(-1)^{x_ax_b}$ on $C$ changes $t$ and fixes all unit slices).

### 1.2 Weight 5 as legality of maps (S39021) — PROVED

**Lemma 4 (maps that see weight 5).** Let $I=\{i,l_1,\dots,l_4\}\subseteq C$, $1_I=\sum_{a\in I}e_a$ (weight 5), $Q$ a Pauli on $R$, $a\ne b\in C$. The following are admissible:
- (a) $D_{I,Q}=\langle e_i|\otimes I-\langle1_I|\otimes Q$ (S38250 with $x=1_I$, $\alpha=-1$): $D_{I,Q}\Phi=\Psi$, $D_{I,Q}(f_4\otimes\Psi)=(I-Q)\Psi$, which is $0$ for $Q=I$.
- (b) The product bra $F_\zeta$ of S38642 on the hull $O_I$ with $(\zeta_{l_1},\dots,\zeta_{l_4})=(i,-i,1,-1)$ and $\zeta_l=0$ for $l\notin I$: $F_\zeta\Phi=(1+\sum\zeta)\Psi=\Psi$ and $F_\zeta(f_4\otimes\Psi)=(1+\sum\zeta+\prod\zeta)\Psi=0$.
- (c) The fold $N^\pm_{ab}=(\langle00|\pm\langle11|)_{ab}\otimes I$: $N^\pm_{ab}(W_m\otimes\Psi)=W_{m-2}\otimes\Psi$, while $N^+_{ab}f_4=\sum_{|y|\ {\rm odd}}|y\rangle$ and $N^-_{ab}f_4=-i\sum_{|y|\ {\rm odd}}i^{|y|}|y\rangle$ are stabilizer states, so $\chi(N^\pm_{ab}(f_4\otimes\Psi))=g$.

*Proof.* (a) Lemma C(ii) of S38250 ($|1_I|\ge2$, $W(1_I)=0$); $f_4(1_I)=f_4(e_i)=1$. (b) On $O_I$ in the coordinates $y=1_L$ ($L\subseteq\{l_1..l_4\}$), $f_4(x(L))=[|L|\in\{0,1,4\}]$ (weights $1,1,3,3,5$ for $|L|=0,\dots,4$), so its generating polynomial is $1+\sum z_l+z_{l_1}z_{l_2}z_{l_3}z_{l_4}$; $\sum\zeta=0$, $\prod\zeta=i(-i)(1)(-1)=-1$. (c) $\langle00|_{ab}W_m=W_{m-2}$, $\langle11|_{ab}W_m=0$ (weight $\ge2$); $\langle00|_{ab}f_4=\sum_{|y|\equiv1}|y\rangle$, $\langle11|_{ab}f_4=\sum_{|y|\equiv3}|y\rangle$ (mod 4). $\square$

So the vanishing at weight 5 makes legal a supply of maps that separate $W$ from its rank-2 imitator; (c) shows that folding (which reads weights $w$ and $w+2$ together) keeps a W state while collapsing $f_4$ to a stabilizer state. RB's witness bra (referee 08 §1.6) is a fourth example.

**Proposition 5 (a gain law whose proof uses the weight-5 vanishing).** For every spanning set $T$ of $W_m\otimes\Psi$ ($c_t$ arbitrary) and $m\ge16$:
$$|T|-\chi(\Psi)\ \ge\ \tfrac19\sum_{t\in T}2^{-r_t}-\tfrac{5|T|}m .$$
*Proof.* Average Lemma C(i) (every map below kills $\le\Delta$ terms) over: with probability $\frac59$, $\langle e_i|$, $i$ uniform; with probability $\frac49$, $F_{i,1_I,I,\alpha}=\langle e_i|+\alpha\langle1_I|$ with $(i,l_1,..,l_4)$ a uniform ordered 5-tuple of distinct indices and $\alpha\in\{\pm1,\pm i\}$ uniform (all four are good: $F\Phi=\Psi$). If $I\subseteq S_t$, then $1_I\in P_t$ and $\tau_t(1_I)+\tau_t(e_i)=\sum_{s=1}^4\tau_t(e_{l_s})$ ($\tau_t$ affine, $1_I$ an odd affine combination), so by S38250(iii) exactly one $\alpha$ kills $t$ when $\sum_s\tau_t(e_{l_s})=0$, i.e. when the four unit twists sum to zero in the translation space $D_t$ of $\tau_t(P_t)$, $|D_t|=2^{r_t}$. Given $I\subseteq S_t$ the $l_s$ are a uniform ordered distinct 4-tuple from $N=n_t-1$ indices; zero-sum 4-tuples with repetition number $\ge N^42^{-r_t}$ (Fourier on $D_t$), those with a repeated index $\le6N^3$, so the conditional probability is $\ge2^{-r_t}-\frac6N$. With $\nu_t=n_t/m$, $\frac{(n_t)_5}{(m)_5}\ge(\nu_t-\frac4m)^5\ge\nu_t^5-\frac{20}m$ and $\frac{(n_t)_5}{(m)_5}\cdot\frac6{n_t-1}\le\frac{19}m$ ($m\ge16$):
$$\Pr[t\ \text{killed}]\ \ge\ \tfrac59(1-\nu_t)+\tfrac19\,2^{-r_t}\nu_t^5-\tfrac{39}{9m}\ \ge\ \tfrac19\,2^{-r_t}-\tfrac5m,$$
since $h(\nu)=\frac59(1-\nu)+\frac192^{-r}\nu^5$ has $h'=\frac59(2^{-r}\nu^4-1)\le0$ on $[0,1]$ (for $n_t\le4$ the first summand alone is $\ge\frac59(1-\frac4m)\ge\frac19$). Sum over $t$. $\square$

**Proposition 6 (channel A through kill counts stays at the $2^{-r}$ scale).**
- (i) The S38253 family $\{t_\pi\}_{\pi\in\Pi}$ ($t_\pi=\sum_x|x\rangle|\pi x\rangle|0\rangle$, $\pi\in GL_m(\mathbb F_2)$) meets every kill inequality of the maps of Lemma 4 and Proposition 5: $F_\zeta t_\pi=\sum_{x\in O_I}\bar\phi_\zeta(x)|\pi x\rangle|0\rangle\ne0$ and $N^\pm_{ab}t_\pi=\sum_y|y\rangle(|\pi(y,00)\rangle\pm|\pi(y,11)\rangle)|0\rangle\ne0$ (distinct basis vectors, $\pi$ injective), and $D_{I,Q}$, $F_{i,1_I,Q,\alpha}$ kill at most $\max_{v\ne0,w}|\{\pi:\pi v=w\}|$ members (S38253(ii) holds for every $|x|\ge2$).
- (ii) For any distribution of bras on $C$ fixed before $T$ (W-specific or not), S38334 and S38605(d) bound the expected kernel by $K2^{-r}$ on slice-independent families.

So reading weight 5 through legality reproduces the $2^{-r}$ law (Proposition 5, constant $\frac19$ versus $\frac17$ in S38252, which needs only weight 3). The barrier families violate the vanishing (S38851), so (i) limits the *method*: the weight-$\ge5$ input must act through merges and higher dependences of the linear kernel law (S38820), or through channel B.

### 1.3 Mass law in every stabilizer basis of $R$ (S39022) — PROVED

For a Clifford $U$ on $R$ (basis $\{U|\lambda\rangle\}$) and a vector $v$ on $C\cup R$ put $s_U(v)=|\{\lambda:(I_C\otimes\langle\lambda|U^\dagger)v\ne0\}|$, the support of the $R$-marginal of $v$ in that basis, and $\beta_U(\Psi)=s_U(\Psi)$, $\beta(\Psi)=\min_U\beta_U(\Psi)$ (the *basis rank*; $\chi(\Psi)\le\beta(\Psi)$).

**Theorem 7.** Let $T$ be a finite set of stabilizer states on $C\cup R$ whose span contains $\Theta$ with $\langle x|_C\Theta=W_m(x)\Psi$ for all $|x|\le r$ ($r=m$: a decomposition of $W_m\otimes\Psi$).
- (a) For every Clifford $U$ on $R$: $\sum_{t\in T}s_U(t)\ \ge\ \iota_r(m)\,\beta_U(\Psi)$; for $r=m$ the factor is $\chi(W_m)=\lceil m/2\rceil$.
- (b) $s_U(t)\ge2^{r_t}$, with equality iff the $R$-slice space $Y_t$ is spanned by basis vectors $U|\lambda\rangle$. If every nonzero slice of every term is a multiple of a basis vector (single frame, S38851), equality holds for all $t$, and also $|T|\ge\beta_U(\Psi)$, using only the weight-1 identity at one unit.
- (c) Hence at a stall ($|T|<(1+\delta)\chi(\Psi)$, $r=m$) the mean of $s_U(t)$ exceeds $\frac{\lceil m/2\rceil}{1+\delta}\cdot\frac{\beta_U(\Psi)}{\chi(\Psi)}\ge\frac m{2(1+\delta)}$ in **every** stabilizer basis of $R$; and a single-frame stall forces $\beta(\Psi)<(1+\delta)\chi(\Psi)$, a property of $\Psi$ alone.

*Proof.* (a) Write $\Theta=\sum_ta_tt$. For $\lambda$ with $\psi_\lambda=\langle\lambda|U^\dagger\Psi\rangle\ne0$, the vectors $u_{t,\lambda}=(I\otimes\langle\lambda|U^\dagger)t$ are stabilizer states on $C$ or $0$ (contraction with a stabilizer bra), and $\sum_ta_tu_{t,\lambda}$ agrees with $\psi_\lambda W_m$ on $|x|\le r$. So at least $\iota_r(m)$ of them are nonzero. Double count the pairs $(t,\lambda)$ with $u_{t,\lambda}\ne0$. (b) The marginal of $t$ is $Y_t$, of dimension $2^{r_t}$; a subspace of dimension $d$ is not contained in the span of fewer than $d$ basis vectors. Single frame: each unit slice $t_{e_i}$ is a multiple of one basis vector, and $\Psi=\sum_ta_tt_{e_i}$, so $\beta_U(\Psi)\le|T^{(i)}|\le|T|$. (c) Rearrange. $\square$

**Calibration.**
- $T\otimes T=t_1+\omega t_2$ ($t_1=|00\rangle+i|11\rangle$, $t_2=|01\rangle+|10\rangle$, $U=I$): $s(t_1)+s(t_2)=4=\chi(T)\beta(T)$, tight, as for any absorbing magic skeleton: the factor there is $\chi(T)=2$, not something growing.
- With only weights $\le4$ the factor in (a) is $\iota_4(m)=2$ (R2, R3: $f_4$); with weights $\le5$ it is $\iota_5(m)\to\infty$ (R4, Ramsey rate); with all weights it is $\lceil m/2\rceil$. **This is the one place where I can quantify what the weight-$\ge5$ vanishing adds as linear relations (channel B): the per-fibre factor jumps from the constant 2 to an unbounded function exactly at weight 5.**
- S38851(c) is the single-frame case $s_U(t)=2^{r_t}$, $\beta_U\ge\chi$.

**Reading.** (1) Theorem 7 forces every stall to be "misaligned" with every stabilizer basis of $R$: mean $R$-support $\gtrsim m/2$. RB and S38252 force only mean Schmidt rank $\gtrsim1/\delta$; (a) is stronger in this sense, but $s_U(t)$ can be large through frame misalignment instead of entanglement, so (a) is no contradiction with a stall. (2) Single-frame stalls reduce to a statement about $\Psi$ alone: $W_m^{\otimes j}$ would need a stabilizer basis in which it has fewer than $(1+\delta)\chi$ nonzero coordinates. A unit vector $\Psi$ has $\beta_U(\Psi)\ge1/F_U(\Psi)$, $F_U$ the largest squared overlap with a basis vector, so single-frame stalls need stabilizer fidelity $F(W_m^{\otimes j})>\frac1{(1+\delta)r_j}$; whether that fails is a large-$m$ scalar question (line 12). (3) In the tower, $\beta_I(W_m^{\otimes j})=m^j\gg r_j$, so the computational basis is far from aligned; (a) is informative only for bases in which $\Psi$ is sparse.

### 1.4 Where the weight-local target is already known (S39023) — PROVED, NORM-BASED

**Corollary 8.** Assume S37700 as recorded (round 57 README: $\chi(\Psi\otimes W_l)\ge(l^2\chi(\Psi))^{2/5-o(1)}$ for every $\Psi$, $o(1)\to0$ as $l\to\infty$; refereed twice, NORM-BASED). For every $\eta>0$ there is $r_\eta$ such that for all $r\ge r_\eta$, all $m\ge r$ and all $\Psi\ne0$ with $\chi(\Psi)\le r^{4/3-\eta}$:
$$\rho_r(m;\Psi)\ \ge\ \chi(W_r\otimes\Psi)\ \ge\ 2\chi(\Psi).$$
In particular, at $j=1$: $\rho_r(m;W_m)\ge2\lceil m/2\rceil$ for every $r\ge m^{3/4+\eta}$ and $m$ large; and CG$_r$ holds at every step with $r_j\le r^{4/3-\eta}$.

*Proof.* R1 (referee 08 §1.7) gives the first inequality. For the second, $(r^2g)^{2/5-o(1)}/g=r^{4/5-2o(1)}g^{-3/5-o(1)}\ge r^{\frac35\eta-O(o(1))}\to\infty$ when $g\le r^{4/3-\eta}$. At $j=1$, $\lceil m/2\rceil\le r^{4/3-\eta'}$ once $r\ge m^{3/4+\eta}$ with $\eta'$ small. $\square$

**Reading.** (1) This answers S38646 check (8) in the only form available now: the relaxed rank at $j=1$ grows already when the identities are kept only up to weight $m^{3/4+\eta}$; fixed $r_0$ at $j=1$ is $\lambda(r_0)>\frac12$ (referee 08), open. (2) Inside the window ($r_j\ge m^{4/3}$) Corollary 8 needs $r\ge m$, i.e. nothing beyond S37700 itself. (3) The descent of S37700 uses the vanishing on all of $Y_C$ (round 57, referee 05); through R1 it needs only weights $\le r$ because it is applied to a sub-block of size $r$. So **with present tools a cutoff $r=m^{\theta}$, $\theta<1$, lowers the reachable rank from $m^{4/3}$ to $m^{4\theta/3}$**.

### 1.5 The coefficient channel: attempted gain laws and where they stop (SKETCH)

**(α) Moments and the mod-4 wall.** For a complete term with $b^t=0$, diagonalizing the commuting $O^t_l$ splits $G_t(z)=\prod_l(I+z_lO^t_l)s_t$ into $2^{r_t}$ pieces $\prod_l(1+\omega_lz_l)\,w_{t,k}$, $\omega\in\{\pm1,\pm i\}^{L_0}$, whose sign patterns form a coset of a binary code of dimension $r_t$ (the joint eigencharacters of the $Q^t_l$). The W identity says that the vector-valued measure $\mu=\sum_{t,k}w_{t,k}\delta_{\omega_{t,k}}$ has multilinear moments $\sum\omega^Lw=[|L|\le1]\Psi$. Pieces with $\omega$ constant across $l$ have moments depending on $|L|\bmod4$; $|L|=4$ (weight 5) is the first moment that $W$ fixes to $0$ and such pieces cannot distinguish from $|L|=0$. This is the moment form of the wall and of R4: the W-specific content of weight 5 is that the *pieces cannot be symmetric on 5-sets*, which Ramsey turns into an unbounded per-fibre count (Theorem 7(a) with $\iota_5$).

**(β) Turning the per-fibre count into growth.** Theorem 7(a) gives growth only if some basis $U$ has $\frac1K\sum_ts_U(t)$ bounded while $\beta_U(\Psi)\approx\chi(\Psi)$. At a stall the mean $s_U(t)$ is $\gtrsim m/2$ in every basis anyway (Theorem 7(c)), and twisted terms provide this for free: the counting is consistent with stalls. I found no inequality that bounds $\sum_ts_U(t)$ from above by $O(K)$ for some $U$; for incoherent multi-frame stalls none can be expected from termwise data, by Corollary 3.

**(γ) Single frame, exact cover.** In a single-frame stall each unit's fibre map $t\mapsto\tau_t(e_i)$ is a bijection onto $\mathrm{supp}\,\psi$ up to $\Delta$ exceptions (Theorem 7(b) with $\beta_U\le K<(1+\delta)g$), so every fibre decomposes $\psi_\lambda W_m$ with each unit covered by one piece, the pieces of a term being the parallel cosets of $\ker\tau_t$. Weight-5 points enter when a piece meets 5 units or when cancellation at a weight-3 point uses pieces through other units (then their hull contains weight-5 points). I could not derive a contradiction: fully twisted terms ($\ker\tau_t=0$, point pieces) meet every count, and the remaining constraints are the coefficient identities themselves.

**(δ) Norm channel (NORM-BASED, SKETCH).** A near-full term has $\|t\|^2=|P_t|\,|\kappa_t|^2\ge2^{n_t-1}|\kappa_t|^2$ but unit mass $n_t|\kappa_t|^2$, so a decomposition of $W_m\otimes\Psi$ whose unit slices are carried by near-full terms has coefficient mass $\sum|c_t|^2\|t\|^2\gtrsim2^{(1-\eta)m}\|\Phi\|^2/(mK)$ (Cauchy–Schwarz at one unit), up to the part of $\Psi$ carried by the $\le\Delta/\eta$ non-near-full terms. $T\otimes T$ has no cancellation and $f_4$ only a constant factor, so exponential cancellation is a genuinely W-specific, all-weights feature of stalls. Turning it into a rank bound is the Gram-conditioning problem of round 7 (no target-independent bound), which is line 12's territory.

**Outcome.** No gain law that uses weight $\ge5$ beyond the $2^{-r}$ scale was found. What is proved: weight $\ge5$ cannot act through termwise data (Corollary 3); through legality and kill counts it reproduces the $2^{-r}$ law and no more (Propositions 5, 6); through linear relations it raises the per-fibre factor of the mass law from 2 to $\iota_5\to\infty$ to $\lceil m/2\rceil$ (Theorem 7), which a stall absorbs by misalignment; through a sub-block it gives the weight-local growth of Corollary 8, below the window only.

## 2 Obstruction

**What a proof must do (from §1).** The weight-$\ge5$ vanishing enters only through legality (A) or the coefficient channel (B) (Corollary 3). In (A), kill counts give the $2^{-r}$ law and no more (Propositions 5, 6), so (A) must act through merges and higher dependences of the kernel law S38820 under W-specific maps (Lemma 4, RB's bras). In (B) it raises the per-fibre factor of the mass law (Theorem 7), which stalls absorb by misalignment. Either way the statement to prove is a rank statement in which only the identities up to some weight are kept, and the natural cutoff is polynomial in $m$: fixed cutoffs are CG (S38646), which at $j=1$ is the open $\lambda(r_0)>\frac12$, while Corollary 8 already handles cutoff $m^{3/4+\eta}$ at $j=1$.

**Conjecture CG$_\theta$ (polynomial cutoff, S39024).** There are $\theta\in(0,1)$, $\delta>0$, $\epsilon\in(0,1]$ and $m_0$ such that for all $m\ge m_0$ and $1\le j\le\frac{3\log_2m}{\log_2(1+\delta)}$:
$$\rho_{\lceil m^\theta\rceil}(m;W_m^{\otimes j})\ \ge\ \min\{(1+\delta)\chi(W_m^{\otimes j}),\ m^{2+\epsilon}\}.$$

**Reduction (PROVED; (ii) is S39025, (i) is S39026, (iii) is recorded in both).** (i) CG (S38646) with constants $(\delta,\epsilon,m_0,r_0)$ implies CG$_\theta$ for every $\theta\in(0,1)$, with $(\delta,\epsilon,\max\{m_0,\lceil r_0^{1/\theta}\rceil\})$. (ii) CG$_\theta$ implies TG$'$ (S38190) with the same $\delta,\epsilon,m_0$, hence S0023 (S38191). (iii) Capped growth under a block of size $\lceil m^\theta\rceil$, $\chi(W_{\lceil m^\theta\rceil}\otimes W_m^{\otimes j})\ge\min\{(1+\delta)\chi(W_m^{\otimes j}),m^{2+\epsilon}\}$ on the same range, implies CG$_\theta$.
*Proof.* (i) $\rho_r$ is nondecreasing in $r$, and $\lceil m^\theta\rceil\ge r_0$ for $m\ge r_0^{1/\theta}$. (ii) $\rho_{\lceil m^\theta\rceil}(m;\Psi)\le\rho_m(m;\Psi)=\chi(W_m\otimes\Psi)$, and $\chi(W_m\otimes W_m^{\otimes j})=\chi(W_m^{\otimes(j+1)})$. (iii) R1: $\rho_r(m;\Psi)\ge\chi(W_r\otimes\Psi)$ for $r\le m$. $\square$

**Restatement checks.**
1. *Not TG$'$ in disguise.* It drops every identity at weights $>m^\theta$; it implies TG$'$ (ii), and no converse is known. It is a rank bound for a relaxed rank, not a witness: no map, kernel or decomposition is asked for, so wave 1's item 1 does not apply.
2. *Weaker than CG* (i): it does not ask that boundedly many weights suffice. *Stronger than TG$'$*, and implied by capped TG$_{\lceil m^\theta\rceil}$ (iii), hence by capped TG$_3$ (referee 08 §1.7: $\chi(W_l\otimes\Psi)$ is nondecreasing in $l$).
3. *Imitation.* $\iota_{\lceil m^\theta\rceil}(m)\ge\lceil m^\theta/2\rceil\to\infty$ (R3), so no bounded-rank state agrees with $W_m$ on the kept weights; S38646's old check (7) does not arise.
4. *$f_4$ calibration.* $f_4$ is not an $\lceil m^\theta\rceil$-imitator once $m^\theta\ge5$. A weight-$\le4$ argument proves CG$_4$, which implies CG$_\theta$, and must also prove $f_4$-growth (open, implied by $\lambda(3)>\frac12$): allowed, not excluded.
5. *$T$ calibration.* The analogue for a magic block $T^{\otimes b}$ with identities kept up to weight $b^\theta$ contains the $T$-analogue of TG$'$ (circular, S38190 check) and is false for small blocks ($\chi(T\otimes T)=\chi(T)$); CG$_\theta$ uses the tower of $W$.
6. *Known part.* By Corollary 8 (NORM-BASED) the inequality holds at every step with $r_j\le m^{\frac43\theta-\eta}$; for $\theta>\frac34$ this includes $j=1$. The window $r_j\in[m^{4/3},m^{2+\epsilon})$ is open for every $\theta<1$.
7. *Uniformity.* A version for all $\Psi$ without the cap would give TG for all $\Psi$, hence exponential bounds for $T$ (S38190 check (5)); CG$_\theta$ keeps the tower and the cap.
8. *Against the barriers.* S38253's families violate the vanishing at weight 3 (S38851), so they are not $\rho_r$-families for $r\ge3$; S38414's block-permutation instance fails weight 3 under S38644's conditions; neither is a counterexample.

**What is still missing, precisely.** A mechanism that turns the coefficient-channel constraints at weights $5,\dots,m^\theta$ (each a degree-$\le m^\theta$ consistency condition on the weight-$\le3$ data of the terms, Corollary 3) into a rank lower bound for incoherently twisted, multi-frame spanning sets in the window. All proved tools act either termwise (weight 3), through kills ($2^{-r}$), through per-fibre counts that misalignment absorbs, or through one sub-block (Corollary 8, below the window).

## Hand-back

Line 11 (beyond the mod-4 wall), file `attacks/round59-bk-star/11-weight-five.md`. No gain law beyond the $2^{-r}$ scale was found. TG$'$, PBIL and CG are not proved in any regime of the window. The coordinator's correction is absorbed: the wall is a calibration (weight-$\le4$ arguments must also prove $f_4$-growth, which follows from $W_3$-growth). Referee 08's R1, R2, R4 are used and not re-carded.
- PROVED (S39020): termwise data are weight-3 data. A term complete on a unit set $I$ is determined on the hull $O_I$ by its slices at the units and at the weight-3 points through one unit (cube lemma). So kills, merges, entanglement, frames and twists are weight-3 data. The weight-$\ge5$ vanishing can enter a proof only through (A) legality of maps or (B) the coefficient vector, i.e. which spans contain $\Phi$.
- PROVED (S39021):
  - explicit weight-5 maps that are good for $W_m\otimes\Psi$ and annihilate or collapse $f_4\otimes\Psi$: $\langle e_i|-\langle1_I|$, a product bra on a 5-hull, and folds $\langle00|\pm\langle11|$;
  - a gain law $|T|-g\ge\frac19\sum_t2^{-r_t}-\frac{5|T|}m$ whose proof uses the weight-5 vanishing; the conclusion is not new (S38252 gives $\frac17$);
  - barrier: kill counts through such maps stay at the $2^{-r}$ scale (S38253 family, S38334).
- PROVED (S39022): mass law in every stabilizer basis $U$ of $R$, $\sum_ts_U(t)\ge\iota_r(m)\,s_U(\Psi)$.
  - The per-fibre factor is $2$ at weights $\le4$, $\iota_5\to\infty$ at weight 5, and $\lceil m/2\rceil$ with all weights. This is the one quantified gain from weight 5 as linear relations. Stalls absorb it by frame misalignment.
  - A single-frame stall forces $\min_Us_U(\Psi)<(1+\delta)\chi(\Psi)$, a property of $\Psi$ alone.
- PROVED, NORM-BASED (S39023): via S37700 and R1, $\rho_r(m;\Psi)\ge2\chi(\Psi)$ when $\chi(\Psi)\le r^{4/3-\eta}$. So at $j=1$ the relaxed step grows with cutoff $m^{3/4+\eta}$; inside the window this gives nothing.
- SKETCH (§1.5): moment form of the wall; exact-cover analysis of single-frame stalls; exponential coefficient cancellation is W-specific but meets round 7's Gram barrier (line 12).
- OPEN (S39024, Conj CG$_\theta$): the relaxed step with identities kept up to weight $m^\theta$, $\theta<1$, still grows in the window. Restatement-checked: weaker than CG; implies TG$'$; not a witness target; $\iota\to\infty$; $f_4$ and $T$ calibrations pass; the known part lies below the window.
- PROVED reductions: S39025 (CG$_\theta\Rightarrow$TG$'\Rightarrow$S0023); S39026 (CG$\Rightarrow$CG$_\theta$). Capped TG$_{\lceil m^\theta\rceil}\Rightarrow$CG$_\theta$ by R1.

Cards in `attacks/round59-bk-star/cards-11/`:
- `S39020-termwise-weight-3-determinacy-a-term-complete-on-a-unit-set-is-determined-by-its-slices-at-weights-1-and-3.md`
- `S39021-weight-5-legality-maps-separating-W-from-f4-a-one-ninth-gain-law-and-why-kill-counts-stay-at-the-2-to-minus-r-scale.md`
- `S39022-mass-law-in-every-stabilizer-basis-of-R-sum-of-R-marginal-supports-is-at-least-iota-r-times-the-basis-support-of-Psi.md`
- `S39023-weight-local-growth-from-the-product-descent-relaxed-rank-with-cutoff-r-grows-when-chi-Psi-is-below-r-to-the-four-thirds.md`
- `S39024-Conj-CG-theta-relaxed-W-tower-step-with-identities-kept-up-to-weight-m-to-the-theta-grows.md`
- `S39025-CG-theta-implies-TG-prime.md`, `S39026-CG-implies-CG-theta-for-every-theta.md`

Ids S39027-S39059 unused.
