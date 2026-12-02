# Referee report: S41806

Referee: fresh-context subagent (Agent B round, 2026-12-02). I did not write any card of the round-65 chain.

## Card and statement

S41806, "Tripartite stabilizer cap and transport to the partial-swap rectangle". Two claims.

(a) Cap. With registers $A,B,C$ at $(w,z),(-w,z),(0,0)$, $z=\sqrt{1-w^2}$, $0<w<1$ (so $W_3=1+w$), every stabilizer state $s$ of widths $(k,k,\ell)$ has raw price $P(s)\le 2wk+(1-w)\ell$.

(b) Rank bound. For $0<u<1$, $v=\sqrt{1-u^2}$, $W_4=2(u+v)$, $H$ the grouped swap space of S41804 of dimension $r$ with rectangle error $E<1$ (S41802), $\ell=2k-r+1$, $0<\eta<1$, $D_\eta=\sqrt{1-2\eta(uw+vz)+\eta^2}$:
$\log_2\chi(T^{\otimes m(2K+L)})\ge\frac{2k(1-D_\eta)/\eta+W_4\log_2(1-E)/(2\eta)-2wk-(1-w)\ell}{1+w}-\log_2(2k+1)$.

## What I read

- The card, and the cards in `uses`: S0001 (via the index), S41567 (BFG normal form, refereed), S41801 (compatible planar prices), S41802 (projector price), S41805 (hashing). Also S41561 (definition of spectral points and its listed facts) and S41804 (preparation), which S41805 and the statement rely on.
- `attacks/round65-exponent/exponent-proof.md` in full; the cited section is lines 93-109; the final displayed inequality of the card is derived in lines 113-119 (section S41807).

## Step-by-step check

### Step 1. Prices are additive over tensor factors and blind to local invertible maps

For a fixed ambient set $S$, $P=W(S)\log_2F_S$ with $F_S$ a spectral point (S41801, S41561). $F_S$ is multiplicative under the party-wise tensor product, invariant under nonzero scalars and invertible local maps, and $F_S=1$ on nonzero product vectors (facts listed in S41561). So $P(X\otimes Y)=P(X)+P(Y)$ when legs sit at the same sites, local Cliffords and qubit reorderings inside a register do not change $P$, and a local $|0\rangle$ has price $0$. Verified.

### Step 2. Prices of the BFG building blocks at the triangle

- EPR between $A$ and $B$: wire of length $\|(w,z)-(-w,z)\|=2w$. Weights $w+w=2w$. Equal.
- EPR between $A$ (or $B$) and $C$: length $\sqrt{w^2+z^2}=1$. Weights $w+(1-w)=1$. Equal.
- GHZ on $A,B,C$: price $W(\{A,B,C\})$, the semiperimeter $(2w+1+1)/2=1+w$ (S41801, common binary label). Weights $w+w+(1-w)=1+w$. Equal.
- Local $|0\rangle$: price $0\le$ its weight, which is $w>0$ or $1-w>0$.

S41567 writes $s$, after local Cliffords, reordering and a nonzero scalar, as a product of these blocks, each qubit in exactly one block, EPR pairs only between two distinct registers. Summing: $P(s)\le\sum_{\text{qubits}}\text{weight}=2wk+(1-w)\ell$. Claim (a) verified. Hypotheses of S41567 (an $n$-qubit stabilizer state split into three registers) hold.

### Step 3. Character sector and the tensor $U$

$H$ has $2^r$ characters, and their sectors partition the $2^{2k}$ Bell labels. Every sector is nonempty: the swap sign of the group $i$ on label $v$ is $s_i(v)=\sum_{j\in\text{group }i}x_jy_j$, the map $v\mapsto s(v)\in\mathbb F_2^{mL}$ is onto, and every character of $H$ is $h\mapsto(-1)^{\langle h,s\rangle}$ for some $s$. So some sector has size $1\le|\mathcal S|\le2^{2k-r}$, as S41805 requires. I checked that a single swap maps the Bell vector $(x,y)$ to $(-1)^{xy}$ times itself, so $\Pi_\sigma=\sum_{v\in\mathcal S}|B_v\rangle\langle B_v|$ and it is real symmetric. Since $r\le m\dim C_0\le mL\le k$, $\ell\ge k+1\ge1$.

### Step 4. Two-copy contraction: $2\eta P(U)\ge P(X)$

Copy 1 of $U$ has legs $A_1,B_1,C_1$ at $\eta(w,z),\eta(-w,z),0$; copy 2 is its point reflection through the origin (a rotation by $\pi$), legs $A_2,B_2,C_2$ at $-\eta(w,z),\eta(w,-z),0$. By scaling and congruence (S41801) each copy has price $\eta P(U)$, $P(U)$ taken at the unit triangle. Their party-wise product has price $2\eta P(U)$, with $V_{C_1}\otimes V_{C_2}$ grouped at the origin. The functional $\sum_c\langle c|\langle c|$ at the origin is a local linear map, so by monotonicity the result $X=\sum_{v\in\mathcal S}|B_v\rangle_{A_1B_1}|B_v\rangle_{A_2B_2}$ has $P(X)\le2\eta P(U)$. Because $B_v$ is real, $X$ is the four-leg tensor of $\Pi_\sigma$ with inputs $A_1B_1$ and outputs $A_2B_2$. Verified.

### Step 5. Transport to the rectangle: $P(\Pi_\sigma)\le2\eta P(U)+4kD_\eta$

The terminals of S41802 are $A_{\rm in}=(u,v)$, $B_{\rm in}=(-u,v)$, $A_{\rm out}=(-u,-v)$, $B_{\rm out}=(u,-v)$; the identity joins $A_{\rm in}$ to $A_{\rm out}$, matching $X$, whose identity part pairs $A_1$ with $A_2$. Send $A_1\to A_{\rm in}$, $B_1\to B_{\rm in}$, $A_2\to A_{\rm out}$, $B_2\to B_{\rm out}$. Each distance is $\|(u,v)-\eta(w,z)\|$ up to a reflection, and $\|(u,v)-\eta(w,z)\|^2=1-2\eta(uw+vz)+\eta^2=D_\eta^2$ since both vectors are unit. Each leg carries $k$ qubits, so tensoring $k$ binary wires of length $D_\eta$ (price $kD_\eta$ by S41801 and multiplicativity) and contracting at the leg site (local map) moves the leg. Four legs give $+4kD_\eta$. As $\eta<1$, no leg site coincides with a terminal. Verified.

Combined with S41802 (applied with grouped $|h|=d(h)$, $E<1$): $P(U)\ge 2k(1-D_\eta)/\eta+W_4\log_2(1-E)/(2\eta)$. The scalar $|H|^{-1}$ and the normalization of the Bell vectors do not matter.

### Step 6. From prices to stabilizer rank

Take $S$ to be the unit triangle, so $F:=F_S$ is a three-party spectral point and $\log_2F=P/(1+w)$. S41805 applies to this $F$ and gives a prepared $V_h$ of widths $(k,k,\ell)$ with $\log_2F(V_h)\ge P(U)/(1+w)-\log_2(2k+1)$. If $V_h=\sum_{i\le s}c_is_i$ then subadditivity, scalar invariance and Step 2 give $F(V_h)\le s\,2^{(2wk+(1-w)\ell)/(1+w)}$. A Clifford circuit with stabilizer ancillas and Pauli postselection maps $T^{\otimes m(2K+L)}$ to $cV_h$, $c\ne0$, and each stabilizer to a stabilizer or zero. So $\chi(V_h)\le\chi(T^{\otimes m(2K+L)})$. Here $V_h\ne0$ because $\mathcal S\ne\emptyset$ and the $B_v$ are orthonormal. Chaining these gives the displayed inequality exactly, with the same signs and denominators. Verified.

## Issues

1. (minor) The card's proof pointer covers only the cap and the transport. The last inequality of the Statement is derived in the next section of the note (lines 113-119, "S41807"). Nothing is missing, but the pointer should include it.
2. (minor) The Statement uses $m,K,L,\sigma$ without defining them; they come from S41804 and S41805. Which character is meant is left implicit. Any sector with $|\mathcal S|\le2^{2k-r}$ works (Step 3), and the conclusion does not depend on the choice.
3. (minor) In the note, $K$ denotes the sector dimension (line 22) and also $\sum_ib_i$ in the cards. The meaning is clear from context.
4. (minor) The note's sentence "the tripartite normal form ... gives the claim including unused local qubits" is terse. Step 2 above writes the argument out; it uses only S41567 as stated.

## Verdict

Verdict: Correct
