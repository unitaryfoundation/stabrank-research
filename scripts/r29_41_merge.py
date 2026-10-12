"""Route 41: merge chunk outputs of r29_41_rank3.py (R41_CHUNK=i,k) into the standard file.
Usage: python3 scripts/r29_41_merge.py N NAME J K   (expects chunks c0ofK .. c(K-1)ofK)
"""
import sys, json
n, name, J, K = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
base = f"attacks/round29-depth/data/r29_41_rank3_n{n}_{name}{J}"
out = None
for i in range(K):
    B = json.load(open(f"{base}_c{i}of{K}.json"))
    if out is None:
        out = {k: v for k, v in B.items()}
        seen = {r: {tuple(sorted(map(tuple, D["states"]))) for D in B[f"rank{r}"]} for r in (2, 3)}
        continue
    for r in (2, 3):
        for D in B[f"rank{r}"]:
            key = tuple(sorted(map(tuple, D["states"])))
            if key not in seen[r]:
                seen[r].add(key)
                out[f"rank{r}"].append(D)
for r in (2, 3):
    ds = sorted(set(D["depth"] for D in out[f"rank{r}"]))
    print(f"merged rank-{r}: {len(out[f'rank{r}'])} decompositions, depths {ds}")
json.dump(out, open(base + ".json", "w"))
print("wrote", base + ".json")
