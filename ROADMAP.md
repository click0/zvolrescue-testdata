# Roadmap

What this repository is to hold next, in the order it is to be done, and
how it is to be published so that a CI job fetches only what it tests.
The rules of [CLAUDE.md](CLAUDE.md) hold throughout: no binary in git,
the oracle from OpenZFS in a VM and never from the tool under test, an
image never rebuilt in place, expectations derived from ZFS redundancy.
`image-v1` stays as it is: zvolrescue's CI pins it.

## Where things stand

`image-v1`, `golden-v2` with it, and the eight satellites now test all five programs against
what OpenZFS itself read of them (`run-matrix.py` in zvolrescue): in every case `zvolrescue`
— the volumes `dump` writes, the datasets and the features `list`
reports against `zdb -t T -d` and `zpool get`, what `scan` reads of the
labels, every slot of their uberblock rings and the vdevs against `zdb
-l`, `zdb -lu`, `zdb -u` and `zpool status` — `zvolfiles` against the
kernel's reading of every filesystem, `zvoltimeline` against `zpool
history -il`, and `zvolreport`, a report built of the case's evidence
log and verified; where carving is what is left, `zvolcarve`, each live
volume found by its bytes. What it cannot be told is what the destroyed
`vm/doomed` held last (`image-v1`'s `volumes.sha256` has it at `s0`–`s2`
only); `golden-v2`'s builder hashes it just before destroying it
(`vm/doomed@destroyed`), and its control records what the carve gets
back of it (stage 2). The features zvolrescue has learned since
`image-v1` was built have their cases (stage 1, item 4).

## Publishing: one tag per pool, one download per need

| Rule | Why |
|---|---|
| A tag per pool, each with its own version: `golden-vN` for the main pool, `sat-<name>-vN` for each satellite. `image-v1` keeps its name. | Rebuilding one satellite touches no other; a job pins only the pools it reads. |
| Each tag has its own `SHA256SUMS`, and each pool its own `oracle/<pool>/`. | The pin in zvolrescue (`tests/golden/<tag>.SHA256SUMS`) stays one file per tag. |
| Within a tag, two sets: the members, and the older copies (`round6-*`). Older copies are published only for the members a manifest names. | `image-v1`'s older copies are 44% of its release, and the manifests use 6 of the 10. |
| A manifest names its pool: `image = "golden"` (the default) or `image = "sat-removal"`. The harness prints what the selected manifests need (`--print-needs`) and `fetch-image.sh` fetches that alone. | A run of manifests without older-self fetches no older copy; a satellite's run fetches nothing of `golden`. |
| A pool is fetched whole. | ZFS spreads every volume over every top-level vdev: no part of a pool reads without the rest. |
| The large `zdb` captures are split per dataset (`zdb-dddddd/<dataset>.txt`), every file under 50 MiB. | `oracle/golden/zdb-dddddd.txt` is 55 MiB already. |

### What a job fetches

| Job | Now | Planned |
|---|---|---|
| zvolrescue CI on every push | no image; the whole of this repository (18 MB packed, 65 MB checked out) | no image, or one satellite of 0.02–0.15 GB; `manifests/` only (sparse checkout, 0.3 MB) |
| `golden`, manifests without older-self | 2.51 GB (everything) | the members: 1.40 GB of `image-v1`, about 1.8 GB of `golden-v2` |
| `golden`, older-self manifests | (the same 2.51 GB) | the members and the older copies named, about 2.7 GB of `golden-v2` |
| a satellite | — | 0.02–0.18 GB |

The runs of `realworld.yml` in zvolrescue, all by hand, become a
matrix: a job per pool, and `golden`'s manifests in a few shards, each
fetching its pool from the release.

### GitHub's limits, and what they mean here

| Limit | Value | Here |
|---|---|---|
| A release file | under 2 GiB; no limit on a release's total size or on downloads | the largest member is 194 MB; fetching from a release costs nothing, so the same pool may be fetched by every shard |
| A file in git | a warning above 50 MiB, refused above 100 MiB | `zdb-dddddd.txt` is past the warning: split it from `golden-v2` on |
| A repository | best under 1 GB, strongly under 5 GB | text only; `.git` is 18 MB today |
| Actions cache | 10 GB per repository; an entry not used for 7 days is evicted | a run by hand can come after its entry is evicted, so the release, not the cache, is where a run fetches from; drop an image's cache entry once its successor is pinned |
| A hosted runner (public repository) | 4 vCPU, 16 GB RAM, 14 GB SSD; a job up to 6 h; up to 256 jobs in a matrix, 20 at once | members decompress sparse — they take what is allocated — and a job holds one pool and the copies the harness damages |

## Stage 1 — on `image-v1`, no new image

Release: +0. Git: under 1 MB of text.

1. *Done.* **The push-time checkout narrowed to `manifests/`** in
   zvolrescue's CI (`sparse-checkout`): 0.3 MB instead of 18 MB packed.
2. *Done.* **A linter for the manifests**, run here on every push
   (`tools/lint-manifests.py`; its first run found a class the format
   does not have, now `member`): TOML that
   parses, `id` equal to the file name, members and top-level vdevs
   present in `oracle/<pool>/layout.json`, outcomes and patterns from
   the format, older copies only for members a release holds.
3. *Done.* **The harness fetches what the selected manifests need**: the
   `image` key, `run-matrix.py --print-needs`, `fetch-image.sh` taking
   that list.
4. *Done.* **Cases for what zvolrescue reads now**, with `[recovery]`
   keys the harness passes on (eleven manifests, all passing against
   `image-v1`; the hints case found that a pool read through `--hints`
   took no feature from its labels and read 2.4's gang headers at 512
   bytes, fixed in zvolrescue `9a04283`):
   * the uberblock rings of every member zeroed: refused without
     headers, recovered with `zvolcarve roots` and `--roots`;
   * the `vdev_phys` of every member zeroed: recovered through the
     layout in `oracle/golden/layout.json` given as `--hints`;
   * the same with a raidz's members out of order and `--search-order`;
   * both at once: hints, roots and the order searched;
   * a range a ddrescue map marks unreadable rather than overwritten
     (the pattern `unreadable`);
   * a wrong and a missing key for the encrypted volumes: refused;
   * negative controls, damage where ZFS reads nothing — the reserved
     boot area after L1, and the slack between the last metaslab and
     L2 (`range = "slack"`, placed from the `zdb -C` capture: 27.5 MiB
     on each mirror and raidz2 member of `image-v1`, 75.5 MiB on each
     dRAID child) — expected bit-exact.
5. *Done, but for zvolreport.* **The oracle extended from the published
   members** (`oracle-capture.yml` in zvolrescue with `what =
   files-history`: OpenZFS 2.4.1 in the ubuntu-26.04 runner's kernel,
   the members imported read-only and checked unchanged after the
   export): every entry of every filesystem and of each of its
   snapshots with its size, owner, mode, inode, mtime and the SHA-256
   of its content and of each extended attribute
   (`oracle/golden/files.json`); `zpool history -il`
   (`zpool-history-il.txt`); how, in `files-capture.txt`. The harness
   judges `zvolfiles` and `zvoltimeline` against them in every case
   (zvolrescue `7f5ef23`; `expect.files`, `expect.timeline` and the
   control case in the manifests; `reports/image-v1-r3`, 70 of 70). The
   exit status after a TXG passed over, 4 from `zvolfiles` where
   `zvolrescue dump` gave 0, is settled: 4 from every tool, the bytes
   judged (zvolrescue `4a95364`, `reports/image-v1-r4`, 70 of 70).
   And `zvolreport`, judged by building and verifying a report of the
   matrix's own evidence logs (item 7).
6. *Done.* **Every matrix run's report kept here**
   (`reports/<tag>-rN/`), not only the first: `tools/add-report.py`
   lays a report out as the next run, with a README written from its
   JSON, and the published image's job of `realworld.yml` in zvolrescue
   calls it after every run on `main` and pushes the result with the
   token `publish-golden.yml` uses. That token (`TESTDATA_TOKEN`) is not
   set yet, by choice: until it is, a run leaves its report as
   an artifact and runs are kept here by hand (`image-v1-r2` to `-r6`).
7. *Done.* **`list` and `scan` judged against zdb's own records**,
   which the oracle had from the build and nothing read: every case
   holds the datasets `list -r` names against `datasets-by-txg/` at the
   TXG it listed at, and what `scan -vv` read against `labels/`,
   `zdb-u.txt` and `zpool-status.txt`; the control lists at every TXG
   of the ring zdb recorded. What each oracle file judges is in
   [oracle/README.md](oracle/README.md).
8. *Done.* **The oracle completed, and judged in full**: every label's
   uberblock ring (`labels-uberblocks/`, `zdb -lu`) and the uberblock
   of the export (`zdb-u-export.txt`), captured offline from the
   published members by `oracle-capture.yml` (`what =
   labels-uberblocks`), every slot judged; the features `list` now
   reports against `zpool get` and zdb's refcounts; `pool-facts.txt`
   against the vdevs `scan` assembles; `zvolreport` and `zvolcarve`
   judged. Unread now only `datasets.txt` and `datasets-exported.txt`,
   the same listings as `datasets-by-txg/`, the pool properties no tool
   reports, and the unpublished `image-v0-ztest` pools.

## Stage 2 — `golden-v2` and the satellites

*Done: `golden-v2`* (2026-11-27; the release `golden-v2`, the oracle in
`oracle/golden-v2/`, pinned in zvolrescue as
`tests/golden/golden-v2.SHA256SUMS`). Built by `build-image.sh` in
zvolrescue on the `ubuntu-26.04` runner's OpenZFS 2.4.1, judged at its
build by the whole matrix, 70 of 70 (`reports/golden-v2`), and published
by `publish-golden.yml`. Everything below is in it, and besides: the
hash of `vm/doomed` just before it is destroyed, volumes written with
content their compression shrinks (`image-v1`'s keystream was stored
uncompressed, so no codec had ever read one of its data blocks), and the
whole oracle captured by the build — the labels' rings, the files, the
history, `zdb -dddddd` one file a dataset. What it came to against the
estimates: 1.19 GB allocated, 33% (not 48%: compressed volumes take less
than the keystream did); a release of 2.2 GB with the six older copies
the manifests name; 100 MB of oracle text checked out, 82 MB of it
`zdb -dddddd` in 294 files, the largest 3 MiB. The manifests name their
older copies `older-self:round6`, which is either image's, and five name
`golden-v2` by its tag for what it alone holds (`copies=2`,
`checksum=off`, 128K blocks); `oracle/golden/` stays `image-v1`'s, and
`realworld.yml` in zvolrescue judges both published images, run by
hand, a job each. On the control, the carve did not find `vm/doomed` among
the newest candidates of its block size: its blocks were freed nine
rounds before the export.

*Done: the satellites* (2026-11-27; the releases `sat-<name>-v1`, the
oracles in `oracle/sat-<name>/`, pinned in zvolrescue as
`tests/golden/sat-<name>-v1.SHA256SUMS`). Built by `build-satellite.sh`
in zvolrescue on the same runner, with the oracle code `build-image.sh`
uses, now shared (`lib-build.sh`): eight pools of the table below, the
two ashifts in one (`sat-ashift`, a raidz1 at each, which is also two
ashifts in one pool) and the intent log and multihost apart (`sat-slog`,
`sat-mmp`). Each holds the same two volumes and a filesystem written
over four rounds of snapshots, with its feature put in between, and is
judged at its build by the manifests that name it: 26, a control each,
26 passed (`reports/sat-<name>-v1`); the manifests that name no pool are
not run against a satellite. Their first builds showed the tool reading
right every case that ran, and the harness misjudging what it had never
met — slots under replacement, the special, dedup and log classes,
a heartbeat's slot in a multihost ring, a checkpoint's uberblock and its
TXG, the blocks of a frozen pool's TXGs that never committed — and
members of 128 MiB running out of space to OpenZFS's slop: they are
256 MiB, their volumes sparse. The expanded raidz is refused by every
program, as it should be until zvolrescue reads a reflowed raidz. What
it came to against the estimates: 0.59 GB of release in all (54 to
97 MB each; 0.8 GB estimated), 43 MB of oracle text. `realworld.yml` in
zvolrescue judges the eight beside the two golden images, a job each,
when it is run.

Release: about 3.6 GB in all — `golden-v2` 2.8 GB with the older copies
the manifests name, the satellites 0.8 GB — beside `image-v1`'s 2.51 GB,
which stays. Git: 20–40 MB of oracle text.

**`golden-v2`**: `image-v1`'s recipe with, besides —
a filesystem with a tree in it (directories, symbolic and hard links,
sparse files, a file of 4K records deep enough for two levels of
indirect blocks, system-attribute spill blocks, `casesensitivity=mixed`
and `normalization=formD`), a filesystem destroyed, `zfs promote`,
`rollback` and a snapshot destroyed, volumes of `volblocksize` 128K, of
`copies=2`, of `checksum=off` and of `zstd-fast`, a block-cloned file,
and the hash of every volume taken just before it is destroyed. About
330 MiB more data; the members of 512 MiB go from 36% to about 48% full.

**Satellites**, one pool-level feature each, small members, no older
copies:

| Tag | What | ≈ |
|---|---|---|
| `sat-removal-v1` | two mirrors, one removed: the indirect vdev, and the removed disks still members | 0.16 GB |
| `sat-checkpoint-v1` | a volume written, the pool checkpointed, the volume destroyed and the space written again | 0.14 GB |
| `sat-spare-v1` | raidz2 with a hot spare at work, and a replacing that did not finish | 0.18 GB |
| `sat-expand-v1` | raidz1 expanded from three disks to four (OpenZFS 2.3 and later) | 0.12 GB |
| `sat-special-v1` | special and dedup vdevs | 0.08 GB |
| `sat-ashift-v1` (planned as two tags) | raidz1 at the two ashifts `image-v1` does not have, one beside the other | 0.08 GB |
| `sat-slog-v1`, `sat-mmp-v1` | an intent log not applied; `multihost=on` | 0.06 GB |

The sizes in this table are the estimates; each satellite's release is
54 to 97 MB as built, a member's free space compressing to nothing.

A dRAID of more than one group waits until the harness maps a DVA
inside a top-level vdev of several groups; until then it refuses such a
case rather than answering wrongly.

## Stage 3 — other systems and versions

* *Done* (2026-11-27). **A pool made on FreeBSD** (its base OpenZFS, GPT and `gptid` as
  FreeBSD writes them), on a slimmed recipe: 0.3–0.5 GB. `sat-freebsd`:
  `build-satellite.sh freebsd` in a FreeBSD 15.1 VM (`vmactions`), its
  base OpenZFS 2.4.2, a raidz1 of three md-backed disks each with a GPT,
  a freebsd-boot partition and a freebsd-zfs one labelled `gpt/fbsdN`,
  the pool on the labels; the oracle captured there, the members whole
  disks with their vdev's offset in `layout.json`; the matrix on the
  runner. 4 manifests, 4 passed at the first build — the primary GPT of a
  disk zeroed among them — and 45 MB, a slim recipe indeed.
* *Done* (2026-11-27). **The feature sets of older pools** without older kernels:
  `zpool create -o compatibility=openzfs-2.0-linux`, `-d` and
  `-o version=28` on the current OpenZFS — three small pools, about
  0.15 GB. Built by `build-satellite.sh` as `sat-compat20` (a raidz1),
  `sat-nofeatures` (a mirror) and `sat-v28` (a raidz2), lzjb where lz4
  is a feature the pool lacks; 7 manifests, 7 passed at the first
  build, the version-28 pool read whole by every program at every TXG
  of its rings. Published as `sat-compat20-v1`, `sat-nofeatures-v1` and
  `sat-v28-v1`, 0.19 GB, and judged with the others.
* *Done* (2026-11-27). **A pool at scale**, `held_out` and in a tag of its own that a
  regular run never fetches: thousands of snapshots and datasets
  (0.2–0.4 GB), or a large volume of content ZFS compresses
  (1–3 GB). The first: `sat-scale`, a mirror with 200 filesystems
  under `fs` and ten rounds of recursive snapshots, 2,255 datasets and
  snapshots — so many records that the pool's history wrapped and lost
  the creation of 986 of them, which the harness now holds to
  `zfs get createtxg,origin`. 2 manifests, 2 passed, the matrix over it
  16½ minutes against under one for any other satellite. Published as
  `sat-scale-v1`, 90 MB, and `held` in the published job: run by
  `only: published-held-out` alone. And the second: `sat-large`, a
  mirror of two 12 GiB members with `vm/big`, 10 GiB of 8K blocks under
  zstd — text, media, and a database's preallocated pages that ZFS keeps
  in their block pointers — 26.67 times compressed to 426 MB, over 1.3
  million blocks under four levels of indirect blocks, every block of it
  past 4 GiB in its members (4.5 GiB of zeros took the first metaslabs,
  and were destroyed after it). 3 manifests, 3 passed — the 10 GiB carve
  among them — at the first build to run its matrix, and 850 MB, `held`
  like the other.
* *Done* (2026-12-03), and not on the plan: **encrypted datasets with
  their checksums off**, `sat-cryptoff`. zvolrescue v0.9.19 came to tell
  such a block from its copies by its MAC — a pool `ztest` made had
  shown it refusing one with a whole copy beside the damaged one — and
  no image here held such a dataset, so the published matrix could say
  nothing of that path. A mirror beside a raidz1, the two kinds of
  redundancy with a choice to make; volumes of `checksum=off` under a
  raw key and under a passphrase, one of `checksum=noparity`, one whose
  writes were ganged by force, and a filesystem. 7 manifests, stated
  from ZFS redundancy — a half of a mirrored block, a column of a raidz
  block, every piece of a block, and the written space of a member of
  each top-level vdev and of both — 7 passed at the first build.
  Published as `sat-cryptoff-v1`, 262 MB, and judged with the others.
* *Done* (2026-12-03), and not on the plan: **gang blocks on one
  raidz2**, `sat-gang`. Every gang block the images here held had the
  second copy of its header on another top-level vdev than the first —
  `sat-cryptoff`'s trace showed 131 headers lost on its raidz and each
  read through the mirror — so nothing said what a reader does where
  there is no other vdev, or where two members hold other bytes at
  once, which a raidz2 can stand. One raidz2 of five members; volumes
  of 16K and of 128K blocks written with ganging forced, checksummed
  and encrypted with no checksum, one with every allocation of 8K or
  more forced, and a filesystem. What OpenZFS 2.4.1 made of it: 488 and
  514 gang blocks of 1,024 in the volumes of 16K blocks, 128 of 128 and
  126 of 128 in those of 128K; headers of 512 bytes and of 4,096; gang
  blocks within gang blocks, three headers deep. 6 manifests, stated
  from the raidz2's parity — the written space of one member, of two
  and of three overwritten, two members absent, one absent beside one
  overwritten — 6 passed at the first build, with the reader as it had
  been made the same day. The reader before that, given the image with
  two members overwritten, lost 20 of 1,024 blocks, 18 and 2 of 128,
  and of the encrypted volumes 318 of 1,024 and 100 of 128 — within the
  raidz2's parity, every one. Published as `sat-gang-v1`, 290 MB, and
  judged with the others.
* *Done* (2026-12-03), and not on the plan: **the parities the golden
  pool lacks**, `sat-parity`. [`COVERAGE.md`](COVERAGE.md) had no column
  for a raidz3 or a dRAID of double parity, and the golden pool's draid1
  has a distributed spare nothing was ever rebuilt onto. A raidz3 of
  five disks beside `draid2:2d:7c:1s`; on the dRAID a child taken
  offline, written past, and rebuilt onto the spare, and another being
  replaced when the pool is exported. 10 manifests, stated from the two
  parities. What the first build found was in the matrix, not the
  reader: its judging of `scan` counted a dRAID's members against its
  children, which a slot under replacement and a spare in use make
  unequal, and the reader's trace called the spare a missing member.
  What it found in the manifests: three children of a draid2 gone is not
  past it under every map — where one of them holds the row's spare
  slice, or each pair of the row's columns has lost one, no group has
  lost three — so that case expects either, and five gone is the one
  that is past it always. And what was found in the image, after it was
  published: `sat-parity-v1` took offline a child that held no block of
  the pool (a dRAID lays a group out over 64 MiB on four of its
  children, and the pool fills little more than one group; that member's
  file held 596 KiB to another's 26 MB), so its spare stood in for a
  disk nothing was read from. `sat-parity-v2` fails two children the
  pool's data columns are on, its builder looking at the members' files
  first; 10 passed, and its trace has the reads through the spare's
  slices that v1's had none of. 96 MB. The next day (2026-12-04) v2 was
  given six more manifests, for what the two slots and the spare's
  slices can lose: the new disk of the unfinished replacing absent, the
  old disks of both slots absent, the stale disk overwritten, the stale
  disk absent with a child the spare's slices are on, that child
  overwritten, and on the raidz3 two members absent beside one
  overwritten. 16 passed, and each of the six was run with its trace
  read: 412 blocks of one volume that did not verify on the overwritten
  stale disk and did on the spare, 412 rebuilt from parity where the
  slot's column was nowhere, 16 where both its sides read and neither
  was the block's. v1 was to be withdrawn that day, and was put right
  instead. It stays published, as an image of what it holds: its oracle
  is back as `oracle/sat-parity-v1/` (`oracle/sat-parity/` is v2's) and
  its report as `reports/sat-parity-v1/`; the four manifests of the
  raidz3 name the pool and run on both builds, v2's twelve name
  `sat-parity-v2`, and eight name `sat-parity-v1` — a control, the stale
  child absent, each side of the unfinished replacing, two children
  absent, two overwritten, three absent and five. They were written with
  its trace read, which is what its publishing lacked: every dRAID block
  of v1 is in one of two groups, children 0, 1, 5, 6 and 1, 4, 5, 6;
  children 2 (the one taken offline) and 3 hold no column, and no read
  goes through the spare; the child being replaced holds a parity column
  of every group, so that with it and a child of data columns absent 429
  block reads are rebuilt from parity, 17 with the column the new disk
  has (the last round's) and 412 past it. A case that overwrites the
  stale disk's written space has nothing to overwrite, and is not among
  them. Judged with the other published images since: 12 passed
  (`reports/sat-parity-v1-r2`).
* *Done* (2026-12-03), and not on the plan: **pools an older OpenZFS
  itself made**, `sat-freebsd14` and `sat-debian12`. The pools of the
  older feature sets (stage 3) were made by OpenZFS 2.4 told to hold
  back; these are made by the code that wrote such pools, in VMs of the
  systems that still ship it. FreeBSD 14.5 with the 2.2.9 of its base:
  the raidz1 on GPT partitions that `sat-freebsd` is — 4 manifests, 4
  passed, 51 MB. Debian 12 with 2.1.11 as `zfs-dkms`: a mirror beside a
  raidz2, with an encrypted volume, one of zstd, and one written with
  ganging forced — 28 gang blocks among its data blocks, each under a
  header of 512 bytes, which the `zdb` of 2.1 prints no mark for (the
  builder counts `zdb -bb`'s `ganged count` instead: 66 in the pool) —
  4 manifests, 4 passed, 191 MB.

## Stage 4 — coverage, stated

Release: +0.

* *Done* (2026-11-27). A table generated from the manifests: class × kind of top-level vdev ×
  where the damage sits against the redundancy (within it, at it, one
  past it), so that an empty cell shows — [`COVERAGE.md`](COVERAGE.md),
  written by `tools/coverage.py` and checked current on every push.
* *Done*, computed rather than written. The redundancy arithmetic in the manifests themselves — what is lost
  per top-level vdev against its parity — so that the linter can check
  that `expect.outcome` follows from it. `tools/redundancy.py` computes
  it from a manifest's damage and the layout of each image it is run
  against, since it is the image's as much as the damage's (two members
  absent are at a raidz2's parity and past a raidz1's), and the linter
  holds every outcome to it where it decides: 38 of the 111 manifests;
  the others move a member, use an older copy of one, aim at a block,
  tell the tool something or damage labels, where finding the pool, not
  its redundancy, decides. Its first run found two places it had to
  learn rather than a manifest wrong: a dedup vdev holds nothing a
  reader needs, and a case that damages nothing is about whether the
  tool reads the pool at all. The table's empty cells are the next
  manifests to write: no data case on a mirror or a dRAID, no member
  case `within` a mirror, nothing past a dRAID but one combination.

## Stage 5 — the ways in, the empty cells, the shapes of pool not yet here

Release: about 0.4 GB for the four pools of item 3. Git: the manifests,
and four oracles.

What began it: zvolrescue v0.9.22 fixed five defects, and none of them
had been found by an image here. One could have been. `zvolcarve roots`
found no object-set header on a pool of 512-byte sectors, where the
MOS's header is stored compressed — and `sat-ashift`, published a month
before, is such a pool: nothing read it without its uberblocks. The ways
into a pool whose labels no longer describe it were tried on the golden
pool alone.

* *Done* (2026-12-26). **The two ways in, on every pool.** The uberblock
  rings of every member zeroed and the pool read at the headers
  `zvolcarve roots` finds; the configuration of every label zeroed and
  the layout given by hand; for four pools both, every label zeroed
  whole. 35 manifests over the sixteen satellites that read
  (`sat-expand` is refused, whatever is done to it), each stated the
  same way: no block of the pool was touched. The case on `sat-ashift`
  fails with the `zvolcarve` of v0.9.21. A manifest names every member
  at once for them (`member = "every"`). What they found was on the
  test's side but for one thing: the harness wrote its layouts for the
  golden pool — one `ashift` for a pool of two, a raidz2 of five disks
  where two slots held two devices each, `disk` for what the pool calls
  `file`, and nothing at all for a pool with a vdev removed, which
  `--hints` had no word for. zvolrescue has one now (`hole`,
  `indirect`), and `sat-removal` reads whole through a layout. And one
  case was not written: `sat-slog`, frozen, has transaction groups on
  its disks that it never committed, and without the rings nothing says
  which was the last ([manifests/README.md](manifests/README.md), "A
  frozen pool has no last state without its rings").

* *Done* (2026-12-26). **The cells of [`COVERAGE.md`](COVERAGE.md) that
  the published pools could fill.** 14 manifests: within a raidz3's
  parity and past it, past a raidz1 and the golden pool's dRAID, a
  dRAID's child absent, the special mirror's written space overwritten
  on one side and on both, the dedup mirror's on both, and a disk — and
  every disk — of the pool FreeBSD made with no partition table left.
  All of them in their category at the first run, the last among them:
  the vdevs are found by their labels.

* *Done* (2026-12-26). **Four pools on the current OpenZFS**, for the
  shapes no image had (`build-satellite.sh`: `stripe`, `mirror3`,
  `hole`, `v28a9`), published as `sat-<name>-v1`, 31 manifests, all in
  their category. `sat-stripe`, two disks with no redundancy — what most
  pools of one disk are — and a volume of `copies=2`: with a disk gone
  that volume is read whole, as an import with `zfs_max_missing_tvds`
  gives it, and the others in part. The linter held the two manifests
  that say so to the vdev's own redundancy, of which a single disk has
  none; it reads from the oracle now which vdevs every block of a named
  volume, and of the MOS, has a copy on (`tools/redundancy.py`).
  `sat-mirror3`, a mirror of three, the third side attached later: the
  only mirror that can be `within` its redundancy — and the side
  attached later has, in the first slot of its ring, the template of TXG
  0 its label was made with, which the matrix took for an uberblock.
  `sat-hole`, two mirrors and the hole between them a removed log device
  leaves: `vdev_children` counts a vdev that no label describes and
  nothing was moved from. zvolrescue called it a missing vdev and the
  pool unreadable, every block of which read; it asks the pool's own
  configuration now. `sat-v28a9`, pool version 28 on 512-byte sectors,
  as old pools are: the MOS's header in one sector, compressed by lzjb,
  which has no header of its own to be found by — 7 of 7 at its first
  build.

* *Done* (2026-12-26). **Pools the oldest code still in use made**,
  published as `sat-ubuntu20-v1` and `sat-ubuntu18-v1`, 20 manifests,
  all in their category. The pools of stage 3 go back to OpenZFS 2.1;
  these are made by ZFS on Linux before it was OpenZFS 2.0, each in a VM
  of the Ubuntu release whose kernel ships it (the `satellite-vm` job of
  `realworld.yml`, as Debian 12's). `sat-ubuntu20`, a mirror beside a
  raidz2 made by 0.8.3, the first release with encryption: volumes of
  aes-256-ccm under a passphrase — 10 of 10 at its first build, run
  51912915775. `sat-ubuntu18`, a mirror beside a raidz1 made by 0.7.5,
  before encryption, device removal and project quotas: every dataset's
  header is of 2 KiB, which the build checks (36 of them, none of 4) — a
  newer OpenZFS told to hold back does not write those, `sat-v28` and
  `sat-nofeatures`, made by 2.4, having headers of four. Every volume,
  file and event of it read at the first build that got as far, the pool
  found at its headers with the rings gone; the ten cases were `defect`
  all the same, for a size: the zdb of 0.7 rounds what a dataset
  references another way than zdb has since 0.8, and the matrix renders
  it now as the zdb that wrote the oracle does. 10 of 10 since, run
  51915975705. The builder had two things to learn from 0.7 besides:
  `zfs version` is not yet a command there, and its zdb does not open a
  pool that has just been exported, finding its name in the cache file
  the export left it in. Both waited some hours for the token
  `publish-golden.yml` writes here with: it stopped being accepted
  between two runs, and when it had been renewed the secret still held
  the string of before. That workflow says now what it can of a secret
  GitHub refuses, and of one it accepts the day it lapses: 2027-01-25.

* *Planned.* **A pool carried across versions**: made by the oldest of
  those, exported, imported and upgraded by the newest, and written
  again — datasets and snapshots of both ages side by side, as a pool
  that has been in use for ten years has them. The nearest an image can
  come to the pool in real use that the three incidents wait for.

All sizes above are estimates from `image-v1`'s release: the volumes'
content is pseudo-random and does not compress, so a compressed member
is what is allocated on it, 1.22 bytes of release per byte the pool
reports used. The numbers that count are the ones each build writes into
its `IMAGE.md`.
