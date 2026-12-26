# Satellite `sat-mirror3` (sat-mirror3-v1)

Built 2026-12-26T06:57:18Z on Linux 7.0.0-1024-azure x86_64 with zfs-2.4.1-1ubuntu5.1.

One mirror of three disks: made of two, the third attached after round 1 (`zpool attach`) and resilvered, as a disk is added to a mirror before another is taken out of it. Two of its sides can be lost at the same place, and the third still reads.

## Layout

Ashift 12, as `zpool status` printed it at the end:

```
config:

	NAME                                    STATE     READ WRITE CKSUM
	sat-mirror3                             ONLINE       0     0     0
	  mirror-0                              ONLINE       0     0     0
	    /var/tmp/sat/members/mirror-0a.img  ONLINE       0     0     0
	    /var/tmp/sat/members/mirror-0b.img  ONLINE       0     0     0
	    /var/tmp/sat/members/mirror-0c.img  ONLINE       0     0     0

```

## Datasets

```
sat-mirror3	filesystem	4194298887599757313	Sat Dec 26  6:54 2026	32.3M	104K	-	-	on	lz4	off	none
sat-mirror3@s0	snapshot	11064100478200426445	Sat Dec 26  6:54 2026	0B	104K	-	-	-	-	off	-
sat-mirror3@s1	snapshot	3639898031219587324	Sat Dec 26  6:54 2026	0B	104K	-	-	-	-	off	-
sat-mirror3@s2	snapshot	8000768434925253173	Sat Dec 26  6:54 2026	0B	104K	-	-	-	-	off	-
sat-mirror3@s3	snapshot	2415815658669093507	Sat Dec 26  6:54 2026	0B	104K	-	-	-	-	off	-
sat-mirror3/fs	filesystem	675706725676937074	Sat Dec 26  6:54 2026	1.34M	1.08M	-	-	on	lz4	off	none
sat-mirror3/fs@s0	snapshot	5494087947520149657	Sat Dec 26  6:54 2026	80K	1.03M	-	-	-	-	off	-
sat-mirror3/fs@s1	snapshot	4730821060565444146	Sat Dec 26  6:54 2026	80K	1.05M	-	-	-	-	off	-
sat-mirror3/fs@s2	snapshot	6677336218972910530	Sat Dec 26  6:54 2026	88K	1.06M	-	-	-	-	off	-
sat-mirror3/fs@s3	snapshot	1625867015688447633	Sat Dec 26  6:54 2026	0B	1.08M	-	-	-	-	off	-
sat-mirror3/vm	filesystem	5132514946019765600	Sat Dec 26  6:54 2026	30.1M	96K	-	-	on	lz4	off	none
sat-mirror3/vm@s0	snapshot	10554374972736366196	Sat Dec 26  6:54 2026	0B	96K	-	-	-	-	off	-
sat-mirror3/vm@s1	snapshot	3161668179634691684	Sat Dec 26  6:54 2026	0B	96K	-	-	-	-	off	-
sat-mirror3/vm@s2	snapshot	15739175021943156670	Sat Dec 26  6:54 2026	0B	96K	-	-	-	-	off	-
sat-mirror3/vm@s3	snapshot	1685308648534354306	Sat Dec 26  6:54 2026	0B	96K	-	-	-	-	off	-
sat-mirror3/vm/disk-16k	volume	1966046366791899999	Sat Dec 26  6:54 2026	19.6M	16.1M	24M	16K	sha256	off	off	none
sat-mirror3/vm/disk-16k@s0	snapshot	13821228623736289546	Sat Dec 26  6:54 2026	1.14M	16.1M	24M	-	-	-	off	-
sat-mirror3/vm/disk-16k@s1	snapshot	8695801055994790740	Sat Dec 26  6:54 2026	144K	16.1M	24M	-	-	-	off	-
sat-mirror3/vm/disk-16k@s2	snapshot	4106373647118982222	Sat Dec 26  6:54 2026	144K	16.1M	24M	-	-	-	off	-
sat-mirror3/vm/disk-16k@s3	snapshot	5311820229653265703	Sat Dec 26  6:54 2026	0B	16.1M	24M	-	-	-	off	-
sat-mirror3/vm/disk-8k	volume	3199770048935248293	Sat Dec 26  6:54 2026	10.4M	8.23M	24M	8K	fletcher4	lz4	off	none
sat-mirror3/vm/disk-8k@s0	snapshot	10480422536454917419	Sat Dec 26  6:54 2026	736K	8.22M	24M	-	-	-	off	-
sat-mirror3/vm/disk-8k@s1	snapshot	1097135180097352884	Sat Dec 26  6:54 2026	232K	8.23M	24M	-	-	-	off	-
sat-mirror3/vm/disk-8k@s2	snapshot	1576526500263473023	Sat Dec 26  6:54 2026	232K	8.23M	24M	-	-	-	off	-
sat-mirror3/vm/disk-8k@s3	snapshot	17214902583359247346	Sat Dec 26  6:54 2026	0B	8.23M	24M	-	-	-	off	-
```

## History

`vm/disk-8k` (8K blocks, lz4, written with content it shrinks) and `vm/disk-16k` (16K blocks, sha256, the keystream), 16 MiB of each, and `fs`, twenty text files, twenty of the keystream in a directory, a symbolic and a hard link. Then rounds of four TXGs with 256 KiB written to every volume and a file to `fs` in each, a recursive snapshot `s<round>` after each round. After round 1, `mirror-0c` attached to the mirror and the resilver waited for. Deterministic content from seed `zvolrescue-sat-mirror3-2026`.

## Oracle

As the golden image's, without older copies: `volumes.sha256`, `zfs-get-destroyed.txt` where something was destroyed, `datasets*.txt`, `datasets-by-txg/`, `labels/`, `labels-uberblocks/`, `zdb-u-export.txt`, `zdb-*.txt` and `zdb-dddddd/`, `files.json`, `zpool-history-il.txt`, `files-capture.txt`, `zpool-status.txt`, `layout.json` (`satellite`: the manifests that name no pool are not run against it), `members.sha256`.

## Release files

```
4119e74a13e73cea3979a144fa42037cde0e967f4dfcc4b6df71e1ad75d0a8d5  mirror-0a.img.zst
c9f4f8469649676e535c617fb69ab06e2e1eb3266f077b8ef86fc299802d8718  mirror-0b.img.zst
fddd1ddea9ed877a127c6c2174dcec9ddd02a9a44306dafc447888cd280c090a  mirror-0c.img.zst
```
