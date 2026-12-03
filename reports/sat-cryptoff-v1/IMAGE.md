# Satellite `sat-cryptoff` (sat-cryptoff-v1)

Built 2026-12-03T10:31:07Z on Linux 7.0.0-1018-aws x86_64 with zfs-2.4.1-1ubuntu5.1.

A mirror beside a raidz1, and on them datasets that are encrypted and have no checksum, where the MAC in a block's pointer is all that tells one copy of the block from another: under `enc` (aes-256-gcm, a raw key) `enc/disk-off` (16K blocks of the keystream), `enc/disk-off-lz4` (8K blocks of content lz4 shrinks), `enc/disk-gang` (16K blocks written with ganging forced, so that some are gang blocks, whose pieces have pointers of their own with no checksum and no MAC), `enc/disk-noparity`, the same under `checksum=noparity`, which is `off` under another code, and the filesystem `enc/fs-off`; under `encpw` (aes-256-ccm, a passphrase) `encpw/disk-off`. `vm/disk-8k`, `vm/disk-16k` and `fs` are as in every satellite, checksummed and not encrypted. The keys are in `keys/`.

## Layout

Ashift 12, 12, as `zpool status` printed it at the end:

```
config:

	NAME                                    STATE     READ WRITE CKSUM
	sat-cryptoff                            ONLINE       0     0     0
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
sat-cryptoff	filesystem	12867416935856752406	Thu Dec  3 10:28 2026	142M	121K	-	-	on	lz4	off	none
sat-cryptoff@s0	snapshot	11750687738713986830	Thu Dec  3 10:28 2026	0B	121K	-	-	-	-	off	-
sat-cryptoff@s1	snapshot	17938061569381568010	Thu Dec  3 10:28 2026	0B	121K	-	-	-	-	off	-
sat-cryptoff@s2	snapshot	6507202512163939283	Thu Dec  3 10:28 2026	0B	121K	-	-	-	-	off	-
sat-cryptoff@s3	snapshot	1062521155731165152	Thu Dec  3 10:28 2026	0B	121K	-	-	-	-	off	-
sat-cryptoff/enc	filesystem	10078189007663121687	Thu Dec  3 10:28 2026	85.0M	223K	-	-	on	lz4	aes-256-gcm	raw
sat-cryptoff/enc@s0	snapshot	5772814901754246402	Thu Dec  3 10:28 2026	0B	223K	-	-	-	-	aes-256-gcm	-
sat-cryptoff/enc@s1	snapshot	17977538363060157957	Thu Dec  3 10:28 2026	0B	223K	-	-	-	-	aes-256-gcm	-
sat-cryptoff/enc@s2	snapshot	40707904231131593	Thu Dec  3 10:28 2026	0B	223K	-	-	-	-	aes-256-gcm	-
sat-cryptoff/enc@s3	snapshot	13111067804969639160	Thu Dec  3 10:28 2026	0B	223K	-	-	-	-	aes-256-gcm	-
sat-cryptoff/enc/disk-gang	volume	5773479774580310547	Thu Dec  3 10:28 2026	25.4M	21.0M	24M	16K	off	off	aes-256-gcm	raw
sat-cryptoff/enc/disk-gang@s0	snapshot	11814285964210888290	Thu Dec  3 10:28 2026	1.46M	20.9M	24M	-	-	-	aes-256-gcm	-
sat-cryptoff/enc/disk-gang@s1	snapshot	8746143880061446276	Thu Dec  3 10:28 2026	228K	21.0M	24M	-	-	-	aes-256-gcm	-
sat-cryptoff/enc/disk-gang@s2	snapshot	1383462404734451662	Thu Dec  3 10:28 2026	228K	21.0M	24M	-	-	-	aes-256-gcm	-
sat-cryptoff/enc/disk-gang@s3	snapshot	7519625728206982608	Thu Dec  3 10:28 2026	0B	21.0M	24M	-	-	-	aes-256-gcm	-
sat-cryptoff/enc/disk-noparity	volume	2940948846351772261	Thu Dec  3 10:28 2026	19.7M	16.2M	24M	16K	noparity	off	aes-256-gcm	raw
sat-cryptoff/enc/disk-noparity@s0	snapshot	17912085847953200556	Thu Dec  3 10:28 2026	1.18M	16.2M	24M	-	-	-	aes-256-gcm	-
sat-cryptoff/enc/disk-noparity@s1	snapshot	3281473091245189363	Thu Dec  3 10:28 2026	184K	16.2M	24M	-	-	-	aes-256-gcm	-
sat-cryptoff/enc/disk-noparity@s2	snapshot	12518470333008442025	Thu Dec  3 10:28 2026	184K	16.2M	24M	-	-	-	aes-256-gcm	-
sat-cryptoff/enc/disk-noparity@s3	snapshot	1623769335574427044	Thu Dec  3 10:28 2026	0B	16.2M	24M	-	-	-	aes-256-gcm	-
sat-cryptoff/enc/disk-off	volume	5524777044886384147	Thu Dec  3 10:28 2026	19.7M	16.2M	24M	16K	off	off	aes-256-gcm	raw
sat-cryptoff/enc/disk-off@s0	snapshot	4122206756146642454	Thu Dec  3 10:28 2026	1.18M	16.2M	24M	-	-	-	aes-256-gcm	-
sat-cryptoff/enc/disk-off@s1	snapshot	3379875793883958725	Thu Dec  3 10:28 2026	184K	16.2M	24M	-	-	-	aes-256-gcm	-
sat-cryptoff/enc/disk-off@s2	snapshot	17010535479196525543	Thu Dec  3 10:28 2026	184K	16.2M	24M	-	-	-	aes-256-gcm	-
sat-cryptoff/enc/disk-off@s3	snapshot	3222076304559672892	Thu Dec  3 10:28 2026	0B	16.2M	24M	-	-	-	aes-256-gcm	-
sat-cryptoff/enc/disk-off-lz4	volume	6563776820092902673	Thu Dec  3 10:28 2026	13.1M	10.4M	24M	8K	off	lz4	aes-256-gcm	raw
sat-cryptoff/enc/disk-off-lz4@s0	snapshot	478893499569690724	Thu Dec  3 10:28 2026	962K	10.4M	24M	-	-	-	aes-256-gcm	-
sat-cryptoff/enc/disk-off-lz4@s1	snapshot	6092761779670045570	Thu Dec  3 10:28 2026	280K	10.4M	24M	-	-	-	aes-256-gcm	-
sat-cryptoff/enc/disk-off-lz4@s2	snapshot	7972667003926187899	Thu Dec  3 10:28 2026	280K	10.4M	24M	-	-	-	aes-256-gcm	-
sat-cryptoff/enc/disk-off-lz4@s3	snapshot	125729739713361079	Thu Dec  3 10:28 2026	0B	10.4M	24M	-	-	-	aes-256-gcm	-
sat-cryptoff/enc/fs-off	filesystem	5208685652742742658	Thu Dec  3 10:28 2026	6.87M	6.26M	-	-	off	lz4	aes-256-gcm	raw
sat-cryptoff/enc/fs-off@s0	snapshot	18351198901192702988	Thu Dec  3 10:28 2026	157K	5.06M	-	-	-	-	aes-256-gcm	-
sat-cryptoff/enc/fs-off@s1	snapshot	4006109473920692075	Thu Dec  3 10:28 2026	125K	5.36M	-	-	-	-	aes-256-gcm	-
sat-cryptoff/enc/fs-off@s2	snapshot	7422287111329520754	Thu Dec  3 10:28 2026	157K	5.66M	-	-	-	-	aes-256-gcm	-
sat-cryptoff/enc/fs-off@s3	snapshot	17041110161880829172	Thu Dec  3 10:28 2026	125K	5.96M	-	-	-	-	aes-256-gcm	-
sat-cryptoff/encpw	filesystem	9661451628046938386	Thu Dec  3 10:28 2026	19.9M	213K	-	-	on	lz4	aes-256-ccm	passphrase
sat-cryptoff/encpw@s0	snapshot	6203152473650981953	Thu Dec  3 10:28 2026	0B	213K	-	-	-	-	aes-256-ccm	-
sat-cryptoff/encpw@s1	snapshot	9010515588802355476	Thu Dec  3 10:28 2026	0B	213K	-	-	-	-	aes-256-ccm	-
sat-cryptoff/encpw@s2	snapshot	12183360245905809289	Thu Dec  3 10:28 2026	0B	213K	-	-	-	-	aes-256-ccm	-
sat-cryptoff/encpw@s3	snapshot	13052842743009651472	Thu Dec  3 10:28 2026	0B	213K	-	-	-	-	aes-256-ccm	-
sat-cryptoff/encpw/disk-off	volume	1115749957397160852	Thu Dec  3 10:28 2026	19.7M	16.2M	24M	16K	off	off	aes-256-ccm	passphrase
sat-cryptoff/encpw/disk-off@s0	snapshot	15501746112992602217	Thu Dec  3 10:28 2026	1.18M	16.2M	24M	-	-	-	aes-256-ccm	-
sat-cryptoff/encpw/disk-off@s1	snapshot	11628390062670759299	Thu Dec  3 10:28 2026	184K	16.2M	24M	-	-	-	aes-256-ccm	-
sat-cryptoff/encpw/disk-off@s2	snapshot	4699103563516062774	Thu Dec  3 10:28 2026	184K	16.2M	24M	-	-	-	aes-256-ccm	-
sat-cryptoff/encpw/disk-off@s3	snapshot	16224992745861932692	Thu Dec  3 10:28 2026	0B	16.2M	24M	-	-	-	aes-256-ccm	-
sat-cryptoff/fs	filesystem	101290313900603971	Thu Dec  3 10:28 2026	1.50M	1.21M	-	-	on	lz4	off	none
sat-cryptoff/fs@s0	snapshot	8875541636558415227	Thu Dec  3 10:28 2026	103K	1.13M	-	-	-	-	off	-
sat-cryptoff/fs@s1	snapshot	12888651859036146766	Thu Dec  3 10:28 2026	93.3K	1.16M	-	-	-	-	off	-
sat-cryptoff/fs@s2	snapshot	11721522389659792666	Thu Dec  3 10:28 2026	93.3K	1.18M	-	-	-	-	off	-
sat-cryptoff/fs@s3	snapshot	13955963902145393445	Thu Dec  3 10:28 2026	0B	1.21M	-	-	-	-	off	-
sat-cryptoff/vm	filesystem	6145453002400336079	Thu Dec  3 10:28 2026	33.1M	112K	-	-	on	lz4	off	none
sat-cryptoff/vm@s0	snapshot	833197069523627127	Thu Dec  3 10:28 2026	0B	112K	-	-	-	-	off	-
sat-cryptoff/vm@s1	snapshot	2919609702436243787	Thu Dec  3 10:28 2026	0B	112K	-	-	-	-	off	-
sat-cryptoff/vm@s2	snapshot	10795382580082119707	Thu Dec  3 10:28 2026	0B	112K	-	-	-	-	off	-
sat-cryptoff/vm@s3	snapshot	14346576802364568135	Thu Dec  3 10:28 2026	0B	112K	-	-	-	-	off	-
sat-cryptoff/vm/disk-16k	volume	2708713540083045611	Thu Dec  3 10:28 2026	19.6M	16.1M	24M	16K	sha256	off	off	none
sat-cryptoff/vm/disk-16k@s0	snapshot	11219753225243924113	Thu Dec  3 10:28 2026	1.15M	16.1M	24M	-	-	-	off	-
sat-cryptoff/vm/disk-16k@s1	snapshot	3449510117715875849	Thu Dec  3 10:28 2026	157K	16.1M	24M	-	-	-	off	-
sat-cryptoff/vm/disk-16k@s2	snapshot	433991814478998451	Thu Dec  3 10:28 2026	157K	16.1M	24M	-	-	-	off	-
sat-cryptoff/vm/disk-16k@s3	snapshot	9698250694174723046	Thu Dec  3 10:28 2026	0B	16.1M	24M	-	-	-	off	-
sat-cryptoff/vm/disk-8k	volume	9070807923418101407	Thu Dec  3 10:28 2026	13.4M	10.7M	24M	8K	fletcher4	lz4	off	none
sat-cryptoff/vm/disk-8k@s0	snapshot	654753552966949208	Thu Dec  3 10:28 2026	922K	10.8M	24M	-	-	-	off	-
sat-cryptoff/vm/disk-8k@s1	snapshot	4920178275784442293	Thu Dec  3 10:28 2026	249K	10.8M	24M	-	-	-	off	-
sat-cryptoff/vm/disk-8k@s2	snapshot	12171459531548944494	Thu Dec  3 10:28 2026	249K	10.7M	24M	-	-	-	off	-
sat-cryptoff/vm/disk-8k@s3	snapshot	14078733790948583446	Thu Dec  3 10:28 2026	0B	10.7M	24M	-	-	-	off	-
```

## History

`vm/disk-8k` (8K blocks, lz4, written with content it shrinks) and `vm/disk-16k` (16K blocks, sha256, the keystream), 16 MiB of each, and `fs`, twenty text files, twenty of the keystream in a directory, a symbolic and a hard link. Then rounds of four TXGs with 256 KiB written to every volume and a file to `fs` in each, a recursive snapshot `s<round>` after each round. The encrypted volumes filled and written to with the others, `enc/disk-gang` with `metaslab_force_ganging` at 16K for its writes alone; `enc/fs-off` given eight text files and eight of the keystream, up to 1 MiB, and a file of 300 KB after every round. Deterministic content from seed `zvolrescue-sat-cryptoff-2026`.

## Oracle

As the golden image's, without older copies: `volumes.sha256`, `zfs-get-destroyed.txt` where something was destroyed, `datasets*.txt`, `datasets-by-txg/`, `labels/`, `labels-uberblocks/`, `zdb-u-export.txt`, `zdb-*.txt` and `zdb-dddddd/`, `files.json`, `zpool-history-il.txt`, `files-capture.txt`, `zpool-status.txt`, `layout.json` (`satellite`: the manifests that name no pool are not run against it), `members.sha256`.

## Release files

```
ee391d68a37b6ce681c32bd9083f1d3bd9864b4be562a66faef8f971709c42d1  mirror-0a.img.zst
cb5f6280c4de33178c13cfb51b07b6134d75b4553c709f9c27e79a7dcb1a5d6a  mirror-0b.img.zst
35c7fdb5e94aa6d42bdf3566a596118a8c74e355f055608deaadfe29a3abc7b2  raidz1-0.img.zst
628c94397e76aae7c2af4c27b075198a9ef2e81c52ecc04194596995227b9e84  raidz1-1.img.zst
6e6ab2de6604c7e9a0a68eb2ba31bfbc7cf736d35c6fece6d0b0283322a8cf6d  raidz1-2.img.zst
```
