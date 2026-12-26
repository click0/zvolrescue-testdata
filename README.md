# zvolrescue-testdata

Test data for [zvolrescue](https://github.com/click0/zvolrescue), the
read-only ZFS zvol recovery tool. This repository holds what zvolrescue's
[SPEC §9.1](https://github.com/click0/zvolrescue/blob/main/docs/SPEC.md)
calls the golden image and the damage matrix:

* **one golden pool image** — a single pool with mirror, RAIDZ2 and dRAID1
  top-level vdevs, zvols, snapshots, clones, encrypted datasets, every
  checksum and compression, gang blocks, hundreds of TXGs — built once by
  a script in a real-kernel VM and then immutable;
* **the oracle** — SHA-256 of every volume at every snapshot, `zdb` output
  for every TXG and member, keys: the "how it should be" every recovery is
  compared against;
* **damage manifests** — declarative descriptions of what to overwrite
  (member, byte range, pattern), applied to temporary copies at test time,
  singly and in combinations.

Recovery is only testable when the right answer is known in advance. The
diversity here comes from the kinds and combinations of damage, not from
more images with different content.

Українською: [README_UK.md](README_UK.md).

## What is here now

**`golden-v2`**, the current golden image, built by the same script on
the same runner's kernel (2026-11-27): `image-v1`'s pool and layout with,
besides, a filesystem of every kind of entry (`fs-tree`: a fat-ZAP
directory, names apart in case alone, one written composed and
decomposed under formD, hard and long symbolic links, a sparse file of
1100 MiB, 4K records two indirect levels deep, spill blocks, a FIFO and
device nodes), cloned blocks, a clone promoted, rollbacks, a snapshot
and a filesystem destroyed, volumes of 128K, `copies=2`, `checksum=off`
and `zstd-fast`, volumes written with content their compression shrinks,
and the hash of `vm/doomed` just before it was destroyed — described in
[IMAGE.md](IMAGE.md). Its oracle, all of it captured by the build, is in
`oracle/golden-v2/` (`zdb -dddddd` one file a dataset); the matrix at its
build, [reports/golden-v2](reports/golden-v2/README.md): 70 manifests,
70 passed. Its release holds the ten members and the six older copies
the manifests name, 2.2 GB. Five manifests name it (`image =
"golden-v2"`) for what only it holds.

**The satellites**, eight small pools built on the same runner's kernel
(2026-11-27) by `build-satellite.sh` in zvolrescue, one pool-level
feature the golden pool does not have each: `sat-removal` (three
mirrors, the middle one removed: the indirect vdev), `sat-checkpoint` (a
pool checkpoint, a volume destroyed after it), `sat-spare` (a hot spare
standing in for a stale disk, a replacing left unfinished), `sat-expand`
(a raidz1 expanded from three disks to four, which zvolrescue refuses),
`sat-special` (special and dedup vdevs), `sat-ashift` (raidz1 at ashift 9
beside raidz1 at 13), `sat-slog` (an intent log the pool never applied)
and `sat-mmp` (`multihost=on`). Each is the release `sat-<name>-v1`, 54
to 97 MB, 0.59 GB in all; its oracle in `oracle/sat-<name>/`, its
`IMAGE.md` and the matrix at its build in `reports/sat-<name>-v1/` — 26
manifests name them (`image = "sat-<name>"`), 26 passed. Three more of
stage 3 carry the feature sets of older pools, made by the current
OpenZFS: `sat-compat20` (`compatibility=openzfs-2.0-linux`),
`sat-nofeatures` (`zpool create -d`) and `sat-v28` (pool version 28) —
0.19 GB, 7 manifests, 7 passed. And `sat-freebsd`, made on FreeBSD 15.1
with the OpenZFS of its base system (2.4.2) on GPT partitions as its
installer lays them out, the members whole disks — 45 MB, 4 manifests,
4 passed. And `sat-scale`, a pool at scale: 2,255 datasets and
snapshots, its history wrapped — 90 MB, 2 manifests, both held out
(`only: published-held-out`), 2 passed. And `sat-large`, a volume of
10 GiB of 8K blocks, over 1.3 million of them, every one past 4 GiB in
its members — 850 MB, 3 manifests, held out, 3 passed. And
`sat-cryptoff` (2026-12-03), a mirror beside a raidz1 with datasets
that are encrypted and have no checksum, where the MAC in a block's
pointer is all that tells one copy of the block from another: volumes
of `checksum=off` under a raw key (aes-256-gcm) and under a passphrase
(aes-256-ccm), one of `checksum=noparity`, one written with ganging
forced (521 of its blocks are gang blocks, whose pieces have neither a
checksum nor a MAC of their own), and a filesystem — 262 MB, 7
manifests, 7 passed. And `sat-gang` (2026-12-03), one raidz2 and
nothing beside it, with gang blocks, whose headers have both their
copies on that one vdev: volumes of 16K blocks with half of them forced
into gang blocks and of 128K blocks with every one, checksummed and,
under a raw key, encrypted with `checksum=off`; one written with every
allocation of 8K or more forced, the pieces of a block among them; and
a filesystem. Headers of both sizes, 512 bytes and 4,096, and gang
blocks within gang blocks, three headers deep — 290 MB, 6 manifests, 6
passed. And `sat-parity` (2026-12-03), the parities the golden pool
lacks: a raidz3 of five disks beside a dRAID of double parity
(`draid2:2d:7c:1s`) whose distributed spare is at work — a child taken
offline and rebuilt onto the spare's slices, which lie on the other
children — and on which another child is being replaced — 96 MB, 16
manifests, 16 passed. That is `sat-parity-v2`, the second build.
`sat-parity-v1`, published a day before it, stays published as what
it is: the same two vdevs, and a child taken offline that held no
block of the pool, so that its distributed spare is in the pool's
tree and nothing is read through it. Its dRAID blocks lie in two
groups of four, on five of the seven children, and the child being
replaced holds a parity column of each. It has its own oracle,
`oracle/sat-parity-v1/` (the release's notes say `oracle/sat-parity/`,
which has been v2's since v2 was built), its report in
`reports/sat-parity-v1/`, and 12 manifests: the four of the raidz3,
which name the pool and run on either build, and eight that name it —
88 MB, 12 passed ([reports/sat-parity-v1-r2](reports/sat-parity-v1-r2/README.md)).
And two pools an older OpenZFS itself made,
where `sat-compat20`, `sat-nofeatures` and `sat-v28` are the newest
told to hold back: `sat-freebsd14`, the raidz1 on GPT partitions that
`sat-freebsd` is, made by the OpenZFS 2.2.9 of FreeBSD 14.5's base —
51 MB, 4 manifests, 4 passed; and `sat-debian12`, a mirror beside a
raidz2 made by the OpenZFS 2.1.11 Debian 12 ships, with an encrypted
volume, one of zstd, and one written with ganging forced (gang blocks
as that code lays them out, a header of 512 bytes and up to three
pieces) — 191 MB, 4 manifests, 4 passed.
And four of stage 5 (2026-12-26), for the shapes of pool no image had,
each made by `build-satellite.sh` on the runner's OpenZFS 2.4.1:
`sat-stripe`, two disks with no redundancy between them — what a pool of
one disk, or one grown by adding a disk, has to spare — with a volume of
`copies=2`, every block of which has a copy on each disk: with a disk
gone or overwritten that volume comes back whole and the volumes of one
copy in part — 70 MB, 9 manifests, 9 passed; `sat-mirror3`, a mirror of
three disks, the third attached later, the one mirror that can lose a
side and still have one to spare — 83 MB, 9 manifests, 9 passed;
`sat-hole`, two mirrors and between them the hole a removed log device
leaves, which `vdev_children` counts and no label describes — 58 MB, 6
manifests, 6 passed, after zvolrescue stopped calling the hole a missing
vdev; and `sat-v28a9`, a raidz1 of pool version 28 on 512-byte sectors,
the MOS's header in one sector and compressed by lzjb — 50 MB, 7
manifests, 7 passed. With them, the pools published before are read at
the two ways in that their labels do not give — the uberblock rings
zeroed and the pool read at the headers `zvolcarve roots` finds, the
configuration of the labels zeroed and the layout said by hand — 35
manifests, for all of them but the two held out and `sat-expand`, which
is refused whole; `sat-slog`, frozen, has no last state without its rings
and is read through a layout alone
([manifests/README.md](manifests/README.md)). And 14 manifests fill the
cells [COVERAGE.md](COVERAGE.md) showed empty. And two pools made by ZFS
on Linux before it was OpenZFS 2.0, each in a VM of the Ubuntu release
whose kernel ships it, where the pools of stage 3 go back to OpenZFS 2.1:
`sat-ubuntu20`, a mirror beside a raidz2 made by the 0.8.3 of Ubuntu
20.04, the first release with encryption, with volumes of aes-256-ccm
under a passphrase and one of gzip — 173 MB, 10 manifests, 10 passed; and
`sat-ubuntu18`, a mirror beside a raidz1 made by the 0.7.5 of Ubuntu
18.04, before encryption, device removal and project quotas, where every
dataset's header is of 2 KiB and not of 4 — 84 MB, 10 manifests, 10
passed. No program had to change for either ([ROADMAP.md](ROADMAP.md),
stage 5).

**`image-v1`**, the first kernel-built golden image: one pool, `golden`, with
mirror-2, raidz2-4 and draid1 top-level vdevs at `ashift` 12, eleven
volumes over every checksum and compression and three block sizes, a
clone, raw-key and passphrase encryption, snapshots after each of twelve
rounds of writes, a rename, a destroy, gang blocks forced, 5015 TXGs —
built by `tests/golden/build-image.sh` in zvolrescue on the OpenZFS 2.4.1
of a GitHub `ubuntu-26.04` runner (the `golden` job of
`realworld.yml`), described in [reports/image-v1/IMAGE.md](reports/image-v1/IMAGE.md). Its oracle is in
`oracle/golden/`; the damage matrix against it, run on the same kernel
right after the build, is in [reports/image-v1](reports/image-v1/README.md):
41 manifests, 35 passed, 6 not applicable, none outside its expected
category. Its first build was refused whole by zvolrescue v0.9.8, which
did not know `dynamic_gang_header`; v0.9.9 reads it. The latest run is
[reports/image-v1-r2](reports/image-v1-r2/README.md): 68 manifests, all
passed, none `n/a` — among them ten for a pool no uberblock or no label
is left of, read at the headers `zvolcarve roots` finds and through the
layout given by hand, one of which found a defect on its way to
passing. Every run after it, of `realworld.yml` in zvolrescue started
by hand, goes into the next `reports/image-v1-rN`,
written by `tools/add-report.py`.
[reports/image-v1-r3](reports/image-v1-r3/README.md), 70 manifests, all
passed, is the first to judge `zvolfiles` and `zvoltimeline` as well,
against the files and the history the kernel read
(`oracle/golden/files.json`, `zpool-history-il.txt`);
[reports/image-v1-r4](reports/image-v1-r4/README.md), 70 of 70, the
first with every tool ending 4 after a TXG passed over and judged by
its bytes;
[reports/image-v1-r5](reports/image-v1-r5/README.md), 70 of 70, the
first to judge `list` and `scan` against zdb's records as well
(`datasets-by-txg/`, `labels/`, `zdb-u.txt`, `zpool-status.txt`); the
latest, [reports/image-v1-r6](reports/image-v1-r6/README.md), 70 of 70,
the first to judge all five programs — `list`'s pool features, every
slot of the uberblock rings `scan` read (`labels-uberblocks/`), and
`zvolreport` and `zvolcarve` as well.

The member files are the `image-v1` release here — twenty `zstd` files,
the ten members and a consistent copy of each taken after round 6 of
the fill (the manifests' older-self pattern), with `SHA256SUMS`; the
sums of the uncompressed members are in `oracle/golden/members.sha256`.
Published by `publish-golden.yml` in zvolrescue from the run that built
and judged the image, never by hand.

Before it there was **`image-v0-ztest`**, built with OpenZFS userland
only (`ztest` + `zdb`, no kernel module, no root, no disks): three pools
— mirror, raidz2, draid1 — with genuine OpenZFS metadata but no zvols. It
stays: its oracle in `oracle/mirror/`, `oracle/raidz2/` and
`oracle/draid1/`, its description in
[reports/image-v0-ztest/IMAGE.md](reports/image-v0-ztest/IMAGE.md), its
members in no release — `tests/golden/build-ztest-image.sh` in zvolrescue
rebuilds pools of that kind in about three minutes, differently each
time — and the matrix against it in
[reports/image-v0-ztest-r2](reports/image-v0-ztest-r2/README.md): 44
manifests over three pools, 112 applicable runs, all passed, one defect
found and fixed on the way (`--assume-member` answered "no scanned pool
is missing a member" about a pool missing a whole top-level vdev). The
[first run](reports/image-v0-ztest/README.md) is kept as a record; its
draid1 column was judged against that pool's spares rather than its
members and does not count. zvolrescue's CI still builds one pool of it
for the pinned subset of the matrix it runs on every push.

## Layout

| Path | What |
|---|---|
| GitHub Releases | image members, `zstd`-compressed, one file each, plus `SHA256SUMS` — never in git (see below) |
| `oracle/<pool>/` | dataset inventory, `zdb` captures, labels, layout, keys, and for `golden` the files of every filesystem and snapshot as the kernel reads them (`files.json`) and the pool's history (`zpool-history-il.txt`) — the recorded truth of each pool |
| `reports/<tag>/`, `reports/<tag>-rN/` | damage-matrix runs against that image, the first and every one since: what passed, what did not, what was not applicable |
| `manifests/` | damage manifests, one file per class and per combination set; format in [manifests/README.md](manifests/README.md) |
| `tools/` | `lint-manifests.py`, which checks every manifest against the format and the oracle on every push; `add-report.py`, which keeps a run's report as the next `reports/<tag>-rN/` |
| `IMAGE.md` | how the current image was built (the script lives in zvolrescue), tool versions, pool layout, TXG history; an earlier image's copy sits under its `reports/<tag>/`, and a satellite's under its own |
| [`ROADMAP.md`](ROADMAP.md) | what comes next: cases on `image-v1` for what zvolrescue reads now, `golden-v2` and small single-feature pools, one tag per pool so that a CI job fetches only what it tests |

## Versioning

Each image version is a release tag here (`image-v1`, `golden-v2`, the satellites' `sat-<name>-v1`, …);
zvolrescue pins the tag and the `SHA256SUMS` it expects. Images are never
edited by hand: a change means a new build and a new tag. Manifests and the
oracle are versioned in git alongside.

## Why not in git

A GitHub repository limits files to 100 MiB and Git LFS bandwidth is
metered; release assets allow 2 GiB per file and unmetered downloads. Image
members compress well (unused space is zeros), so a release holds a few
hundred MiB in total. CI in zvolrescue downloads the assets once and keeps
them in the Actions cache.

## Licence

BSD 3-Clause, as zvolrescue. The pool content is synthetic and carries no
real data; the encryption keys in `oracle/` protect nothing.
