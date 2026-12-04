# Damage matrix: sat-parity-v1

| Manifest | Expected | Actual | Files | Timeline | Datasets | Scan | Report | Carve | Verdict | Inputs unchanged | Detail |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `combo-sat-parity-raidz3-two-gone-one-overwritten` | bit-exact \| reconstructed | reconstructed | reconstructed | bit-exact | bit-exact | bit-exact | bit-exact | — | pass | yes |  |
| `control-sat-parity-v1` | bit-exact | bit-exact | bit-exact | bit-exact | bit-exact | bit-exact | bit-exact | bit-exact | pass | yes |  |
| `data-sat-parity-raidz3-four-members` | refused \| partial | partial | partial | bit-exact | bit-exact | bit-exact | bit-exact | — | pass | yes | sat-parity/vm/disk-8k: incomplete (blocks written as zeros); sat-parity/vm/disk-16k: incomplete (blocks written as zeros); files sat-parity/fs: incomplete (entries said not whole) |
| `data-sat-parity-raidz3-three-members` | bit-exact \| reconstructed | reconstructed | reconstructed | bit-exact | bit-exact | bit-exact | bit-exact | — | pass | yes |  |
| `data-sat-parity-v1-draid-two-children` | bit-exact \| reconstructed | reconstructed | reconstructed | bit-exact | bit-exact | bit-exact | bit-exact | — | pass | yes |  |
| `member-sat-parity-raidz3-three-gone` | bit-exact \| reconstructed | reconstructed | reconstructed | bit-exact | bit-exact | bit-exact | bit-exact | — | pass | yes |  |
| `member-sat-parity-v1-draid-five-gone` | refused \| partial | partial | partial | bit-exact | bit-exact | bit-exact | bit-exact | — | pass | yes | sat-parity/vm/disk-8k: incomplete (blocks written as zeros); sat-parity/vm/disk-16k: incomplete (blocks written as zeros); files sat-parity/fs: incomplete (entries said not whole) |
| `member-sat-parity-v1-draid-three-gone` | refused \| bit-exact \| reconstructed \| partial | partial | partial | bit-exact | bit-exact | bit-exact | bit-exact | — | pass | yes | sat-parity/vm/disk-16k: incomplete (blocks written as zeros); files sat-parity/fs: incomplete (entries said not whole) |
| `member-sat-parity-v1-draid-two-gone` | bit-exact \| reconstructed | reconstructed | reconstructed | bit-exact | bit-exact | bit-exact | bit-exact | — | pass | yes |  |
| `member-sat-parity-v1-replacing-new-side-gone` | bit-exact \| reconstructed | reconstructed | reconstructed | bit-exact | bit-exact | bit-exact | bit-exact | — | pass | yes |  |
| `member-sat-parity-v1-replacing-old-side-gone` | bit-exact \| reconstructed | reconstructed | reconstructed | bit-exact | bit-exact | bit-exact | bit-exact | — | pass | yes |  |
| `member-sat-parity-v1-stale-child-gone` | bit-exact \| reconstructed | reconstructed | reconstructed | bit-exact | bit-exact | bit-exact | bit-exact | — | pass | yes |  |
