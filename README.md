# CACD Research Archive

**Restricted evidence — keep this repository private.**

Companion to [CACD](https://github.com/mwania-011/CACD), frozen reproducibility commit [6e7fdaf](https://github.com/mwania-011/CACD/commit/6e7fdaf824ae6655797b74106bd22b9997c60c3d). The main repository provides tested aggregate CPU replay; this companion is for original, access-controlled evidence.

## Evidence asset

Intended private release asset: `CACD_FULL_EVIDENCE_PRIVATE_V1.zip`.

The author reported a valid seven-member ZIP on the experimental server, with 369.51 MiB of uncompressed member contents. The asset still needs to be uploaded and its member hashes verified after download. This repository contains only the verification metadata and script, not the private ZIP itself.

| Member | Purpose |
|---|---|
| CACD_CORE_V1.tar.gz | Original frozen core, text-bearing manifests, and core evidence |
| CACD_RAW_V1.tar.gz | Retained raw generation databases and raw evidence |
| CACD_REVIEW_V1.tar.gz | Restricted individual annotations and review materials |
| ARCHIVE_MANIFEST.json | Original artifact inventory |
| SHA256SUMS | Original archive checksum ledger |
| README.md | Original archive documentation |
| BUILD_SUMMARY.json | Original build receipt |

The comparative and policy-release archives represent 6,720,000 and 5,756,000 retained generations respectively. No additional inference was performed.

## Verification

Download the private release asset (once uploaded) into a secure local directory. Use Python 3 and the verification script in this repository:

```bash
python verify_archive.py /path/to/CACD_FULL_EVIDENCE_PRIVATE_V1.zip
```

The validator checks all seven expected ZIP member names, byte counts, and SHA-256 digests against the original verified archive-build receipt, streaming without extraction. It refuses missing or duplicate members. This is an integrity check, not an independent semantic or human-review provenance audit.

## Access and submission

Do not track raw archives, databases, individual review records, sample keys, or benchmark passage text in Git history. Use a private release attachment for the ZIP; the automatic GitHub source-code download contains only the tracked files. This repository must not become public or be linked as a publicly accessible artifact in the manuscript.

Do not import this entire private evidence archive into a publicly published Code Ocean capsule. Release only files authorized for redistribution by the responsible authors and applicable dataset/model licenses; use the main CACD repository for the aggregate reproduction capsule. Obtain appropriate permissions before sharing restricted review evidence even for peer review. No license or redistribution authorization is implied here.
