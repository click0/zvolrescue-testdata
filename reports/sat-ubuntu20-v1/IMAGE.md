# Satellite `sat-ubuntu20` (sat-ubuntu20-v1)

Built 2026-12-26T07:08:15Z on Linux 5.4.0-216-generic x86_64 with zfs-0.8.3-1ubuntu12.18.

A mirror beside a raidz2 made on Ubuntu 20.04.6 LTS with the ZFS on Linux in its kernel (zfs-0.8.3-1ubuntu12.18): the pool, its features and every block of it as the code of 2020 wrote them — the first release with encryption, device removal, allocation classes and project quotas, and the last before OpenZFS 2.0. Beside every satellite's datasets, `vm/disk-gzip` (8K blocks, gzip), and under `enc` (aes-256-ccm, under a passphrase) `enc/disk` (16K blocks, sha256) and `enc/disk-lz4` (8K blocks, lz4). The passphrase is in `keys/`.

## Layout

Ashift 12, 12, as `zpool status` printed it at the end:

```
config:

	NAME                                    STATE     READ WRITE CKSUM
	sat-ubuntu20                            ONLINE       0     0     0
	  mirror-0                              ONLINE       0     0     0
	    /var/tmp/sat/members/mirror-0a.img  ONLINE       0     0     0
	    /var/tmp/sat/members/mirror-0b.img  ONLINE       0     0     0
	  raidz2-1                              ONLINE       0     0     0
	    /var/tmp/sat/members/raidz2-0.img   ONLINE       0     0     0
	    /var/tmp/sat/members/raidz2-1.img   ONLINE       0     0     0
	    /var/tmp/sat/members/raidz2-2.img   ONLINE       0     0     0
	    /var/tmp/sat/members/raidz2-3.img   ONLINE       0     0     0

```

## Datasets

```
sat-ubuntu20	filesystem	12037097203001753048	Sat Dec 26  7:04 2026	86.5M	128K	-	-	on	lz4	off	none
sat-ubuntu20@s0	snapshot	9531367870296472512	Sat Dec 26  7:04 2026	0B	128K	-	-	-	-	off	-
sat-ubuntu20@s1	snapshot	15971553334423681610	Sat Dec 26  7:04 2026	0B	128K	-	-	-	-	off	-
sat-ubuntu20@s2	snapshot	4966351917885368561	Sat Dec 26  7:04 2026	0B	128K	-	-	-	-	off	-
sat-ubuntu20@s3	snapshot	9881755585848861225	Sat Dec 26  7:04 2026	0B	128K	-	-	-	-	off	-
sat-ubuntu20/enc	filesystem	2992320603921623830	Sat Dec 26  7:04 2026	34.7M	224K	-	-	on	lz4	aes-256-ccm	passphrase
sat-ubuntu20/enc@s0	snapshot	12214284446629399228	Sat Dec 26  7:04 2026	0B	224K	-	-	-	-	aes-256-ccm	-
sat-ubuntu20/enc@s1	snapshot	17112890811931828222	Sat Dec 26  7:04 2026	0B	224K	-	-	-	-	aes-256-ccm	-
sat-ubuntu20/enc@s2	snapshot	11611842400771229752	Sat Dec 26  7:04 2026	0B	224K	-	-	-	-	aes-256-ccm	-
sat-ubuntu20/enc@s3	snapshot	4392249175331190874	Sat Dec 26  7:04 2026	0B	224K	-	-	-	-	aes-256-ccm	-
sat-ubuntu20/enc/disk	volume	10536977342291839860	Sat Dec 26  7:04 2026	21.1M	17.2M	24M	16K	sha256	off	aes-256-ccm	passphrase
sat-ubuntu20/enc/disk@s0	snapshot	5442751595407932077	Sat Dec 26  7:04 2026	1.29M	17.3M	24M	-	-	-	aes-256-ccm	-
sat-ubuntu20/enc/disk@s1	snapshot	11530416168017970688	Sat Dec 26  7:04 2026	216K	17.3M	24M	-	-	-	aes-256-ccm	-
sat-ubuntu20/enc/disk@s2	snapshot	14761651565566465569	Sat Dec 26  7:04 2026	216K	17.2M	24M	-	-	-	aes-256-ccm	-
sat-ubuntu20/enc/disk@s3	snapshot	16585281427896962217	Sat Dec 26  7:04 2026	0B	17.2M	24M	-	-	-	aes-256-ccm	-
sat-ubuntu20/enc/disk-lz4	volume	8476016352433040478	Sat Dec 26  7:04 2026	13.4M	10.5M	24M	8K	fletcher4	lz4	aes-256-ccm	passphrase
sat-ubuntu20/enc/disk-lz4@s0	snapshot	2323758345648553214	Sat Dec 26  7:04 2026	1.00M	10.6M	24M	-	-	-	aes-256-ccm	-
sat-ubuntu20/enc/disk-lz4@s1	snapshot	8142595211455719169	Sat Dec 26  7:04 2026	340K	10.6M	24M	-	-	-	aes-256-ccm	-
sat-ubuntu20/enc/disk-lz4@s2	snapshot	15826814354779818450	Sat Dec 26  7:04 2026	340K	10.4M	24M	-	-	-	aes-256-ccm	-
sat-ubuntu20/enc/disk-lz4@s3	snapshot	1028415875632248488	Sat Dec 26  7:04 2026	0B	10.5M	24M	-	-	-	aes-256-ccm	-
sat-ubuntu20/fs	filesystem	8857905415331155512	Sat Dec 26  7:04 2026	1.49M	1.20M	-	-	on	lz4	off	none
sat-ubuntu20/fs@s0	snapshot	18297883628383662289	Sat Dec 26  7:04 2026	98.1K	1.14M	-	-	-	-	off	-
sat-ubuntu20/fs@s1	snapshot	6557030278083816225	Sat Dec 26  7:04 2026	98.1K	1.16M	-	-	-	-	off	-
sat-ubuntu20/fs@s2	snapshot	3071433740776038654	Sat Dec 26  7:04 2026	98.1K	1.18M	-	-	-	-	off	-
sat-ubuntu20/fs@s3	snapshot	10642499917276087026	Sat Dec 26  7:04 2026	0B	1.20M	-	-	-	-	off	-
sat-ubuntu20/vm	filesystem	14865310061131885367	Sat Dec 26  7:04 2026	48.4M	118K	-	-	on	lz4	off	none
sat-ubuntu20/vm@s0	snapshot	3708856851409138827	Sat Dec 26  7:04 2026	0B	118K	-	-	-	-	off	-
sat-ubuntu20/vm@s1	snapshot	18410545472751241442	Sat Dec 26  7:04 2026	0B	118K	-	-	-	-	off	-
sat-ubuntu20/vm@s2	snapshot	3773754129173284446	Sat Dec 26  7:04 2026	0B	118K	-	-	-	-	off	-
sat-ubuntu20/vm@s3	snapshot	407519990632445818	Sat Dec 26  7:04 2026	0B	118K	-	-	-	-	off	-
sat-ubuntu20/vm/disk-16k	volume	5424371177096566912	Sat Dec 26  7:04 2026	20.8M	17.2M	24M	16K	sha256	off	off	none
sat-ubuntu20/vm/disk-16k@s0	snapshot	3508102362846384530	Sat Dec 26  7:04 2026	1.21M	17.2M	24M	-	-	-	off	-
sat-ubuntu20/vm/disk-16k@s1	snapshot	1143987785939602892	Sat Dec 26  7:04 2026	159K	17.2M	24M	-	-	-	off	-
sat-ubuntu20/vm/disk-16k@s2	snapshot	3942184572822327147	Sat Dec 26  7:04 2026	159K	17.2M	24M	-	-	-	off	-
sat-ubuntu20/vm/disk-16k@s3	snapshot	17246800829792010540	Sat Dec 26  7:04 2026	0B	17.2M	24M	-	-	-	off	-
sat-ubuntu20/vm/disk-8k	volume	16988118797154047784	Sat Dec 26  7:04 2026	13.5M	10.8M	24M	8K	fletcher4	lz4	off	none
sat-ubuntu20/vm/disk-8k@s0	snapshot	5251547894651358817	Sat Dec 26  7:04 2026	974K	11.2M	24M	-	-	-	off	-
sat-ubuntu20/vm/disk-8k@s1	snapshot	6340421369326123301	Sat Dec 26  7:04 2026	240K	10.9M	24M	-	-	-	off	-
sat-ubuntu20/vm/disk-8k@s2	snapshot	13679508091374324081	Sat Dec 26  7:04 2026	240K	10.9M	24M	-	-	-	off	-
sat-ubuntu20/vm/disk-8k@s3	snapshot	14683559341393354097	Sat Dec 26  7:04 2026	0B	10.8M	24M	-	-	-	off	-
sat-ubuntu20/vm/disk-gzip	volume	1507566973401054171	Sat Dec 26  7:04 2026	13.9M	11.0M	24M	8K	fletcher4	gzip	off	none
sat-ubuntu20/vm/disk-gzip@s0	snapshot	3523762524448295791	Sat Dec 26  7:04 2026	994K	11.2M	24M	-	-	-	off	-
sat-ubuntu20/vm/disk-gzip@s1	snapshot	7631212862643051090	Sat Dec 26  7:04 2026	250K	11.2M	24M	-	-	-	off	-
sat-ubuntu20/vm/disk-gzip@s2	snapshot	17344617883434730260	Sat Dec 26  7:04 2026	250K	11.0M	24M	-	-	-	off	-
sat-ubuntu20/vm/disk-gzip@s3	snapshot	10465136797191078367	Sat Dec 26  7:04 2026	0B	11.0M	24M	-	-	-	off	-
```

## History

`vm/disk-8k` (8K blocks, lz4, written with content it shrinks) and `vm/disk-16k` (16K blocks, sha256, the keystream), 16 MiB of each, and `fs`, twenty text files, twenty of the keystream in a directory, a symbolic and a hard link. Then rounds of four TXGs with 256 KiB written to every volume and a file to `fs` in each, a recursive snapshot `s<round>` after each round. `enc/disk`, `enc/disk-lz4` and `vm/disk-gzip` filled and written to with the others. Deterministic content from seed `zvolrescue-sat-ubuntu20-2026`.

## Oracle

As the golden image's, without older copies: `volumes.sha256`, `zfs-get-destroyed.txt` where something was destroyed, `datasets*.txt`, `datasets-by-txg/`, `labels/`, `labels-uberblocks/`, `zdb-u-export.txt`, `zdb-*.txt` and `zdb-dddddd/`, `files.json`, `zpool-history-il.txt`, `files-capture.txt`, `zpool-status.txt`, `layout.json` (`satellite`: the manifests that name no pool are not run against it), `members.sha256`.

## Release files

```
b8d181e13318508d9a38c0a9d68b12de915aed1f985b5066582ef1d2ae87fe1a  mirror-0a.img.zst
17644bd66f06feb626f84f72b791985372824f3be2432013eae595be72992d6b  mirror-0b.img.zst
dfbc5bde386692ab70f47ca10116dd0158786bec4cd43e607159b4c1367240db  raidz2-0.img.zst
2173f9d718b5073d4cbc3dc4a7bb1e4caf134ce6872a3ba10eed985aefc826fe  raidz2-1.img.zst
119be7cbe255c1977154776bd9326aabbf85d2193ab007824394a50c544d95bb  raidz2-2.img.zst
c1ef689d34c169e8fa673d1d4d532119294ef1083c6db7b9bcdcd220023f5876  raidz2-3.img.zst
```
