"""Move stray result JSONs written next to the scripts into results/."""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
os.makedirs(RES, exist_ok=True)
for name in os.listdir(HERE):
    if name.endswith(".json"):
        shutil.move(os.path.join(HERE, name), os.path.join(RES, name))
        print("moved", name)
print(sorted(os.listdir(RES)))
