# Satellite `sat-freebsd14` (sat-freebsd14-v1)

Built 2026-12-03T20:11:44Z on FreeBSD 14.5-RELEASE amd64 with zfs-2.2.9-FreeBSD_g079ba86d7.

One raidz1 of three disks made on FreeBSD 14.5-RELEASE with the OpenZFS of its base system (zfs-2.2.9-FreeBSD_g079ba86d7), each disk laid out as FreeBSD's installer lays one out — a GPT with a freebsd-boot partition of 512 KiB and a freebsd-zfs one aligned to 1 MiB, labelled `gpt/<disk>` — and the pool made on the labels. The members are the whole disks, partition table and all, and `layout.json` gives each the offset of its vdev.

## Layout

Ashift 12, as `zpool status` printed it at the end:

```
config:

	NAME           STATE     READ WRITE CKSUM
	sat-freebsd14  ONLINE       0     0     0
	  raidz1-0     ONLINE       0     0     0
	    gpt/fbsd0  ONLINE       0     0     0
	    gpt/fbsd1  ONLINE       0     0     0
	    gpt/fbsd2  ONLINE       0     0     0

```

## Datasets

```
sat-freebsd14	filesystem	7565916392300949745	Thu Dec  3 20:08 2026	36.2M	128K	-	-	on	lz4	off	none
sat-freebsd14@s0	snapshot	6258804158863243030	Thu Dec  3 20:08 2026	0B	128K	-	-	-	-	off	-
sat-freebsd14@s1	snapshot	7863410229982418919	Thu Dec  3 20:08 2026	0B	128K	-	-	-	-	off	-
sat-freebsd14@s2	snapshot	1073438037007518414	Thu Dec  3 20:08 2026	0B	128K	-	-	-	-	off	-
sat-freebsd14@s3	snapshot	9639306764843457952	Thu Dec  3 20:08 2026	0B	128K	-	-	-	-	off	-
sat-freebsd14/fs	filesystem	17848300115574222076	Thu Dec  3 20:08 2026	1.47M	1.15M	-	-	on	lz4	off	none
sat-freebsd14/fs@s0	snapshot	672215262564695687	Thu Dec  3 20:08 2026	117K	1.09M	-	-	-	-	off	-
sat-freebsd14/fs@s1	snapshot	10147732030246525859	Thu Dec  3 20:08 2026	95.9K	1.11M	-	-	-	-	off	-
sat-freebsd14/fs@s2	snapshot	14622621468835839481	Thu Dec  3 20:08 2026	95.9K	1.13M	-	-	-	-	off	-
sat-freebsd14/fs@s3	snapshot	2141438960648834348	Thu Dec  3 20:08 2026	0B	1.15M	-	-	-	-	off	-
sat-freebsd14/vm	filesystem	11184201385547895919	Thu Dec  3 20:08 2026	33.4M	128K	-	-	on	lz4	off	none
sat-freebsd14/vm@s0	snapshot	16864693932614746130	Thu Dec  3 20:08 2026	0B	128K	-	-	-	-	off	-
sat-freebsd14/vm@s1	snapshot	17943728460065806942	Thu Dec  3 20:08 2026	0B	128K	-	-	-	-	off	-
sat-freebsd14/vm@s2	snapshot	9037058999848847686	Thu Dec  3 20:08 2026	0B	128K	-	-	-	-	off	-
sat-freebsd14/vm@s3	snapshot	3418334859498134222	Thu Dec  3 20:08 2026	0B	128K	-	-	-	-	off	-
sat-freebsd14/vm/disk-16k	volume	14785740445361351136	Thu Dec  3 20:08 2026	19.6M	16.2M	24M	16K	sha256	off	off	none
sat-freebsd14/vm/disk-16k@s0	snapshot	5803022907475984587	Thu Dec  3 20:08 2026	1.17M	16.2M	24M	-	-	-	off	-
sat-freebsd14/vm/disk-16k@s1	snapshot	12212207262277383271	Thu Dec  3 20:08 2026	170K	16.2M	24M	-	-	-	off	-
sat-freebsd14/vm/disk-16k@s2	snapshot	2953775751757508111	Thu Dec  3 20:08 2026	170K	16.2M	24M	-	-	-	off	-
sat-freebsd14/vm/disk-16k@s3	snapshot	12410986470624268764	Thu Dec  3 20:08 2026	0B	16.2M	24M	-	-	-	off	-
sat-freebsd14/vm/disk-8k	volume	4138821306715259533	Thu Dec  3 20:08 2026	13.6M	10.9M	24M	8K	fletcher4	lz4	off	none
sat-freebsd14/vm/disk-8k@s0	snapshot	5245124748896292595	Thu Dec  3 20:08 2026	927K	10.9M	24M	-	-	-	off	-
sat-freebsd14/vm/disk-8k@s1	snapshot	1702990571655710462	Thu Dec  3 20:08 2026	245K	10.9M	24M	-	-	-	off	-
sat-freebsd14/vm/disk-8k@s2	snapshot	1063954790406178519	Thu Dec  3 20:08 2026	245K	10.9M	24M	-	-	-	off	-
sat-freebsd14/vm/disk-8k@s3	snapshot	2469624715002108988	Thu Dec  3 20:08 2026	0B	10.9M	24M	-	-	-	off	-
```

## History

`vm/disk-8k` (8K blocks, lz4, written with content it shrinks) and `vm/disk-16k` (16K blocks, sha256, the keystream), 16 MiB of each, and `fs`, twenty text files, twenty of the keystream in a directory, a symbolic and a hard link. Then rounds of four TXGs with 256 KiB written to every volume and a file to `fs` in each, a recursive snapshot `s<round>` after each round.  Deterministic content from seed `zvolrescue-sat-freebsd14-2026`.

## Oracle

As the golden image's, without older copies: `volumes.sha256`, `zfs-get-destroyed.txt` where something was destroyed, `datasets*.txt`, `datasets-by-txg/`, `labels/`, `labels-uberblocks/`, `zdb-u-export.txt`, `zdb-*.txt` and `zdb-dddddd/`, `files.json`, `zpool-history-il.txt`, `files-capture.txt`, `zpool-status.txt`, `layout.json` (`satellite`: the manifests that name no pool are not run against it), `members.sha256`.

## Release files

```
252533758eaae627acf512e171ed565703fce9245d17fbadf647baa5b0f61551  fbsd0.img.zst
0c9a99bf0a32dbc10c8add89a6e0ef401b710813af2a670f757f09c1ca9fdea2  fbsd1.img.zst
ca163c2a11afe2cf2bf9a2099cb0e4fe625bfe290a53c37d73ade7f02c98c640  fbsd2.img.zst
```
