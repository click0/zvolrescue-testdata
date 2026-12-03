# Satellite `sat-parity` (sat-parity-v2)

Built 2026-12-03T20:18:26Z on Linux 7.0.0-1020-azure x86_64 with zfs-2.4.1-1ubuntu5.1.

A raidz3 of five disks beside a dRAID of double parity (`draid2:2d:7c:1s`: seven children, groups of two data and two parity, one distributed spare). On the dRAID, the seventh child taken offline after round 0, written past for a round, and replaced by the distributed spare after round 1 (`spare-6`: a sequential rebuild onto `draid2-1-0`, whose slices lie on the other children, waited for with the scrub that follows it; the disk left offline and stale); after round 2 the second child replaced by a new disk with the resilver held still (`zfs_scan_suspend_progress`), so that the pool is exported with `replacing-1` unfinished — the new disk holding only what was written after. Both are children the pool's blocks have data columns on. Every device of both slots is a member (`t1-draid2-1.1` is the new disk); the distributed spare is no device.

## Layout

Ashift 12, 12, as `zpool status` printed it at the end:

```
config:

	NAME                                     STATE     READ WRITE CKSUM
	sat-parity                               DEGRADED     0     0     0
	  raidz3-0                               ONLINE       0     0     0
	    /var/tmp/sat/members/raidz3-0.img    ONLINE       0     0     0
	    /var/tmp/sat/members/raidz3-1.img    ONLINE       0     0     0
	    /var/tmp/sat/members/raidz3-2.img    ONLINE       0     0     0
	    /var/tmp/sat/members/raidz3-3.img    ONLINE       0     0     0
	    /var/tmp/sat/members/raidz3-4.img    ONLINE       0     0     0
	  draid2:2d:7c:1s-1                      DEGRADED     0     0     0
	    /var/tmp/sat/members/draid2-0.img    ONLINE       0     0     0
	    replacing-1                          ONLINE       0     0     0
	      /var/tmp/sat/members/draid2-1.img  ONLINE       0     0     0
	      /var/tmp/sat/members/new-0.img     ONLINE       0     0     0
	    /var/tmp/sat/members/draid2-2.img    ONLINE       0     0     0
	    /var/tmp/sat/members/draid2-3.img    ONLINE       0     0     0
	    /var/tmp/sat/members/draid2-4.img    ONLINE       0     0     0
	    /var/tmp/sat/members/draid2-5.img    ONLINE       0     0     0
	    spare-6                              DEGRADED     0     0     0
	      /var/tmp/sat/members/draid2-6.img  OFFLINE      0     0     0
	      draid2-1-0                         ONLINE       0     0     0
	spares
	  draid2-1-0                             INUSE     currently in use

```

## Datasets

```
sat-parity	filesystem	1696266982753703104	Thu Dec  3 20:16 2026	45.5M	187K	-	-	on	lz4	off	none
sat-parity@s0	snapshot	12388274706062246890	Thu Dec  3 20:16 2026	0B	187K	-	-	-	-	off	-
sat-parity@s1	snapshot	6554526944464411606	Thu Dec  3 20:16 2026	0B	187K	-	-	-	-	off	-
sat-parity@s2	snapshot	4144336303164846602	Thu Dec  3 20:16 2026	0B	187K	-	-	-	-	off	-
sat-parity@s3	snapshot	10074322723830814987	Thu Dec  3 20:16 2026	0B	187K	-	-	-	-	off	-
sat-parity/fs	filesystem	8663356659712685047	Thu Dec  3 20:16 2026	1.84M	1.38M	-	-	on	lz4	off	none
sat-parity/fs@s0	snapshot	2360354662377223791	Thu Dec  3 20:16 2026	158K	1.29M	-	-	-	-	off	-
sat-parity/fs@s1	snapshot	13197177751405397642	Thu Dec  3 20:16 2026	144K	1.32M	-	-	-	-	off	-
sat-parity/fs@s2	snapshot	10163659192220123027	Thu Dec  3 20:16 2026	144K	1.35M	-	-	-	-	off	-
sat-parity/fs@s3	snapshot	6483807310317212824	Thu Dec  3 20:16 2026	0B	1.38M	-	-	-	-	off	-
sat-parity/vm	filesystem	8741841288002978521	Thu Dec  3 20:16 2026	42.0M	172K	-	-	on	lz4	off	none
sat-parity/vm@s0	snapshot	3829922033936160701	Thu Dec  3 20:16 2026	0B	172K	-	-	-	-	off	-
sat-parity/vm@s1	snapshot	8270942355420978282	Thu Dec  3 20:16 2026	0B	172K	-	-	-	-	off	-
sat-parity/vm@s2	snapshot	5008315416865040493	Thu Dec  3 20:16 2026	0B	172K	-	-	-	-	off	-
sat-parity/vm@s3	snapshot	13175383761380388679	Thu Dec  3 20:16 2026	0B	172K	-	-	-	-	off	-
sat-parity/vm/disk-16k	volume	5702974516606625712	Thu Dec  3 20:16 2026	22.0M	18.0M	24M	16K	sha256	off	off	none
sat-parity/vm/disk-16k@s0	snapshot	14928866580548502318	Thu Dec  3 20:16 2026	1.39M	18.1M	24M	-	-	-	off	-
sat-parity/vm/disk-16k@s1	snapshot	2783579704614763990	Thu Dec  3 20:16 2026	200K	18.0M	24M	-	-	-	off	-
sat-parity/vm/disk-16k@s2	snapshot	1030424558834518623	Thu Dec  3 20:16 2026	200K	18.0M	24M	-	-	-	off	-
sat-parity/vm/disk-16k@s3	snapshot	15592767432703251736	Thu Dec  3 20:16 2026	0B	18.0M	24M	-	-	-	off	-
sat-parity/vm/disk-8k	volume	1163003094478268434	Thu Dec  3 20:16 2026	19.8M	15.9M	24M	8K	fletcher4	lz4	off	none
sat-parity/vm/disk-8k@s0	snapshot	7438611490568262450	Thu Dec  3 20:16 2026	1.29M	16.2M	24M	-	-	-	off	-
sat-parity/vm/disk-8k@s1	snapshot	684375637059742353	Thu Dec  3 20:16 2026	299K	16.1M	24M	-	-	-	off	-
sat-parity/vm/disk-8k@s2	snapshot	11595437207586929362	Thu Dec  3 20:16 2026	299K	16.0M	24M	-	-	-	off	-
sat-parity/vm/disk-8k@s3	snapshot	975287622263876476	Thu Dec  3 20:16 2026	0B	15.9M	24M	-	-	-	off	-
```

## History

`vm/disk-8k` (8K blocks, lz4, written with content it shrinks) and `vm/disk-16k` (16K blocks, sha256, the keystream), 16 MiB of each, and `fs`, twenty text files, twenty of the keystream in a directory, a symbolic and a hard link. Then rounds of four TXGs with 256 KiB written to every volume and a file to `fs` in each, a recursive snapshot `s<round>` after each round. After round 0, `draid2-6` taken offline; after round 1, replaced by the distributed spare `draid2-1-0` (`zpool replace -s`), the rebuild and its scrub waited for; after round 2, `draid2-1` replaced by `new-0` with the scan suspended. Deterministic content from seed `zvolrescue-sat-parity-2026`.

## Oracle

As the golden image's, without older copies: `volumes.sha256`, `zfs-get-destroyed.txt` where something was destroyed, `datasets*.txt`, `datasets-by-txg/`, `labels/`, `labels-uberblocks/`, `zdb-u-export.txt`, `zdb-*.txt` and `zdb-dddddd/`, `files.json`, `zpool-history-il.txt`, `files-capture.txt`, `zpool-status.txt`, `layout.json` (`satellite`: the manifests that name no pool are not run against it), `members.sha256`.

## Release files

```
d8bfec1b1bcd0cf04f00c0d8eeb304ecb5c6e3e3afcb71458cc013a260ab2099  draid2-0.img.zst
d649e45f8f4cd1df950e5e2cf98421ccaf9b04c34d11ae06caa5afe387d96cf6  draid2-1.img.zst
62ac4a8194caa9666c2cc74c45a78c68c359c78611a69bc7873f736460f6fc1f  draid2-2.img.zst
caccb8f6c4b5643358ce3a69e4b3f403cec1de75b0c47f87956cb334bc8b9801  draid2-3.img.zst
fabfd6257871b3c8cb0d3f7b94ceb146aa3bea96c20b7e36345a74e77fe2144b  draid2-4.img.zst
27eae1427ebdf7afd17defbc851b61f4e80466fee2bf777df6ee1f69e993e47a  draid2-5.img.zst
0877c825657faef874cd66be946c5ae75b88c9120a8c516a071293a0608e3a15  draid2-6.img.zst
b7c674be80b7a59f4720494efcb731792fe624af91c53fcc17d8e3525769f1a1  new-0.img.zst
9f713926f98ab94a5019b29ab1cc34dc655515274e9e4a410f5f139a7933051a  raidz3-0.img.zst
5d9efaa834a6991809b8a679f076cd96324ef157948ae8f89ed85bbeeaeb85ae  raidz3-1.img.zst
e1b9d0964a5d2d198124db662bcd02a82f576a41aa522d3f91740b399dd07f9c  raidz3-2.img.zst
1eab69a59138c25afac42c2765cf1ced1868da7829ee82bf60cd35f4034b1b67  raidz3-3.img.zst
a87b09af06f242ff3e53f57379f3f22365df690f2c1c14f874b2ee10623db8aa  raidz3-4.img.zst
```
