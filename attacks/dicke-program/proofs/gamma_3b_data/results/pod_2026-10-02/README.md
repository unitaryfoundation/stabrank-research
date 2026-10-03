Pod run of the gamma(3,b) chain, 2026-10-01 13:59 UTC to 2026-10-03 03:36 UTC
(RunPod CPU pod, 32 vCPU, 64 GB cgroup limit). Item phase at 29 workers, then
19 items killed by the memory limit were re-run at 3 to 6 at a time (finisher
script g3b_finish9.sh, memory guard); all 376 representatives have records
(gg_2_3/item_*.json; *.killed*.log are the logs of the killed attempts).
Aggregate with three seeded re-runs: exit 0. Lift gg_2_3 -> gg_2_4: CERTIFIED
chi(gg_2_4) >= 5 (base digest 29930ae532d7b816, lift sha256 243d515e01784570),
so gamma(3,5) = 5 with the stored five-term witness. Lift to gg_2_5 on the
empty base list: CERTIFIED chi(gg_2_5) >= 5 (lift sha256 2ef28b2d175472f0),
so gamma(3,6) = 5. This run is the independent enumeration cross-checking the
one-up list of proofs/structured_rank (which gave the same values on
2026-10-02). Logs: g3b_chain.log (controls), g3b_rest.log (precheck and the
first item phase), g3b_finish.log (re-runs, aggregate, lifts, summary).
