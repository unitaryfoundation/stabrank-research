# Referee report on S44621

Referee: fresh-context agent, 2026-12-03. Object: the `## Statement` of S44621 (parts 1 and 2). Proof: `01-floor.md`, Theorem 3 and Corollary 4. Lemmas 1 and 2 there are the Statement of [[S44620]] (parts 1, 2, 3), taken as given; only their application is checked.

## Step 1. Pigeonhole over scale intervals

- $a=4k^2>1$, $b=6k\log_2(2k)>0$, $T_0=0$, $T_{t+1}=aT_t+b$. So $T_t$ is strictly increasing and the $K+1$ half-open intervals $(T_t,T_{t+1}]$, $0\le t\le K$, are pairwise disjoint.
- There are $K=\binom k2$ numbers $D_{ij}$ ($i<j$). Each lies in at most one interval, so at most $K$ intervals are hit and some $t\le K$ has none. Correct. ($T_{K+1}$ is defined, so $t=K$ is allowed.)
- Remark: $D_{ij}=0$ is possible for independent states (e.g. $|0\rangle,|1\rangle$, orthogonal with equal Lagrangians). Such values lie in no interval and are joined at every scale. Harmless; see Step 3.

## Step 2. Clusters, diameter, cross-cluster entries

- Edges: $D_{ij}\le T_t$; clusters = connected components. In a component of size $m$, any two indices are joined by a path of at most $m-1\le k-1$ edges, so by S44620(1) (triangle inequality) $D_{ij}\le(m-1)T_t\le(k-1)T_t$. Correct.
- Across clusters there is no edge, so $D_{ij}>T_t$; the interval $(T_t,T_{t+1}]$ is empty of distances, so $D_{ij}>T_{t+1}$. By S44620(1), $|G_{ij}|\in\{0,2^{-D_{ij}/2}\}$, hence $|G_{ij}|<2^{-T_{t+1}/2}$. Correct (phase-independent, so the rephasing is irrelevant here).

## Step 3. Blocks and Lemma 2

- Each diagonal block of $G_0$ is the Gram matrix of a sublist of an independent list, hence of an independent list of $m$ unit stabilizer states. $\lambda_{\min}(G_0)$ is the minimum over blocks.
- $T_t$ is in general not an integer. Since the $D_{ij}$ are integers, $D_{ij}\le(k-1)T_t$ implies $D_{ij}\le\Delta:=\lfloor(k-1)T_t\rfloor$, an integer $\ge0$; the diagonal $D_{ii}=0\le\Delta$ too. So S44620(3) applies exactly as stated, giving $\lambda_{\min}\ge2^{-2m\Delta}m^{-5m/2}$.
- Monotonicity: $\Delta\ge0$ makes $2^{-2m\Delta}$ nonincreasing in $m$, and $m^{-5m/2}$ is decreasing for $m\ge1$; with $m\le k$ and $\Delta\le(k-1)T_t$ this gives $\ge2^{-2k(k-1)T_t}k^{-5k/2}=L_t$. Correct. A block with $\Delta=0$ (including the $D=0$ case of Step 1) is covered by the same lemma.
- The eigenvalues of $G$ do not depend on the phases of the states, so applying S44620(3) (stated for the Gram matrix with no phase condition) is legitimate.

## Step 4. Operator norm of $E$ and Weyl

- $E$ is Hermitian, zero on the diagonal blocks, with at most $k-m\le k-1$ nonzero entries per row, each of modulus $<2^{-T_{t+1}/2}$. For Hermitian $E$, $\|E\|\le\max_i\sum_j|E_{ij}|$ (Schur test), so $\|E\|\le(k-1)2^{-T_{t+1}/2}$. Correct; $E=0$ when there is one cluster.
- Weyl: $\lambda_{\min}(G_0+E)\ge\lambda_{\min}(G_0)-\|E\|\ge L_t-(k-1)2^{-T_{t+1}/2}$. Correct.

## Step 5. The recursion is large enough

- $(k-1)2^{-T_{t+1}/2}\le L_t/2$ is, after $\log_2$, $T_{t+1}\ge2+2\log_2(k-1)+4k(k-1)T_t+5k\log_2k$. I re-derived this; it matches the file (for $k=2$ the term $\log_2(k-1)=0$).
- $aT_t=4k^2T_t\ge4k(k-1)T_t$ as $T_t\ge0$.
- $b=6k\log_2(2k)=6k+6k\log_2k$, and $6k+6k\log_2k\ge2+2\log_2(k-1)+5k\log_2k$ iff $6k+k\log_2k\ge2+2\log_2(k-1)$, true for all $k\ge2$ since $6k\ge12$ and $2\log_2(k-1)<6k-2$. Correct.
- Hence $\lambda_{\min}(G)\ge L_t/2\ge L_K/2$, since $t\le K$, $T_t\le T_K$, and $L$ is decreasing in $T$.

## Step 6. Constants

- $T_K=b(a^K-1)/(a-1)\le ba^K/(4k^2-1)$, so $2k(k-1)T_K\le\frac{2k(k-1)}{4k^2-1}ba^K\le ba^K$ since $2k(k-1)\le4k^2-1$. The file writes the factor as $\frac{2k^2}{4k^2-1}$, a valid (larger) upper bound, still $\le1$.
- $a^K=(4k^2)^{k(k-1)/2}=(2k)^{k(k-1)}$. So $2k(k-1)T_K\le6k\log_2(2k)(2k)^{k(k-1)}$.
- $L_K/2=\tfrac12k^{-5k/2}2^{-2k(k-1)T_K}\ge\tfrac12k^{-5k/2}2^{-6k\log_2(2k)(2k)^{k(k-1)}}=c(k)$. Correct.
- $k=1$: a single unit vector has Gram $[1]$, $\lambda_{\min}=1=c(1)$. So part 1 holds for all $k\ge1$ and all $n$; nothing in the argument depends on $n$.

## Step 7. Monotonicity of $c$

- For $k\ge2$, $c(k)$ is a product of $\tfrac12$, $k^{-5k/2}$ (decreasing) and $2^{-E(k)}$ with $E(k)=6k\log_2(2k)(2k)^{k(k-1)}$ (increasing). So $c$ is decreasing on $k\ge2$, and $c(2)=\tfrac12\cdot2^{-5}\cdot2^{-192}<1=c(1)$. So $c$ is nonincreasing on $k\ge1$. Correct.

## Step 8. Corollary 4 (part 2 of the Statement)

- $W$ is spanned by $k\ge1$ unit vectors, so $W\ne0$. A maximal linearly independent sublist spans $W$ (each other list element is dependent on it), so it is a basis of $W$ of size $1\le d\le k$, consisting of unit stabilizer states in $W$.
- $d=1$: Gram $[1]$, $\lambda_{\min}=1\ge c(k)$ (this is the $\dim W=1$ case). $d\ge2$: Theorem 3 gives $\lambda_{\min}\ge c(d)\ge c(k)$ by Step 7. Correct.
- Fidelity: for unit $u=\sum_jc_jb_j$, $\langle b_i|u\rangle=(Gc)_i$, so $\sum_i|\langle b_i|u\rangle|^2=c^*G^2c$. As $G\succeq0$, $G^2-\lambda_{\min}G=G^{1/2}(G-\lambda_{\min})G^{1/2}\succeq0$, so $c^*G^2c\ge\lambda_{\min}c^*Gc=\lambda_{\min}\|u\|^2=\lambda_{\min}$. Some $i$ has $|\langle b_i|u\rangle|^2\ge\lambda_{\min}/d\ge c(k)/k$, and $s=b_i$ is a unit stabilizer state in $W$. Correct.
- The Statement's "some sublist of the spanning list is a basis" is exactly what the proof provides.

## Required fixes

None.

## Optional fixes

1. Theorem 3, Constants: replace $\frac{2k^2}{4k^2-1}$ by $\frac{2k(k-1)}{4k^2-1}$ (the written factor is a correct upper bound, but the step reads as if it were an identity).
2. Theorem 3, Split: say explicitly that $\Delta=\lfloor(k-1)T_t\rfloor$ is used because $T_t$ is not an integer and the $D_{ij}$ are, and that $2^{-2m\Delta}m^{-5m/2}$ is nonincreasing in $m$ (both are used silently; both are true).
3. Theorem 3, Split: name the bound $\|E\|\le\max$ row sum (Schur test / Gershgorin for Hermitian matrices).
4. Corollary 4: $c(1)=1$ is already part of the definition in the card; "read as 1" can go.
5. Optional remark: $D_{ij}=0$ can occur for distinct independent (orthogonal) states; it is handled since such pairs are always in one cluster and Lemma 2 covers $\Delta=0$.

Verdict: Correct
