# Satellite `sat-stripe` (sat-stripe-v1)

Built 2026-12-26T07:08:03Z on Linux 7.0.0-1024-azure x86_64 with zfs-2.4.1-1ubuntu5.1.

Two disks side by side with no redundancy between them — a pool grown by adding a disk, and in what it has to spare a pool of one: every block of data in one place, and the pool's own metadata in two or three, on both disks (ditto blocks). Beside every satellite's datasets, `vm/disk-copies2` (16K blocks, `copies=2`), each block of which is on both disks: with one of them lost it reads whole, and the other volumes in part.

## Layout

Ashift 12, 12, as `zpool status` printed it at the end:

```
config:

	NAME                               STATE     READ WRITE CKSUM
	sat-stripe                         ONLINE       0     0     0
	  /var/tmp/sat/members/disk-0.img  ONLINE       0     0     0
	  /var/tmp/sat/members/disk-1.img  ONLINE       0     0     0

```

## Datasets

```
sat-stripe	filesystem	13082594712644864154	Sat Dec 26  7:05 2026	71.4M	96K	-	-	on	lz4	off	none
sat-stripe@s0	snapshot	466016596563541401	Sat Dec 26  7:05 2026	0B	96K	-	-	-	-	off	-
sat-stripe@s1	snapshot	7053080222322255527	Sat Dec 26  7:05 2026	0B	96K	-	-	-	-	off	-
sat-stripe@s2	snapshot	8914339916521343427	Sat Dec 26  7:05 2026	0B	96K	-	-	-	-	off	-
sat-stripe@s3	snapshot	434376885100842399	Sat Dec 26  7:05 2026	0B	96K	-	-	-	-	off	-
sat-stripe/fs	filesystem	7089220158512817175	Sat Dec 26  7:05 2026	1.34M	1.09M	-	-	on	lz4	off	none
sat-stripe/fs@s0	snapshot	12513520298465274463	Sat Dec 26  7:05 2026	80K	1.03M	-	-	-	-	off	-
sat-stripe/fs@s1	snapshot	9380320948177681241	Sat Dec 26  7:05 2026	80K	1.05M	-	-	-	-	off	-
sat-stripe/fs@s2	snapshot	13721658510764874114	Sat Dec 26  7:05 2026	88K	1.07M	-	-	-	-	off	-
sat-stripe/fs@s3	snapshot	17017829393373018105	Sat Dec 26  7:05 2026	0B	1.09M	-	-	-	-	off	-
sat-stripe/vm	filesystem	9468716268027644757	Sat Dec 26  7:05 2026	69.0M	96K	-	-	on	lz4	off	none
sat-stripe/vm@s0	snapshot	14730535220741791019	Sat Dec 26  7:05 2026	0B	96K	-	-	-	-	off	-
sat-stripe/vm@s1	snapshot	6216019382418082595	Sat Dec 26  7:05 2026	0B	96K	-	-	-	-	off	-
sat-stripe/vm@s2	snapshot	7346476079862634243	Sat Dec 26  7:05 2026	0B	96K	-	-	-	-	off	-
sat-stripe/vm@s3	snapshot	2706975525228965373	Sat Dec 26  7:05 2026	0B	96K	-	-	-	-	off	-
sat-stripe/vm/disk-16k	volume	10459528014689677770	Sat Dec 26  7:05 2026	19.6M	16.1M	24M	16K	sha256	off	off	none
sat-stripe/vm/disk-16k@s0	snapshot	14447186083097656922	Sat Dec 26  7:05 2026	1.14M	16.1M	24M	-	-	-	off	-
sat-stripe/vm/disk-16k@s1	snapshot	8451064380779080408	Sat Dec 26  7:05 2026	144K	16.1M	24M	-	-	-	off	-
sat-stripe/vm/disk-16k@s2	snapshot	13223703567857060572	Sat Dec 26  7:05 2026	144K	16.1M	24M	-	-	-	off	-
sat-stripe/vm/disk-16k@s3	snapshot	16699951521847723937	Sat Dec 26  7:05 2026	0B	16.1M	24M	-	-	-	off	-
sat-stripe/vm/disk-8k	volume	4124993102880354228	Sat Dec 26  7:05 2026	10.4M	8.23M	24M	8K	fletcher4	lz4	off	none
sat-stripe/vm/disk-8k@s0	snapshot	14601787871325792099	Sat Dec 26  7:05 2026	744K	8.23M	24M	-	-	-	off	-
sat-stripe/vm/disk-8k@s1	snapshot	13559860422588275016	Sat Dec 26  7:05 2026	232K	8.23M	24M	-	-	-	off	-
sat-stripe/vm/disk-8k@s2	snapshot	17671730344405625842	Sat Dec 26  7:05 2026	232K	8.23M	24M	-	-	-	off	-
sat-stripe/vm/disk-8k@s3	snapshot	1071059526422713273	Sat Dec 26  7:05 2026	0B	8.23M	24M	-	-	-	off	-
sat-stripe/vm/disk-copies2	volume	10103319094160670613	Sat Dec 26  7:05 2026	39.0M	32.2M	24M	16K	sha256	off	off	none
sat-stripe/vm/disk-copies2@s0	snapshot	12990574921897637810	Sat Dec 26  7:05 2026	2.25M	32.2M	24M	-	-	-	off	-
sat-stripe/vm/disk-copies2@s1	snapshot	9336736260549035598	Sat Dec 26  7:05 2026	252K	32.2M	24M	-	-	-	off	-
sat-stripe/vm/disk-copies2@s2	snapshot	15516023860052590291	Sat Dec 26  7:05 2026	252K	32.2M	24M	-	-	-	off	-
sat-stripe/vm/disk-copies2@s3	snapshot	10860548842980343790	Sat Dec 26  7:05 2026	0B	32.2M	24M	-	-	-	off	-
```

## History

`vm/disk-8k` (8K blocks, lz4, written with content it shrinks) and `vm/disk-16k` (16K blocks, sha256, the keystream), 16 MiB of each, and `fs`, twenty text files, twenty of the keystream in a directory, a symbolic and a hard link. Then rounds of four TXGs with 256 KiB written to every volume and a file to `fs` in each, a recursive snapshot `s<round>` after each round.  Deterministic content from seed `zvolrescue-sat-stripe-2026`.

## Oracle

As the golden image's, without older copies: `volumes.sha256`, `zfs-get-destroyed.txt` where something was destroyed, `datasets*.txt`, `datasets-by-txg/`, `labels/`, `labels-uberblocks/`, `zdb-u-export.txt`, `zdb-*.txt` and `zdb-dddddd/`, `files.json`, `zpool-history-il.txt`, `files-capture.txt`, `zpool-status.txt`, `layout.json` (`satellite`: the manifests that name no pool are not run against it), `members.sha256`.

## Release files

```
f1d35f692f581418a39bd699441701e0f15df6fbb6a3ec5b1b9c00e7f117c4fc  disk-0.img.zst
a68f65973f4cdb4546bbf142bf9e89eec39257712fcdcbeb9b30055f62d387f6  disk-1.img.zst
```
