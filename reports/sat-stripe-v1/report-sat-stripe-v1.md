# Damage matrix: sat-stripe-v1

| Manifest | Expected | Actual | Files | Timeline | Datasets | Scan | Report | Carve | Verdict | Inputs unchanged | Detail |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `control-sat-stripe` | bit-exact | bit-exact | bit-exact | bit-exact | bit-exact | bit-exact | bit-exact | bit-exact | pass | yes |  |
| `data-sat-stripe-block-of-one-copy` | refused \| partial | partial | bit-exact | bit-exact | bit-exact | bit-exact | bit-exact | — | pass | yes | sat-stripe/vm/disk-16k: incomplete (blocks written as zeros) |
| `data-sat-stripe-one-disk-overwritten-copies2` | bit-exact \| reconstructed | bit-exact | partial | bit-exact | bit-exact | bit-exact | bit-exact | — | pass | yes | files sat-stripe/fs: incomplete (entries said not whole) |
| `data-sat-stripe-one-disk-overwritten` | refused \| partial | partial | partial | bit-exact | bit-exact | bit-exact | bit-exact | — | pass | yes | sat-stripe/vm/disk-8k: incomplete (blocks written as zeros); sat-stripe/vm/disk-16k: incomplete (blocks written as zeros); files sat-stripe/fs: incomplete (entries said not whole) |
| `labels-sat-stripe-rings-roots` | bit-exact \| reconstructed | bit-exact | bit-exact | bit-exact | bit-exact | refused | bit-exact | — | pass | yes | object-set headers from zvolcarve roots; scan uberblock txg 298: refused; scan uberblock txg 316: refused; scan rings t0-file-0: refused; scan rings t1-file-0: refused |
| `labels-sat-stripe-vdev-phys-hints` | bit-exact \| reconstructed | bit-exact | bit-exact | bit-exact | bit-exact | refused | bit-exact | — | pass | yes | hints from the oracle's layout; scan label t0-file-0: refused; scan label t1-file-0: refused |
| `member-sat-stripe-one-gone-copies2` | bit-exact \| reconstructed | bit-exact | partial | bit-exact | bit-exact | bit-exact | bit-exact | — | pass | yes | files sat-stripe/fs: incomplete (entries said not whole) |
| `member-sat-stripe-one-gone` | refused \| partial | partial | partial | bit-exact | bit-exact | bit-exact | bit-exact | — | pass | yes | sat-stripe/vm/disk-8k: incomplete (blocks written as zeros); sat-stripe/vm/disk-16k: incomplete (blocks written as zeros); files sat-stripe/fs: incomplete (entries said not whole) |
| `metadata-sat-stripe-mos-one-copy` | bit-exact \| reconstructed | bit-exact | bit-exact | bit-exact | bit-exact | bit-exact | bit-exact | — | pass | yes |  |
