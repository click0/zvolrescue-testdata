# Satellite `sat-debian12` (sat-debian12-v1)

Built 2026-12-03T20:28:06Z on Linux 6.1.0-57-cloud-amd64 x86_64 with zfs-2.1.11-1+deb12u1.

A mirror beside a raidz2 made on Debian GNU/Linux 12 (bookworm) with the OpenZFS it ships as `zfs-dkms` (zfs-2.1.11-1+deb12u1): the pool, its features and every block of it as that code writes them. Beside every satellite's datasets, `vm/disk-zstd` (8K blocks, zstd), `vm/disk-gang` (16K blocks written with `metaslab_force_ganging` at 16K, so that some are gang blocks as this OpenZFS lays them out: a header of 512 bytes and up to three pieces), and under `enc` (aes-256-gcm, a raw key) `enc/disk` (16K blocks, sha256). The key is in `keys/`.

## Layout

Ashift 12, 12, as `zpool status` printed it at the end:

```
config:

	NAME                                    STATE     READ WRITE CKSUM
	sat-debian12                            ONLINE       0     0     0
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
sat-debian12	filesystem	982098424458471436	Thu Dec  3 20:24 2026	94.3M	128K	-	-	on	lz4	off	none
sat-debian12@s0	snapshot	12750126334346824719	Thu Dec  3 20:24 2026	0B	128K	-	-	-	-	off	-
sat-debian12@s1	snapshot	8814861592331590672	Thu Dec  3 20:24 2026	0B	128K	-	-	-	-	off	-
sat-debian12@s2	snapshot	16317302767799636866	Thu Dec  3 20:24 2026	0B	128K	-	-	-	-	off	-
sat-debian12@s3	snapshot	2942430912324660412	Thu Dec  3 20:24 2026	0B	128K	-	-	-	-	off	-
sat-debian12/enc	filesystem	1794355166834691526	Thu Dec  3 20:24 2026	21.2M	224K	-	-	on	lz4	aes-256-gcm	raw
sat-debian12/enc@s0	snapshot	4603665469742462296	Thu Dec  3 20:24 2026	0B	224K	-	-	-	-	aes-256-gcm	-
sat-debian12/enc@s1	snapshot	13504301101846019892	Thu Dec  3 20:24 2026	0B	224K	-	-	-	-	aes-256-gcm	-
sat-debian12/enc@s2	snapshot	6549555579562782616	Thu Dec  3 20:24 2026	0B	224K	-	-	-	-	aes-256-gcm	-
sat-debian12/enc@s3	snapshot	3365486379230732444	Thu Dec  3 20:24 2026	0B	224K	-	-	-	-	aes-256-gcm	-
sat-debian12/enc/disk	volume	14159234036713289549	Thu Dec  3 20:24 2026	21.0M	17.2M	24M	16K	sha256	off	aes-256-gcm	raw
sat-debian12/enc/disk@s0	snapshot	13556107248508391600	Thu Dec  3 20:24 2026	1.28M	17.3M	24M	-	-	-	aes-256-gcm	-
sat-debian12/enc/disk@s1	snapshot	991579531082701546	Thu Dec  3 20:24 2026	216K	17.2M	24M	-	-	-	aes-256-gcm	-
sat-debian12/enc/disk@s2	snapshot	5541383176068267355	Thu Dec  3 20:24 2026	216K	17.2M	24M	-	-	-	aes-256-gcm	-
sat-debian12/enc/disk@s3	snapshot	5499788973223030786	Thu Dec  3 20:24 2026	0B	17.2M	24M	-	-	-	aes-256-gcm	-
sat-debian12/fs	filesystem	790692655728767090	Thu Dec  3 20:24 2026	1.47M	1.19M	-	-	on	lz4	off	none
sat-debian12/fs@s0	snapshot	8102958009837844941	Thu Dec  3 20:24 2026	98.1K	1.13M	-	-	-	-	off	-
sat-debian12/fs@s1	snapshot	5522630460274389576	Thu Dec  3 20:24 2026	98.1K	1.15M	-	-	-	-	off	-
sat-debian12/fs@s2	snapshot	3852624038019895880	Thu Dec  3 20:24 2026	88.3K	1.17M	-	-	-	-	off	-
sat-debian12/fs@s3	snapshot	7585153482723059007	Thu Dec  3 20:24 2026	0B	1.19M	-	-	-	-	off	-
sat-debian12/vm	filesystem	16272023104233871559	Thu Dec  3 20:24 2026	69.8M	118K	-	-	on	lz4	off	none
sat-debian12/vm@s0	snapshot	609511887399689303	Thu Dec  3 20:24 2026	0B	118K	-	-	-	-	off	-
sat-debian12/vm@s1	snapshot	977018727524808382	Thu Dec  3 20:24 2026	0B	118K	-	-	-	-	off	-
sat-debian12/vm@s2	snapshot	6607722907887555345	Thu Dec  3 20:24 2026	0B	118K	-	-	-	-	off	-
sat-debian12/vm@s3	snapshot	2994741827841054236	Thu Dec  3 20:24 2026	0B	118K	-	-	-	-	off	-
sat-debian12/vm/disk-16k	volume	892883642496313200	Thu Dec  3 20:24 2026	20.7M	17.1M	24M	16K	sha256	off	off	none
sat-debian12/vm/disk-16k@s0	snapshot	10308544391456704437	Thu Dec  3 20:24 2026	1.21M	17.0M	24M	-	-	-	off	-
sat-debian12/vm/disk-16k@s1	snapshot	7675379344531881683	Thu Dec  3 20:24 2026	159K	17.1M	24M	-	-	-	off	-
sat-debian12/vm/disk-16k@s2	snapshot	1114764794067371544	Thu Dec  3 20:24 2026	159K	17.1M	24M	-	-	-	off	-
sat-debian12/vm/disk-16k@s3	snapshot	3760211874836700980	Thu Dec  3 20:24 2026	0B	17.1M	24M	-	-	-	off	-
sat-debian12/vm/disk-8k	volume	9256690655562002620	Thu Dec  3 20:24 2026	13.8M	11.1M	24M	8K	fletcher4	lz4	off	none
sat-debian12/vm/disk-8k@s0	snapshot	2319227608169765388	Thu Dec  3 20:24 2026	934K	10.9M	24M	-	-	-	off	-
sat-debian12/vm/disk-8k@s1	snapshot	6027107662575806327	Thu Dec  3 20:24 2026	240K	11.0M	24M	-	-	-	off	-
sat-debian12/vm/disk-8k@s2	snapshot	7099660946154985488	Thu Dec  3 20:24 2026	230K	11.0M	24M	-	-	-	off	-
sat-debian12/vm/disk-8k@s3	snapshot	9241554674230956874	Thu Dec  3 20:24 2026	0B	11.1M	24M	-	-	-	off	-
sat-debian12/vm/disk-gang	volume	7558527679579818781	Thu Dec  3 20:24 2026	21.7M	18.0M	24M	16K	fletcher4	off	off	none
sat-debian12/vm/disk-gang@s0	snapshot	11241370551243709524	Thu Dec  3 20:24 2026	1.24M	17.9M	24M	-	-	-	off	-
sat-debian12/vm/disk-gang@s1	snapshot	8698372223291318521	Thu Dec  3 20:24 2026	159K	17.9M	24M	-	-	-	off	-
sat-debian12/vm/disk-gang@s2	snapshot	13966977803096635571	Thu Dec  3 20:24 2026	159K	17.9M	24M	-	-	-	off	-
sat-debian12/vm/disk-gang@s3	snapshot	17466356101469560738	Thu Dec  3 20:24 2026	0B	18.0M	24M	-	-	-	off	-
sat-debian12/vm/disk-zstd	volume	14488694912486006514	Thu Dec  3 20:24 2026	13.5M	10.7M	24M	8K	fletcher4	zstd	off	none
sat-debian12/vm/disk-zstd@s0	snapshot	9015690571805062414	Thu Dec  3 20:24 2026	878K	10.9M	24M	-	-	-	off	-
sat-debian12/vm/disk-zstd@s1	snapshot	14776657370601783685	Thu Dec  3 20:24 2026	250K	10.9M	24M	-	-	-	off	-
sat-debian12/vm/disk-zstd@s2	snapshot	5639427158598038511	Thu Dec  3 20:24 2026	250K	10.7M	24M	-	-	-	off	-
sat-debian12/vm/disk-zstd@s3	snapshot	16854620752836465150	Thu Dec  3 20:24 2026	0B	10.7M	24M	-	-	-	off	-
```

## History

`vm/disk-8k` (8K blocks, lz4, written with content it shrinks) and `vm/disk-16k` (16K blocks, sha256, the keystream), 16 MiB of each, and `fs`, twenty text files, twenty of the keystream in a directory, a symbolic and a hard link. Then rounds of four TXGs with 256 KiB written to every volume and a file to `fs` in each, a recursive snapshot `s<round>` after each round. `enc/disk`, `vm/disk-zstd` and `vm/disk-gang` filled and written to with the others, the last with `metaslab_force_ganging` at 16K for its writes alone. Deterministic content from seed `zvolrescue-sat-debian12-2026`.

## Oracle

As the golden image's, without older copies: `volumes.sha256`, `zfs-get-destroyed.txt` where something was destroyed, `datasets*.txt`, `datasets-by-txg/`, `labels/`, `labels-uberblocks/`, `zdb-u-export.txt`, `zdb-*.txt` and `zdb-dddddd/`, `files.json`, `zpool-history-il.txt`, `files-capture.txt`, `zpool-status.txt`, `layout.json` (`satellite`: the manifests that name no pool are not run against it), `members.sha256`.

## Release files

```
7cc6eb7d26a927e94acb83c58b5829c1b3777ade5a0cf8a529b28e2bd4fd665c  mirror-0a.img.zst
4a571cb56fdd7e3f5f2efd31088a445381d4d997a7043931ab8d5ef2c3b26ed6  mirror-0b.img.zst
6dd21881aa1354beb8e25917bb88b5d173de375b513e447caf1a498e9268b611  raidz2-0.img.zst
e8c519bad2bcfd843f4b704dbe5f69c836e3d51a39fb7631f4ff9a93cd7b1e11  raidz2-1.img.zst
745f7e7f965155bb1c53ba55c6b69162cc61976a46004968765bd9b0b4f3f862  raidz2-2.img.zst
0caad5e18d050eb45273f9fd06ad52f589c3790b8c8853266d8f868f71699933  raidz2-3.img.zst
```
