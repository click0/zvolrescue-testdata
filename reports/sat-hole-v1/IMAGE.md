# Satellite `sat-hole` (sat-hole-v1)

Built 2026-12-26T06:57:36Z on Linux 7.0.0-1024-azure x86_64 with zfs-2.4.1-1ubuntu5.1.

A mirror with a separate log device, a second mirror added to it after round 0, and the log device removed after round 1 (`zpool remove`): top-level vdevs 0 and 2 with a hole between them (`type: 'hole'` in the pool's configuration), as a pool has that was grown and then gave up its log. The removed device is no member of the pool any more, and not in the release.

## Layout

Ashift 12, 0, 12, as `zpool status` printed it at the end:

```
config:

	NAME                                    STATE     READ WRITE CKSUM
	sat-hole                                ONLINE       0     0     0
	  mirror-0                              ONLINE       0     0     0
	    /var/tmp/sat/members/mirror-0a.img  ONLINE       0     0     0
	    /var/tmp/sat/members/mirror-0b.img  ONLINE       0     0     0
	  mirror-2                              ONLINE       0     0     0
	    /var/tmp/sat/members/mirror-2a.img  ONLINE       0     0     0
	    /var/tmp/sat/members/mirror-2b.img  ONLINE       0     0     0

```

## Datasets

```
sat-hole	filesystem	12901347867873513007	Sat Dec 26  6:54 2026	32.3M	96K	-	-	on	lz4	off	none
sat-hole@s0	snapshot	17737616205135860432	Sat Dec 26  6:54 2026	0B	96K	-	-	-	-	off	-
sat-hole@s1	snapshot	14403672540092700582	Sat Dec 26  6:54 2026	0B	96K	-	-	-	-	off	-
sat-hole@s2	snapshot	7176647833371049597	Sat Dec 26  6:54 2026	0B	96K	-	-	-	-	off	-
sat-hole@s3	snapshot	3813626527786265489	Sat Dec 26  6:54 2026	0B	96K	-	-	-	-	off	-
sat-hole/fs	filesystem	13234559432871010777	Sat Dec 26  6:54 2026	1.34M	1.09M	-	-	on	lz4	off	none
sat-hole/fs@s0	snapshot	18215802334743021198	Sat Dec 26  6:54 2026	88K	1.03M	-	-	-	-	off	-
sat-hole/fs@s1	snapshot	14416813128317033019	Sat Dec 26  6:54 2026	80K	1.05M	-	-	-	-	off	-
sat-hole/fs@s2	snapshot	4647451219258476044	Sat Dec 26  6:54 2026	80K	1.07M	-	-	-	-	off	-
sat-hole/fs@s3	snapshot	3030957494923524521	Sat Dec 26  6:54 2026	0B	1.09M	-	-	-	-	off	-
sat-hole/vm	filesystem	10091055156002095197	Sat Dec 26  6:54 2026	30.0M	96K	-	-	on	lz4	off	none
sat-hole/vm@s0	snapshot	3546112688612763020	Sat Dec 26  6:54 2026	0B	96K	-	-	-	-	off	-
sat-hole/vm@s1	snapshot	5939394506999061078	Sat Dec 26  6:54 2026	0B	96K	-	-	-	-	off	-
sat-hole/vm@s2	snapshot	74559401389518267	Sat Dec 26  6:54 2026	0B	96K	-	-	-	-	off	-
sat-hole/vm@s3	snapshot	15401419634623429694	Sat Dec 26  6:54 2026	0B	96K	-	-	-	-	off	-
sat-hole/vm/disk-16k	volume	3508168842045026601	Sat Dec 26  6:54 2026	19.6M	16.1M	24M	16K	sha256	off	off	none
sat-hole/vm/disk-16k@s0	snapshot	7285197033231199196	Sat Dec 26  6:54 2026	1.14M	16.1M	24M	-	-	-	off	-
sat-hole/vm/disk-16k@s1	snapshot	15598486841393449994	Sat Dec 26  6:54 2026	144K	16.1M	24M	-	-	-	off	-
sat-hole/vm/disk-16k@s2	snapshot	464528371853127751	Sat Dec 26  6:54 2026	144K	16.1M	24M	-	-	-	off	-
sat-hole/vm/disk-16k@s3	snapshot	5954592833576405326	Sat Dec 26  6:54 2026	0B	16.1M	24M	-	-	-	off	-
sat-hole/vm/disk-8k	volume	7988045804714508738	Sat Dec 26  6:54 2026	10.4M	8.23M	24M	8K	fletcher4	lz4	off	none
sat-hole/vm/disk-8k@s0	snapshot	15818213997304055521	Sat Dec 26  6:54 2026	728K	8.21M	24M	-	-	-	off	-
sat-hole/vm/disk-8k@s1	snapshot	17676043053069149774	Sat Dec 26  6:54 2026	232K	8.23M	24M	-	-	-	off	-
sat-hole/vm/disk-8k@s2	snapshot	5140274535930590803	Sat Dec 26  6:54 2026	232K	8.23M	24M	-	-	-	off	-
sat-hole/vm/disk-8k@s3	snapshot	4090798111590908390	Sat Dec 26  6:54 2026	0B	8.23M	24M	-	-	-	off	-
```

## History

`vm/disk-8k` (8K blocks, lz4, written with content it shrinks) and `vm/disk-16k` (16K blocks, sha256, the keystream), 16 MiB of each, and `fs`, twenty text files, twenty of the keystream in a directory, a symbolic and a hard link. Then rounds of four TXGs with 256 KiB written to every volume and a file to `fs` in each, a recursive snapshot `s<round>` after each round. After round 0, a second mirror added (`zpool add`); after round 1, the log device removed (`zpool remove`). Deterministic content from seed `zvolrescue-sat-hole-2026`.

## Oracle

As the golden image's, without older copies: `volumes.sha256`, `zfs-get-destroyed.txt` where something was destroyed, `datasets*.txt`, `datasets-by-txg/`, `labels/`, `labels-uberblocks/`, `zdb-u-export.txt`, `zdb-*.txt` and `zdb-dddddd/`, `files.json`, `zpool-history-il.txt`, `files-capture.txt`, `zpool-status.txt`, `layout.json` (`satellite`: the manifests that name no pool are not run against it), `members.sha256`.

## Release files

```
bdb06ec5b784f601cd8fe5decf360fe9852bc296fe062f56d2dda3d46f4e8b84  mirror-0a.img.zst
79c2f6bfae3eca206429cc6a243535019e71d691f129f4bd9e5e6403144827a4  mirror-0b.img.zst
41ac3c6f4913d288720532df1fd53f2b3f51da998ddeb26932c45178fe8fb9ed  mirror-2a.img.zst
38cb7f3de8c53ccf43647c99cb0f8f479e428eba176c327aca8a1b5710d20fcd  mirror-2b.img.zst
```
