# 01 What averaging over the symmetries of T^m keeps

Notation:
- $v=\sum_{i\le k}a_is_i$ with $\|v-T^{\otimes m}\|\le\delta=\delta_m$, and $V=\mathrm{span}(s_i)$.
- $G=S_m\ltimes\langle SX\rangle^{m}$ acts on $m$ qubits. $SX$ fixes $|0\rangle+e^{i\pi/4}|1\rangle$ up to phase: $SX(|0\rangle+\zeta|1\rangle)=\zeta|0\rangle+i|1\rangle=\zeta(|0\rangle+\zeta|1\rangle)$. Modulo phases it has order 2, since $(SX)^2=iI$.

## 1. Averaging the vector loses the rank

$\bar v=\frac1{|G|}\sum_g\lambda_g\,gv$ (with the phases $\lambda_g$ that fix $T^{\otimes m}$) is again within $\delta$, but its rank is up to $k|G|$. Averaging is a contraction for the distance and not for the rank. So the averaged vector is not a candidate; what survives is the family of $|G|$ lists $gL$, all of whose spans capture at least $1-\delta^2$.

## 2. Projection onto the symmetric subspace is empty

$P_{\rm Sym}v=\sum_ia_iP_{\rm Sym}s_i$ is within $\delta$ of $T^{\otimes m}$. But the $P_{\rm Sym}s_i$ are not stabilizer states, and $m+1$ of them already span $\mathrm{Sym}$; for example, the projections of $|0\rangle^{\otimes w}|{+}\rangle^{\otimes m-w}$ have nonzero top Dicke coefficient in $w$ and are triangular in the Dicke basis. So the symmetric projection certifies only rank $m+1$. This is consistent with round 15 (only 18 symmetric stabilizer rays).

## 3. What is left: the averaged projector

$A=\frac1{|G|}\sum_gP_{gV}$ commutes with $G$ and satisfies:
- $\mathrm{tr}A=k$;
- $\langle T^{\otimes m}|A|T^{\otimes m}\rangle\ge1-\delta^2$.

Its restriction to the isotypic component of the trivial representation of $S_m$ (that is, $\mathrm{Sym}$) has trace at most $k$ and must nearly fix $T^{\otimes m}$. This is a constraint on lists only through the diagonal Dicke weights $\sum_g\|P_{\rm Sym}gs\|^2$, which again do not see stabilizer structure beyond the weight $|x|\bmod4$.

**Status.** Steps 1-2 are dead ends, recorded so that nobody repeats them. Step 3 is open: next run, compute $\langle D_w|A|D_{w'}\rangle$ for lists of the S40641 type and for product lists, and check whether near-fixing of $T^{\otimes m}$ by an operator of trace $m^{2+\epsilon}$ forces anything.
