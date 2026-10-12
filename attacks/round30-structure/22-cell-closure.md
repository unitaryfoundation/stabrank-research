# Route 22: cell closure (S1908), N bound, tower multiplicity (S1907)

Status: in progress (skeleton). Round 30, wave 2, row 22. Ids S2100-S2119.

## 0. Reading notes
(to fill: S1900-S1909, S1726, S0828, S0831, referee 21)

## 1. S1908 attack
### 1.1 Setup and notation
Route 15 notation: $s_l=\tau_l\mathbf 1_{A_l}$, $T(x)=\{l:x\in A_l\}$, $A_T=\bigcap_{l\in T}A_l$, exact region $\Omega_T=A_T^\circ=\{x:T(x)=T\}$; $T$ is *realised* if $\Omega_T\ne\emptyset$. $B^{\rm cell}=\{\tau_l\mathbf 1_{A_T}:l\in T,A_T\ne\emptyset\}$, $V^{\rm cell}=\mathrm{span}B^{\rm cell}$, $e(B')=\min\{e:\varpi^eL_V\subseteq L_{B'}\}$. For realised $T$ let $N_T$ be the $\Omega_T\times T$ matrix $(\tau_l(x))$ (unit entries), $\rho_T=\mathrm{rank}N_T$, $\Lambda_T=N_TR^T$, and $\epsilon_T=v(d_{\rho_T}(N_T))$, the exponent of $\mathrm{tors}(R^{\Omega_T}/\Lambda_T)=(K\Lambda_T\cap R^{\Omega_T})/\Lambda_T$. Put $\epsilon_T(V)=\min\{e:\varpi^et|_{\Omega_T}\in\Lambda_T\ \forall t\in L_V\}\le\epsilon_T$.

### 1.2 Cell decoupling (Proved)
**Theorem 1.2.** $e(B^{\rm cell})=\max_{T\ \rm realised}\epsilon_T(V)\le\max_T\epsilon_T$. Hence $r(V,V^{\rm cell})\le\max_T\epsilon_T$.

*Proof.* ($\le$) Let $e=\max_T\epsilon_T(V)$, $t\in L_V$. For each realised $T$ choose $f_l(T)\in R$ ($l\in T$) with $\varpi^et(x)=\sum_{l\in T}f_l(T)\tau_l(x)$ on $\Omega_T$. For the other $T$ with $A_T\ne\emptyset$ put $f_l(T)=0$. Define by Moebius inversion on the Boolean interval $[\{l\},T]$: $d_{l,T}=\sum_{l\in T'\subseteq T}(-1)^{|T\setminus T'|}f_l(T')\in R$ (every $T'\subseteq T$ has $A_{T'}\supseteq A_T\ne\emptyset$, so $f_l(T')$ is defined). At $x$ the state $\tau_l\mathbf 1_{A_T}$ is nonzero iff $l\in T\subseteq T(x)$, so
$$\sum_{T}\sum_{l\in T}d_{l,T}\tau_l\mathbf 1_{A_T}(x)=\sum_{l\in T(x)}\tau_l(x)\sum_{l\in T\subseteq T(x)}d_{l,T}=\sum_{l\in T(x)}f_l(T(x))\tau_l(x)=\varpi^et(x),$$
and $T(x)$ is realised. So $\varpi^et\in L_{B^{\rm cell}}$. ($\ge$) If $\varpi^et=\sum d_{l,T}\tau_l\mathbf 1_{A_T}$ with $d\in R$, restricting to $\Omega_U$ gives $\varpi^et|_{\Omega_U}=\sum_{l\in U}(\sum_{l\in T\subseteq U}d_{l,T})\tau_l|_{\Omega_U}\in\Lambda_U$. $\square$

So in the cell closure the problem is **local**: one cell at a time, the restricted phases on the exact region, no interaction between cells. All of the chain mechanism (propagation across cells) is gone; what is left is the thin-pattern problem on single cells (S0420, S0425, S0544, S1100).

**Lemma 1.3 (Smith ceiling; S0420's argument). Proved.** $\epsilon_T\le s(\rho_T)$, where $s(\rho)=\max v(d_\rho(N'))$ over nonsingular $\rho\times\rho$ matrices $N'$ with $\mu_4$ entries; likewise $s_{\mathbb R}(\rho)$ over $\pm1$ matrices when all ratios $\tau_l/\tau_{l'}$ on $A_T$ are real. $s(1)=0$; $s(\rho)\le v(\det N')-(\rho-2)$, $s_{\mathbb R}(\rho)\le v(\det N')-2(\rho-2)$ ($\rho\ge2$), and $v(z)=v_2(|z|^2)$ with Hadamard $|\det|^2\le\rho^\rho$.
*Proof.* Choose $\rho$ independent columns $T'$: $K\Lambda_{T'}=K\Lambda_T$, $\Lambda_{T'}\subseteq\Lambda_T$, so the exponent for $T$ is at most that for $T'$, which is at most $v(d_\rho)$ of any nonsingular $\rho$-row submatrix (S0420). $d_1=1$ (unit entries); $2\times2$ minors of unit matrices have $v\ge1$ (resp. $\pm1$: $v\ge2$), so $d_2,\dots,d_{\rho-1}$ do. $\square$

Values: $s(2)=2$, $s(3)\le3$ ($|\det|^2\le27<32$, $v(\det)\le4$), $s(4)=5$ (S0425, exhaustive), $s(5)\le8$. Real: $s_{\mathbb R}(2)=s_{\mathbb R}(3)=2$ ($3\times3$ dets $\in\{0,\pm4\}$), $s_{\mathbb R}(4)=s_{\mathbb R}(5)=4$ (S0425), $s_{\mathbb R}(6)=6$ ($2^5\mid\det$, $|\det|\le160<2^8$, so $v_2(d_6)\le7-4$; attained by $J-2I$, S0544(d)), $s_{\mathbb R}(7)\le8$ ($|\det|\le576<2^{10}$).

### 1.3 Consequences: mu = 2, 3 and real mu <= 6 (Proved)
**Corollary 1.4.** For every stabilizer basis $B$ of multiplicity $\mu$ (so $\rho_T\le|T|\le\mu$):
(a) $\mu\le3$: $\varpi^{3}L_V\subseteq L_{B^{\rm cell}}$, and $\varpi^2L_V\subseteq L_{B^{\rm cell}}$ if $\mu\le2$ (also S1900 with $L_B$). So S1908 holds at $\mu\le3$ ($3\le2\lceil\log_23\rceil=4$), in the strong form with $L_{B^{\rm cell}}$.
(b) Real ratios (e.g. all $\tau_l$ real up to a common unit): $e(B^{\rm cell})\le s_{\mathbb R}(\mu)\le2\lceil\log_2\mu\rceil$ for $\mu\le6$; in particular $\le2$ at $\mu\le3$. This proves S1909(a) (two-strand chains, real, $\mu=3$: $e(B^{\rm cell})\le2$) for **every** $L$ and every real multiplicity-3 span, and route 15's Sketch 5.3 for sign chains with real phases (if their basis has $\mu\le3$).
(c) $\mu_4$, $\mu=4$: $e(B^{\rm cell})\le5=2\lceil\log_24\rceil+1$.
(d) In general $e(B^{\rm cell})\le s(\mu)\le\mu\log_2\mu-\mu+2$: an **$n$-free, $M$-free** bound at dimension $\le\mu N$ (compare S1902: $2\mu$ at $5^\mu N$).

**$L_{B^{\rm cell}}$ is not enough at $\mu=4$ (Proved, from S0425).** S0425 found $48$ realisable $\mu_4$ pattern sets with $|P|=M=4$ and $\epsilon(P)=5$; on such a single-flat span $V^{\rm cell}=V$, $B^{\rm cell}=B$, and $e(B)=\epsilon(P)=5>4$, while $a_{\max}(V)=0$ (atoms are flats). So S1908 must be read with $L_S(V^{\rm cell})$, as stated; the strong $L_{B^{\rm cell}}$ form fails at $\mu=4$.

### 1.4 Flat cells and the reduction to local statements (Proved)
Call a realised $T$ a **flat cell** if $\Omega_T=A_T$ (no other piece meets $A_T$). Every $T$ with $|T|=\mu$ is a flat cell: a point of $A_T\cap A_l$, $l\notin T$, would have multiplicity $\mu+1$. For a flat cell let $V_T=\mathrm{span}\{\tau_l\mathbf 1_{A_T}:l\in T\}\subseteq V^{\rm cell}$ (a single-flat span of dimension $\rho_T$).

**Theorem 1.5.** $r(V,V^{\rm cell})\le\max\big(\max_{T\ \text{non-flat}}\epsilon_T,\ \max_{T\ \text{flat}}a_{\max}(V_T)\big)$.
*Proof.* Let $e$ be the right side, $t\in L_V$. For a flat cell $T$, $t\mathbf 1_{A_T}=t\mathbf 1_{\Omega_T}\in V_T$ (on $\Omega_T$, $t=\sum_{l\in T}c_l\tau_l$) and is integral, so $\varpi^et\mathbf 1_{A_T}\in L_S(V_T)\subseteq L_S(V^{\rm cell})$. Put $t'=t-\sum_{T\ \rm flat}t\mathbf 1_{A_T}$. The function $g=\varpi^et'$ is integral, vanishes on flat cells (where $0\in\Lambda_T$) and equals $\varpi^et$ on the other exact regions, where it lies in $\Lambda_T$. The ($\le$) half of Theorem 1.2 used only these two properties of $\varpi^et$, so $g\in L_{B^{\rm cell}}$. $\square$

So S1908 follows from two local statements: **(L1)** every single-flat span of dimension $\rho\le\mu$ has $a_{\max}\le2\lceil\log_2\mu\rceil$ (flat cells); **(L2)** every non-flat cell, which has $|T|\le\mu-1$, has $\epsilon_T\le2\lceil\log_2\mu\rceil$. (L1) is also **necessary**: a single-flat span of dimension $M$ is its own cell closure, with $\mu=M$. So S1908 contains the single-flat case of the refuted S0426 (refuted only by multi-flat two-strand chains), which is open since round 25 (S0131, S0425, S1100: "thin patterns"). (L2) is sufficient but not necessary (Section 1.5).

**Corollary 1.6 (S1908 for mu <= 5 real, mu <= 4 general). Proved.**
- $\mu\le4$, any phases: non-flat cells have $|T|\le3$, $\epsilon_T\le s(3)\le3$; flat cells are single-flat spans of dimension $\le4$, $a_{\max}\le4$ (S0425). So $\varpi^4L_V\subseteq L_S(V^{\rm cell})$ at $\mu=4$, and $\varpi^3L_V\subseteq L_{B^{\rm cell}}$ at $\mu\le3$.
- Real ratios, $\mu\le6$: Cor 1.4(b) already ($L_{B^{\rm cell}}$).
- Real ratios, $\mu=7$: non-flat cells $\le s_{\mathbb R}(6)=6$; so S1908 at real $\mu=7$ is equivalent (given (L1) necessity) to: real single-flat spans of dimension $7$ have $a_{\max}\le6$.
- $\mu_4$, $\mu=5$: non-flat $\le s(4)=5\le6$; S1908 at $\mu=5$ reduces to $\mu_4$ single-flat spans of dimension $5$ having $a_{\max}\le6$.
First genuinely open cases: single flat ($\mu_4$, $M=5$; real, $M=7$) and thin non-flat cells ($\mu_4$ with $5$ phases at $\mu=6$; real with $7$ phases at $\mu=8$), where the Smith ceiling exceeds $2\lceil\log_2\mu\rceil$.


## 2. Bounding N
### 2.1 Trivial bound
### 2.2 Classes with polynomial N
### 2.3 Consuming reduction card

## 3. S1907: tower multiplicity at small m

## 4. Cards

## 5. Hand-back
