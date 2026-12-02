# Referee report: S41805

Referee: fresh-context subagent, 2026-12-02. Not the prover.

## Card and statement

S41805, "Compressing Bell labels with at most $2k+1$ linear hashes". In the setting of S41804, with $r=\dim H$ and a character whose label set $\mathcal S$ satisfies $1\le|\mathcal S|\le2^{2k-r}$, put $\ell=2k-r+1$ and $U=\sum_{v\in\mathcal S}|B_v\rangle_{AB}|v\rangle_C$. Claim: there are at most $2k+1$ linear maps $h:\mathbb F_2^{2k}\to\mathbb F_2^\ell$ such that each $V_h=\sum_{v\in\mathcal S}t_v|B_v\rangle|h(v)\rangle$ has widths $(k,k,\ell)$ and is preparable up to a nonzero scalar from $m(2K+L)$ magic states by a postselected stabilizer circuit, and for every tripartite spectral point $F$ (S41561) some $h$ in the family has $\log_2F(V_h)\ge\log_2F(U)-\log_2(2k+1)$.

## What I read

- The card `ledger/cards/S41805-compressing-Bell-labels-with-linear-hashes.md`.
- Its `uses`: `ledger/cards/S41804-preparing-a-partial-swap-character-sector-from-T-states.md` and `ledger/cards/S41561-spectral-points-spectral-distance-and-tripartite-qubit-tensors.md` (definition of spectral points; its Description records invariance under nonzero scalars, subadditivity $\phi(U+V)\le\phi(U)+\phi(V)$, and monotonicity under restriction, which I take as given with the card).
- `attacks/round65-exponent/exponent-proof.md`: preamble (lines 1-12), sections S41802-S41803 for notation, section S41805 (lines 83-91).

## Step-by-step check

1. **$\ell$ is a valid width.** $r\le\dim C_0^m\le mL\le mK=k$ since every $b_i\ge1$, so $\ell\ge k+1\ge2$. Not needed for truth, but the maps are nondegenerate objects.

2. **Collision probability.** Let $h$ be a uniformly random $\ell\times2k$ binary matrix. For $v\ne v'$, $h(v)-h(v')=h(v-v')$ is uniform on $\mathbb F_2^\ell$, so $\Pr[h(v)=h(v')]=2^{-\ell}$. By the union bound, for fixed $v\in\mathcal S$, $\Pr[v\text{ not isolated}]\le(|\mathcal S|-1)2^{-\ell}\le(2^{2k-r}-1)2^{-(2k-r+1)}<1/2$. Verified.

3. **Family of $2k+1$ hashes.** For $2k+1$ independent hashes, $\Pr[v\text{ isolated by none}]<2^{-(2k+1)}$. A union bound over $|\mathcal S|\le2^{2k}$ labels gives failure probability $<2^{2k}2^{-(2k+1)}=1/2<1$. So a fixed family of $2k+1$ hashes (fewer after removing repeats, hence "at most") isolates every $v\in\mathcal S$ under at least one member. The family does not depend on $F$, which matches the quantifier order of the statement ("there exist hashes ... for every $F$ one of those"). Verified.

4. **Preparation of $V_h$.** Start from $\widetilde U_\sigma$ of S41804 (the $t_v$ of S41805 are those of S41804). Compute $h(v)$ into $\ell$ fresh $|0\rangle$ ancillas with CNOTs: $\sum t_v|B_v\rangle|v\rangle|h(v)\rangle$. Postselect the $2k$ old label qubits on $|+\rangle^{\otimes2k}$ (Pauli $X$ outcomes $+1$): $\langle+^{2k}|v\rangle=2^{-k}$ for every $v$, leaving $2^{-k}V_h$. Composing with the S41804 circuit gives a postselected stabilizer circuit on the same $m(2K+L)$ T states. Widths $(k,k,\ell)$. $V_h\ne0$ because the $B_v$ are orthonormal and $\mathcal S\ne\emptyset$. Verified.

5. **Local decoding maps.** Assign each $v\in\mathcal S$ to one hash of the family that isolates it; let $A_h$ be the labels assigned to $h$, so the $A_h$ partition $\mathcal S$. Define $M_h:(\mathbb C^2)^{\otimes\ell}\to(\mathbb C^2)^{\otimes2k}$ on basis vectors by $M_h|h(v)\rangle=t_v^{-1}|v\rangle$ for $v\in A_h$ and $M_h|b\rangle=0$ otherwise. This is well defined: distinct $v,v''\in A_h$ have $h(v)\ne h(v'')$ by isolation. For $v\in\mathcal S\setminus A_h$, $h(v)$ is not the bucket of any $v''\in A_h$ (again by isolation of $v''$), so it is killed. Hence $(I_A\otimes I_B\otimes M_h)V_h=\sum_{v\in A_h}|B_v\rangle|v\rangle$, and summing over the family gives exactly $U$. Verified.

6. **Spectral inequality.** $F$ is monotone under restriction, so $F((I\otimes I\otimes M_h)V_h)\le F(V_h)$; the restricted tensors and $U$ all lie in $V_A\otimes V_B\otimes(\mathbb C^2)^{\otimes2k}$, so subadditivity applies and $F(U)\le\sum_hF(V_h)\le(2k+1)\max_hF(V_h)$. Taking $\log_2$ of the maximising $h$ gives the claim. Since $U\ne0$, $F(U)\ge1>0$ (restrict to the scalar $1$ by local functionals), so no $\log0$ issue arises. Verified.

The inverse phases $t_v^{-1}$ appear only inside the local maps $M_h$, which may be arbitrary linear maps; the physically prepared object is $V_h$, as the card says.

## Issues

- (minor) The proof file writes $K$ for $|\mathcal S|$ (from S41802) while S41803/S41804 use $K$, $K_0$ for $\sum_ib_i$; the card itself uses $|\mathcal S|$ correctly.
- (minor) The card's statement takes the phases $t_v$ from S41804 implicitly ("In [[S41804]] take ..."); this is the intended reading and is how step 4 uses it.
- (remark, not an issue for this card) The statement is for tripartite spectral points. The proof uses only monotonicity under restriction and subadditivity, which S41561 records for spectral points on any party set $S\supseteq\{A,B,C\}$. So the same inequality holds for the points $F_S$ at larger site sets that the proof file's S41806 step ("at any fixed triangle") may need; a downstream referee should check that S41806 cites it in the form it uses.

No essential issue.

Verdict: Correct
