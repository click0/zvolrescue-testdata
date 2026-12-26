# Coverage of the manifests

Written by `tools/coverage.py` from the manifests and the oracles —
do not edit by hand; the `Manifests` workflow fails when this file is
not what they make of it. The arithmetic is `tools/redundancy.py`'s:
every top-level vdev a manifest's damage reaches, on the image of its
pool it is written for (of `golden`, the newest), is placed against
the vdev's redundancy by the most of its members lost at any one
place — `none` (nothing of its data lost: labels, the boot area, the
slack), `within` (fewer than its parity), `at` (as many), `past`
(more) — or `?` where the arithmetic does not decide (a member moved,
grown or an older copy of itself, bits flipped over more members than
the parity, a slot under replacement). A block aimed at by its pointer
is counted by its case alone, and a class that damages no member
(the control; metadata, every case of which aims at a block) has no
rows here. An empty cell (—) is a combination no manifest tests.

218 manifests; not counted, their pool having no oracle here: combo-sat-mirror3-two-sides-everywhere, control-sat-hole, control-sat-mirror3, control-sat-stripe, control-sat-ubuntu18, control-sat-ubuntu20, control-sat-v28a9, data-sat-mirror3-all-three-sides, data-sat-mirror3-one-side, data-sat-mirror3-two-sides, data-sat-stripe-block-of-one-copy, data-sat-stripe-one-disk-overwritten-copies2, data-sat-stripe-one-disk-overwritten, data-sat-ubuntu18-first-mirror-side, data-sat-ubuntu18-one-raidz1-member, data-sat-ubuntu18-two-raidz1-members, data-sat-ubuntu20-first-mirror-side, data-sat-ubuntu20-two-raidz2-members, data-sat-v28a9-one-member, data-sat-v28a9-two-members, labels-sat-hole-all-hints-roots, labels-sat-hole-rings-roots, labels-sat-hole-vdev-phys-hints, labels-sat-mirror3-rings-roots, labels-sat-mirror3-vdev-phys-hints, labels-sat-stripe-rings-roots, labels-sat-stripe-vdev-phys-hints, labels-sat-ubuntu18-all-hints-roots, labels-sat-ubuntu18-rings-roots, labels-sat-ubuntu18-vdev-phys-hints, labels-sat-ubuntu20-all-hints-roots, labels-sat-ubuntu20-rings-roots, labels-sat-ubuntu20-vdev-phys-hints, labels-sat-v28a9-all-hints-roots, labels-sat-v28a9-rings-roots, labels-sat-v28a9-vdev-phys-hints, member-sat-hole-one-of-each-mirror, member-sat-hole-second-mirror-gone, member-sat-mirror3-one-gone, member-sat-mirror3-two-gone, member-sat-stripe-one-gone-copies2, member-sat-stripe-one-gone, member-sat-ubuntu18-one-of-each, member-sat-ubuntu18-two-raidz1-gone, member-sat-ubuntu20-one-of-each, member-sat-v28a9-missing-one, metadata-sat-stripe-mos-one-copy, metadata-sat-ubuntu18-mos-one-copy, metadata-sat-ubuntu20-key-none, metadata-sat-ubuntu20-key-wrong, metadata-sat-ubuntu20-mos-one-copy.

## Top-level vdevs, by class and position

| Class | Position | `draid1` | `draid2` | `file (log)` | `mirror` | `mirror (dedup)` | `mirror (special)` | `raidz1` | `raidz2` | `raidz3` |
|---|---|---|---|---|---|---|---|---|---|---|
| labels | none | 9 | — | 1 | 25 | 3 | 3 | 19 | 22 | 2 |
| labels | within | — | — | — | — | — | — | — | — | — |
| labels | at | — | — | — | — | — | — | — | — | — |
| labels | past | — | — | — | — | — | — | — | — | — |
| labels | ? | — | 2 | — | — | — | — | — | 3 | — |
| partition | none | — | — | — | — | — | — | 4 | 1 | — |
| partition | within | — | — | — | — | — | — | — | — | — |
| partition | at | — | — | — | — | — | — | — | — | — |
| partition | past | — | — | — | — | — | — | — | — | — |
| partition | ? | — | — | — | — | — | — | — | 3 | — |
| data | none | — | — | — | — | — | — | — | — | — |
| data | within | — | 2 | — | — | — | — | — | 8 | 2 |
| data | at | 1 | 1 | — | 5 | — | 1 | 5 | 4 | 1 |
| data | past | 1 | — | — | 1 | 1 | 1 | 1 | 1 | 1 |
| data | ? | — | 2 | — | — | — | — | — | — | — |
| member | none | — | — | — | — | — | — | — | — | — |
| member | within | — | 2 | — | — | — | — | — | 2 | 2 |
| member | at | 1 | 1 | — | 8 | — | 1 | 6 | 4 | 1 |
| member | past | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 1 | 1 |
| member | ? | — | 10 | — | — | — | — | — | 2 | — |
| older-self | none | — | — | — | — | — | — | — | — | — |
| older-self | within | — | — | — | — | — | — | — | — | — |
| older-self | at | — | — | — | — | — | — | — | — | — |
| older-self | past | — | — | — | — | — | — | — | — | — |
| older-self | ? | 1 | — | — | 2 | — | — | — | 1 | — |
| combo | none | — | — | — | — | — | — | — | 2 | — |
| combo | within | — | — | — | — | — | — | — | 12 | — |
| combo | at | — | — | — | 1 | — | — | — | 5 | 1 |
| combo | past | 1 | — | — | — | — | — | — | — | — |
| combo | ? | — | — | — | — | — | — | — | 5 | — |

## Cases, by class

The position of a case is its worst vdev's that holds data (a log
device or a dedup vdev does not); where it is `none`, `within` or
`at`, the arithmetic leaves the data recovered, and where it is
`past`, a refusal or a partial image — and the linter holds
`expect.outcome` to that, unless the case tells the tool something
(`[recovery]`), damages labels (which is about finding the pool, not
its data) or damages nothing (which is about whether the tool reads
the pool at all).

| Class | none | within | at | past | ? | outcome decided |
|---|---|---|---|---|---|---|
| labels | 47 | — | — | — | 5 | 2 |
| partition | 5 | — | — | — | 3 | 5 |
| metadata | 2 | — | — | — | 10 | 0 |
| data | 1 | 12 | 17 | 6 | 12 | 36 |
| member | 3 | 5 | 20 | 7 | 12 | 35 |
| older-self | — | — | — | — | 4 | 0 |
| combo | 2 | 8 | 7 | 1 | 8 | 8 |
| control | 21 | — | — | — | — | 0 |
