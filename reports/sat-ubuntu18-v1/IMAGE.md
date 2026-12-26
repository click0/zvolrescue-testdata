# Satellite `sat-ubuntu18` (sat-ubuntu18-v1)

Built 2026-12-26T07:34:41Z on Linux 4.15.0-212-generic x86_64 with zfs-0.7.5-1ubuntu16.12.

A mirror beside a raidz1 made on Ubuntu 18.04.6 LTS with the ZFS on Linux in its kernel (zfs-0.7.5-1ubuntu16.12): the pool, its features and every block of it as the code of 2017 wrote them, before encryption, device removal, allocation classes and project quotas. A dataset's header is of 2 KiB here, where every later release writes 4, and the pool's space maps are of the first version. Beside every satellite's datasets, `vm/disk-gzip` (8K blocks, gzip) and `vm/disk-4k` (4K blocks, lz4).

## Layout

Ashift 12, 12, as `zpool status` printed it at the end:

```
config:

	NAME                                    STATE     READ WRITE CKSUM
	sat-ubuntu18                            ONLINE       0     0     0
	  mirror-0                              ONLINE       0     0     0
	    /var/tmp/sat/members/mirror-0a.img  ONLINE       0     0     0
	    /var/tmp/sat/members/mirror-0b.img  ONLINE       0     0     0
	  raidz1-1                              ONLINE       0     0     0
	    /var/tmp/sat/members/raidz1-0.img   ONLINE       0     0     0
	    /var/tmp/sat/members/raidz1-1.img   ONLINE       0     0     0
	    /var/tmp/sat/members/raidz1-2.img   ONLINE       0     0     0

```

## Datasets

```
sat-ubuntu18	filesystem	1721111277195155685	Sat Dec 26  7:33 2026	71.5M	112K	-	-	on	lz4
sat-ubuntu18@s0	snapshot	17953690960333050467	Sat Dec 26  7:33 2026	0B	112K	-	-	-	-
sat-ubuntu18@s1	snapshot	9305087515832918549	Sat Dec 26  7:33 2026	0B	112K	-	-	-	-
sat-ubuntu18@s2	snapshot	5247442239307729700	Sat Dec 26  7:33 2026	0B	112K	-	-	-	-
sat-ubuntu18@s3	snapshot	5667794247970894149	Sat Dec 26  7:33 2026	0B	112K	-	-	-	-
sat-ubuntu18/fs	filesystem	8293310185662008243	Sat Dec 26  7:33 2026	1.45M	1.18M	-	-	on	lz4
sat-ubuntu18/fs@s0	snapshot	3469873952876009981	Sat Dec 26  7:33 2026	93.3K	1.11M	-	-	-	-
sat-ubuntu18/fs@s1	snapshot	9258904474904094363	Sat Dec 26  7:33 2026	93.3K	1.13M	-	-	-	-
sat-ubuntu18/fs@s2	snapshot	13632538090678611754	Sat Dec 26  7:33 2026	93.3K	1.16M	-	-	-	-
sat-ubuntu18/fs@s3	snapshot	8782551627017419821	Sat Dec 26  7:33 2026	0B	1.18M	-	-	-	-
sat-ubuntu18/vm	filesystem	6009540315759916002	Sat Dec 26  7:33 2026	68.8M	112K	-	-	on	lz4
sat-ubuntu18/vm@s0	snapshot	7879905179819028928	Sat Dec 26  7:33 2026	0B	112K	-	-	-	-
sat-ubuntu18/vm@s1	snapshot	1949567372130807758	Sat Dec 26  7:33 2026	0B	112K	-	-	-	-
sat-ubuntu18/vm@s2	snapshot	11221684477300324316	Sat Dec 26  7:33 2026	0B	112K	-	-	-	-
sat-ubuntu18/vm@s3	snapshot	6014737457296135404	Sat Dec 26  7:33 2026	0B	112K	-	-	-	-
sat-ubuntu18/vm/disk-16k	volume	5188149824319997599	Sat Dec 26  7:33 2026	19.6M	16.1M	24M	16K	sha256	off
sat-ubuntu18/vm/disk-16k@s0	snapshot	12987748731883074883	Sat Dec 26  7:33 2026	1.15M	16.1M	24M	-	-	-
sat-ubuntu18/vm/disk-16k@s1	snapshot	14710117919513032931	Sat Dec 26  7:33 2026	157K	16.1M	24M	-	-	-
sat-ubuntu18/vm/disk-16k@s2	snapshot	357030581543405126	Sat Dec 26  7:33 2026	157K	16.1M	24M	-	-	-
sat-ubuntu18/vm/disk-16k@s3	snapshot	10915808793511854346	Sat Dec 26  7:33 2026	0B	16.1M	24M	-	-	-
sat-ubuntu18/vm/disk-4k	volume	17850188879047838000	Sat Dec 26  7:33 2026	24.0M	19.4M	24M	4K	fletcher4	lz4
sat-ubuntu18/vm/disk-4k@s0	snapshot	8777408183476092973	Sat Dec 26  7:33 2026	1.58M	19.6M	24M	-	-	-
sat-ubuntu18/vm/disk-4k@s1	snapshot	1014053490755008363	Sat Dec 26  7:33 2026	240K	19.5M	24M	-	-	-
sat-ubuntu18/vm/disk-4k@s2	snapshot	16792814984204671755	Sat Dec 26  7:33 2026	249K	19.4M	24M	-	-	-
sat-ubuntu18/vm/disk-4k@s3	snapshot	3460312221640318436	Sat Dec 26  7:33 2026	0B	19.4M	24M	-	-	-
sat-ubuntu18/vm/disk-8k	volume	13328013848793063138	Sat Dec 26  7:33 2026	12.5M	9.97M	24M	8K	fletcher4	lz4
sat-ubuntu18/vm/disk-8k@s0	snapshot	11906822739561299021	Sat Dec 26  7:33 2026	852K	10.1M	24M	-	-	-
sat-ubuntu18/vm/disk-8k@s1	snapshot	14694326169061375095	Sat Dec 26  7:33 2026	249K	10.1M	24M	-	-	-
sat-ubuntu18/vm/disk-8k@s2	snapshot	3061927166396943955	Sat Dec 26  7:33 2026	249K	10.1M	24M	-	-	-
sat-ubuntu18/vm/disk-8k@s3	snapshot	15942388470039341087	Sat Dec 26  7:33 2026	0B	9.97M	24M	-	-	-
sat-ubuntu18/vm/disk-gzip	volume	17865166776874677383	Sat Dec 26  7:33 2026	12.5M	9.97M	24M	8K	fletcher4	gzip
sat-ubuntu18/vm/disk-gzip@s0	snapshot	3504303007377239096	Sat Dec 26  7:33 2026	930K	10.1M	24M	-	-	-
sat-ubuntu18/vm/disk-gzip@s1	snapshot	13994185722995248469	Sat Dec 26  7:33 2026	249K	9.97M	24M	-	-	-
sat-ubuntu18/vm/disk-gzip@s2	snapshot	12267191093078996445	Sat Dec 26  7:33 2026	249K	10.0M	24M	-	-	-
sat-ubuntu18/vm/disk-gzip@s3	snapshot	14574359741472671180	Sat Dec 26  7:33 2026	0B	9.97M	24M	-	-	-
```

## History

`vm/disk-8k` (8K blocks, lz4, written with content it shrinks) and `vm/disk-16k` (16K blocks, sha256, the keystream), 16 MiB of each, and `fs`, twenty text files, twenty of the keystream in a directory, a symbolic and a hard link. Then rounds of four TXGs with 256 KiB written to every volume and a file to `fs` in each, a recursive snapshot `s<round>` after each round. `vm/disk-gzip` and `vm/disk-4k` filled and written to with the others. Deterministic content from seed `zvolrescue-sat-ubuntu18-2026`.

## Oracle

As the golden image's, without older copies: `volumes.sha256`, `zfs-get-destroyed.txt` where something was destroyed, `datasets*.txt`, `datasets-by-txg/`, `labels/`, `labels-uberblocks/`, `zdb-u-export.txt`, `zdb-*.txt` and `zdb-dddddd/`, `files.json`, `zpool-history-il.txt`, `files-capture.txt`, `zpool-status.txt`, `layout.json` (`satellite`: the manifests that name no pool are not run against it), `members.sha256`.

## Release files

```
dbc52f3e8357e41fc8bf4f7875d4dcccd5663c4020e58c8e27cd2f8bcdec798e  mirror-0a.img.zst
e0cbb493f9601aaff104d7fe34ce84a58d9c28572639d8d5c58da91fa8bdbca2  mirror-0b.img.zst
b6696e70e983e547b5b9cf848fbaa1b60223563e040688ff598040eddd169368  raidz1-0.img.zst
37542d8467b4411817fc84535b9d4d4390c8e452d2001f4800287e799dc831b0  raidz1-1.img.zst
d72df513028365dd1cad10d28c2e67d7c39bc771c48ecaeccb0bda444ca89b19  raidz1-2.img.zst
```
