# Damage matrix: sat-mirror3-v1

| Manifest | Expected | Actual | Files | Timeline | Datasets | Scan | Report | Carve | Verdict | Inputs unchanged | Detail |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `combo-sat-mirror3-two-sides-everywhere` | bit-exact \| reconstructed | bit-exact | bit-exact | bit-exact | bit-exact | bit-exact | bit-exact | — | pass | yes |  |
| `control-sat-mirror3` | bit-exact | bit-exact | bit-exact | bit-exact | bit-exact | bit-exact | bit-exact | bit-exact | pass | yes |  |
| `data-sat-mirror3-all-three-sides` | refused \| partial | refused | refused | refused | refused | bit-exact | bit-exact | refused | pass | yes | sat-mirror3/vm/disk-8k: refused; refused_detail: {'sat-mirror3/vm/disk-8k': 'exit 3: zvolrescue: cannot read the pool at any of 32 verified TXG(s) (newest: txg 258: every copy failed its checksum)', 'sat-mirror3/vm/disk-16k': 'exit 3: zvolrescue: cannot read the pool at any of 32 verified TXG(s) (newest: txg 258: every copy failed its checksum)'}; sat-mirror3/vm/disk-16k: refused; files sat-mirror3: refused; files sat-mirror3/fs: refused; files sat-mirror3/vm: refused; timeline: refused; datasets newest: refused; carve sat-mirror3/vm/disk-8k: refused; carve sat-mirror3/vm/disk-16k: refused |
| `data-sat-mirror3-one-side` | bit-exact \| reconstructed | bit-exact | bit-exact | bit-exact | bit-exact | bit-exact | bit-exact | — | pass | yes |  |
| `data-sat-mirror3-two-sides` | bit-exact \| reconstructed | bit-exact | bit-exact | bit-exact | bit-exact | bit-exact | bit-exact | — | pass | yes |  |
| `labels-sat-mirror3-rings-roots` | bit-exact \| reconstructed | bit-exact | bit-exact | bit-exact | bit-exact | refused | bit-exact | — | pass | yes | object-set headers from zvolcarve roots; scan uberblock txg 240: refused; scan uberblock txg 258: refused; scan rings t0-mirror-0: refused; scan rings t0-mirror-1: refused; scan rings t0-mirror-2: refused |
| `labels-sat-mirror3-vdev-phys-hints` | bit-exact \| reconstructed | bit-exact | bit-exact | bit-exact | bit-exact | refused | bit-exact | — | pass | yes | hints from the oracle's layout; scan label t0-mirror-0: refused; scan label t0-mirror-1: refused; scan label t0-mirror-2: refused |
| `member-sat-mirror3-one-gone` | bit-exact \| reconstructed | reconstructed | reconstructed | bit-exact | bit-exact | bit-exact | bit-exact | — | pass | yes |  |
| `member-sat-mirror3-two-gone` | bit-exact \| reconstructed | reconstructed | reconstructed | bit-exact | bit-exact | bit-exact | bit-exact | — | pass | yes |  |
