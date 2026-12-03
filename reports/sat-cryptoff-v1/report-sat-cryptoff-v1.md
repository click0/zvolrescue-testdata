# Damage matrix: sat-cryptoff-v1

| Manifest | Expected | Actual | Files | Timeline | Datasets | Scan | Report | Carve | Verdict | Inputs unchanged | Detail |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `control-sat-cryptoff` | bit-exact | bit-exact | bit-exact | bit-exact | bit-exact | bit-exact | bit-exact | bit-exact | pass | yes |  |
| `data-sat-cryptoff-every-piece` | refused \| partial | partial | bit-exact | bit-exact | bit-exact | bit-exact | bit-exact | — | pass | yes | sat-cryptoff/enc/disk-off: incomplete (blocks written as zeros) |
| `data-sat-cryptoff-first-mirror-side` | bit-exact \| reconstructed | reconstructed | bit-exact | bit-exact | bit-exact | bit-exact | bit-exact | — | pass | yes |  |
| `data-sat-cryptoff-one-of-each` | bit-exact \| reconstructed | reconstructed | reconstructed | bit-exact | bit-exact | bit-exact | bit-exact | — | pass | yes |  |
| `data-sat-cryptoff-one-piece-mirror` | bit-exact \| reconstructed | bit-exact | bit-exact | bit-exact | bit-exact | bit-exact | bit-exact | — | pass | yes |  |
| `data-sat-cryptoff-one-piece-raidz` | bit-exact \| reconstructed | reconstructed | bit-exact | bit-exact | bit-exact | bit-exact | bit-exact | — | pass | yes |  |
| `data-sat-cryptoff-one-raidz-member` | bit-exact \| reconstructed | reconstructed | reconstructed | bit-exact | bit-exact | bit-exact | bit-exact | — | pass | yes |  |
