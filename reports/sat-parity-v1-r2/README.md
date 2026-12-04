# Damage matrix run: sat-parity-v1, run 2

The damage matrix against the published image `sat-parity-v1` (see
[IMAGE.md](../sat-parity-v1/IMAGE.md)), judged against the oracle in
`oracle/sat-parity-v1/`.

Run by `realworld.yml` in zvolrescue, run by hand with only:
published-held-out ubuntu debian freebsd mfsbsd, on 2026-12-04:
https://github.com/click0/zvolrescue/actions/runs/47415662202.
zvolrescue `b1b3051`, manifests at `2f78e5f`: **12 manifests: pass 12**;
inputs unchanged in every run; the held-out manifests run too.

Outcomes: 8 reconstructed, 3 partial, 1 bit-exact.

Files: 8 reconstructed, 3 partial, 1 bit-exact.

History: 12 bit-exact.

Datasets: 12 bit-exact.

Scan: 12 bit-exact.

Report: 12 bit-exact.

Carve: 1 bit-exact.

| File | What |
|---|---|
| `report-sat-parity-v1.md`, `report-sat-parity-v1.json` | the verdict of every manifest, with the outcome per volume |
| `sat-parity-v1-matrix.log` | the matrix's own log |
