#!/usr/bin/env python3
r"""Derived constants for writeup/dicke/main.tex.

Change ONLY the table S below (and \Srecm, \SrecV in the paper's preamble);
then run this and copy the printed values into the DERIVED block of the
preamble.  Nothing in the text hard-codes these numbers.

  \csym        = log2(S[m*])/m*            (rounded UP, so c_sym <= csym stays true)
  \uniconsharp = 2^{max_{u<m*} (log2 S(u) - csym*u)}   (rounded UP)
  \unicon      = any convenient C >= uniconsharp
  \stein       = -min_sigma sigma*(csym - H(1/sigma))  (rounded DOWN)
  \steinsig    = the minimising sigma
"""
import math

# S(m) upper bounds, m -> value.  S(0)=1 by convention.
S = {0:1, 1:2, 2:3, 3:4, 4:5, 5:6, 6:8, 7:13, 8:15, 9:18,
     10:24, 11:36, 12:45, 13:54, 14:86}

def H(x):
    return 0.0 if x in (0.0, 1.0) else -x*math.log2(x) - (1-x)*math.log2(1-x)

mstar = min((math.log2(S[m])/m, m) for m in S if m >= 1)[1]
csym_exact = math.log2(S[mstar])/mstar
csym = math.ceil(csym_exact*1e5)/1e5            # round UP: c_sym <= csym must stay true

sharp = max(math.log2(S[u]) - csym*u for u in S if u < mstar)
uniconsharp = math.ceil(2**sharp*100)/100       # round UP

grid = [1 + i*1e-4 for i in range(1, 200000)]
val, sig = min((s*(csym - H(1/s)), s) for s in grid)
stein = math.floor(-val*100)/100                # round DOWN

print(f"\\Srecm        {mstar}")
print(f"\\SrecV        {S[mstar]}")
print(f"\\csym         {csym:.5f}      (exact {csym_exact:.7f})")
print(f"\\csymlong     {csym_exact:.7f}")
print(f"\\uniconsharp  {uniconsharp:.2f}")
print(f"\\unicon       >= {uniconsharp:.2f}  (we state {S[mstar]}, a safe weakening)")
print(f"\\stein        {stein:.2f}       (exact {-val:.4f})")
print(f"\\steinsig     {sig:.2f}")

# ---------------------------------------------------------------- the table
MSHOW = [m for m in sorted(S) if m >= 3]
EXACT = {3, 4, 5, 6}          # values known exactly (S(6)=8 is proved)

def row(cells):
    return " & ".join(cells) + r"\\"

def cell(m):
    v = (r"\mathbf{%d}" % S[m]) if m == mstar else str(S[m])
    return ("$%s$" % v) if m in EXACT else (r"$\le%s$" % v)

def ecell(m):
    e = math.log2(S[m]) / m
    v = (r"\mathbf{%.4f}" % e) if m == mstar else ("%.3f" % e)
    v = v.replace("0.", ".", 1)
    return ("$%s$" % v) if m in EXACT else (r"$\le%s$" % v)

hdr  = row(["$m$"] + [f"${m}$" for m in MSHOW])
vals = row(["$S(m)$"] + [cell(m) for m in MSHOW])
exps = row([r"$\frac1m\log_2S(m)$"] + [ecell(m) for m in MSHOW])
print()
print(r"Table 1 body (replaces everything between \toprule and \bottomrule):")
print(hdr)
print(r"\midrule")
print(vals)
print(exps)

# ------------------------------------------------- the enforced cross-check
print()
env = {m: min(math.log2(S[j])/j for j in S if 3 <= j <= m) for m in MSHOW}
fail = []
if abs(env[max(MSHOW)] - math.log2(S[mstar])/mstar) > 1e-12:
    fail.append(f"the envelope ends at {env[max(MSHOW)]:.6f} but the record row m={mstar} "
                f"gives {math.log2(S[mstar])/mstar:.6f}: the record is not the minimum of the table")
for m in MSHOW:
    if math.log2(S[m])/m < math.log2(S[mstar])/mstar - 1e-12:
        fail.append(f"m={m} has log2 S/m = {math.log2(S[m])/m:.6f}, BELOW the declared record "
                    f"m={mstar} ({math.log2(S[mstar])/mstar:.6f}): \\Srecm/\\SrecV are stale")
if csym < csym_exact - 1e-12:
    fail.append(f"csym={csym} rounds DOWN past the true {csym_exact:.7f}: the bound would be false")
if uniconsharp < 2**sharp - 1e-12:
    fail.append("uniconsharp rounds down past the true maximum")
if fail:
    print("*** CROSS-CHECK FAILED ***")
    for f in fail:
        print("  !", f)
    raise SystemExit(1)
print("cross-check OK: the record row is the minimum of the table, and every")
print("derived constant is rounded in the direction that keeps the paper true.")
print()
print("envelope min_{m'<=m} log2 S(m')/m':")
for m in MSHOW:
    print(f"  m={m:2d}  S<={S[m]:3d}  log2S/m={math.log2(S[m])/m:.5f}  envelope={env[m]:.5f}")
