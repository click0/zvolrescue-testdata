# Satellite `sat-v28a9` (sat-v28a9-v1)

Built 2026-12-26T06:32:24Z on Linux 7.0.0-1024-azure x86_64 with zfs-2.4.1-1ubuntu5.1.

One raidz1 of three disks of 512-byte sectors (ashift 9) created with `-o version=28`: the pool version and the sector size of the pools of ten and more years ago. Its labels say version 28 and list no features, its volume is compressed with lzjb — and so is the header of its MOS, which on sectors of 512 bytes is stored compressed into one of them.

## Layout

Ashift 9, as `zpool status` printed it at the end:

```
config:

	NAME                                   STATE     READ WRITE CKSUM
	sat-v28a9                              ONLINE       0     0     0
	  raidz1-0                             ONLINE       0     0     0
	    /var/tmp/sat/members/raidz1-0.img  ONLINE       0     0     0
	    /var/tmp/sat/members/raidz1-1.img  ONLINE       0     0     0
	    /var/tmp/sat/members/raidz1-2.img  ONLINE       0     0     0

```

## Datasets

```
sat-v28a9	filesystem	16508605434338338585	Sat Dec 26  6:29 2026	31.8M	77.3K	-	-	on	lzjb	off	none
sat-v28a9@s0	snapshot	12375548816700814516	Sat Dec 26  6:29 2026	0B	77.3K	-	-	-	-	off	-
sat-v28a9@s1	snapshot	6968984952709822473	Sat Dec 26  6:29 2026	0B	77.3K	-	-	-	-	off	-
sat-v28a9@s2	snapshot	6476680744668525894	Sat Dec 26  6:29 2026	0B	77.3K	-	-	-	-	off	-
sat-v28a9@s3	snapshot	10787756679490351143	Sat Dec 26  6:29 2026	0B	77.3K	-	-	-	-	off	-
sat-v28a9/fs	filesystem	12841036974206825909	Sat Dec 26  6:29 2026	1.18M	1004K	-	-	on	lzjb	off	none
sat-v28a9/fs@s0	snapshot	14820324209474246369	Sat Dec 26  6:29 2026	66.6K	964K	-	-	-	-	off	-
sat-v28a9/fs@s1	snapshot	10973638691544484756	Sat Dec 26  6:29 2026	69.3K	979K	-	-	-	-	off	-
sat-v28a9/fs@s2	snapshot	2932765912827583760	Sat Dec 26  6:29 2026	65.3K	992K	-	-	-	-	off	-
sat-v28a9/fs@s3	snapshot	14668807189924967738	Sat Dec 26  6:29 2026	0B	1004K	-	-	-	-	off	-
sat-v28a9/vm	filesystem	15647655831159725092	Sat Dec 26  6:29 2026	30.0M	70.6K	-	-	on	lzjb	off	none
sat-v28a9/vm@s0	snapshot	5516820095666165704	Sat Dec 26  6:29 2026	0B	70.6K	-	-	-	-	off	-
sat-v28a9/vm@s1	snapshot	31462010556541261	Sat Dec 26  6:29 2026	0B	70.6K	-	-	-	-	off	-
sat-v28a9/vm@s2	snapshot	13898639927298279586	Sat Dec 26  6:29 2026	0B	70.6K	-	-	-	-	off	-
sat-v28a9/vm@s3	snapshot	1304859235642370415	Sat Dec 26  6:29 2026	0B	70.6K	-	-	-	-	off	-
sat-v28a9/vm/disk-16k	volume	522774467631083182	Sat Dec 26  6:29 2026	19.5M	16.1M	24M	16K	sha256	off	off	none
sat-v28a9/vm/disk-16k@s0	snapshot	17959898214459063411	Sat Dec 26  6:29 2026	1.14M	16.1M	24M	-	-	-	off	-
sat-v28a9/vm/disk-16k@s1	snapshot	15097074716477104468	Sat Dec 26  6:29 2026	143K	16.1M	24M	-	-	-	off	-
sat-v28a9/vm/disk-16k@s2	snapshot	13065187156310518327	Sat Dec 26  6:29 2026	143K	16.1M	24M	-	-	-	off	-
sat-v28a9/vm/disk-16k@s3	snapshot	16498734707412906472	Sat Dec 26  6:29 2026	0B	16.1M	24M	-	-	-	off	-
sat-v28a9/vm/disk-8k	volume	7361232408079782145	Sat Dec 26  6:29 2026	10.4M	8.22M	24M	8K	fletcher4	lzjb	off	none
sat-v28a9/vm/disk-8k@s0	snapshot	6281035850224481734	Sat Dec 26  6:29 2026	741K	8.22M	24M	-	-	-	off	-
sat-v28a9/vm/disk-8k@s1	snapshot	3370386210272251118	Sat Dec 26  6:29 2026	229K	8.22M	24M	-	-	-	off	-
sat-v28a9/vm/disk-8k@s2	snapshot	9619201836669234439	Sat Dec 26  6:29 2026	229K	8.22M	24M	-	-	-	off	-
sat-v28a9/vm/disk-8k@s3	snapshot	6348156667860963219	Sat Dec 26  6:29 2026	0B	8.22M	24M	-	-	-	off	-
```

## History

`vm/disk-8k` (8K blocks, lzjb, written with content it shrinks) and `vm/disk-16k` (16K blocks, sha256, the keystream), 16 MiB of each, and `fs`, twenty text files, twenty of the keystream in a directory, a symbolic and a hard link. Then rounds of four TXGs with 256 KiB written to every volume and a file to `fs` in each, a recursive snapshot `s<round>` after each round.  Deterministic content from seed `zvolrescue-sat-v28a9-2026`.

## Oracle

As the golden image's, without older copies: `volumes.sha256`, `zfs-get-destroyed.txt` where something was destroyed, `datasets*.txt`, `datasets-by-txg/`, `labels/`, `labels-uberblocks/`, `zdb-u-export.txt`, `zdb-*.txt` and `zdb-dddddd/`, `files.json`, `zpool-history-il.txt`, `files-capture.txt`, `zpool-status.txt`, `layout.json` (`satellite`: the manifests that name no pool are not run against it), `members.sha256`.

## Release files

```
fcefa2ff66f9a39e809becd9ff928009fe3a15eac765648924c8fcffe8f2bcb3  raidz1-0.img.zst
fb5cab78f1fd538f02853f66fd191e16e6b9cf4d8d0784571d335decd546b3c0  raidz1-1.img.zst
e6b5fc64c4c214ba2e1667b40664064e66b394e1ca44bf10b27ac7d7c13b4623  raidz1-2.img.zst
```
