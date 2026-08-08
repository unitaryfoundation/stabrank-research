# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""Is (-1)^{z_1} -- a legitimate full-support stabilizer amplitude
function -- inside the dictionary my sweeps used?"""
import numpy as np
from itertools import product
n = 3
P = list(product([0,1],repeat=n))
E = [(a,b) for a in range(n) for b in range(a+1,n)]
mine = []
for d in product([0,1],repeat=n):                 # my dictionary
    for q in product([0,1],repeat=len(E)):
        mine.append([ (1j)**sum(d[v]*z[v] for v in range(n)) *
                      (-1.0)**sum(q[e]*z[x]*z[y] for e,(x,y) in enumerate(E))
                      for z in P])
mine = np.array(mine)
target = np.array([(-1.0)**z[0] for z in P])
hit = any(np.allclose(row/row[0], target/target[0]) for row in mine)
print("my dictionary size:", len(mine))
print("(-1)^{z_1} present in my dictionary:", hit)
# carry identity check: i^{integer sum} = i^{sum mod 2} * (-1)^{e_2}
ok = True
for z in product([0,1],repeat=4):
    s = sum(z)
    e2 = sum(z[i]*z[j] for i in range(4) for j in range(i+1,4)) % 2
    if abs((1j)**s - (1j)**(s % 2) * (-1)**e2) > 1e-12: ok = False
print("carry identity i^s = i^(s mod 2)(-1)^{e_2} holds:", ok)
print("=> my dict = {i^(d.z)(-1)^(cross-term q)}; the TRUE full-support")
print("   dictionary also allows LINEAR terms in q, a factor 2^n more.")
