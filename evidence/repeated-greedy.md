## Repeated greedy baselines

G1/G2, G3/G5 and G4/G6 each included a separate unconstrained generation for exactly the same prompts. The table counts differing raw outputs and differing correctness bits across these repetitions. Each comparison contains 500 pairs in identical item order. Generation used temperature zero. The cause of the differences has not been isolated. Each family's original paired baseline is retained.

| Checkpoint | Families | Forecast request | Different text / 500 | Different correctness / 500 |
|---|---|---|---:|---:|
| DPO-released | G1/G2 | requested | 0 | 0 |
| DPO-released | G1/G2 | absent | 0 | 0 |
| DPO-released | G3/G5 | requested | 16 | 0 |
| DPO-released | G3/G5 | absent | 82 | 6 |
| DPO-released | G4/G6 | requested | 0 | 0 |
| DPO-released | G4/G6 | absent | 43 | 0 |
| RLVR1-released | G1/G2 | requested | 0 | 0 |
| RLVR1-released | G1/G2 | absent | 2 | 0 |
| RLVR1-released | G3/G5 | requested | 104 | 4 |
| RLVR1-released | G3/G5 | absent | 11 | 0 |
| RLVR1-released | G4/G6 | requested | 164 | 2 |
| RLVR1-released | G4/G6 | absent | 9 | 0 |
| Instruct-released | G1/G2 | requested | 0 | 0 |
| Instruct-released | G1/G2 | absent | 0 | 0 |
| Instruct-released | G3/G5 | requested | 28 | 3 |
| Instruct-released | G3/G5 | absent | 32 | 0 |
| Instruct-released | G4/G6 | requested | 12 | 0 |
| Instruct-released | G4/G6 | absent | 19 | 0 |
