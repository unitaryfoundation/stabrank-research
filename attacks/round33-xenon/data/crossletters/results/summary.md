## Census

| n | dict dim | inv. subspaces | inv. flats | invariant states | exact | products | in dict | dict products | cross | cross by k | parity proj. stab | time (s) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 8 | 16 | 20 | 44 | 540 | 540 | 324 | 88 | 64 | 24 | {7: 8, 8: 16} | 112 | 6.73 |
| 10 | 36 | 20 | 44 | 540 | 540 | 324 | 540 | 324 | 216 | {1: 8, 2: 16, 5: 32, 6: 64, 9: 32, 10: 64} | 612 | 23.66 |

## Ranks

| n | letter set | L | target | rank | status | dual bound | exact re-fit | eq. rows | wall (s) |
|---|---|---|---|---|---|---|---|---|---|
| 8 | dict | 88 | E | 8 | optimal (proved) | 8.000 |  | 16 | 3.2 |
| 8 | dict | 88 | H | 15 | optimal (proved) | 15.000 | PASS | 16 | 191.4 |
| 8 | dict | 88 | O | 7 | optimal (proved) | 7.000 |  | 16 | 0.4 |
| 8 | letters_8_dictK.npz | 18688 | H | None | Time limit reached. (HiGHS Status 13: model_status is Time limit reached; primal_status is None) |  |  | 256 | 19829.1 |
| 8 | letters_8_dictKPb.npz | 11172 | H | None | Time limit reached. (HiGHS Status 13: model_status is Time limit reached; primal_status is None) |  |  | 256 | 20215.4 |
| 8 | letters_8_dictKb.npz | 292 | E | 8 | optimal (proved) | 8.000 |  | 25 | 486.4 |
| 8 | letters_8_dictKb.npz | 292 | H | 16 | Time limit reached. (HiGHS Status 13: Time limit reached) | 10.000 | PASS | 25 | 19853.3 |
| 8 | letters_8_dictKb.npz | 292 | O | 6 | optimal (proved) | 6.000 |  | 25 | 15.5 |
| 8 | letters_8_symK.npz | 34560 | H | None | Time limit reached. (HiGHS Status 13: model_status is Time limit reached; primal_status is None) |  |  | 256 | 20203.6 |
| 8 | letters_8_symP.npz | 18288 | H | None | Time limit reached. (HiGHS Status 13: model_status is Time limit reached; primal_status is None) |  |  | 256 | 20202.0 |
| 8 | products | 64 | E | 8 | optimal (proved) | 8.000 |  | 16 | 5.5 |
| 8 | products | 64 | H | 15 | optimal (proved) | 15.000 | PASS | 16 | 42.8 |
| 8 | products | 64 | O | 8 | optimal (proved) | 8.000 |  | 16 | 0.6 |
| 8 | sym | 540 | E | 7 | optimal (proved) | 7.000 |  | 25 | 207.5 |
| 8 | sym | 540 | H | 21 | Time limit reached. (HiGHS Status 13: Time limit reached) | 9.000 | PASS | 25 | 20219.0 |
| 8 | sym | 540 | O | 6 | optimal (proved) | 6.000 |  | 25 | 341.2 |
| 10 | letters_10_dictKw2.npz | 30240 | H | None | Time limit reached. (HiGHS Status 13: model_status is Time limit reached; primal_status is None) |  |  | 604 | 19749.1 |
| 10 | letters_10_dictP.npz | 65790 | H | None | Time limit reached. (HiGHS Status 13: model_status is Time limit reached; primal_status is None) |  |  | 1024 | 20602.4 |
