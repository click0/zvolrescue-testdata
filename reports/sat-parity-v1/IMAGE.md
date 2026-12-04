# Satellite `sat-parity` (sat-parity-v1)

Built 2026-12-03T20:05:44Z on Linux 7.0.0-1020-azure x86_64 with zfs-2.4.1-1ubuntu5.1.

A raidz3 of five disks beside a dRAID of double parity (`draid2:2d:7c:1s`: seven children, groups of two data and two parity, one distributed spare). On the dRAID, the third child taken offline after round 0, written past for a round, and replaced by the distributed spare after round 1 (`spare-2`: a sequential rebuild onto `draid2-1-0`, whose slices lie on the other children, waited for with the scrub that follows it; the disk left offline and stale); after round 2 the sixth child replaced by a new disk with the resilver held still (`zfs_scan_suspend_progress`), so that the pool is exported with `replacing-5` unfinished — the new disk holding only what was written after. Every device of both slots is a member (`t1-draid2-5.1` is the new disk); the distributed spare is no device.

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
	    /var/tmp/sat/members/draid2-1.img    ONLINE       0     0     0
	    spare-2                              DEGRADED     0     0     0
	      /var/tmp/sat/members/draid2-2.img  OFFLINE      0     0     0
	      draid2-1-0                         ONLINE       0     0     0
	    /var/tmp/sat/members/draid2-3.img    ONLINE       0     0     0
	    /var/tmp/sat/members/draid2-4.img    ONLINE       0     0     0
	    replacing-5                          ONLINE       0     0     0
	      /var/tmp/sat/members/draid2-5.img  ONLINE       0     0     0
	      /var/tmp/sat/members/new-0.img     ONLINE       0     0     0
	    /var/tmp/sat/members/draid2-6.img    ONLINE       0     0     0
	spares
	  draid2-1-0                             INUSE     currently in use

```

## Datasets

```
sat-parity	filesystem	12573405934241654035	Thu Dec  3 20:03 2026	45.4M	187K	-	-	on	lz4	off	none
sat-parity@s0	snapshot	9207045204306196420	Thu Dec  3 20:03 2026	0B	187K	-	-	-	-	off	-
sat-parity@s1	snapshot	8331290158383014557	Thu Dec  3 20:03 2026	0B	187K	-	-	-	-	off	-
sat-parity@s2	snapshot	296460475614375255	Thu Dec  3 20:03 2026	0B	187K	-	-	-	-	off	-
sat-parity@s3	snapshot	6751025828480727792	Thu Dec  3 20:04 2026	0B	187K	-	-	-	-	off	-
sat-parity/fs	filesystem	6104757809874630852	Thu Dec  3 20:03 2026	1.84M	1.38M	-	-	on	lz4	off	none
sat-parity/fs@s0	snapshot	7193697619660262045	Thu Dec  3 20:03 2026	158K	1.29M	-	-	-	-	off	-
sat-parity/fs@s1	snapshot	6948504728350147603	Thu Dec  3 20:03 2026	144K	1.33M	-	-	-	-	off	-
sat-parity/fs@s2	snapshot	7442786997145786578	Thu Dec  3 20:03 2026	144K	1.35M	-	-	-	-	off	-
sat-parity/fs@s3	snapshot	15465824646278869096	Thu Dec  3 20:04 2026	0B	1.38M	-	-	-	-	off	-
sat-parity/vm	filesystem	16605462631086427617	Thu Dec  3 20:03 2026	41.9M	172K	-	-	on	lz4	off	none
sat-parity/vm@s0	snapshot	2668343343275643924	Thu Dec  3 20:03 2026	0B	172K	-	-	-	-	off	-
sat-parity/vm@s1	snapshot	9394518637950504854	Thu Dec  3 20:03 2026	0B	172K	-	-	-	-	off	-
sat-parity/vm@s2	snapshot	3603258601110824081	Thu Dec  3 20:03 2026	0B	172K	-	-	-	-	off	-
sat-parity/vm@s3	snapshot	6211816332413227959	Thu Dec  3 20:04 2026	0B	172K	-	-	-	-	off	-
sat-parity/vm/disk-16k	volume	4015131080962391916	Thu Dec  3 20:03 2026	22.0M	18.0M	24M	16K	sha256	off	off	none
sat-parity/vm/disk-16k@s0	snapshot	3239561220283988430	Thu Dec  3 20:03 2026	1.39M	18.1M	24M	-	-	-	off	-
sat-parity/vm/disk-16k@s1	snapshot	11149992064018897063	Thu Dec  3 20:03 2026	200K	18.0M	24M	-	-	-	off	-
sat-parity/vm/disk-16k@s2	snapshot	14480705249029024387	Thu Dec  3 20:03 2026	200K	18.0M	24M	-	-	-	off	-
sat-parity/vm/disk-16k@s3	snapshot	2848343568746642292	Thu Dec  3 20:04 2026	0B	18.0M	24M	-	-	-	off	-
sat-parity/vm/disk-8k	volume	8383313620870331321	Thu Dec  3 20:03 2026	19.8M	15.9M	24M	8K	fletcher4	lz4	off	none
sat-parity/vm/disk-8k@s0	snapshot	18387900166333087979	Thu Dec  3 20:03 2026	1.29M	16.2M	24M	-	-	-	off	-
sat-parity/vm/disk-8k@s1	snapshot	7509414418938255142	Thu Dec  3 20:03 2026	299K	16.1M	24M	-	-	-	off	-
sat-parity/vm/disk-8k@s2	snapshot	11794490318644577827	Thu Dec  3 20:03 2026	299K	16.0M	24M	-	-	-	off	-
sat-parity/vm/disk-8k@s3	snapshot	8142587722037610563	Thu Dec  3 20:04 2026	0B	15.9M	24M	-	-	-	off	-
```

## History

`vm/disk-8k` (8K blocks, lz4, written with content it shrinks) and `vm/disk-16k` (16K blocks, sha256, the keystream), 16 MiB of each, and `fs`, twenty text files, twenty of the keystream in a directory, a symbolic and a hard link. Then rounds of four TXGs with 256 KiB written to every volume and a file to `fs` in each, a recursive snapshot `s<round>` after each round. After round 0, `draid2-2` taken offline; after round 1, replaced by the distributed spare `draid2-1-0` (`zpool replace -s`), the rebuild and its scrub waited for; after round 2, `draid2-5` replaced by `new-0` with the scan suspended. Deterministic content from seed `zvolrescue-sat-parity-2026`.

## Oracle

As the golden image's, without older copies: `volumes.sha256`, `zfs-get-destroyed.txt` where something was destroyed, `datasets*.txt`, `datasets-by-txg/`, `labels/`, `labels-uberblocks/`, `zdb-u-export.txt`, `zdb-*.txt` and `zdb-dddddd/`, `files.json`, `zpool-history-il.txt`, `files-capture.txt`, `zpool-status.txt`, `layout.json` (`satellite`: the manifests that name no pool are not run against it), `members.sha256`.

## Release files

```
d28d2631a2939becf6b01ffe2dfd2a1952a4193c42af7384c7e01c2b720c23f9  draid2-0.img.zst
e41c97ff02ede20edebc6a199825ff59713a3b8475ff4f551ce01d6545bc30d4  draid2-1.img.zst
749a50d6b56c2e5dad9f0c9b5f8696e3b10fd7237dd20320e3c866068a1b8174  draid2-2.img.zst
bb8eeb236b7e41f63f851ebbee0029d094f4caf8ced106714345b7fd752e528e  draid2-3.img.zst
3dee3c3e6e3e2550d7d1d5766095343b65e3b89b80e03fb4ad8b2cc958ba26de  draid2-4.img.zst
b51d060c4aa9b57fd2ec4fac337ebc40ff7c94b2a67dac16bb72a68f24e31ad2  draid2-5.img.zst
9550976e074ada9b66f7293c249600773e913d0da936e026f51b7ee1b1b75ac5  draid2-6.img.zst
38e3d2062d6f557f80dc01827102fa6bec1bfb50c607ce68bf09343962ef6d73  new-0.img.zst
419a8a77e2ed078360419bfb4d90980fe7c1f05a853156273b1129eb14786448  raidz3-0.img.zst
6e899fec20cfa9f7cbacbb0a17abdc740eef27bd74d3b3d4a47ef02c1d0899ce  raidz3-1.img.zst
632075c28760946e6c26a06eac445947ed439b32c05493a2b693a9a1b73eb004  raidz3-2.img.zst
24ee78c013739ca1f5a97b679e8b8be4cf1683c70665ae0bdf8cd47f5228e77b  raidz3-3.img.zst
594e3e4c9bed934fa13a5ae6ad7adb77636728169d3466cc96df4e803da26a26  raidz3-4.img.zst
```
