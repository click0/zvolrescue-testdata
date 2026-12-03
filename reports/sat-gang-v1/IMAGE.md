# Satellite `sat-gang` (sat-gang-v1)

Built 2026-12-03T19:29:15Z on Linux 7.0.0-1020-azure x86_64 with zfs-2.4.1-1ubuntu5.1.

One raidz2 of five members and nothing beside it, with gang blocks, whose headers have both their copies on that raidz. Under `gang` (compression off): `gang/disk-16k` (16K blocks, fletcher4, half of them forced into gang blocks), `gang/disk-128k` (128K blocks, sha256, every one a gang block), `gang/disk-deep` (128K blocks written with every allocation of 8K or more forced into a gang block, the pieces of a block among them) and the filesystem `gang/fs`, its files written as `gang/disk-128k` is. Under `enc` (aes-256-gcm, a raw key) `enc/disk-gang` and `enc/disk-gang-128k`, the same as the first two with `checksum=off`: the pieces of their gang blocks have pointers with no checksum and no MAC, and the MAC of the whole block is all that says a piece is wrong. `vm/disk-8k`, `vm/disk-16k` and `fs` are as in every satellite, with no gang block forced. The key is in `keys/`.

## Layout

Ashift 12, as `zpool status` printed it at the end:

```
config:

	NAME                                   STATE     READ WRITE CKSUM
	sat-gang                               ONLINE       0     0     0
	  raidz2-0                             ONLINE       0     0     0
	    /var/tmp/sat/members/raidz2-0.img  ONLINE       0     0     0
	    /var/tmp/sat/members/raidz2-1.img  ONLINE       0     0     0
	    /var/tmp/sat/members/raidz2-2.img  ONLINE       0     0     0
	    /var/tmp/sat/members/raidz2-3.img  ONLINE       0     0     0
	    /var/tmp/sat/members/raidz2-4.img  ONLINE       0     0     0

```

## Datasets

```
sat-gang	filesystem	17500064854923613331	Thu Dec  3 19:25 2026	212M	185K	-	-	on	lz4	off	none
sat-gang@s0	snapshot	10061673057193136959	Thu Dec  3 19:26 2026	0B	185K	-	-	-	-	off	-
sat-gang@s1	snapshot	10886384345738576850	Thu Dec  3 19:26 2026	0B	185K	-	-	-	-	off	-
sat-gang@s2	snapshot	17927213421615266345	Thu Dec  3 19:26 2026	0B	185K	-	-	-	-	off	-
sat-gang@s3	snapshot	4535870002225639974	Thu Dec  3 19:26 2026	0B	185K	-	-	-	-	off	-
sat-gang/enc	filesystem	9569696106150628642	Thu Dec  3 19:25 2026	57.0M	312K	-	-	on	lz4	aes-256-gcm	raw
sat-gang/enc@s0	snapshot	2422014245311952610	Thu Dec  3 19:26 2026	0B	312K	-	-	-	-	aes-256-gcm	-
sat-gang/enc@s1	snapshot	11420262400313476523	Thu Dec  3 19:26 2026	0B	312K	-	-	-	-	aes-256-gcm	-
sat-gang/enc@s2	snapshot	4665571459520437683	Thu Dec  3 19:26 2026	0B	312K	-	-	-	-	aes-256-gcm	-
sat-gang/enc@s3	snapshot	7681384264230571557	Thu Dec  3 19:26 2026	0B	312K	-	-	-	-	aes-256-gcm	-
sat-gang/enc/disk-gang	volume	3678806209665543869	Thu Dec  3 19:25 2026	34.7M	28.7M	24M	16K	off	off	aes-256-gcm	raw
sat-gang/enc/disk-gang@s0	snapshot	13438169473420389379	Thu Dec  3 19:26 2026	2.08M	28.6M	24M	-	-	-	aes-256-gcm	-
sat-gang/enc/disk-gang@s1	snapshot	13169392396659707543	Thu Dec  3 19:26 2026	241K	28.5M	24M	-	-	-	aes-256-gcm	-
sat-gang/enc/disk-gang@s2	snapshot	6965812416372531239	Thu Dec  3 19:26 2026	256K	28.6M	24M	-	-	-	aes-256-gcm	-
sat-gang/enc/disk-gang@s3	snapshot	7973508860797624373	Thu Dec  3 19:26 2026	0B	28.7M	24M	-	-	-	aes-256-gcm	-
sat-gang/enc/disk-gang-128k	volume	13211133835952419126	Thu Dec  3 19:25 2026	22.0M	18.1M	24M	128K	off	off	aes-256-gcm	raw
sat-gang/enc/disk-gang-128k@s0	snapshot	4674503547851855697	Thu Dec  3 19:26 2026	1.28M	18.0M	24M	-	-	-	aes-256-gcm	-
sat-gang/enc/disk-gang-128k@s1	snapshot	11623216765824482226	Thu Dec  3 19:26 2026	170K	18.0M	24M	-	-	-	aes-256-gcm	-
sat-gang/enc/disk-gang-128k@s2	snapshot	3059083504575528960	Thu Dec  3 19:26 2026	170K	18.1M	24M	-	-	-	aes-256-gcm	-
sat-gang/enc/disk-gang-128k@s3	snapshot	592604031797681889	Thu Dec  3 19:26 2026	0B	18.1M	24M	-	-	-	aes-256-gcm	-
sat-gang/fs	filesystem	685161025976438978	Thu Dec  3 19:25 2026	1.87M	1.39M	-	-	on	lz4	off	none
sat-gang/fs@s0	snapshot	7357155308817302206	Thu Dec  3 19:26 2026	156K	1.29M	-	-	-	-	off	-
sat-gang/fs@s1	snapshot	6876985886592444336	Thu Dec  3 19:26 2026	156K	1.32M	-	-	-	-	off	-
sat-gang/fs@s2	snapshot	14386993056554944542	Thu Dec  3 19:26 2026	156K	1.36M	-	-	-	-	off	-
sat-gang/fs@s3	snapshot	4492757069216385206	Thu Dec  3 19:26 2026	0B	1.39M	-	-	-	-	off	-
sat-gang/gang	filesystem	17397009737372194223	Thu Dec  3 19:25 2026	106M	170K	-	-	on	off	off	none
sat-gang/gang@s0	snapshot	11449223951109217561	Thu Dec  3 19:26 2026	0B	170K	-	-	-	-	off	-
sat-gang/gang@s1	snapshot	10355953486614833461	Thu Dec  3 19:26 2026	0B	170K	-	-	-	-	off	-
sat-gang/gang@s2	snapshot	4088345911700643060	Thu Dec  3 19:26 2026	0B	170K	-	-	-	-	off	-
sat-gang/gang@s3	snapshot	17704463522304293102	Thu Dec  3 19:26 2026	0B	170K	-	-	-	-	off	-
sat-gang/gang/disk-128k	volume	2781270621473307428	Thu Dec  3 19:25 2026	39.1M	31.9M	24M	128K	sha256	off	off	none
sat-gang/gang/disk-128k@s0	snapshot	15772749132850856618	Thu Dec  3 19:26 2026	2.40M	35.4M	24M	-	-	-	off	-
sat-gang/gang/disk-128k@s1	snapshot	11579654729154545142	Thu Dec  3 19:26 2026	128K	34.2M	24M	-	-	-	off	-
sat-gang/gang/disk-128k@s2	snapshot	5145917471538839077	Thu Dec  3 19:26 2026	128K	33.1M	24M	-	-	-	off	-
sat-gang/gang/disk-128k@s3	snapshot	3582359499109634531	Thu Dec  3 19:26 2026	0B	31.9M	24M	-	-	-	off	-
sat-gang/gang/disk-16k	volume	7146439159545426633	Thu Dec  3 19:25 2026	34.3M	28.3M	24M	16K	fletcher4	off	off	none
sat-gang/gang/disk-16k@s0	snapshot	15431637161565127745	Thu Dec  3 19:26 2026	1.87M	28.3M	24M	-	-	-	off	-
sat-gang/gang/disk-16k@s1	snapshot	5123547807306292167	Thu Dec  3 19:26 2026	256K	28.5M	24M	-	-	-	off	-
sat-gang/gang/disk-16k@s2	snapshot	6135961899065669562	Thu Dec  3 19:26 2026	227K	28.4M	24M	-	-	-	off	-
sat-gang/gang/disk-16k@s3	snapshot	10837867386170131606	Thu Dec  3 19:26 2026	0B	28.3M	24M	-	-	-	off	-
sat-gang/gang/disk-deep	volume	179733321575624766	Thu Dec  3 19:25 2026	25.0M	20.8M	24M	128K	fletcher4	off	off	none
sat-gang/gang/disk-deep@s0	snapshot	12413259505882688837	Thu Dec  3 19:26 2026	1.41M	20.7M	24M	-	-	-	off	-
sat-gang/gang/disk-deep@s1	snapshot	14633986434892362820	Thu Dec  3 19:26 2026	142K	20.7M	24M	-	-	-	off	-
sat-gang/gang/disk-deep@s2	snapshot	12342812132905451034	Thu Dec  3 19:26 2026	142K	20.7M	24M	-	-	-	off	-
sat-gang/gang/disk-deep@s3	snapshot	14312928562780471911	Thu Dec  3 19:26 2026	0B	20.8M	24M	-	-	-	off	-
sat-gang/gang/fs	filesystem	5164138535392531486	Thu Dec  3 19:25 2026	6.98M	6.53M	-	-	on	off	off	none
sat-gang/gang/fs@s0	snapshot	9038224482055612476	Thu Dec  3 19:26 2026	99.4K	4.15M	-	-	-	-	off	-
sat-gang/gang/fs@s1	snapshot	16021181084677901995	Thu Dec  3 19:26 2026	114K	4.75M	-	-	-	-	off	-
sat-gang/gang/fs@s2	snapshot	17615551114300558967	Thu Dec  3 19:26 2026	114K	5.35M	-	-	-	-	off	-
sat-gang/gang/fs@s3	snapshot	13692062136895197741	Thu Dec  3 19:26 2026	128K	5.94M	-	-	-	-	off	-
sat-gang/vm	filesystem	15676894939454127705	Thu Dec  3 19:25 2026	44.3M	170K	-	-	on	lz4	off	none
sat-gang/vm@s0	snapshot	12689238100200533160	Thu Dec  3 19:26 2026	0B	170K	-	-	-	-	off	-
sat-gang/vm@s1	snapshot	4264033283235117447	Thu Dec  3 19:26 2026	0B	170K	-	-	-	-	off	-
sat-gang/vm@s2	snapshot	7798415215273747431	Thu Dec  3 19:26 2026	0B	170K	-	-	-	-	off	-
sat-gang/vm@s3	snapshot	1359214508500574628	Thu Dec  3 19:26 2026	0B	170K	-	-	-	-	off	-
sat-gang/vm/disk-16k	volume	14854290604088513557	Thu Dec  3 19:25 2026	26.1M	21.5M	24M	16K	sha256	off	off	none
sat-gang/vm/disk-16k@s0	snapshot	6677753720403683509	Thu Dec  3 19:26 2026	1.53M	21.5M	24M	-	-	-	off	-
sat-gang/vm/disk-16k@s1	snapshot	13402317195366268789	Thu Dec  3 19:26 2026	199K	21.5M	24M	-	-	-	off	-
sat-gang/vm/disk-16k@s2	snapshot	9338236612187430672	Thu Dec  3 19:26 2026	199K	21.5M	24M	-	-	-	off	-
sat-gang/vm/disk-16k@s3	snapshot	13632091276606841442	Thu Dec  3 19:26 2026	0B	21.5M	24M	-	-	-	off	-
sat-gang/vm/disk-8k	volume	18305466054575560611	Thu Dec  3 19:25 2026	18.0M	14.5M	24M	8K	fletcher4	lz4	off	none
sat-gang/vm/disk-8k@s0	snapshot	18171809330170754589	Thu Dec  3 19:26 2026	1.18M	14.5M	24M	-	-	-	off	-
sat-gang/vm/disk-8k@s1	snapshot	7451891493873546802	Thu Dec  3 19:26 2026	298K	14.5M	24M	-	-	-	off	-
sat-gang/vm/disk-8k@s2	snapshot	4432831256042866343	Thu Dec  3 19:26 2026	298K	14.5M	24M	-	-	-	off	-
sat-gang/vm/disk-8k@s3	snapshot	7148070934055153459	Thu Dec  3 19:26 2026	0B	14.5M	24M	-	-	-	off	-
```

## History

`vm/disk-8k` (8K blocks, lz4, written with content it shrinks) and `vm/disk-16k` (16K blocks, sha256, the keystream), 16 MiB of each, and `fs`, twenty text files, twenty of the keystream in a directory, a symbolic and a hard link. Then rounds of four TXGs with 256 KiB written to every volume and a file to `fs` in each, a recursive snapshot `s<round>` after each round. The volumes under `gang` and `enc` filled and written to with the others, each with `metaslab_force_ganging` set for its writes alone — 16K and half of such allocations for the volumes of 16K blocks, 16K and all of them for those of 128K, 8K and all of them for `gang/disk-deep`; `gang/fs` given six files of the keystream, up to 1.5 MiB, and one of 400 KB after every round, written with 16K and all. Deterministic content from seed `zvolrescue-sat-gang-2026`.

## Oracle

As the golden image's, without older copies: `volumes.sha256`, `zfs-get-destroyed.txt` where something was destroyed, `datasets*.txt`, `datasets-by-txg/`, `labels/`, `labels-uberblocks/`, `zdb-u-export.txt`, `zdb-*.txt` and `zdb-dddddd/`, `files.json`, `zpool-history-il.txt`, `files-capture.txt`, `zpool-status.txt`, `layout.json` (`satellite`: the manifests that name no pool are not run against it), `members.sha256`.

## Release files

```
ae3cd4b542df5733b514494541c87a249f31a4e0c6aaab13ef1719b58fb67b90  raidz2-0.img.zst
3f81faa94eaf8e4be7e06e35df36387cb340145e0a0083b6079983a26b161b41  raidz2-1.img.zst
6ae0d9b3fab73c17109383e211b5356257f5bfe69f5221b628ad2c056ca1f613  raidz2-2.img.zst
3d240300dd1479574d9bfbc83cbc5c25701dbcf53d4b942cfed04db58bee097b  raidz2-3.img.zst
dbac6236cfe6f4f45bd8f945a95948161e68e9998a924661e94b7a6854bd9c55  raidz2-4.img.zst
```
