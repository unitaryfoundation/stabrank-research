# Single-qubit split recursion for two-local lists (run 140; notes)

**Notation.** $|T\rangle\propto|0\rangle+e^{i\pi/4}|1\rangle$ and $F=\cos^2(\pi/8)$. Then $\langle T|X|T\rangle=\langle T|Y|T\rangle=1/\sqrt2$ and $\langle T|Z|T\rangle=0$. For a list $L$ on a qubit set $Q$ with $|Q|=m$, put $c(L)=\|P_{\mathrm{span}L}T^{\otimes Q}\|^2$.

**Split.** Let $g=\pm P_j$ be a single-qubit Pauli with eigenvectors $e_\pm$, and put $w_\pm=|\langle e_\pm|T\rangle|^2$. Then
$$c(L)\le w_+\,c(L'_+)+w_-\,c(L'_-),\qquad L'_\pm=\{\langle e_\pm|_js\ne0:s\in L\}\ \text{on }Q\setminus j .$$
The proof is the syndrome split of [[S44061]] for one Pauli, followed by factoring out qubit $j$.
- The weights are $(w_+,w_-)=(\frac12,\frac12)$ for $Z$, and $(F,1-F)$ for $X$ and $Y$.
- Each vector $\langle e_\pm|_js$ is again two-local. A pair $\{j,k\}$ of $s$ becomes a singleton at $k$, so the class is closed under splits and splits only break pairs.

**Accounting.** Unfold the recursion down to leaves holding one term, or no qubits.
- A leaf with one term on $m'$ qubits contributes at most $F^{m'}$, by multiplicativity of the stabilizer fidelity of $T$ powers.
- Relative to $F^m$, a split whose two branches keep all $k$ terms costs a factor $(w_++w_-)/F=1/F$.
- A *heavy* split, with $g$ fixing $\alpha k$ terms, costs nothing: the larger branch has weight at most $F$, and the smaller branch has at most $(1-\alpha)k$ terms. This gives the frame recursion $N(k,m)\le N(k,m-1)+N((1-\alpha)k,m-1)$ of [[S43860]], hence $N\le(m+1)^{\ln k/\alpha}$.
- Most heavy splits even gain: when the fixed terms sit in $|{-}\rangle$, the large branch has weight $1-F$, and in the $Z$ basis it has weight $\frac12<F$.

So $c(L)\le(m+1)^{\ln k/\alpha}F^{m-D}$, where $D$ is the largest number of *unproductive* splits on a root-to-leaf path. LOWCAP follows if $D\le(1-c)m$.

**When a heavy Pauli exists.** Let $s_j$ be the number of terms in which $j$ is a singleton. Some signed Pauli at $j$ fixes at least $s_j/6$ terms. So if $\max_js_j\ge\beta k$, there is a heavy split with $\alpha=\beta/6$. Otherwise (case B) every qubit is paired in more than $(1-\beta)k$ terms, so the average pair count per term is $\rho>(1-\beta)m/2$.

**Within one segment (no shrink of $k$).** Put $\Delta=m/2-\rho\ge0$. Case B needs $\Delta<\beta m/2$.
- A case-B split on $Z_j$ breaks at least $(1-\beta)k$ pairs, so it raises $\Delta$ by at least $\frac12-\beta$.
- A heavy split that keeps all terms lowers $\Delta$ by at most $\frac12$.
- So in a segment with $H$ heavy splits, $D\le(\beta m+H)/(1-2\beta)+1$. With $D+H\le m$ this gives $D\le\frac{(1+\beta)m}{2-2\beta}+O(1)$, about $m/2$.
- That is enough: $F^{m/2}$ is exponentially small.

**Obstacle: resets at shrinks.** In the branch where $k$ drops to $(1-\alpha)k$, the terms removed may be the singleton-rich ones, so $\rho$ can jump back to $m/2$ and $\Delta$ to $0$. A path has up to $S=\ln k/\alpha$ segments, and the bound becomes $D\lesssim(S\beta m+H)/(1-2\beta)$. Since $S\beta=6\ln k$, this is useless.

Next run:
- a potential that survives term removal (per-term pair counts never increase; an average over the *final* list of a path);
- or a choice of heavy Pauli that removes pair-rich terms preferentially;
- check the fidelity facts: entangled two-qubit stabilizer states have fidelity at most $\frac12$ with $T^{\otimes2}$, so each pair also costs the term a factor $(2F^2)^{-1}\approx0.686$.
