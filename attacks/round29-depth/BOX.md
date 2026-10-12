# Box status (coordinator)

- 2026-10-10: `stabrank-r28` created (gcp g2-standard-32, 32 cores, 125 GB RAM, python 3 with numpy 1.21.5 from apt; no pip). ssh accepted connections about 15 minutes after `brev create`; if `ssh stabrank-r28` times out, the coordinator runs `brev refresh` and the alias comes back.
- Pre-uploaded to `~/stabrank-research/scripts/`: `r26_04_amax.py`, `r28_02_chain.py`, `r28_02_exact_support.py`, `r28_02_chain_rays.py`, `r28_01_lib.py`, `run_capped.py`. Logs go to `~/stabrank-research/logs/`.
- Only route 02 computes on the box this round. Upload your own scripts with `rsync -a scripts/r29_02_<name>.py stabrank-r28:~/stabrank-research/scripts/`.
