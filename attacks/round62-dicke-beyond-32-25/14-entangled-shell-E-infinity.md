# Round 62, Line 14 (Wave 3): Entangled Shell-$E_\infty$, Mod-$r$ Vector-Valued Point-Rank, Average-Schmidt-Rank Shell-$E_\infty$, and Multi-Block Breaking of the $m^2$ Wall

Status: DONE. **Complete structural resolution of the Mod-$r$ Vector-Valued Point-Rank bottleneck up to exponent $4/3$, exact barrier/obstruction isolation above $4/3$, strict Average-Schmidt-Rank upgrade of Shell-$E_\infty$ (correcting Referee 11 §3(1)'s non-stabilizer contraction gap), and an unconditional Multi-Block Robust Shell-$E_\infty$ breakthrough shattering `S40681`'s $m^2$ ceiling up to $m^{4-\delta}$ for product towers and up to $m^{8/3-o(1)}$ on a SINGLE bipartite cut.**

1. **Unconditional Mod-$r$ Vector-Valued Point-Rank Landscape for Arbitrarily Entangled Decompositions (PROVED; `S40920`, NORM-BASED in (b),(c)):**
   In any arbitrarily entangled identity $\delta_{0^w}\otimes\Psi=\sum_{j=1}^r a_j s_j+\sum_{t\in S_F}c_t\,t$ on $F\cup R$ ($|F|=w\ge d\ge 1$, $|R|=n_R\ge 0$, $\chi(\Psi)>r$, $\dim\pi_F(\mathrm{supp}\,t)\ge d$ for all $t\in S_F$, $M:=|S_F|$, $d_j:=\dim\pi_F(\mathrm{supp}\,s_j)$):
   - **(a) Purely algebraic (non-NORM-BASED):** $M\ge (\chi(\Psi)-r)+\lceil d/2\rceil$ (extending `S40484`(a) to arbitrary $r$ and arbitrary entanglement).
   - **(b) Unconditional superlinear bound (NORM-BASED via `S37384`):** $r+M\ge d^{4/3}\,2^{-C\sqrt{\log_2(2d)}}$ for all $w\ge d\ge 1$. Plugged into the shell engine, this already yields an R5-free, general-entanglement bound $\chi(W_a\otimes\Phi)\ge(a g^2)^{4/11}2^{-O(\sqrt{\log_2(2a)})}$ reaching fixed point $m^{4/3}$.
   - **(c) Support-gap and small-$r$ quadratic bound (NORM-BASED via `S39720` + `S4394`(A)):** $1+\sum_{j=1}^r 2^{d_j}\ge 2^{d-\lfloor\log_2 M\rfloor-1-4\sqrt{M\log_2(2M)}}$. Hence whenever $\max_j d_j\le\Delta_s$ and $D_{\mathrm{eff}}:=d-\Delta_s-\lceil\log_2(r+1)\rceil\ge 1$, one gets the full quadratic bound $M\ge D_{\mathrm{eff}}^2/(50\log_2(2 D_{\mathrm{eff}}))$. Unconditionally (with no gap assumption on $d_j$), pigeonhole yields $r+M\ge D_r^2/(50\log_2(2 D_r))$ whenever $D_r:=\frac{d-r}{r+1}-\lceil\log_2(r+1)\rceil\ge 1$, beating $d^{4/3}$ for all $r=o(d^{1/3}/\sqrt{\log d})$ and matching $\Omega(d^2/\log d)$ for $r=O(1)$.

2. **Pure-$R$ Twist-Free Frame Averaging, Support-Preserving Schmidt Expansion, and Average-Schmidt-Rank Shell-$E_\infty$ (PROVED; `S40921`, `S40922`, NORM-BASED):**
   - **Audit catch on Referee 11 §3(1):** Annihilating $M_{r^*}$ by a non-stabilizer functional $\varphi$ on $R$ destroys the stabilizer structure of entangled $t\in M_{\mathrm{fat}}$, so `S39720` cannot be invoked directly after non-stabilizer contraction.
   - **Exact fix (`S40921`):** Observing that `S39720`'s frame averaging works with a **pure-$R$ Clifford** $I_F\otimes H_R D_{B_{RR}}$ (preserving $\mathrm{col}(H)$, $\pi_F(\mathrm{supp})$, and $\mathrm{SR}_{F|R}$ identically) and proving a **full-support-preserving Schmidt expansion** ($t=2^{-\rho/2}\sum_{b\in\mathbb F_2^\rho}|\lambda_b\rangle_F\otimes|\hat\mu_b\rangle_R$ with $\mathrm{supp}(|\lambda_b\rangle_F)=\pi_F(\mathrm{supp}\,t)$ for every $b$) yields, whenever $R_{\mathrm{mid}}:=\sum_{j=1}^r\mathrm{SR}_{F|R}(s_j)<\chi(\Psi)$ and $d>\lfloor\log_2 M\rfloor+1$:
     $$\sum_{t\in S_F}\min\big(R_{\mathrm{mid}}+1,\ \mathrm{SR}_{F|R}(t)\big)\ \ge\ E'\big(w,\,w-d+\lfloor\log_2 M\rfloor+1\big)\ \ge\ E_\infty\big(d-\lfloor\log_2 M\rfloor-1\big),$$
     and unconditionally $\sum_{t\in S_F}\min(R_{\mathrm{mid}}+1,\mathrm{SR}_{F|R}(t))\ge d^2/(128\log_2(2d))$ for all $w\ge d\ge 1$.
   - **Average-Schmidt-Rank Shell-$E_\infty$ (`S40922`):** Strictly upgrades `S40681`(a),(b) from worst-case Schmidt rank $\le 2^j$ (factor $2^{-j}$) to **average** Schmidt rank $\bar S=\frac{1}{|T|}\sum_{t\in T}\mathrm{SR}_{A|R}(t)$ with exponent **$-\frac35$**:
     $$|T|\ \ge\ \frac{1}{32}\,\bar S^{-3/5}\,\frac{a^{2/5}\,g^{4/5}}{(\log_2(2a))^{1/5}}$$
     (and $\ge\frac{1}{32}(s_{\mathrm{low}}^2 s_{\mathrm{tot}}\log_2(2a))^{-1/5}a^{2/5}g^{4/5}$ when $P_t\subseteq O_A$). This allows maximally entangled terms and nearly doubles the entanglement range at layers 2 and 3 (layer 2 beats linear up to $\bar S\ll m^{1/3}/\log^{1/3}m$; layer 3 beats $m^{32/25}$ up to $\bar S\ll m^{2/15-o(1)}$ and beats $m^{4/3}$ up to $\bar S\ll m^{2/45-o(1)}$).

3. **Multi-Block Robust Shell-$E_\infty$ Shatters the $m^2$ Wall for Single-Cut and Product $W$-Towers (PROVED; `S40923`, `S40924`, NORM-BASED in (a),(b)):**
   - Combining `S40683`'s block filtration with AM–GM ($|P_t\cap\Lambda_1^{(J)}|\le(\frac{\dim P_t}{J}+1)^J$) and Grassmann slicing on $\Gamma_{x_*}=\prod_{r=1}^J\Gamma_{u_r}^{(r)}$ proves, for every $J\ge 1$, $m\ge 16J$, and $g\ge\max(4,J^2 m^{-\frac{J}{J+1}})$ (automatic for all $g\ge m/2$):
     $$\chi^{(g)}\big(W_m^{\otimes J}\big)\ \ge\ 2^{-10}\,\frac{(Jm)^{\frac{2J}{3J+2}}\,g^{\frac{2J+2}{3J+2}}}{\big(\log_2(2Jm)\big)^{\frac{J}{3J+2}}}$$
     (with factor $\bar S^{-\frac{3J}{3J+2}}$ for average-Schmidt-rank decompositions of $W_m^{\otimes J}\otimes\Phi$ across $(C_1\cdots C_J)\mid R$). Its fixed point is **$(Jm)^2/\log_2(2Jm)$** instead of $m^2/\log_2(2m)$!
   - **Single bipartite cut shatters $m^2$ (`S40924`(a)):** For $W_m^{\otimes 4}$ across $(AB)\mid(CD)$, $|T|\ge\bar S^{-3/4}m^{7/5-o(1)}>m^{4/3}$. For $W_m^{\otimes 2J}$ across the single half-cut $(C_1\cdots C_J)\mid(C_{J+1}\cdots C_{2J})$ with $1+3\log_2 m\le J\le m/16$ (feeding `S38296`), $|T|\ge\bar S^{-\frac{3J}{3J+2}}J^{\frac{10J+4}{9J+6}}m^{\frac{14J+8}{9J+6}}2^{-O(\sqrt{\log(Jm)})}$, which at $J=\lfloor m^\theta\rfloor$ gives $\bar S^{-1}m^{\frac{14+10\theta}{9}-o(1)}$ — **crossing $m^2$ at $\theta>2/5$ ($J=m^{0.41}$) and reaching $m^{8/3-o(1)}$ at $J=\lfloor m/16\rfloor$ on a SINGLE cut!**
   - **Product $W$-towers shatter $m^2$ up to $m^{4-\delta}$ (`S40924`(b)):** For all $J\ge 1$, $m\ge 16J$, $t\ge 1$, with $\alpha_J=\frac{2J+2}{3J+2}\in(\frac23,\frac45]$,
     $$\chi_{\mathrm{prod}}\big(W_m^{\otimes(tJ)}\big)\ \ge\ 2^{-50}\,\left(\frac{(Jm)^2}{\log_2(2Jm)}\right)^{1-\alpha_J^{t-1}}\chi_{\mathrm{prod}}\big(W_m^{\otimes J}\big)^{\alpha_J^{t-1}},$$
     giving $\Omega_{\theta,\delta}(m^{2+2\theta-\delta}/\log m)$ at height $H=O_\delta(m^\theta)$ and **$\Omega_\delta(m^{4-\delta}/\log m)$** at $H=O_\delta(m)$ (quadratic in total qubit count $N=Hm$). Under `E-AND_A` (`S39784`), the fixed point lifts to $(Jm)^A$, pushing $\chi_{\mathrm{prod}}$ to $m^{2A-\delta}$ (exceeding $N^2$).

4. **Exact Barriers Above $4/3$, Calibrated Open Problem `Conj MVPR(\alpha)`, and Sharp Reduction (`S40925`–`S40927`):**
   - `S40925` proves the **Continuous-Norm Barrier** ($\Psi_\varepsilon=|0^{4r+2}\rangle+\varepsilon W_{4r+2}$ has $\chi(\Psi_\varepsilon)\ge 2r$ yet $\mathrm{dist}_2\to 0$ to $r=1, |S_F|=0$), the **Code-Merging $\mathbb R^3$ Cancellation Obstruction** (together with the exact small-dim/fat-cluster orthogonality law $\|\Pi_{\mathcal S_{\mathrm{small}}}P_{\mathcal C_a}\|_{\mathrm{op}}\le\sqrt r\,2^{(B-d_{\mathrm{eff}})/2}$), and why `S40689` alone does not constrain average coordinate support in `S40800`/`S40803`.
   - `S40926` isolates the exact remaining bottleneck as **`Conj MVPR(\alpha)`** ($\alpha>\frac43$): $|S_F|\ge c\,d^\alpha/(\log_2(2d))^C$ whenever $\chi(\Psi)\ge 2r+1$.
   - `S40927` proves cleanly that `MVPR(\alpha)` transfers Shell-$E_\infty$ to **general arbitrarily entangled decompositions**, giving $\chi(W_a\otimes\Phi)\ge c_1(ag^2)^{\frac{\alpha}{2\alpha+1}}/(\log_2(2a))^{\frac{C}{2\alpha+1}}$, general Dicke bounds $\chi(D^n_k)\ge c'_k n^{\alpha-(\alpha-1)(\frac{2\alpha}{2\alpha+1})^{k-1}}/\log^{C_k}n\to n^\alpha$ (shattering $n^{4/3}$ for EVERY $\alpha>4/3$, shattering $n^{32/25}$ at layer 3 for EVERY $\alpha>\frac{32}{21}$, beating $n^{4/3}$ already at layer 3 for EVERY $\alpha>\frac{20}{11}$, reaching $n^{34/25-o(1)}$ and $n^{2-(4/5)^{k-1}-o(1)}$ at $\alpha=2$, and settling `S0622` and `S0023` for any $\alpha>2$!).

One short capped Python script (`uv run --with numpy python -u scripts/run_capped.py --gib 2 --floor 10 -- python -c ...`, no scratch files created) verified exact Fraction exponent identities and finite numerical constant checks. Assigned IDs used: `S40920`–`S40927` (`S40928`–`S40959` free).

---

## 0 Inputs read

- `attacks/round62-dicke-beyond-32-25/00-brief.md` in full.
- `ledger/TEMPLATE.md`, `ledger/README.md`, `ledger/OBJECTS.md`, `ledger/objects/object-S0040.md`, `ledger/objects/object-S0301.md`.
- Round 62 Wave 2 & Referee files: `08-attacking-BJ-and-layer2-3-exponents.md` (in full), `11-referee-08.md` (in full), `cards-08/S40680`, `S40681`, `S40682`, `S40689`, `cards-03/S40484`, `S40485`, `cards-06/S40603`.
- Ledger cards: `S2300`, `S2303`, `S4270`, `S4271`, `S4394`, `S33590`, `S33862`, `S36820`, `S37382`, `S37384`, `S37700`, `S37820`, `S37880`, `S38018`, `S38296`, `S38297`, `S38332`, `S39443`, `S39561`, `S39720`, `S39784`.
- Private folders `writeup/dicke-proxy/` and `attacks/dicke-program/` were never accessed; `ledger/` was never edited.

---

## 1 Claims

### 1.0 Conventions and notation

- For disjoint finite qubit sets $F,R$ ($|F|=w$, $|R|=n_R$), computational basis strings are indexed by $\mathbb F_2^w\times\mathbb F_2^{n_R}$. For a stabilizer state $s$ on $F\cup R$:
  - $G_s$ is its canonical signed stabilizer group, $L_s\le\mathbb F_2^{2(w+n_R)}$ its projective stabilizer Lagrangian ([[S36780]]), $c(s):=\mathrm{codim}_{\mathbb F_2^{w+n_R}}(\mathrm{supp}\,s)=\dim(L_s\cap\mathcal Z_{F\cup R})$ its total support codimension ([[S2306]](1)), and $P_s^F:=\pi_F(\mathrm{supp}\,s)\subseteq\mathbb F_2^w$ its $F$-marginal support flat, with $\dim P_s^F=w-\dim(L_s\cap(\mathcal Z_F\times\{0\}))$.
  - $\mathrm{SR}_{F|R}(s):=\mathrm{rank}(\mathrm{Tr}_R(|s\rangle\langle s|))\in\{2^0,2^1,\dots,2^{\min(w,n_R)}\}$ denotes its Schmidt rank across $F\mid R$ (number of nonzero singular values of its $2^w\times 2^{n_R}$ matricization).
- For a qubit block $A$ of size $a$, $O_A:=\{x\in\mathbb F_2^A:|x|\text{ odd}\}$ ($\dim O_A=a-1$), $\Lambda_1(A):=\{e_u:u\in A\}$, and $\Gamma_u:=\{x\in O_A:x_u=1\}$ ($\dim\Gamma_u=a-2$, $\Gamma_u\cap\Lambda_1(A)=\{e_u\}$). For $J$ pairwise disjoint blocks $C_1,\dots,C_J$ of size $m$ ($C=\bigsqcup_{r=1}^J C_r$), $O_C^{(J)}:=O_{C_1}\times\cdots\times O_{C_J}$ ($\dim O_C^{(J)}=J(m-1)$), $\Lambda_1^{(J)}:=\Lambda_1(C_1)\times\cdots\times\Lambda_1(C_J)$ ($|\Lambda_1^{(J)}|=m^J$), and for $x_*=(e_{u_1},\dots,e_{u_J})\in\Lambda_1^{(J)}$, $\Gamma_{x_*}:=\Gamma_{u_1}^{(1)}\times\cdots\times\Gamma_{u_J}^{(J)}$ ($\dim\Gamma_{x_*}=J(m-2)$, $\Gamma_{x_*}\cap\Lambda_1^{(J)}=\{x_*\}$).
- $\chi^{(g)}(\psi)$ is the $g$-robust stabilizer rank ([[S33862]]), $\chi_{\mathrm{prod}}(W_m^{\otimes H})$ the fully-product stabilizer rank, $E'(w,\tau)$ and $E_\infty(d)=\lim_{w\to\infty}E'(w,w-d)$ the point-rank functions of [[S39561]]/[[S40484]], and $\Lambda(K)$ the uncertainty threshold of [[S36660]]/[[S36820]].

---

### 1.1 Unconditional Mod-$r$ Vector-Valued Point-Rank Bounds (PROVED; card S40920)

**Theorem 1.1 (Unconditional Mod-$r$ Vector-Valued Point-Rank Bounds; PROVED, non-NORM-BASED in (a), NORM-BASED in (b),(c); card S40920).** Let $F,R$ be disjoint finite qubit sets ($|F|=w\ge 1$, $|R|=n_R\ge 0$), $r\ge 0$ an integer, $\Psi\in\mathbb C^{\mathbb F_2^{n_R}}$ a nonzero vector with $\chi(\Psi)>r$, and suppose
$$\delta_{0^w}\otimes\Psi\ =\ \sum_{j=1}^r a_j\,s_j\ +\ \sum_{t\in S_F}c_t\,t$$
where $s_1,\dots,s_r$ and all $t\in S_F$ are (arbitrarily entangled) stabilizer states on $F\cup R$ with $\dim\pi_F(\mathrm{supp}\,t)\ge d$ for every $t\in S_F$ ($0\le d\le w$). Put $M:=|S_F|$ and $d_j:=\dim\pi_F(\mathrm{supp}\,s_j)$ ($1\le j\le r$). Then:
- **(a) (Elementary, non-NORM-BASED.)** For every $0\le d\le w$,
  $$M\ \ge\ \big(\chi(\Psi)-r\big)\ +\ \left\lceil\frac{d}{2}\right\rceil.$$
- **(b) (Superlinear $d^{4/3}$ bound, NORM-BASED via [[S37384]].)** There exists an absolute constant $C>0$ such that for every $1\le d\le w$,
  $$r+M\ \ge\ d^{4/3}\,2^{-C\sqrt{\log_2(2d)}}.$$
- **(c) (Dimension-gap and small-$r$ quadratic bound, NORM-BASED via [[S39720]] and [[S4394]](A).)** For every $1\le d\le w$, $M\ge 1$ and
  $$1+\sum_{j=1}^r 2^{d_j}\ \ge\ 2^{\,d-\lfloor\log_2 M\rfloor-1-4\sqrt{M\log_2(2M)}}.$$
  In particular:
  1. if either $r=0$ (set $\Delta_s:=0$) or $r\ge 1$ with $\Delta_s:=\max_{1\le j\le r}d_j$, and $D_{\mathrm{eff}}:=d-\Delta_s-\lceil\log_2(r+1)\rceil\ge 1$, then
     $$M\ \ge\ \frac{D_{\mathrm{eff}}^2}{50\log_2(2 D_{\mathrm{eff}})};$$
  2. unconditionally (with no hypothesis on $d_1,\dots,d_r$), setting $D_r:=\frac{d-r}{r+1}-\lceil\log_2(r+1)\rceil$, whenever $D_r\ge 1$ one has
     $$r+M\ \ge\ \frac{D_r^2}{50\log_2(2 D_r)}.$$

*Proof.*
**(a)** We first note a general fact about Pauli projections on stabilizer states on $F\cup R$. Let $P$ be any signed Hermitian Pauli on $F\cup R$ and $\Pi_P:=\frac{I-P}{2}$. For any stabilizer state $v$ on $F\cup R$ with $\Pi_P v\ne 0$:
- if $P$ commutes with $G_v$, then $Pv=-v$ and $\Pi_P v=v$, so $\dim\pi_F(\mathrm{supp}(\Pi_P v))=\dim\pi_F(\mathrm{supp}\,v)$;
- if $P$ anticommutes with some element of $G_v$, then $v':=\sqrt 2\,\Pi_P v$ is a stabilizer state with projective Lagrangian $L_{v'}=\mathrm{span}\{L_P\}\oplus A$ where $A:=L_v\cap L_P^\perp$. Setting $Z_0:=\mathcal Z_F\times\{0\}$, the quotient $(L_{v'}\cap Z_0)/(A\cap Z_0)$ injects into $L_{v'}/A$ (dim $1$), so $\dim(L_{v'}\cap Z_0)\le\dim(A\cap Z_0)+1\le\dim(L_v\cap Z_0)+1$, giving
  $$\dim\pi_F(\mathrm{supp}(\Pi_P v))\ =\ w-\dim(L_{v'}\cap Z_0)\ \ge\ \dim\pi_F(\mathrm{supp}\,v)-1.$$

Now we induct strongly on $d\ge 0$ (for all $w\ge d$, $n_R\ge 0$, $r\ge 0$, $\chi(\Psi)>r$).
- *Base $d=0$:* Contracting $F$ with $\langle 0^w|_F$ gives $\Psi=\sum_{j=1}^r a_j(\langle 0^w|_F s_j)+\sum_{t\in S_F}c_t(\langle 0^w|_F t)$. Each $\langle 0^w|_F(\cdot)$ is $0$ or a scalar multiple of a stabilizer state on $R$, so $\chi(\Psi)\le r+M$, i.e. $M\ge\chi(\Psi)-r=(\chi(\Psi)-r)+\lceil 0/2\rceil$.
- *Step $d\ge 1$ (hence $w\ge 1$):* By the base case, $M\ge\chi(\Psi)-r\ge 1$; pick $t_1\in S_F$. Since $\dim\pi_F(\mathrm{supp}\,t_1)\ge d\ge 1$, the direction space $V_{t_1}\le\mathbb F_2^w\times\mathbb F_2^{n_R}$ satisfies $\dim\pi_F(V_{t_1})\ge 1$, so $G_{t_1}$ contains a signed Hermitian Pauli $P=\sigma(X_F^u Z_F^z)\otimes Q_R$ with $u:=X_F(P)\ne 0^w$ ($\sigma\in\{\pm 1,\pm i\}$, $Q_R\in\mathcal P_R$). Applying $\Pi_P=\frac{I-P}{2}$ kills $t_1$ identically ($\Pi_P t_1=0$) and maps $\delta_{0^w}\otimes\Psi\mapsto\frac12(\delta_{0^w}\otimes\Psi-\delta_u\otimes(\sigma Q_R\Psi))$ (as $Z_F^z|0^w\rangle=|0^w\rangle$).
  Choose a linear hyperplane $H\le\mathbb F_2^w$ with $u\notin H$ ($\dim H=w-1$, $0^w\in H$) and restrict to $H\times\mathbb F_2^{n_R}$:
  - $(\Pi_P(\delta_{0^w}\otimes\Psi))|_{H\times\mathbb F_2^{n_R}}=\frac12\delta_{0^w}|_H\otimes\Psi$ (since $u\notin H$);
  - if $w=1$ (hence $d=1$, $H=\{0\}$), evaluating at $x=0$ expresses $\frac12\Psi$ as a combination of at most $r+(M-1)$ stabilizer states on $R$, giving $\chi(\Psi)\le r+M-1$, i.e. $M\ge(\chi(\Psi)-r)+1=(\chi(\Psi)-r)+\lceil 1/2\rceil$;
  - if $w\ge 2$, identify $H\cong\mathbb F_2^{w-1}$ via a linear bijection (a CNOT circuit on $F$, sending $0^w\mapsto 0^{w-1}$ and preserving stabilizer states). Each surviving $t\in S_F\setminus\{t_1\}$ maps to a stabilizer state $\tilde t$ on $\mathbb F_2^{w-1}\times\mathbb F_2^{n_R}$ whose $F'$-marginal support $\pi_F(\mathrm{supp}(\Pi_P t))\cap H$ is a nonempty hyperplane section in $\mathbb F_2^w$, hence has dimension at least $\max(\dim\pi_F(\mathrm{supp}(\Pi_P t))-1,\,0)\ge\max(d-2,\,0)\le w-1$. Each surviving $s_j$ maps to a stabilizer state on $\mathbb F_2^{w-1}\times\mathbb F_2^{n_R}$, leaving $r'\le r$ terms and $|\tilde S_F|\le M-1$. By the induction hypothesis at $d'=\max(d-2,0)$,
    $$M-1\ \ge\ |\tilde S_F|\ \ge\ (\chi(\Psi)-r')+\left\lceil\frac{\max(d-2,0)}{2}\right\rceil\ \ge\ (\chi(\Psi)-r)+\left\lceil\frac{d}{2}\right\rceil-1,$$
    so $M\ge(\chi(\Psi)-r)+\lceil d/2\rceil$.

**(b)** Put $K:=r+M\ge 1$ (if $d\in\{1,2,3\}$, $K\ge 1\ge d^{4/3}2^{-C}$ for $C\ge 2$; assume $d\ge 4$, so $K\ge M\ge 3$ by (a)). Set $t_{\mathrm{steps}}:=\lfloor d/4\rfloor\ge 1$, $H^*_k:=\lfloor\Lambda(K)+\log_2 k\rfloor+1$ (with $\Lambda$ of [[S36660]]), and let $k\ge 0$ be the largest integer satisfying
$$2k H^*_k(2+\ln k)+k+1\ \le\ \lceil d/2\rceil$$
($k:=0$ if no integer $k\ge 1$ qualifies). Initialize $F_0:=F$ ($w_0=w$), $d_0:=d$, and the tagged multiset $T^{(0)}:=S_{\mathrm{mid}}^{(0)}\sqcup S_F^{(0)}$ with $|S_{\mathrm{mid}}^{(0)}|=r$, $|S_F^{(0)}|=M$, $|T^{(0)}|=K$.

For $i=0,1,\dots,t_{\mathrm{steps}}-1$, maintain $T^{(i)}=S_{\mathrm{mid}}^{(i)}\sqcup S_F^{(i)}$ spanning $\delta_{0^{w_i}}\otimes\Psi$ on $F_i\cup R$ with $|S_{\mathrm{mid}}^{(i)}|\le r$, $w_i=w-i\ge d_i=d-2i\ge\lceil d/2\rceil+1$, and $\dim\pi_{F_i}(\mathrm{supp}\,t)\ge d_i$ for all $t\in S_F^{(i)}$:
1. Choose a minimum-cardinality subset $\widetilde T^{(i)}\subseteq T^{(i)}$ whose span contains $\phi_i:=\delta_{0^{w_i}}\otimes\Psi$. Minimality guarantees that every term in the unique expansion $\phi_i=\sum_{v\in\widetilde T^{(i)}}c_v^{(i)}v$ has $c_v^{(i)}\ne 0$ and no nonempty subset $N\subseteq\widetilde T^{(i)}$ satisfies $\sum_{v\in N}c_v^{(i)}v=0$ (else subtracting that zero-sum reduces cardinality).
2. Because $|\widetilde T^{(i)}\cap S_{\mathrm{mid}}^{(i)}|\le r<\chi(\Psi)$, evaluating at $x=0^{w_i}$ forces $\widetilde T^{(i)}\cap S_F^{(i)}\ne\emptyset$. Pick $u\in\widetilde T^{(i)}\cap S_F^{(i)}$; then $\pi_u:=\dim\pi_{F_i}(V_u)\ge d_i>\lceil d/2\rceil$.
3. Since $\phi_i(x,y)=0$ whenever $x_{F_i}\ne 0^{w_i}$ (a fortiori whenever $|x_{F_i}|\ge 2$) and $|\widetilde T^{(i)}|\le K$ (so $H_k(\widetilde T^{(i)})\le H^*_k$ by monotonicity of $\Lambda$), we obtain a signed Hermitian Pauli $Q$ on $F_i\cup R$ with $X_{F_i}(Q)\ne 0^{w_i}$ that fixes ($Qv=+v$) $u$ and at least $k$ further elements of $\widetilde T^{(i)}$: if $k\ge 1$ this is [[S37384]] applied to $(\widetilde T^{(i)},c^{(i)})$ on block $B=F_i$ at $u$ (giving $|X_{F_i}(Q)|\ge 2$, hence $X_{F_i}(Q)\ne 0^{w_i}$); if $k=0$ pick any Hermitian $Q\in G_u$ with $X_{F_i}(Q)\ne 0^{w_i}$ (as in (a)).
4. Apply $\Pi_Q=\frac{I-Q}{2}$ and restrict $F_i$ to a linear hyperplane $F_{i+1}\le F_i$ missing $X_{F_i}(Q)$ (identified with $\mathbb F_2^{w_i-1}$ keeping $0^{w_i}\mapsto 0^{w_i-1}$). Exactly as in (a), $\phi_i\mapsto\frac12\delta_{0^{w_i-1}}\otimes\Psi$, all $\ge k+1$ elements of $\widetilde T^{(i)}$ fixed by $Q$ are annihilated, $|S_{\mathrm{mid}}^{(i+1)}|\le|\widetilde T^{(i)}\cap S_{\mathrm{mid}}^{(i)}|\le r$, every surviving $t\in S_F^{(i+1)}$ has $\dim\pi_{F_{i+1}}(\mathrm{supp}\,t)\ge d_i-2=d_{i+1}$, and
   $$|T^{(i+1)}|\ \le\ |\widetilde T^{(i)}|-(k+1)\ \le\ |T^{(i)}|-(k+1).$$

After $t_{\mathrm{steps}}=\lfloor d/4\rfloor$ steps, $T^{(t_{\mathrm{steps}})}$ is nonempty (as $\delta_{0^{w-t_{\mathrm{steps}}}}\otimes\Psi\ne 0$), so
$$K\ =\ |T^{(0)}|\ \ge\ 1+t_{\mathrm{steps}}(k+1)\ >\ \left\lfloor\frac d4\right\rfloor(k+1).$$
Now $k+1\le K$, and by [[S36660]], $\Lambda(K)\ge 8+\log_2 K$, so $H^*_{k+1}=\lfloor\Lambda(K)+\log_2(k+1)\rfloor+1\le 2\Lambda(K)$. By maximality of $k$,
$$\frac d2\ \le\ \lceil d/2\rceil\ <\ 2(k+1)H^*_{k+1}(2+\ln(k+1))+(k+1)+1\ \le\ 4(k+1)\Lambda(K)(3+\ln K)$$
(using $K\ge 3$ so $(k+1)+1\le 2(k+1)<4(k+1)\Lambda(K)$). With $\lfloor d/4\rfloor\ge d/7$ (for $d\ge 4$), we obtain
$$K\ \ge\ \frac{d^2}{56\,\Lambda(K)(3+\ln K)}.$$
From [[S36660]], $\Lambda(K)(3+\ln K)\le K^{1/2}2^{C_1\sqrt{\log_2(2K)}}$ for an absolute constant $C_1>0$. If $K\ge d^{4/3}$ the claim holds trivially; if $K<d^{4/3}$ then $\log_2(2K)\le 3\log_2(2d)$, whence $K^{3/2}\ge(d^2/56)2^{-C_1\sqrt{3\log_2(2d)}}$ and $K\ge d^{4/3}2^{-C\sqrt{\log_2(2d)}}$ for an absolute $C>0$.

**(c)** By (a), $M\ge\chi(\Psi)-r\ge 1$. For a uniformly random symmetric binary matrix $B$ on $F\cup R$, apply the Clifford unitary $U_B:=H_R D_B$ of [[S39720]] (Steps 2–4):
- Every $t\in S_F$ has $\hat c_t:=\mathrm{codim}_F(\pi_F(\mathrm{supp}\,t))\le w-d$, so $\mathbb E_B[2^{c(U_B t)}]<2^{w-d+1}$. By Markov and a union bound over $|S_F|=M$, fix $B$ such that every $t':=U_B t$ ($t\in S_F$) has total support codimension on $F\times R$ at most
  $$t_0\ :=\ w-d+\lfloor\log_2 M\rfloor+1.$$
- Since $D_B$ is diagonal on $F\times R$ and $H_R$ acts on $R$ alone, $U_B(\delta_{0^w}\otimes\Psi)=\delta_{0^w}\otimes\Psi'$ with $\Psi'=H_R D'_B\Psi$ satisfying $\chi(\Psi')=\chi(\Psi)>r$. Moreover, $U_B$ acts unitarily on each $x$-fiber $\{x\}\times\mathbb F_2^{n_R}$ independently, so every $s'_j:=U_B s_j$ satisfies $\pi_F(\mathrm{supp}\,s'_j)=\pi_F(\mathrm{supp}\,s_j)$ identically!

Define $H'(x,y):=\sum_{t\in S_F}c_t\,t'(x,y)=\delta_{0^w}(x)\Psi'(y)-\sum_{j=1}^r a_j s'_j(x,y)$. At $x=0^w$, $H'(0^w,\cdot)=\Psi'-\sum_{j=1}^r a_j(\langle 0^w|_F s'_j)\ne 0$ because $\chi(\Psi')>r$. Pick $y_0\in\mathbb F_2^{n_R}$ with $H'(0^w,y_0)\ne 0$, and define $h:\mathbb F_2^w\to\mathbb C$ by $h(x):=H'(x,y_0)$. Then $h\not\equiv 0$, and $h$ is a linear combination of at most $M$ nonzero $w$-qubit stabilizer slices $t'(\cdot,y_0)$, each of support codimension in $\mathbb F_2^w$ at most $t_0$ (slicing an affine flat of codimension $\le t_0$ in $\mathbb F_2^w\times\mathbb F_2^{n_R}$ at $y=y_0$ yields $\emptyset$ or an affine flat of codimension $\le t_0$). Applying [[S4394]](A) to $|h\rangle$ (using $\|h\|_\infty^2\le 2^{-w}\Lambda_{\mathrm{fs}}(|h\rangle)^2$ since $|\langle x|\phi\rangle|=2^{-w/2}$ for every normalized full-support stabilizer state $\phi$ on $w$ qubits):
$$\|h\|_\infty^2\ \le\ 2^{t_0-w}\,2^{4\sqrt{M\log_2(2M)}}\,\|h\|_2^2\ \le\ 2^{t_0-w+4\sqrt{M\log_2(2M)}}\,|\mathrm{supp}(h)|\,\|h\|_\infty^2.$$
Canceling $\|h\|_\infty^2>0$ gives
$$|\mathrm{supp}(h)|\ \ge\ 2^{w-t_0-4\sqrt{M\log_2(2M)}}\ =\ 2^{d-\lfloor\log_2 M\rfloor-1-4\sqrt{M\log_2(2M)}}.$$
On the other hand, for every $x\ne 0^w$ we have $h(x)=-\sum_{j=1}^r a_j s'_j(x,y_0)$, so $\mathrm{supp}(h)\subseteq\{0^w\}\cup\bigcup_{j=1}^r\pi_F(\mathrm{supp}\,s'_j)=\{0^w\}\cup\bigcup_{j=1}^r\pi_F(\mathrm{supp}\,s_j)$, yielding
$$1+\sum_{j=1}^r 2^{d_j}\ \ge\ |\mathrm{supp}(h)|\ \ge\ 2^{d-\lfloor\log_2 M\rfloor-1-4\sqrt{M\log_2(2M)}}.$$

For (c.1): $1+\sum_{j=1}^r 2^{d_j}\le (r+1)2^{\Delta_s}\le 2^{\Delta_s+\lceil\log_2(r+1)\rceil}$ (including $r=0$, where $\Delta_s=0$ and both sides equal $1$). Taking $\log_2$ and using $\lfloor\log_2 M\rfloor+1\le\log_2(2M)\le\sqrt{M\log_2(2M)}$ (valid for all integers $M\ge 1$ since $\log_2(2M)\le M$) yields
$$5\sqrt{M\log_2(2M)}\ \ge\ d-\Delta_s-\lceil\log_2(r+1)\rceil\ =\ D_{\mathrm{eff}}.$$
When $D_{\mathrm{eff}}\ge 1$, if $M\ge D_{\mathrm{eff}}^2$ then $M\ge D_{\mathrm{eff}}^2/(50\log_2(2D_{\mathrm{eff}}))$ trivially; otherwise $\log_2(2M)<2\log_2(2D_{\mathrm{eff}})$, so $50 M\log_2(2D_{\mathrm{eff}})>25 M\log_2(2M)\ge D_{\mathrm{eff}}^2$.

For (c.2): set $X:=\{-1,d\}\cup\{d_j:1\le j\le r,\,0\le d_j<d\}$ ($|X|\le r+2$), sorted as $-1=x_0<x_1<\dots<x_\ell=d$ ($\ell\le r+1$). By pigeonhole some $i^*\in\{1,\dots,\ell\}$ has $x_{i^*}-x_{i^*-1}\ge\frac{d+1}{\ell}\ge\frac{d+1}{r+1}$. Move every $s_j$ with $d_j\ge x_{i^*}$ into $S_F$, forming $S'_F$ ($M':=|S'_F|\le M+r$, minimum dimension $d':=x_{i^*}\ge 1$) and $S'_{\mathrm{mid}}$ ($r':=|S'_{\mathrm{mid}}|\le r$).
- If $i^*=1$, then $r'=0$ and (c.1) gives $5\sqrt{M'\log_2(2M')}\ge x_1=x_1-x_0-1\ge\frac{d+1}{r+1}-1=\frac{d-r}{r+1}\ge D_r$.
- If $i^*\ge 2$, then $\max_{s\in S'_{\mathrm{mid}}}d_s=x_{i^*-1}\ge 0$, so (c.1) gives $5\sqrt{M'\log_2(2M')}\ge x_{i^*}-x_{i^*-1}-\lceil\log_2(r'+1)\rceil\ge\frac{d+1}{r+1}-\lceil\log_2(r+1)\rceil>D_r$.
Since $M'\le r+M$, whenever $D_r\ge 1$ the same doubling-log step gives $r+M\ge D_r^2/(50\log_2(2D_r))$. $\square$

---

### 1.2 Pure-$R$ Frame Averaging, Support-Preserving Schmidt Expansion, and Average-Schmidt-Rank Shell-$E_\infty$ (PROVED; cards S40921, S40922)

**Remark (Audit of Referee 11 `11-referee-08.md` §3(1)).** Referee 11's strategic remark §3(1) observed that in `S40680`, annihilating $M_{r^*}$ on $R$ imposes $\sum_{t\in M_{r^*}}\mathrm{SR}_{A|R}(t)$ linear constraints, and suggested that $M_{\mathrm{fat}}$ needs no Schmidt-rank bound via `S39720`. However, applying a non-stabilizer linear functional $\varphi$ on $R$ to annihilate $\sum_{t\in M_{r^*}}\mathcal C_t^R$ turns an entangled stabilizer state $t\in M_{\mathrm{fat}}$ into a non-stabilizer linear combination of up to $\mathrm{SR}_{A|R}(t)$ stabilizer states on $F$, so `S39720` cannot be invoked directly after $\varphi$. Theorem 1.2 supplies the exact rigorous replacement — preserving `S39720`'s frame averaging via a **pure-$R$** Clifford and extracting an explicit column-space basis — showing how $\min(R_{\mathrm{mid}}+1,\mathrm{SR}_{F|R}(t))$ genuinely enters for entangled $M_{\mathrm{fat}}$, and Theorem 1.3 converts this into a strict Average-Schmidt-Rank upgrade of `S40681`.

**Theorem 1.2 (Pure-$R$ Twist-Free Frame Averaging, Support-Preserving Schmidt Expansion, and Low-Schmidt-Rank Middle-Shell Point-Rank Bound; PROVED, non-NORM-BASED in (a)–(c), NORM-BASED in (d); card S40921).** Let $F,R$ be disjoint finite qubit sets ($|F|=w\ge 1$, $|R|=n_R\ge 0$).
- **(a) (Pure-$R$ twist-free frame averaging.)** For any stabilizer state $s$ on $F\cup R$ with $e:=\mathrm{codim}_F(\pi_F(\mathrm{supp}\,s))$ and total support codimension $c(s)$, letting $B_{RR}$ be a uniformly random symmetric $n_R\times n_R$ binary matrix on $R$ alone and $U_{B_{RR}}:=I_F\otimes H_R D_{B_{RR}}$,
  $$\mathbb E_{B_{RR}}\big[2^{c(U_{B_{RR}}s)}\big]\ =\ 2^{e+1}-2^{c(s)-n_R}\ <\ 2^{e+1}.$$
  Moreover $U_{B_{RR}}$ acts unitarily on $R$ alone, preserving $\pi_F(\mathrm{supp}\,s)$, $\mathrm{SR}_{F|R}(s)$, and the $F$-column space of every linear combination identically.
- **(b) (Full-support-preserving Schmidt expansion.)** Every normalized stabilizer state $t$ on $F\cup R$ with $\mathrm{SR}_{F|R}(t)=2^\rho$ ($\rho\ge 0$) admits an expansion
  $$t\ =\ 2^{-\rho/2}\sum_{b\in\mathbb F_2^\rho}|\lambda_b\rangle_F\otimes|\hat\mu_b\rangle_R$$
  where $\{|\hat\mu_b\rangle_R\}_{b\in\mathbb F_2^\rho}$ are pairwise orthogonal normalized stabilizer states on $R$ and every $|\lambda_b\rangle_F$ is a normalized stabilizer state on $F$ with exact computational support $\mathrm{supp}(|\lambda_b\rangle_F)=\pi_F(\mathrm{supp}\,t)$.
- **(c) (Low-Schmidt-Rank Middle-Shell Point-Rank Bound.)** Suppose $\delta_{0^w}\otimes\Psi=\sum_{j=1}^r a_j s_j+\sum_{t\in S_F}c_t\,t$ on $F\cup R$ where $R_{\mathrm{mid}}:=\sum_{j=1}^r\mathrm{SR}_{F|R}(s_j)<\chi(\Psi)$ and every $t\in S_F$ ($M:=|S_F|$) satisfies $\dim\pi_F(\mathrm{supp}\,t)\ge d$ ($1\le d\le w$). Then $M\ge 1$, and whenever $d>\lfloor\log_2 M\rfloor+1$,
  $$\sum_{t\in S_F}\min\big(R_{\mathrm{mid}}+1,\ \mathrm{SR}_{F|R}(t)\big)\ \ge\ E'\big(w,\,w-d+\lfloor\log_2 M\rfloor+1\big)\ \ge\ E_\infty\big(d-\lfloor\log_2 M\rfloor-1\big).$$
- **(d) (Unconditional quadratic corollary, NORM-BASED via [[S40484]](b).)** Under the hypotheses of (c), for every $1\le d\le w$ (with no condition on $d$ vs $\log_2 M$),
  $$\sum_{t\in S_F}\min\big(R_{\mathrm{mid}}+1,\ \mathrm{SR}_{F|R}(t)\big)\ \ge\ \frac{d^2}{128\log_2(2d)}.$$

*Proof.*
**(a)** When $n_R=0$, $U_{B_{RR}}=I_F$ and $c(s)=e$, so LHS $=2^e=2^{e+1}-2^{e-0}<2^{e+1}$. For $n_R\ge 1$, repeat Step 3 of [[S39720]] with $D_B$ replaced by $I_F\otimes D_{B_{RR}}$: an element $X^a Z^z\in G_s$ becomes $Z$-type under $I_F\otimes H_R D_{B_{RR}}$ iff $a_F=0$ (i.e. $a\subseteq R$) and $z_R+B_{RR}a_R=0$.
- For $a=0$, this holds iff $z_R=0$, giving $2^e$ elements deterministically ($e=\dim(Z_s\cap\mathbb F_2^F)$).
- For $0\ne a_R\in X_s\cap\mathbb F_2^R$ (where $\dim(X_s\cap\mathbb F_2^R)=n_R-c(s)+e$, since $X_s=Z_s^\perp$), [[S2321]] makes $B_{RR}a_R$ uniform on $\mathbb F_2^R$, so each of the $2^{c(s)}$ elements of $G_s$ with $X$-part $(0,a_R)$ qualifies with probability $2^{-n_R}$.
Summing gives $\mathbb E_{B_{RR}}[2^{c(U_{B_{RR}}s)}]=2^e+(2^{n_R-c(s)+e}-1)2^{c(s)}2^{-n_R}=2^{e+1}-2^{c(s)-n_R}<2^{e+1}$. Because $U_{B_{RR}}=I_F\otimes(H_R D_{B_{RR}})$ acts as a unitary on $R$ alone, it preserves $\pi_F(\mathrm{supp}\,s)$, $\mathrm{SR}_{F|R}(s)$, and the $F$-column space of every matrix $H:\mathbb C^{\mathbb F_2^{n_R}}\to\mathbb C^{\mathbb F_2^w}$ identically.

**(b)** Put $P_t:=\pi_F(\mathrm{supp}\,t)=a_0+V_t^F$. For $x=a_0\in P_t$, let $|\psi_0\rangle_R$ be the normalized slice proportional to $t(a_0,\cdot)$, with signed stabilizer group $G_0\le\mathcal P_R$ and projective Lagrangian $L_0$. For every $v\in V_t^F$, there exists a signed stabilizer $P_v=\sigma_v(X_F^v Z_F^{z_v})\otimes Q_R(v)\in G_t$; from $P_v|t\rangle=|t\rangle$ we obtain $t(a_0+v,\cdot)\propto Q_R(v)|\psi_0\rangle_R$. Since $Q_R(v)$ is a Pauli on $R$, $Q_R(v)|\psi_0\rangle_R$ has the same projective Lagrangian $L_0$, with signs flipped by the homomorphism $\chi_v:L_0\to\{\pm 1\}$ recording commutation with $Q_R(v)$. The map $v\mapsto\chi_v\in\mathrm{Hom}(L_0,\{\pm 1\})$ is $\mathbb F_2$-linear with kernel $W_0:=\{v\in V_t^F:Q_R(v)|\psi_0\rangle_R\propto|\psi_0\rangle_R\}$. Put $k_1:=\dim(V_t^F/W_0)$.
Choose $u_1,\dots,u_{k_1}\in V_t^F$ projecting to a basis of $V_t^F/W_0$, and for $a\in\mathbb F_2^{k_1}$ let $u_a:=\sum_{j=1}^{k_1}a_j u_j$ and $Q_R(u_a):=\prod_{j=1}^{k_1}Q_R(u_j)^{a_j}$. Since $a\mapsto\chi_{u_a}$ is injective into $\mathrm{Hom}(L_0,\{\pm 1\})$, choose $g_1,\dots,g_{k_1}\in G_0$ dual to $\chi_{u_1},\dots,\chi_{u_{k_1}}$ (so $g_i Q_R(u_j)=(-1)^{\delta_{ij}}Q_R(u_j)g_i$). Then $|\mu_a\rangle_R:=Q_R(u_a)|\psi_0\rangle_R$ satisfy $g_i|\mu_a\rangle_R=(-1)^{a_i}|\mu_a\rangle_R$, hence are $2^{k_1}$ pairwise orthogonal normalized stabilizer states on $R$. Decomposing $P_t=\bigsqcup_{a\in\mathbb F_2^{k_1}}(a_0+u_a+W_0)$ gives $t=2^{-k_1/2}\sum_{a\in\mathbb F_2^{k_1}}|\tilde\lambda_a\rangle_F\otimes|\mu_a\rangle_R$, where $|\tilde\lambda_a\rangle_F$ are normalized stabilizer states with pairwise disjoint supports $a_0+u_a+W_0$ (hence pairwise orthogonal). Therefore $2^{k_1}=\mathrm{SR}_{F|R}(t)=2^\rho$, so $k_1=\rho$.

Now let $G_{\mathcal C}:=\{g\in G_0:\chi_{u_a}(g)=+1\ \forall a\in\mathbb F_2^\rho\}$ be the stabilizer group of $\mathcal C_t^R:=\mathrm{span}\{|\mu_a\rangle_R:a\in\mathbb F_2^\rho\}$. Inductively for $j=1,\dots,\rho$, multiply $Q_R(u_j)$ by $\prod_{\ell<j:\,[Q_R(u_j),\bar X_\ell]\ne 0}g_\ell$ (and rescale by $i$ if needed to make it Hermitian): since $g_\ell$ anticommutes with $\bar X_\ell$ and commutes with all $\bar X_m$ ($m\ne\ell$) and all $G_{\mathcal C}$, the resulting Hermitian Paulis $\bar X_1,\dots,\bar X_\rho$ commute with $G_{\mathcal C}$, pairwise commute with each other, satisfy $g_i\bar X_j=(-1)^{\delta_{ij}}\bar X_j g_i$, and hence satisfy $\bar X_1^{a_1}\cdots\bar X_\rho^{a_\rho}|\mu_0\rangle_R=\eta_a|\mu_a\rangle_R$ for phases $|\eta_a|=1$. Let $\{|\hat\mu_b\rangle_R:b\in\mathbb F_2^\rho\}$ be the orthonormal stabilizer eigenbasis of $\langle G_{\mathcal C},\bar X_1,\dots,\bar X_\rho\rangle$ ($\bar X_j|\hat\mu_b\rangle_R=(-1)^{b_j}|\hat\mu_b\rangle_R$). For all $a,b\in\mathbb F_2^\rho$,
$$|\langle\hat\mu_b|\mu_a\rangle|\ =\ |\langle\hat\mu_b|\bar X^a|\mu_0\rangle|\ =\ |\langle\hat\mu_b|\mu_0\rangle|\ =\ 2^{-\rho/2}$$
(since $\sum_a|\langle\hat\mu_b|\mu_a\rangle|^2=1$). Setting $|\lambda_b\rangle_F:=2^{\rho/2}(\langle\hat\mu_b|_R t)=\sum_{a\in\mathbb F_2^\rho}(2^{\rho/2}\langle\hat\mu_b|\mu_a\rangle)|\tilde\lambda_a\rangle_F$ gives a normalized stabilizer state on $F$ (contraction of a stabilizer state by a stabilizer bra) whose support is the disjoint union $\bigsqcup_{a\in\mathbb F_2^\rho}(a_0+u_a+W_0)=P_t$, and $t=2^{-\rho/2}\sum_{b\in\mathbb F_2^\rho}|\lambda_b\rangle_F\otimes|\hat\mu_b\rangle_R$.

**(c)** Each $s_j$ ($1\le j\le r$) has $R$-marginal range $\mathcal C_j^R$ spanned by $\mathrm{SR}_{F|R}(s_j)$ stabilizer states on $R$ (e.g. by (b)), so $W:=\sum_{j=1}^r\mathcal C_j^R\subseteq\mathbb C^{\mathbb F_2^{n_R}}$ is spanned by at most $R_{\mathrm{mid}}<\chi(\Psi)$ stabilizer states on $R$. Hence $\Psi\notin W$. Put $H:=\sum_{t\in S_F}c_t\,t=\delta_{0^w}\otimes\Psi-\sum_{j=1}^r a_j s_j$ (viewed as a $2^w\times 2^{n_R}$ matrix). Then:
1. $H(0^w,\cdot)=\Psi-\sum_{j=1}^r a_j s_j(0^w,\cdot)\notin W$, whereas $H(x,\cdot)\in W$ for every $x\ne 0^w$; thus $H\ne 0$ (forcing $M=|S_F|\ge 1$), $\mathrm{rank}(H)\le\dim(\mathbb C\Psi+W)\le R_{\mathrm{mid}}+1$, and choosing $v\in W^\perp$ with $\langle v|\Psi\rangle=1$ gives $Hv=|0^w\rangle_F$, so $|0^w\rangle_F\in\mathrm{col}(H)$.
2. By (a), Markov's inequality, and a union bound over $|S_F|=M$, fix a symmetric $n_R\times n_R$ matrix $B_{RR}$ such that every $t':=U_{B_{RR}}t$ ($t\in S_F$) has total support codimension at most $t_0:=w-d+\lfloor\log_2 M\rfloor+1<w$. Set $H':=U_{B_{RR}}H=\sum_{t\in S_F}c_t\,t'$. By (a), $\mathrm{col}(H')=\mathrm{col}(H)$, so $|0^w\rangle_F\in\mathrm{col}(H')$ and $\dim\mathrm{col}(H')=\mathrm{rank}(H')\le R_{\mathrm{mid}}+1$.
3. Select a basis of $\mathrm{col}(H')$ consisting of $k+1\le R_{\mathrm{mid}}+1$ columns $H'(\cdot,y_0),\dots,H'(\cdot,y_k)$ ($y_\ell\in\mathbb F_2^{n_R}$), and write $|0^w\rangle_F=\sum_{\ell=0}^k\lambda_\ell H'(\cdot,y_\ell)=\sum_{t\in S_F}c_t\,h_t$, where $h_t:=\sum_{\ell=0}^k\lambda_\ell\,t'(\cdot,y_\ell)$.
4. For each $t\in S_F$:
   - on the one hand, $h_t$ is a linear combination of the at most $k+1\le R_{\mathrm{mid}}+1$ nonzero stabilizer slices $t'(\cdot,y_\ell)$, each of support codimension in $\mathbb F_2^w$ at most $t_0$;
   - on the other hand, writing $t=2^{-\rho_t/2}\sum_{b\in\mathbb F_2^{\rho_t}}|\lambda_{t,b}\rangle_F\otimes|\hat\mu_{t,b}\rangle_R$ by (b) and contracting $t'=U_{B_{RR}}t$ with $\langle\tilde v|_R:=\sum_{\ell=0}^k\lambda_\ell\langle y_\ell|_R$ expresses $h_t$ as a linear combination of at most $2^{\rho_t}=\mathrm{SR}_{F|R}(t)$ stabilizer states $|\lambda_{t,b}\rangle_F$, each of support codimension $\mathrm{codim}_F(\pi_F(\mathrm{supp}\,t))\le w-d\le t_0$.
   Choosing the smaller expansion for each $t\in S_F$ places $|0^w\rangle_F$ in the span of at most $\sum_{t\in S_F}\min(R_{\mathrm{mid}}+1,\mathrm{SR}_{F|R}(t))$ $w$-qubit stabilizer states of support codimension $\le t_0<w$. By [[S39561]], this count is at least $E'(w,t_0)\ge E_\infty(w-t_0)=E_\infty(d-\lfloor\log_2 M\rfloor-1)$.

**(d)** Put $S^*:=\sum_{t\in S_F}\min(R_{\mathrm{mid}}+1,\mathrm{SR}_{F|R}(t))\ge M\ge 1$. If $d\in\{1,2\}$, $S^*\ge 1>\frac{d^2}{128\log_2(2d)}$. For $d\ge 3$: if $M\ge 2^{d/2-1}$, then $S^*\ge M\ge 2^{d/2-1}\ge\frac{d^2}{128\log_2(2d)}$ (since $2^{d/2-1}\cdot 128\log_2(2d)/d^2\ge 1$ for all $d\ge 3$); if $M<2^{d/2-1}$, then $\lfloor\log_2 M\rfloor+1<d/2$, so $d':=d-\lfloor\log_2 M\rfloor-1>d/2\ge 1$, and (c) + [[S40484]](b) give $S^*\ge E_\infty(d')\ge\frac{(d')^2}{32\log_2(2d')}>\frac{d^2}{128\log_2(2d)}$. $\square$

---

**Theorem 1.3 (Average-Schmidt-Rank Shell-$E_\infty$ Lower Bound; PROVED, NORM-BASED; card S40922).** Let $a\ge 1$ be an integer, $\Phi$ a nonzero vector on a disjoint finite qubit set $R$ with $g:=\chi(\Phi)$, and $W_a\otimes\Phi=\sum_{t\in T}c_t\,t$ any decomposition of size $K:=|T|$ with average Schmidt rank $\bar S:=\frac{1}{K}\sum_{t\in T}\mathrm{SR}_{A|R}(t)\ge 1$ across $A\mid R$. Then
$$K\ \ge\ \frac{1}{32}\,\bar S^{-3/5}\,\frac{a^{2/5}\,g^{4/5}}{(\log_2(2a))^{1/5}}.$$
Moreover, if every $t\in T$ satisfies $P_t:=\pi_A(\mathrm{supp}\,t)\subseteq O_A$, setting $D_{\max}:=\lfloor\frac{ag}{4K}\rfloor-1$, $s_{\mathrm{low}}:=\max\!\big(1,\,\frac{1}{K}\sum_{1\le\dim P_t\le D_{\max}}\mathrm{SR}_{A|R}(t)\big)$, and $s_{\mathrm{tot}}:=\max\!\big(1,\,\frac{1}{K}\sum_{\dim P_t\ge 1}\min(\lfloor g/4\rfloor+1,\,\mathrm{SR}_{A|R}(t))\big)$, one has
$$K\ \ge\ \frac{1}{32}\,\frac{a^{2/5}\,g^{4/5}}{\big(s_{\mathrm{low}}^2\,s_{\mathrm{tot}}\,\log_2(2a)\big)^{1/5}}.$$
In particular:
- **(a) Layer 2:** Every decomposition $T$ of $W_m\otimes W_m$ ($m\ge 1$) with average Schmidt rank $\bar S$ across $A\mid B$ satisfies $|T|\ge\frac{1}{64}\bar S^{-3/5}m^{6/5}/(\log_2(2m))^{1/5}$ (beating linear $m$ whenever $\bar S\ll m^{1/3}/(\log m)^{1/3}$).
- **(b) Layer 3:** Every decomposition $T$ of $W_m^{\otimes 3}$ ($m\ge 1$) with average Schmidt rank $\bar S$ across $A\mid(BC)$ satisfies $|T|\ge\bar S^{-3/5}m^{34/25}2^{-O(\sqrt{\log m})}$ (beating $m^{32/25}$ for $\bar S\ll m^{2/15-o(1)}$ and beating $m^{4/3}$ for $\bar S\ll m^{2/45-o(1)}$).

*Proof.* We prove the split bound for decompositions supported in $O_A\times\mathbb F_2^R$; the general bound follows immediately because applying the local projector $\Pi_{O_A}\otimes I_R=\frac{I-Z^{\otimes A}}{2}\otimes I_R$ fixes $W_a\otimes\Phi$, does not increase $\mathrm{SR}_{A|R}(t)$ for any $t\in T$, and after discarding zeros leaves $K'\le K$ terms with $s_{\mathrm{low}}K'\le\sum_{t\in T'}\mathrm{SR}_{A|R}(t)\le\bar S K$ and $s_{\mathrm{tot}}K'\le\bar S K$ (so running the proof below with $s_1:=s_2:=\bar S$ and $K$ as the upper bound on $|T'|$ gives the displayed $\bar S^{-3/5}$ bound).

Put $c_0:=\frac{1}{32}$, $s_1:=s_{\mathrm{low}}\ge 1$, $s_2:=s_{\mathrm{tot}}\ge 1$, and suppose for contradiction that
$$K\ <\ c_0\,\frac{a^{2/5}\,g^{4/5}}{\big(s_1^2\,s_2\,\log_2(2a)\big)^{1/5}}.$$
**Step 1 (Parameter window).** Contracting $A$ with $\langle e_1|_A$ gives $K\ge\chi(\Phi)=g$, and contracting $R$ with $\langle y_0|_R$ (where $\Phi(y_0)\ne 0$) gives $K\ge\chi(W_a)=\lceil a/2\rceil\ge a/2$ ([[S0030]]).
- From $g\le K$: $g<c_0^5\frac{a^2}{s_1^2 s_2\log_2(2a)}\le 2^{-25}a^2$, and hence $K<2^{-25}a^2$ and $\lceil\log_2(2K)\rceil\le 2\log_2(2a)$.
- From $a/2\le K$: $g>(2c_0)^{-5/4}(s_1^2 s_2)^{1/4}a^{3/4}(\log_2(2a))^{1/4}$.
- Comparing the two bounds on $g$ yields $a^{5/4}>2^{5/4}c_0^{-25/4}(s_1^2 s_2)^{5/4}(\log_2(2a))^{5/4}$, i.e. $a>2 c_0^{-5} s_1^2 s_2\log_2(2a)\ge 2^{26}\log_2(2a)$. Since $2^{31}/\log_2(2^{32})=2^{26}$, this forces $a>2^{31}$, $g>2^{28}\ge 4$, and $K\ge g>2^{28}$.

**Step 2 (Schmidt-weighted shell pigeonhole).** Set $D_{\max}:=\lfloor\frac{ag}{4K}\rfloor-1\le\frac a4-1$ and $L:=\lceil\frac{4 s_1 K}{g}\rceil$. Since $s_1\ge 1$ and $K\ge g$, $4\le L\le\frac{5 s_1 K}{g}$. Moreover $\frac{ag}{4K}>\frac{1}{4c_0}(s_1^2 s_2)^{1/5}a^{3/5}g^{1/5}(\log_2(2a))^{1/5}>8 a^{3/4}>2^{26}$, so $D_{\max}\ge\frac{ag}{5K}$. Substituting $K<c_0(s_1^2 s_2)^{-1/5}a^{2/5}g^{4/5}(\log_2(2a))^{-1/5}$ and $g^{2/5}>(2c_0)^{-1/2}(s_1^2 s_2)^{1/10}a^{3/10}(\log_2(2a))^{1/10}$ causes $s_1$ to cancel identically ($s_1^{4/5+1/5-1}=1$):
$$\frac{D_{\max}}{L}\ \ge\ \frac{a g^2}{25 s_1 K^2}\ >\ \frac{1}{25\sqrt 2\,c_0^{5/2}}\,s_2^{1/2}\,a^{1/2}\,(\log_2(2a))^{1/2}\ >\ 160\,a^{1/2}\,(\log_2(2a))^{1/2}\ >\ 10^8.$$
Thus $\Delta:=\lfloor D_{\max}/L\rfloor\ge\frac{ag^2}{26 s_1 K^2}>10^8$. Partition $\{1,\dots,L\Delta\}$ into $I_r=((r-1)\Delta,r\Delta]$ ($r=1,\dots,L$) and put $M_r:=\{t\in T:\dim P_t\in I_r\}$. Since $\sum_{r=1}^L\sum_{t\in M_r}\mathrm{SR}_{A|R}(t)\le\sum_{1\le\dim P_t\le D_{\max}}\mathrm{SR}_{A|R}(t)\le s_1 K$, pigeonhole selects $r^*\in\{1,\dots,L\}$ with
$$R_{\mathrm{mid}}\ :=\ \sum_{t\in M_{r^*}}\mathrm{SR}_{A|R}(t)\ \le\ \left\lfloor\frac{s_1 K}{L}\right\rfloor\ \le\ \left\lfloor\frac g4\right\rfloor.$$
Put $D_0:=(r^*-1)\Delta\ge 0$, $D_1:=r^*\Delta$, $M_{\mathrm{thin}}:=\{t\in T:\dim P_t\le D_0\}$, and $M_{\mathrm{fat}}:=\{t\in T:\dim P_t>D_1\}$.

**Step 3 (Light-slice averaging, random flat, and Theorem 1.2).** Every $t\in M_{\mathrm{thin}}$ has $|P_t\cap\Lambda_1(A)|\le D_0+1\le D_{\max}+1\le\frac{ag}{4K}$, so averaging over $u\in A$ gives $u\in A$ with $X_u:=\{t\in M_{\mathrm{thin}}:e_u\in P_t\}$ of size $|X_u|\le\lfloor g/4\rfloor$. Draw a uniformly random $w$-flat $F=e_u+V_F\subseteq\Gamma_u$ with $w:=a-2-D_0-\lceil\log_2(2K)\rceil\in(\frac a2,a-2)$. Exactly as in [[S40689]], $\Pr[\exists t\in M_{\mathrm{thin}}:(P_t\cap F)\setminus\{e_u\}\ne\emptyset]<K\cdot 2^{D_0+w-(a-2)}\le\frac12<1$. Fixing such an $F$, every $t\in M_{\mathrm{thin}}\setminus X_u$ vanishes on $F\times\mathbb F_2^R$ while every $t\in X_u$ collapses to $\delta_{e_u}\otimes(\langle e_u|_A t)$. Moving $X_u$ to the left yields
$$\delta_{e_u}\otimes\Psi\ =\ \sum_{s\in M_{r^*}}c_s\,s|_{F\times\mathbb F_2^R}\ +\ \sum_{t\in S_F}c_t\,t|_{F\times\mathbb F_2^R},\qquad \Psi:=\Phi-\sum_{t\in X_u}c_t\langle e_u|_A t,$$
with $S_F:=\{t\in M_{\mathrm{fat}}:P_t\cap F\ne\emptyset\}$. Here $\chi(\Psi)\ge g-|X_u|\ge\frac34 g>\frac g4\ge R_{\mathrm{mid}}$. Because restricting $A$ to $F$ is a local linear map on $A$, it never increases Schmidt rank: $\sum_{s\in M_{r^*}}\mathrm{SR}_{F|R}(s|_{F\times\mathbb F_2^R})\le R_{\mathrm{mid}}<\chi(\Psi)$ and $\mathrm{SR}_{F|R}(t|_{F\times\mathbb F_2^R})\le\mathrm{SR}_{A|R}(t)$ for every $t\in S_F$. By Grassmann inside $O_A$, every $t\in S_F$ satisfies $\dim(P_t\cap F)\ge(D_0+\Delta+1)+w-(a-1)=\Delta-\lceil\log_2(2K)\rceil=:d_F$. Set $d:=d_F-\lfloor\log_2 K\rfloor-1=\Delta-\lceil\log_2(2K)\rceil-\lfloor\log_2 K\rfloor-1$. Since $\lceil\log_2(2K)\rceil+\lfloor\log_2 K\rfloor+1\le 4\log_2(2a)<\frac{\Delta}{100}$ (as $a>2^{31}$), we have $1\le\frac{ag^2}{27 s_1 K^2}\le d<w<a$.

Applying Theorem 1.2(c) (identifying $F\cong\mathbb F_2^w$ with $e_u\mapsto 0^w$) and [[S40484]](b), and noting that every $t\in S_F\subseteq M_{\mathrm{fat}}$ has $\dim P_t>D_1\ge 1$ and $R_{\mathrm{mid}}\le\lfloor g/4\rfloor$:
$$s_2 K\ \ge\ \sum_{t\in S_F}\min\big(R_{\mathrm{mid}}+1,\ \mathrm{SR}_{F|R}(t|_{F\times\mathbb F_2^R})\big)\ \ge\ E_\infty(d)\ \ge\ \frac{d^2}{32\log_2(2d)}\ \ge\ \frac{a^2 g^4}{23328\,s_1^2 K^4\log_2(2a)}.$$
Hence $K^5\ge\frac{a^2 g^4}{23328\,s_1^2 s_2\log_2(2a)}>\frac{a^2 g^4}{32^5\,s_1^2 s_2\log_2(2a)}$, contradiction. Clauses (a) and (b) follow immediately from $g=\lceil m/2\rceil\ge m/2$ ([[S0030]], with $\frac{1}{32}\cdot 2^{-4/5}>\frac{1}{64}$) and $g=\gamma(m,m)\ge m^{6/5}2^{-O(\sqrt{\log m})}$ ([[S37385]]). $\square$

---

### 1.3 Multi-Block Robust Shell-$E_\infty$ Shatters the $m^2$ Wall (PROVED; cards S40923, S40924)

**Theorem 1.4 (Multi-Block Robust Shell-$E_\infty$ Lower Bound; PROVED, NORM-BASED; card S40923).** Let $J\ge 1$ and $m\ge 16J$ be integers, $C_1,\dots,C_J$ pairwise disjoint blocks of $m$ qubits ($C=\bigsqcup_{r=1}^J C_r$), $R$ a disjoint finite qubit set, and $\Phi\ne 0$ a vector on $R$ with $g:=\chi(\Phi)\ge\max\big(4,\,J^2 m^{-\frac{J}{J+1}}\big)$.
- **(a) (Average-Schmidt-rank $C\mid R$ bound.)** Every decomposition $T$ of $W_m^{\otimes J}\otimes\Phi$ with average Schmidt rank $\bar S:=\frac{1}{|T|}\sum_{t\in T}\mathrm{SR}_{C|R}(t)\ge 1$ across $C\mid R$ satisfies
  $$|T|\ \ge\ 2^{-10}\,\bar S^{-\frac{3J}{3J+2}}\,\frac{(Jm)^{\frac{2J}{3J+2}}\,g^{\frac{2J+2}{3J+2}}}{\big(\log_2(2Jm)\big)^{\frac{J}{3J+2}}}.$$
- **(b) (Multi-block robust rank.)** For all integers $J\ge 1$, $m\ge 16J$, and $g\ge\max\big(4,\,J^2 m^{-\frac{J}{J+1}}\big)$ (which holds automatically whenever $g\ge m/2$),
  $$\chi^{(g)}\big(W_m^{\otimes J}\big)\ \ge\ 2^{-10}\,\frac{(Jm)^{\frac{2J}{3J+2}}\,g^{\frac{2J+2}{3J+2}}}{\big(\log_2(2Jm)\big)^{\frac{J}{3J+2}}}.$$

*Proof.* First verify that $m\ge 16J$ and $g\ge m/2$ imply $g\ge\max(4,J^2 m^{-\frac{J}{J+1}})$: $m\ge 16\implies m/2\ge 8\ge 4$; for $J=1$, $m^{-1/2}<8$; for $2\le J\le\sqrt m$, $J^2 m^{-\frac{J}{J+1}}=\frac{J^2}{m}m^{\frac{1}{J+1}}\le m^{1/3}<m/2$; for $\sqrt m<J\le m/16$, $m^{\frac{1}{J+1}}\le\exp(\frac{\ln m}{\sqrt m})\le e^{2/e}<2.1$, so $\frac{J^2}{m}m^{\frac{1}{J+1}}<\frac{2.1}{256}m<\frac m2$.

Next record the multi-block weight-$1$ counting lemma (from the block filtration of [[S40683]]): for any affine flat $P\subseteq O_C^{(J)}$ of dimension $D=\dim P$, filter its direction space $V\le\prod_{r=1}^J\mathrm{Even}_{C_r}$ by $V^{(r)}:=\ker(\pi_{C_1\cup\cdots\cup C_r}|_V)$ with complements $W_r$ ($d_r:=\dim W_r$, $\sum_{r=1}^J d_r=D$). Counting $x\in P\cap\Lambda_1^{(J)}$ sequentially for $r=1,\dots,J$ gives at most $d_r+1$ choices in block $C_r$ per prefix, hence by AM–GM:
$$|P\cap\Lambda_1^{(J)}|\ \le\ \prod_{r=1}^J(d_r+1)\ \le\ \left(\frac{\sum_{r=1}^J(d_r+1)}{J}\right)^J\ =\ \left(\frac{\dim P}{J}+1\right)^J.$$

Now prove (a) and (b) simultaneously! Put $c_0:=2^{-10}$, let $K:=|T|$ in (a) (resp. $K:=\chi^{(g)}(W_m^{\otimes J})$ and $\bar S:=1$ in (b)), and suppose for contradiction that
$$K\ <\ c_0\,\bar S^{-\frac{3J}{3J+2}}\,\frac{(Jm)^{\frac{2J}{3J+2}}\,g^{\frac{2J+2}{3J+2}}}{\big(\log_2(2Jm)\big)^{\frac{J}{3J+2}}}.$$

**Step 1 (Parameter window).** In (a), contracting $C$ with $\langle e_1,\dots,e_1|_C$ gives $K\ge\chi(\Phi)=g$; in (b), [[S33862]](c) gives $K\ge\chi(W_m^{\otimes J})+g-1\ge g$. From $g\le K$, raising to the $\frac{3J+2}{J}=3+\frac2J$ power gives
$$g\ <\ c_0^{3+\frac2J}\,\frac{(Jm)^2}{\bar S^3\log_2(2Jm)}\ \le\ c_0^3\,\frac{(Jm)^2}{\bar S^3\log_2(2Jm)}\ =\ 2^{-30}\,\frac{(Jm)^2}{\bar S^3\log_2(2Jm)}.$$
Substituting this back into the assumed upper bound on $K$ yields the exact same bound for $K$:
$$4\ \le\ g\ \le\ K\ <\ 2^{-30}\,\frac{(Jm)^2}{\bar S^3\log_2(2Jm)}\ <\ 2^{-30}(Jm)^2.$$
Since $\bar S\ge 1$ and $g\ge 4$, we get $(Jm)^2/\log_2(2Jm)>2^{32}$, forcing $Jm>2^{18}=262{,}144$ (checked: $(2^{18})^2/19<2^{32}$), and since $m\ge 16J$, $m^2\ge 16Jm>2^{22}$, so $m>2^{11}=2048$. Also $\lceil\log_2(2K)\rceil\le 2\log_2(2Jm)$ and $\lfloor\log_2 K\rfloor+1\le 2\log_2(2Jm)$.

**Step 2 (Block odd-parity projection and shell width).** Apply $\Pi:=\bigotimes_{r=1}^J\frac{I-Z^{\otimes C_r}}{2}$ (tensored with $I_R$ in (a)) termwise, discard zeros, and normalize scalars; in (a) $\sum_{t\in T'}\mathrm{SR}_{C|R}(t)\le\bar S K$ since $\Pi$ acts locally on $C$, while in (b) $g$-robustness is preserved with $|M'|\le K$. Set
$$D_{\max}\ :=\ \left\lfloor J\left(m\left(\frac{g}{4K}\right)^{1/J}-1\right)\right\rfloor,\qquad L\ :=\ \left\lceil\frac{4\bar S K}{g}\right\rceil.$$
Check the bounds on $D_{\max}$ and $L$:
- For every $t$ with $\dim P_t\le D_{\max}$, $\frac{\dim P_t}{J}+1\le m(g/(4K))^{1/J}$, so $|P_t\cap\Lambda_1^{(J)}|\le(\frac{\dim P_t}{J}+1)^J\le\frac{m^J g}{4K}$.
- Since $\frac{g}{4K}\le\frac14$ and $1-e^{-x}\ge\frac{1-e^{-\ln 4}}{\ln 4}x=\frac{3}{4\ln 4}x$ on $(0,\ln 4]$, at $x=\frac{\ln 4}{J}$ we have $1-(g/(4K))^{1/J}\ge 1-4^{-1/J}\ge\frac{3}{4J}$ for every $J\ge 1$. Hence
  $$D_{\max}\ \le\ Jm\left(1-\frac{3}{4J}\right)-J\ =\ Jm-\frac34 m-J.$$
- Since $\bar S\ge 1$ and $K\ge g$, $4\le L\le\frac{5\bar S K}{g}$.
- Put $\mathcal M:=\frac{Jm(g/(4K))^{1/J}}{5\bar S K/g}=\frac{Jm\,g^{1+1/J}}{5\cdot 4^{1/J}\,\bar S\,K^{1+1/J}}$. Substituting our contradiction hypothesis on $K$ gives a strictly positive exponent on $\bar S$ ($-1+\frac{3J}{3J+2}\cdot\frac{J+1}{J}=+\frac{1}{3J+2}>0$):
  $$\mathcal M\ >\ \frac{c_0^{-(1+1/J)}}{5\cdot 4^{1/J}}\,\bar S^{\frac{1}{3J+2}}\,\Big((Jm)^J\,g^{J+1}\,\big(\log_2(2Jm)\big)^{J+1}\Big)^{\frac{1}{3J+2}}\ \ge\ \frac{2^{10}}{20}\,\Big((Jm)^J\,g^{J+1}\,\big(\log_2(2Jm)\big)^{J+1}\Big)^{\frac{1}{3J+2}}.$$
  We extract two simultaneous lower bounds on $\mathcal M$ (using $Jm>2^{18}$, $\log_2(2Jm)>19$):
  1. From $g\ge J^2 m^{-\frac{J}{J+1}}$, $(Jm)^J g^{J+1}\ge J^{3J+2}$, so $\mathcal M>\frac{1024}{20}J(\log_2(2Jm))^{1/3}>136\,J$.
  2. From $g\ge 4$, $(Jm)^J g^{J+1}\ge(Jm)^J 4^{J+1}$, so $\mathcal M>\frac{1024}{20}(Jm)^{1/5}4^{1/3}(\log_2(2Jm))^{1/3}>140\log_2(2Jm)$ (since $(Jm)^{1/5}/(\log_2(2Jm))^{2/3}$ increases for $Jm\ge 2^{18}$, where $2^{18/5}\cdot 4^{1/3}\cdot 51.2/19^{2/3}>140$).
- Therefore $\frac{D_{\max}}{L}\ge\mathcal M-\frac{(J+1)g}{5\bar S K}\ge\mathcal M-\frac{J+1}{5}$ and $\Delta:=\lfloor D_{\max}/L\rfloor\ge\mathcal M-\frac{J+1}{5}-1$. Setting $d:=\Delta-J+1-\lceil\log_2(2K)\rceil-\lfloor\log_2 K\rfloor-1$ (in (b), omit $-\lfloor\log_2 K\rfloor-1$, which only increases $d$), we get
  $$\mathcal M-d\ \le\ \frac65 J+\frac65+4\log_2(2Jm)\ <\ \left(\frac{6}{5\cdot 136}+\frac{6}{5\cdot 136}+\frac{4}{140}\right)\mathcal M\ <\ \frac{1}{10}\mathcal M,$$
  whence $d\ge\frac{9}{10}\mathcal M\ge\frac{Jm\,g^{1+1/J}}{23\,\bar S\,K^{1+1/J}}\ge 100$ (since $\frac{10}{9}\cdot 5\cdot 4^{1/J}\le\frac{200}{9}<23$).

**Step 3 (Pigeonhole shell, weight-$1$ averaging, and random flat in $\Gamma_{x_*}$).** Partition $\{1,\dots,L\Delta\}$ into $L$ shells $I_r=((r-1)\Delta,r\Delta]$. Pigeonhole picks $r^*\in\{1,\dots,L\}$ with $R_{\mathrm{mid}}:=\sum_{t\in M_{r^*}}\mathrm{SR}_{C|R}(t)\le\lfloor\bar S K/L\rfloor\le\lfloor g/4\rfloor$ (in (b), $|M_{r^*}|\le\lfloor g/4\rfloor$). Put $D_0:=(r^*-1)\Delta$, $D_1:=r^*\Delta\le D_{\max}$, $M_{\mathrm{thin}}:=\{t:\dim P_t\le D_0\}$, $M_{\mathrm{fat}}:=\{t:\dim P_t>D_1\}$. By Step 2, $\sum_{t\in M_{\mathrm{thin}}}|P_t\cap\Lambda_1^{(J)}|\le K\cdot\frac{m^J g}{4K}=\frac{m^J g}{4}$, so averaging over $x_*\in\Lambda_1^{(J)}$ yields $x_*=(e_{u_1},\dots,e_{u_J})\in\Lambda_1^{(J)}$ with $|X_{x_*}|\le\lfloor g/4\rfloor$ where $X_{x_*}:=\{t\in M_{\mathrm{thin}}:x_*\in P_t\}$.

Let $\Gamma_{x_*}:=\Gamma_{u_1}^{(1)}\times\cdots\times\Gamma_{u_J}^{(J)}\subseteq O_C^{(J)}$ ($\dim\Gamma_{x_*}=J(m-2)$, $\Gamma_{x_*}\cap\Lambda_1^{(J)}=\{x_*\}$), and put
$$w\ :=\ J(m-2)-D_0-\lceil\log_2(2K)\rceil.$$
Since $D_0\le D_{\max}\le Jm-\frac34 m-J$, $J\le m/16$, and $m>2048$, we have $w\ge\frac34 m-J-2\log_2(2Jm)\ge\frac58 m>1280$, and
$$w-d\ =\ Jm-J-(D_0+\Delta)+\lfloor\log_2 K\rfloor\ \ge\ \frac34 m\ >\ 0,$$
so $1\le d<w<Jm$. Draw a uniformly random $w$-flat $F=x_*+V_F\subseteq\Gamma_{x_*}$. By union bound over $|M_{\mathrm{thin}}|\le K$ terms (each with $|(P_t\cap\Gamma_{x_*})\setminus\{x_*\}|\le 2^{D_0}$), $\Pr[\exists t\in M_{\mathrm{thin}}:(P_t\cap F)\setminus\{x_*\}\ne\emptyset]<K\cdot 2^{D_0+w-J(m-2)}\le\frac12<1$. Fix such an $F$.
- Every $t\in S_F:=\{t\in M_{\mathrm{fat}}:P_t\cap F\ne\emptyset\}$ intersects $F$ inside $O_C^{(J)}$ ($\dim J(m-1)$), so by Grassmann's formula ($D_0$ cancels identically!):
  $$\dim(P_t\cap F)\ \ge\ (D_0+\Delta+1)+\big(J(m-2)-D_0-\lceil\log_2(2K)\rceil\big)-J(m-1)\ =\ \Delta-J+1-\lceil\log_2(2K)\rceil.$$
- In (b), delete $X:=X_{x_*}\cup M_{r^*}$ ($|X|\le g/2\le g-1$ since $g\ge 4$), use $g$-robustness to write $W_m^{\otimes J}\in\mathrm{span}(M'\setminus X)$, restrict to $F$ to get $\delta_{x_*}\in\mathrm{span}\{t|_F:t\in S_F\}$, and apply [[S39561]] + [[S40484]](b) directly.
- In (a), move $X_{x_*}$ to the LHS on $F\times\mathbb F_2^R$ to get $\delta_{x_*}\otimes\Psi=\sum_{s\in M_{r^*}}c_s s|_{F\times\mathbb F_2^R}+\sum_{t\in S_F}c_t t|_{F\times\mathbb F_2^R}$ with $\chi(\Psi)\ge g-|X_{x_*}|\ge\frac34 g>\frac g4\ge R_{\mathrm{mid}}$ and $\dim(P_t\cap F)\ge d+\lfloor\log_2|S_F|\rfloor+1$, and apply Theorem 1.2(c) + [[S40484]](b).

In both (a) and (b) (using $2d<2Jm$),
$$\bar S K\ \ge\ E_\infty(d)\ \ge\ \frac{d^2}{32\log_2(2d)}\ \ge\ \frac{(Jm)^2\,g^{2+2/J}}{32\cdot 23^2\,\bar S^2\,K^{2+2/J}\,\log_2(2Jm)},$$
whence $K^{3+\frac2J}\ge\frac{(Jm)^2 g^{2+2/J}}{16928\,\bar S^3\log_2(2Jm)}$. Since $c_0^{-(3+2/J)}\ge 2^{30}=1{,}073{,}741{,}824>16{,}928$, this contradicts our assumption on $K$. $\square$

---

**Theorem 1.5 (Multi-Block Shell-$E_\infty$ Shatters $m^2$ for Single-Cut and Product $W$-Towers; PROVED, NORM-BASED in (a),(b), non-NORM-BASED conditional in (c); card S40924).**
- **(a) (Single bipartite cut beats $4/3$ at layer 4 and shatters $m^2$ up to $m^{8/3-o(1)}$ at growing half-cut.)** There exists an absolute constant $C>0$ such that:
  1. for every $m\ge 1$, every decomposition $T$ of $W_m^{\otimes 4}$ with average Schmidt rank $\bar S$ across $(AB)\mid(CD)$ (arbitrary entanglement inside $AB$ and inside $CD$) satisfies $|T|\ge\bar S^{-3/4}\,m^{7/5}\,2^{-C\sqrt{\log_2(2m)}}>\bar S^{-3/4}m^{4/3-o(1)}$;
  2. for every $m\ge 16$ and every integer $J$ with $1+3\log_2 m\le J\le m/16$, every decomposition $T$ of $W_m^{\otimes 2J}$ with average Schmidt rank $\bar S$ across the single half-cut $(C_1\cdots C_J)\mid(C_{J+1}\cdots C_{2J})$ satisfies
     $$|T|\ \ge\ \bar S^{-\frac{3J}{3J+2}}\,J^{\frac{10J+4}{9J+6}}\,m^{\frac{14J+8}{9J+6}}\,2^{-C\sqrt{\log_2(2Jm)}}.$$
     In particular, for any $\theta\in(0,1]$ and $J=\lfloor m^\theta\rfloor$ (with $m\ge m_0(\theta)$ so $1+3\log_2 m\le J\le m/16$, or $J=\lfloor m/16\rfloor$ at $\theta=1$), $|T|\ge\bar S^{-1}m^{\frac{14+10\theta}{9}}2^{-C\sqrt{\log_2(2Jm)}}$, crossing $m^2$ for every $\theta>\frac25$ and reaching $m^{8/3-o(1)}$ at $J=\lfloor m/16\rfloor$!
- **(b) (Fully-product and coarse-superblock-product $W$-towers shatter $m^2$ up to $m^{4-\delta}$.)** For all integers $J\ge 1$, $m\ge 16J$, and $t\ge 1$, setting $\alpha_J:=\frac{2J+2}{3J+2}\in(\frac23,\frac45]$,
  $$\chi_{\mathrm{prod}}\big(W_m^{\otimes(tJ)}\big)\ \ge\ 2^{-50}\,\left(\frac{(Jm)^2}{\log_2(2Jm)}\right)^{1-\alpha_J^{t-1}}\,\chi_{\mathrm{prod}}\big(W_m^{\otimes J}\big)^{\alpha_J^{t-1}}$$
  (and the same bound with $\chi(W_m^{\otimes J})$ in place of $\chi_{\mathrm{prod}}(W_m^{\otimes J})$ holds for decompositions that are only product across the $t$ super-blocks of size $J$, with arbitrary entanglement inside each super-block). Consequently, for every $\theta\in(0,1]$ and every $\delta>0$, taking $t=\lceil 1+\frac{\ln(4\theta/\delta)}{\ln(10/7)}\rceil$ and $J=\lfloor m^\theta\rfloor$ (or $J=\lfloor m/16\rfloor$ at $\theta=1$), there exist $c(\theta,\delta)>0$ and $m_0(\theta,\delta)$ such that for all $m\ge m_0(\theta,\delta)$,
  $$\chi_{\mathrm{prod}}\big(W_m^{\otimes(tJ)}\big)\ \ge\ c(\theta,\delta)\,\frac{m^{2+2\theta-\delta}}{\log_2(2m)},$$
  achieving $\Omega_\delta(m^{4-\delta}/\log m)$ at height $H=O_\delta(m)$ (quadratic in total qubit count $N=Hm$).
- **(c) (Conditional under `E-AND_A`, [[S39784]], non-NORM-BASED.)** If $E_\infty(d)\ge c_* d^A$ for all $d\ge d_0$ ($A>2$, $c_*>0$, $d_0\ge 1$), then there exist $c_1=c_1(A,c_*,d_0)\in(0,1]$ and $m_1=m_1(A,c_*,d_0)$ such that for all $J\ge 1$, $m\ge\max(16J,m_1)$, and $g\ge\max(4,\,J^A m^{-\frac{J}{J+1}})$,
  $$\chi^{(g)}\big(W_m^{\otimes J}\big)\ \ge\ c_1\,\big((Jm)^A\big)^{1-\beta_{A,J}}\,g^{\beta_{A,J}},\qquad \beta_{A,J}:=\frac{A(J+1)}{A(J+1)+J}\in\left(\frac{A}{A+1},\,\frac{2A}{2A+1}\right].$$
  Iterating from [[S40682]](a) yields, for every $\theta\in(0,1]$ and $\delta>0$, $\chi_{\mathrm{prod}}(W_m^{\otimes(tJ)})\ge\Omega_{A,\theta,\delta}(m^{A(1+\theta)-\delta})$ at $J=\lfloor m^\theta\rfloor$ (or $\lfloor m/16\rfloor$ at $\theta=1$) and constant $t=O_{A,\theta,\delta}(1)$, reaching $m^{2A-\delta}\gg(Hm)^2$ at $H=O_{A,\delta}(m)$.

*Proof.*
**(a)**
1. For $m<32$, $|T|\ge 1$ is absorbed in $C$. For $m\ge 32=16\cdot 2$, apply Theorem 1.4(a) at $J=2$ with $\Phi=W_m^{\otimes 2}$ and $g=\gamma(m,m)\ge\max(\lceil m/2\rceil,\,m^{6/5}2^{-C_1\sqrt{\log_2(2m)}})$ ([[S0030]], [[S37385]]): since $g\ge m/2$ and $\frac{4}{8}=\frac12,\frac{6}{8}=\frac34$, $|T|\ge 2^{-10}\bar S^{-3/4}(2m)^{1/2}g^{3/4}(\log_2(4m))^{-1/4}\ge\bar S^{-3/4}m^{7/5}2^{-C\sqrt{\log_2(2m)}}$.
2. For $m\ge 16$ and $1+3\log_2 m\le J\le m/16$, $\Phi=W_m^{\otimes J}$ satisfies $g=\chi(W_m^{\otimes J})\ge\lceil m/2\rceil\ge\max(4,J^2 m^{-\frac{J}{J+1}})$ and, by [[S38296]], $g\ge(Jm^2)^{2/3}2^{-C_2\sqrt{\log_2(2Jm)}}$. Plugging into Theorem 1.4(a):
   - exponent of $J$: $\frac{2J}{3J+2}+\frac23\cdot\frac{2J+2}{3J+2}=\frac{10J+4}{9J+6}$;
   - exponent of $m$: $\frac{2J}{3J+2}+\frac43\cdot\frac{2J+2}{3J+2}=\frac{14J+8}{9J+6}$;
   and $(\log_2(2Jm))^{-\frac{J}{3J+2}}$ is absorbed into $2^{-C\sqrt{\log_2(2Jm)}}$. At $J=\lfloor m^\theta\rfloor$, $\frac{10J+4}{9J+6}\theta+\frac{14J+8}{9J+6}=\frac{14+10\theta}{9}+\frac{4(1-\theta)}{9(3J+2)}\ge\frac{14+10\theta}{9}$.

**(b)** Induct on $t\ge 1$ for fixed $J\ge 1$ and $m\ge 16J$ (hence $m\ge 16$). Base $t=1$ is trivial since $2^{-50}<1$. Assuming the claim at $t\ge 1$, put $g_t:=\chi_{\mathrm{prod}}(W_m^{\otimes(tJ)})\ge\chi(W_m)=\lceil m/2\rceil\ge m/2\ge\max(4,J^2 m^{-\frac{J}{J+1}})$. As in [[S40681]](c), in an optimal fully-product decomposition of $W_m^{\otimes((t+1)J)}=W_m^{\otimes J}\otimes W_m^{\otimes(tJ)}$, the first-$J$-block factors form a $g_t$-robust multiset for $W_m^{\otimes J}$ (since every remaining-$tJ$-block factor is itself a fully-product state). By Theorem 1.4(b) (using $1-\alpha_J=\frac{J}{3J+2}$ and $\alpha_J\le\frac45$, so $2^{-10}(2^{-50})^{\alpha_J}\ge 2^{-10}\cdot 2^{-40}=2^{-50}$):
$$g_{t+1}\ \ge\ 2^{-10}\left(\frac{(Jm)^2}{\log_2(2Jm)}\right)^{1-\alpha_J}g_t^{\alpha_J}\ \ge\ 2^{-50}\left(\frac{(Jm)^2}{\log_2(2Jm)}\right)^{1-\alpha_J^t}g_1^{\alpha_J^t}.$$
(For $t$-superblock-product decompositions, the same induction holds with $g_t$ the superblock-product rank and $g_1=\chi(W_m^{\otimes J})$.)
For the asymptotic clause: choose $m_0(\theta,\delta)$ large enough that $6\le J\le m/16$ (so $\alpha_J=\frac{2J+2}{3J+2}\le\frac{7}{10}$) and $(4/5)^{J-1}\le\delta/2$. By [[S40681]](c), $g_1\ge 2^{-25}m^{2-(4/5)^{J-1}}/(\log_2(2m))^{1-(4/5)^{J-1}}$. With $t=\lceil 1+\frac{\ln(4\theta/\delta)}{\ln(10/7)}\rceil$, we have $2\theta\alpha_J^{t-1}\le\delta/2$ and $(4/5)^{J-1}\alpha_J^{t-1}\le\delta/2$, so the total exponent of $m$ is $(2+2\theta)(1-\alpha_J^{t-1})+(2-(4/5)^{J-1})\alpha_J^{t-1}\ge 2+2\theta-\delta$, while the log denominator is at most $\log_2(2Jm)\le 2\log_2(2m)$ and $J/m^\theta\ge\frac{1}{32}$ (at $\theta=1$, $J/m\ge\frac{1}{32}$).

**(c)** Assume $E_\infty(d)\ge c_* d^A$ for all $d\ge d_0$ ($A>2$). Choose $c_1\in(0,\frac12]$ and $m_1\ge 32$ depending only on $(A,c_*,d_0)$ such that: (i) $c_1^{A+1}\le c_*/23^A$; (ii) $\frac{1}{20 c_1}\ge 100$; and (iii) for all $x\ge m_1$, $\frac{1}{20 c_1}x^{\frac{1}{2A+1}}\ge\max(20 d_0,\,100(A\log_2(2x)+2))$ and $\frac58 x>2(A\log_2(2x)+1)$. Suppose $K=\chi^{(g)}(W_m^{\otimes J})<c_1((Jm)^A)^{1-\beta_{A,J}}g^{\beta_{A,J}}$ for $J\ge 1$, $m\ge\max(16J,m_1)$, and $g\ge\max(4,J^A m^{-\frac{J}{J+1}})$.
- From $g\le K$: $g<c_1^{A+1+A/J}(Jm)^A\le(Jm)^A$ and $K<(Jm)^A$, so $\lceil\log_2(2K)\rceil\le A\log_2(2Jm)+1$.
- Running Steps 2–3 of Theorem 1.4(b) with $D_{\max}=\lfloor J(m(g/(4K))^{1/J}-1)\rfloor\le Jm-\frac34 m-J$ and $L=\lceil 4K/g\rceil\le 5K/g$ gives
  $$\mathcal M\ =\ \frac{Jm\,g^{1+1/J}}{5\cdot 4^{1/J}K^{1+1/J}}\ >\ \frac{c_1^{-(1+1/J)}}{20}\Big((Jm)^J g^{J+1}\Big)^{\frac{1}{A(J+1)+J}}.$$
  From $g\ge J^A m^{-\frac{J}{J+1}}$, $(Jm)^J g^{J+1}\ge J^{A(J+1)+J}$, so $\mathcal M>\frac{1}{20 c_1}J\ge 100 J$; from $g\ge 4$, $\mathcal M>\frac{1}{20 c_1}(Jm)^{\frac{1}{2A+1}}\ge\max(20 d_0,\,100(A\log_2(2Jm)+2))$.
- Hence $d:=\Delta-J+1-\lceil\log_2(2K)\rceil\ge\frac{9}{10}\mathcal M\ge\max(d_0,\,\frac{Jm\,g^{1+1/J}}{23 K^{1+1/J}})$, and $w:=J(m-2)-D_0-\lceil\log_2(2K)\rceil\ge\frac34 m-J-A\log_2(2Jm)-1>d$.
- By [[S39561]] and hypothesis, $K\ge E_\infty(d)\ge c_* d^A\ge\frac{c_*}{23^A}\frac{(Jm)^A g^{A(1+1/J)}}{K^{A(1+1/J)}}$, so $K^{A+1+A/J}\ge\frac{c_*}{23^A}(Jm)^A g^{A(1+1/J)}\ge c_1^{A+1+A/J}(Jm)^A g^{A(1+1/J)}$ (as $c_1^{A+1+A/J}\le c_1^{A+1}\le c_*/23^A$), contradiction!
- For $\chi_{\mathrm{prod}}(W_m^{\otimes(tJ)})$: by [[S40682]](a), once $J\ge J_0(A)$ (so $(A-1)(\frac{2A}{2A+1})^{J-1}\le\frac14$ and $\frac{1}{J+1}\le\frac14$), $g_1=\chi_{\mathrm{prod}}(W_m^{\otimes J})\ge c'_A m^{A-1/4}\ge\max(4,J^A m^{-\frac{J}{J+1}})$ for all $J\in[J_0(A),m/16]$ and large $m$. Iterating $t-1$ times with $\beta_{A,J}\le\frac{2A}{2A+1}<1$ gives $\chi_{\mathrm{prod}}(W_m^{\otimes(tJ)})\ge\Omega_{A,\theta,\delta}(m^{A(1+\theta)-\delta})$ for $t=O_{A,\theta,\delta}(1)$. $\square$

---

### 1.4 Continuous-Norm & Code-Merging Barriers for Mod-$r$ Point-Rank (PROVED; card S40925)

**Proposition 1.6 (Continuous-Norm Barrier, Small-Dim Orthogonality & Code-Merging $\mathbb R^3$ Obstruction, and Non-Implication of `S40689`; PROVED; card S40925).**
- **(a) (Continuous-norm / approximate-rank barrier.)** For every pair of integers $w\ge 1, r\ge 1$ and every $\varepsilon>0$, the state $\Psi_\varepsilon:=|0^{4r+2}\rangle+\varepsilon W_{4r+2}$ on $4r+2$ qubits satisfies $\chi(\Psi_\varepsilon)\ge 2r$, yet
  $$\mathrm{dist}_2\Big(\delta_{0^w}\otimes\Psi_\varepsilon,\ \mathrm{span}\big\{\delta_{0^w}\otimes|0^{4r+2}\rangle\big\}\Big)\ =\ \varepsilon\sqrt{4r+2}\ \xrightarrow{\varepsilon\to 0}\ 0,$$
  approximated arbitrarily closely using $1\le r$ middle term and $|S_F|=0$ fat terms. Consequently, no proof mechanism whose contradiction depends solely on showing $\chi_{\varepsilon'}(\Psi)\le r$ at some positive $\ell_2$-error $\varepsilon'>0$ (without exploiting target-specific approximate-rank lower bounds on $\Psi$) can establish any nontrivial lower bound on $|S_F|$ from the exact hypothesis $\chi(\Psi)\ge 2r$.
- **(b) (Small-dim/fat-cluster orthogonality and $\mathbb R^3$ cancellation obstruction.)** Let $\mathcal C_a\subseteq\mathbb C^{\mathbb F_2^w}\otimes\mathbb C^{\mathbb F_2^{n_R}}$ be any stabilizer code with orthogonal projector $P_{\mathcal C_a}$ and $\dim X_F(H_{\mathcal C_a})\ge d_{\mathrm{eff}}$, and let $S_{\mathrm{small}}$ be any family of $r$ stabilizer states on $F\cup R$ each having $\dim\pi_F(\mathrm{supp}\,s)\le B$. Setting $\mathcal S_{\mathrm{small}}:=\mathrm{span}(S_{\mathrm{small}})$,
  $$\big\|\Pi_{\mathcal S_{\mathrm{small}}}\,P_{\mathcal C_a}\big\|_{\mathrm{op}}\ \le\ \sqrt r\,2^{\frac{B-d_{\mathrm{eff}}}{2}}.$$
  Nevertheless, in the code-merging decomposition $|0^w\rangle\otimes|\Phi\rangle=|w_{\mathrm{small}}\rangle+\sum_{b\in\mathcal A_{\mathrm{mid}}}|v_b\rangle+\sum_{a\in\mathcal A_{\mathrm{fat}}}|v_a\rangle$ (obtained by merging $T_{\mathrm{large}}=\{u:\dim_F(u)>B\}$ at threshold $\eta=(10K)^{-1}$ while setting aside $T_{\mathrm{small}}=\{u:\dim_F(u)\le B\}$), the inequalities $\|\Pi_{\mathcal S_{\mathrm{small}}}P_{\mathcal A_{\mathrm{fat}}}\|\le\epsilon$ and $\|P_{\mathcal A_{\mathrm{mid}}}P_{\mathcal A_{\mathrm{fat}}}\|\le\frac15$ DO NOT bound $\|v_{\mathrm{fat}}\|_2$ in terms of $\|\Phi\|_2$: for every $\theta\in(0,\frac\pi 2)$ with $\sin\theta\le\frac15$, the three unit vectors $u_1=(1,0,0), u_2=(\cos\theta,0,-\sin\theta), u_3=(0,0,1)\in\mathbb R^3$ satisfy $\langle u_1|u_3\rangle=0$, $|\langle u_2|u_3\rangle|=\sin\theta\le\frac15$, and yet $\cot\theta\,u_1-\csc\theta\,u_2-u_3=0$ (unbounded cancellation between $T_{\mathrm{small}}$ and $T_{\mathrm{large}}\cap S_{\mathrm{mid}}$ whenever no empty dimension gap of width $\Omega(\sqrt{K\log K})$ separates them).
- **(c) (Non-implication of `S40689` for `SC(\eta)`.)** For any $K\ge m$ and $D^*\ge ag/K-2$, the consecutive-gap law of [[S40689]] (gaps $\le\sqrt{32K\log_2(2a)}+O(\log K)$) is satisfied by a dimension profile having only $\lceil D^*/\sqrt{32K\log_2(2a)}\rceil$ terms below $D^*$ (at layer 2, $K=m^{6/5}$: $O(m^{1/5}/\sqrt{\log m})\ll K$ terms) while all remaining $K-O(m^{1/5}/\sqrt{\log m})$ terms have $\dim P_t=a-1$. Moreover, even a $1$-dimensional subspace $\mathrm{span}\{1^a\}\le\mathbb F_2^a$ has full coordinate support $|C(V)|=a$. Thus [[S40689]] alone does not bound average coordinate support in [[S40800]] / [[S40803]].

*Proof.*
**(a)** By [[S0030]] and subadditivity of $\chi$, $\chi(W_{4r+2})=2r+1\le\chi(\Psi_\varepsilon)+\chi(|0^{4r+2}\rangle)=\chi(\Psi_\varepsilon)+1$, so $\chi(\Psi_\varepsilon)\ge 2r$ for all $\varepsilon>0$. The distance computation is immediate since $|0^{4r+2}\rangle\perp W_{4r+2}$ and $\|W_{4r+2}\|_2=\sqrt{4r+2}$.

**(b)** Put $U_a:=X_F(H_{\mathcal C_a})\le\mathbb F_2^w$ ($\dim U_a\ge d_{\mathrm{eff}}$). For every $u\in U_a$ there is a signed Hermitian stabilizer $P_u=\sigma_u X_F^u Z_F^{z_u}\otimes Q_{u,R}\in H_{\mathcal C_a}$. For any $|v\rangle\in\mathcal C_a$, $P_u|v\rangle=|v\rangle$ implies $\|v(x+u,\cdot)\|_2=\|Q_{u,R}v(x,\cdot)\|_2=\|v(x,\cdot)\|_2$ for all $x\in\mathbb F_2^w$, so $\|v(x,\cdot)\|_2^2$ is constant on every coset $C\in\mathbb F_2^w/U_a$, equaling $2^{-\dim U_a}\|v|_C\|_2^2$. Set $P_{\mathrm{small}}:=\bigcup_{s\in S_{\mathrm{small}}}\pi_F(\mathrm{supp}\,s)$; then $|P_{\mathrm{small}}|\le r\cdot 2^B$, and every $|w\rangle\in\mathcal S_{\mathrm{small}}$ is supported in $P_{\mathrm{small}}\times\mathbb F_2^{n_R}$. By Cauchy–Schwarz,
$$|\langle w|v\rangle|^2\ \le\ \|w\|_2^2\sum_{x\in P_{\mathrm{small}}}\|v(x,\cdot)\|_2^2\ =\ \|w\|_2^2\sum_{C\in\mathbb F_2^w/U_a}|P_{\mathrm{small}}\cap C|\,2^{-\dim U_a}\|v|_C\|_2^2\ \le\ r\,2^{B-\dim U_a}\|w\|_2^2\|v\|_2^2,$$
yielding $\|\Pi_{\mathcal S_{\mathrm{small}}}P_{\mathcal C_a}\|_{\mathrm{op}}\le\sqrt r\,2^{(B-d_{\mathrm{eff}})/2}$. The $\mathbb R^3$ verification is direct: $\cot\theta(1,0,0)-\csc\theta(\cos\theta,0,-\sin\theta)-(0,0,1)=(0,0,0)$.

**(c)** Direct arithmetic: spacing $\lceil D^*/\sqrt{32K\log_2(2a)}\rceil$ points at step $\lfloor\sqrt{32K\log_2(2a)}\rfloor$ across $[0,D^*]$ satisfies every gap bound of [[S40689]] while leaving $K-O(D^*/\sqrt{K\log a})$ terms free at $\dim=a-1$. For $V=\mathrm{span}\{1^a\}$ ($a$ even, or $\mathrm{span}\{1^{a-1}0\}$ for $a$ odd), $\dim V=1$ while $|C(V)|\ge a-1$. $\square$

---

## 2 Obstruction

The exact single obstruction separating `S40680`'s R5-free Shell-$E_\infty$ engine from **general arbitrarily entangled** decompositions of $W_a\otimes\Phi$ and all Dicke states $D^n_k$ is pushing Theorem 1.1(b) strictly past $\alpha=\frac43$:

**Conjecture MVPR($\alpha$) (Mod-$r$ Vector-Valued Point-Rank above $4/3$; OPEN; card S40926).** *For $\alpha>\frac43$, there exist constants $c>0$ and $C\ge 0$ such that for all integers $w\ge d\ge 2$, $r\ge 0$, every vector $\Psi$ on a disjoint finite qubit set $R$ with $\chi(\Psi)\ge 2r+1$, and every exact decomposition*
$$\delta_{0^w}\otimes\Psi\ =\ \sum_{j=1}^r a_j\,s_j\ +\ \sum_{t\in S_F}c_t\,t$$
*by (arbitrarily entangled) stabilizer states $s_1,\dots,s_r$ and $t\in S_F$ on $F\cup R$ satisfying $\dim\pi_F(\mathrm{supp}\,t)\ge d$ for all $t\in S_F$, one has*
$$|S_F|\ \ge\ c\,\frac{d^\alpha}{(\log_2(2d))^C}.$$
*(Note: since $|S_F|\ge\chi(\Psi)-r\ge r+1$ by Theorem 1.1(a), $|S_F|<r+|S_F|<2|S_F|$, so bounding $|S_F|$ and bounding $r+|S_F|$ are equivalent up to factor $2$.)*

**Theorem 2.1 (Reduction: `MVPR(\alpha)` transfers Shell-$E_\infty$ to general entangled $W$-towers and Dicke states, shattering $32/25$ and $4/3$; PROVED, non-NORM-BASED reduction from [[S40926]], plus NORM-BASED layer-3 combination with [[S37385]]; card S40927).** Suppose Conjecture `MVPR(\alpha)` ([[S40926]]) holds for some $\alpha>\frac43$ with constants $c>0,C\ge 0$. Then:
- **(a) (General entangled product-step bound.)** There exists $c_1=c_1(\alpha,c,C)\in(0,\frac12]$ such that for all integers $a\ge 1$ and every nonzero vector $\Phi$ on a disjoint qubit set $R$ with $g=\chi(\Phi)$,
  $$\chi(W_a\otimes\Phi)\ \ge\ c_1\,\frac{\big(a g^2\big)^{\frac{\alpha}{2\alpha+1}}}{\big(\log_2(2a)\big)^{\frac{C}{2\alpha+1}}}.$$
  *(Remark: running the exact same proof with the unconditional bound Theorem 1.1(b) at $\alpha=4/3$ already yields the R5-free, general-entanglement bound $\chi(W_a\otimes\Phi)\ge(ag^2)^{4/11}2^{-O(\sqrt{\log_2(2a)})}$.)*
- **(b) (General $W$-tower and Dicke states shatter $4/3$ and approach $n^\alpha$.)** For every integer $k\ge 1$, every $m\ge 1$, and every $n\ge k$, putting $e_k(\alpha):=\alpha-(\alpha-1)\left(\frac{2\alpha}{2\alpha+1}\right)^{k-1}\to\alpha$ and $C_k:=C\left(1-\left(\frac{2\alpha}{2\alpha+1}\right)^{k-1}\right)\le C$,
  $$\chi\big(W_m^{\otimes k}\big)\ \ge\ c_1^{2\alpha+1}\,\frac{m^{e_k(\alpha)}}{\big(\log_2(2m)\big)^{C_k}},\qquad \chi\big(D^n_k\big)\ \ge\ c_1^{2\alpha+1}\,\frac{(n/(2k))^{e_k(\alpha)}}{\big(\log_2(2n)\big)^{C_k}}.$$
  In particular, for every $\alpha>\frac43$, $\chi(D^n_k)$ beats $n^{4/3}$ at constant $k=O_\alpha(1)$; at $\alpha=2$, $\chi(D^n_k)\ge\Omega_k(n^{2-(4/5)^{k-1}}/\log^{C_k}n)\to n^2$; and for any $\alpha>2$, taking $k=\lceil 1+\frac{\ln((\alpha-1)/(\alpha-2-\epsilon))}{\ln((2\alpha+1)/(2\alpha))}\rceil$ ($\epsilon\in(0,\alpha-2)$) settles [[S0622]] and (via [[S38018]]) [[S0023]].
- **(c) (Layer-3 combination with [[S37385]]; NORM-BASED.)** For all $m\ge 1$ and $n\ge 3$,
  $$\chi\big(W_m^{\otimes 3}\big)\ \ge\ m^{\frac{17\alpha}{5(2\alpha+1)}}\,2^{-O_{\alpha,c,C}(\sqrt{\log_2(2m)})},\qquad \chi\big(D^n_3\big)\ \ge\ n^{\frac{17\alpha}{5(2\alpha+1)}}\,2^{-O_{\alpha,c,C}(\sqrt{\log_2(2n)})}.$$
  This strictly beats [[S37820]] ($n^{32/25}$) for every $\alpha>\frac{32}{21}\approx 1.5238$, beats $n^{4/3}$ already at layer 3 for every $\alpha>\frac{20}{11}\approx 1.8182$, and reaches $n^{34/25-o(1)}=n^{1.36-o(1)}$ at $\alpha=2$.

*Proof of Theorem 2.1.*
**(a)** Choose $a_0=a_0(\alpha,c,C)\ge 2^{10}$ so that for all $a\ge a_0$: (i) $\alpha\log_2(2a)+1<a/4$; (ii) $\frac{1}{25}a^{1/\alpha}(\log_2(2a))^{C/\alpha}\ge\max(200(\alpha\log_2(2a)+1),\,400)$; (iii) $a^{1/2}>400$; and (iv) $a^{\frac{\alpha+1}{2\alpha}}>16$. Choose $c_1\in(0,\frac12]$ small enough that $c_1\le(c/27^\alpha)^{\frac{1}{2\alpha+1}}$ and $\frac12 c_1^{-(2\alpha+1)}>a_0^{\alpha-1}$ (which guarantees that $a^{\alpha-1}>\frac12 c_1^{-(2\alpha+1)}(\log_2(2a))^C$ forces $a>a_0$, since $\alpha-1>\frac13>0$).

Put $K:=\chi(W_a\otimes\Phi)$ and suppose $K<c_1(ag^2)^{\frac{\alpha}{2\alpha+1}}(\log_2(2a))^{-\frac{C}{2\alpha+1}}$. Since $K\ge\max(a/2,\,g)$:
- $g\le K\implies g<c_1^{2\alpha+1}a^\alpha(\log_2(2a))^{-C}\le c_1^{2\alpha+1}a^\alpha$, whence $K<a^\alpha$ and $\lceil\log_2(2K)\rceil\le\alpha\log_2(2a)+1$;
- $a/2\le K\implies g>(2c_1)^{-(1+\frac{1}{2\alpha})}a^{\frac{\alpha+1}{2\alpha}}(\log_2(2a))^{\frac{C}{2\alpha}}$.
Comparing the two bounds gives $a^{\frac{(2\alpha+1)(\alpha-1)}{2\alpha}}>\frac12 c_1^{-(2\alpha+1)(1+\frac{1}{2\alpha})}(\log_2(2a))^{C(1+\frac{1}{2\alpha})}$, so raising to $\frac{2\alpha}{2\alpha+1}$ gives $a^{\alpha-1}>\frac12 c_1^{-(2\alpha+1)}(\log_2(2a))^C>a_0^{\alpha-1}$, forcing $a>a_0$ (and $g>16$, $\lceil\log_2(2K)\rceil<a/4$).

Project an optimal decomposition $T$ of $W_a\otimes\Phi$ by $\Pi_{O_A}\otimes I_R$, set $D_{\max}:=\lfloor\frac{ag}{4K}\rfloor-1\le\frac a4-1$ and $L:=\lceil\frac{4K}{g}\rceil\le\frac{5K}{g}$. Then $\frac{ag}{4K}>\frac{1}{4c_1}a^{\frac{\alpha+1}{2\alpha+1}}g^{\frac{1}{2\alpha+1}}(\log_2(2a))^{\frac{C}{2\alpha+1}}>a^{1/2}>400$, so $D_{\max}\ge\frac{ag}{5K}$, and
$$\frac{D_{\max}}{L}\ \ge\ \frac{ag^2}{25 K^2}\ >\ \frac{1}{25 c_1^2}(ag^2)^{\frac{1}{2\alpha+1}}(\log_2(2a))^{\frac{2C}{2\alpha+1}}\ >\ \frac{1}{25}a^{1/\alpha}(\log_2(2a))^{C/\alpha}\ \ge\ \max\big(200\lceil\log_2(2K)\rceil,\,400\big).$$
Hence $\Delta:=\lfloor D_{\max}/L\rfloor\ge\frac{ag^2}{26 K^2}$ and $d:=\Delta-\lceil\log_2(2K)\rceil\ge\frac{99}{100}\Delta\ge\frac{ag^2}{27 K^2}\ge 2$, while $w:=a-2-D_0-\lceil\log_2(2K)\rceil>\frac a2-1>d$. Pigeonholing $L$ shells gives $r:=|M_{r^*}|\le\lfloor g/4\rfloor$, weight-$1$ averaging gives $u\in A$ with $|X_u|\le\lfloor g/4\rfloor$, and a random $w$-flat $F=e_u+V_F\subseteq\Gamma_u$ collapses $M_{\mathrm{thin}}$ to $\{e_u\}$ (exactly as in [[S40689]]). Moving $X_u$ to the LHS yields $\delta_{e_u}\otimes\Psi=\sum_{s\in M_{r^*}}c_s s|_{F\times\mathbb F_2^R}+\sum_{t\in S_F}c_t t|_{F\times\mathbb F_2^R}$ with $\chi(\Psi)\ge g-\lfloor g/4\rfloor\ge\frac34 g>\frac g2+1\ge 2r+1$ (as $g>16$) and $\dim(P_t\cap F)\ge d$ for all $t\in S_F$. By `MVPR(\alpha)` (with $2d<2a$),
$$K\ \ge\ |S_F|\ \ge\ c\,\frac{d^\alpha}{(\log_2(2d))^C}\ \ge\ \frac{c}{27^\alpha}\,\frac{(ag^2)^\alpha}{K^{2\alpha}(\log_2(2a))^C}\ \ge\ c_1^{2\alpha+1}\,\frac{(ag^2)^\alpha}{K^{2\alpha}(\log_2(2a))^C},$$
contradicting $K<c_1(ag^2)^{\frac{\alpha}{2\alpha+1}}(\log_2(2a))^{-\frac{C}{2\alpha+1}}$.

**(b)** Induct on $k\ge 1$ using $c_1^{2\alpha+1}\le\frac12$ at $k=1$ ([[S0030]]: $\chi(W_m)=\lceil m/2\rceil\ge\frac12 m$) and $c_1(c_1^{2\alpha+1})^{\frac{2\alpha}{2\alpha+1}}=c_1^{2\alpha+1}$, $\frac{\alpha}{2\alpha+1}(1+2e_k(\alpha))=e_{k+1}(\alpha)$, $\frac{C}{2\alpha+1}+\frac{2\alpha}{2\alpha+1}C_k=C_{k+1}$ at step $k\to k+1$. For $D^n_k$ ($n\ge k$), [[S0314]] + [[S3796]] give $\chi(D^n_k)\ge\chi(W_{\lfloor n/k\rfloor}^{\otimes k})$ with $\lfloor n/k\rfloor\ge\frac{n}{2k}$ and $\log_2(2\lfloor n/k\rfloor)\le\log_2(2n)$. When $\alpha>2$, choosing $k=\lceil 1+\frac{\ln((\alpha-1)/(\alpha-2-\epsilon))}{\ln((2\alpha+1)/(2\alpha))}\rceil$ gives $e_k(\alpha)\ge 2+\epsilon$, settling [[S0622]] and (via [[S38018]]) [[S0023]].

**(c)** Plug $\Phi=W_m^{\otimes 2}$ and $g=\gamma(m,m)\ge m^{6/5}2^{-O(\sqrt{\log_2(2m)})}$ ([[S37385]]) into (a): $\frac{\alpha}{2\alpha+1}(1+2\cdot\frac65)=\frac{17\alpha}{5(2\alpha+1)}$, and transfer to $D^n_3$ ($n\ge 3$) via [[S0314]] + [[S3796]] (absorbing $n\in\{3,4,5\}$ into the constant in $2^{-O(\sqrt{\log_2(2n)})}$). The threshold checks $\frac{17\alpha}{5(2\alpha+1)}>\frac{32}{25}\iff\alpha>\frac{32}{21}$ and $\frac{17\alpha}{5(2\alpha+1)}>\frac43\iff\alpha>\frac{20}{11}$ are exact. $\square$

**Restatement check on `Conj MVPR(\alpha)` (`S40926`):**
1. *Target-independent & non-circular:* Makes no mention of $W_m$, $W$-towers, or Dicke states — purely about $\delta_{0^w}\otimes\Psi$.
2. *Anchored at both ends:* Proved unconditionally at $\alpha=\frac43$ (up to $2^{-O(\sqrt{\log d})}$, `S40920`(b)), and proved at $\alpha=2$ for $r=O(1)$, gapped $s_j$ (`S40920`(c)), and product decompositions (`S40680`/`S40921`).
3. *Consistent with all known constructions & barriers:* No construction achieves even $\mathrm{poly}(d)$ (best upper bound on $E_\infty(d)$ is $2^{\lceil d/2\rceil}$); consistent with the continuous-norm barrier (`S40925`(a)) because the hypothesis is exact $\chi(\Psi)\ge 2r+1$ (requiring scale-invariant / algebraic or support-exact elimination rather than $\ell_2$-approximation alone).
4. *Not a disguised goal:* For $\alpha\in(\frac43,2]$, `MVPR(\alpha)` breaks $n^{32/25}$ and $n^{4/3}$ up to $n^2$ without implying `S0622` or `S0023`.

---

## 3 Attempts

Exact `## Attempts` lines (per `ledger/README.md`) for existing open ledger cards attacked without settling:

- For **[[S33375]]** (`Q - quadratic rank in bounded Schmidt rank class`):
  `- 2026-11-25 attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md **partial**: Average-Schmidt-Rank Shell-E_infinity ([[S40921]], [[S40922]]) strengthens [[S40681]] from worst-case Schmidt rank 2^j (loss 2^(-j)) to average Schmidt rank bar S (loss bar S^(-3/5)), giving |T| >= (1/64) bar S^(-3/5) m^(6/5) / (log2(2m))^(1/5) for W_m tensor W_m (superlinear up to bar S << m^(1/3)/log^(1/3) m) and |T| >= bar S^(-3/5) m^(34/25-o(1)) at layer 3; quadratic rank ab at a = b = m still hits the single-block E_infinity(d) = Omega(d^2/log d) ceiling.`
- For **[[S38297]]** (`Conj TG''`):
  `- 2026-11-25 attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md **partial**: Multi-Block Robust Shell-E_infinity ([[S40923]], [[S40924]]) shatters [[S40681]]'s m^2 wall for fully-product W-towers up to Omega_delta(m^(4-delta)/log m) at height O_delta(m) (and Omega(m^(2+2theta-delta)/log m) at height O_delta(m^theta)), and crosses m^2 even on a SINGLE bipartite cut W_m^(x)J tensor W_m^(x)J for J = floor(m^theta), theta > 2/5 (reaching m^(8/3-o(1)) at J = floor(m/16)); general entangled decompositions stall at the Mod-r Vector-Valued Point-Rank threshold alpha = 4/3 ([[S40920]], [[S40925]], [[S40926]]).`
- For **[[S0622]]** (`Conj fixed Dicke layer k >= n^(2+eps)`) and **[[S0351]]** (`Conj third layer constant positive`):
  `- 2026-11-25 attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md **reduced**: [[S40920]] proves Mod-r Vector-Valued Point-Rank unconditionally at alpha = 4/3 (r + |S_F| >= d^(4/3-o(1))), [[S40925]] isolates the continuous-norm and R^3 code-merging barriers above 4/3, and [[S40927]] reduces beating n^(32/25) (at alpha > 32/21), beating n^(4/3) (at alpha > 4/3), reaching n^(2-(4/5)^(k-1)-o(1)) (at alpha = 2), and settling [[S0622]]/[[S0023]] (at alpha > 2) to Conj MVPR(alpha) ([[S40926]]).`

---

## 4 Hand-back

Report file: `attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md`.
Proposed cards in `attacks/round62-dicke-beyond-32-25/cards-14/` (IDs `S40920`–`S40927`; `S40928`–`S40959` free):

1. `cards-14/S40920-unconditional-mod-r-vector-valued-point-rank-bounds.md` — **PROVED** (non-NORM-BASED in (a), NORM-BASED in (b),(c); `priority: high`). Elementary $M\ge(\chi(\Psi)-r)+\lceil d/2\rceil$, `S37384` superlinear $r+M\ge d^{4/3}2^{-O(\sqrt{\log d})}$, and support-gap/small-$r$ quadratic bound $1+\sum 2^{d_j}\ge 2^{d-\lfloor\log_2 M\rfloor-1-4\sqrt{M\log_2(2M)}}$.
2. `cards-14/S40921-pure-R-frame-averaging-support-preserving-schmidt-expansion-and-low-schmidt-middle-shell-point-rank.md` — **PROVED** (non-NORM-BASED in (a)–(c), NORM-BASED in (d); `priority: high`). Pure-$R$ `S39720` frame averaging, full-support-preserving Schmidt expansion, and $\sum_{t\in S_F}\min(R_{\mathrm{mid}}+1,\mathrm{SR}_{F|R}(t))\ge E_\infty(d-\lfloor\log_2 M\rfloor-1)\ge d^2/(128\log_2(2d))$ (repairing Referee 11 §3(1)).
3. `cards-14/S40922-average-schmidt-rank-shell-E-infinity-lower-bound-for-W-a-tensor-Phi.md` — **PROVED, NORM-BASED** (`priority: high`). $|T|\ge\frac{1}{32}\bar S^{-3/5}a^{2/5}g^{4/5}/(\log_2(2a))^{1/5}$ (plus split $(s_{\mathrm{low}},s_{\mathrm{tot}})$ form), strictly upgrading `S40681`(a),(b) from worst-case $2^{-j}$ to average $\bar S^{-3/5}$.
4. `cards-14/S40923-multi-block-robust-shell-E-infinity-lower-bound-for-W-m-tensor-J.md` — **PROVED, NORM-BASED** (`priority: high`). $\chi^{(g)}(W_m^{\otimes J})\ge 2^{-10}(Jm)^{\frac{2J}{3J+2}}g^{\frac{2J+2}{3J+2}}/(\log_2(2Jm))^{\frac{J}{3J+2}}$ (and $\bar S^{-\frac{3J}{3J+2}}$ average-Schmidt-rank form) for all $J\ge 1,m\ge 16J,g\ge\max(4,J^2 m^{-\frac{J}{J+1}})$, lifting the fixed point from $m^2/\log m$ to $(Jm)^2/\log(Jm)$.
5. `cards-14/S40924-multi-block-shell-E-infinity-breaks-m-squared-for-single-cut-and-product-W-towers.md` — **PROVED** (NORM-BASED in (a),(b), non-NORM-BASED conditional in (c); `priority: high`). Shatters $m^2$ on a SINGLE bipartite cut $W_m^{\otimes 2J}$ up to $m^{8/3-o(1)}$ (crossing $m^2$ at $J=m^{0.41}$, beating $4/3$ at $W_m^{\otimes 4}$ across $(AB)|(CD)$), pushes $\chi_{\mathrm{prod}}(W_m^{\otimes H})$ to $m^{4-\delta}/\log m$ at $H=O_\delta(m)$ (and $m^{2A-\delta}$ under `E-AND_A`).
6. `cards-14/S40925-continuous-norm-and-code-merging-barriers-for-mod-r-point-rank.md` — **PROVED** (`priority: normal`). Continuous-norm barrier $\Psi_\varepsilon=|0^{4r+2}\rangle+\varepsilon W_{4r+2}$, exact small-dim/fat-cluster orthogonality + $\mathbb R^3$ code-merging cancellation obstruction, and non-implication of `S40689` for `SC(\eta)`.
7. `cards-14/S40926-Conj-MVPR-mod-r-vector-valued-point-rank-above-four-thirds.md` — **OPEN** (`priority: high`, restatement-checked). Conjecture `MVPR(\alpha)` ($\alpha>\frac43$): $|S_F|\ge c\,d^\alpha/(\log_2(2d))^C$ whenever $\chi(\Psi)\ge 2r+1$.
8. `cards-14/S40927-MVPR-transfers-shell-E-infinity-to-general-entangled-Dicke-and-W-tower.md` — **PROVED** (non-NORM-BASED reduction in (a),(b); NORM-BASED in (c); `priority: high`). `MVPR(\alpha)` ($\alpha>4/3$) transfers Shell-$E_\infty$ to general entangled decompositions: beats $n^{4/3}$ for all $\alpha>4/3$, beats $n^{32/25}$ at layer 3 for all $\alpha>32/21$, beats $n^{4/3}$ already at layer 3 for $\alpha>20/11$, reaches $n^{34/25-o(1)}$ and $n^{2-(4/5)^{k-1}-o(1)}$ at $\alpha=2$, and settles `S0622`/`S0023` for $\alpha>2$.
