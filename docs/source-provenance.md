# Source provenance

This document maps every Impulse ROM release binary to the exact source used
to build it. It exists so that GPL "corresponding source" obligations and
XDA's request for a source link containing Impulse's own modifications can
both be verified independently by a third party, not just asserted.

Rule for every future release: **do not build from an uncommitted working
tree.** Commit, tag, then build. Record the tag and the resulting artifact
hash in the table below before the artifact is distributed anywhere. Every
row below that predates this rule is marked accordingly.

## Upstream base

- Upstream project: [Ocin4ever/EternityROM](https://github.com/Ocin4ever/EternityROM)
  (branch `fifteen`), GPLv3.
- Impulse's working branch (`bringup/oneui85-d2s`) is based on upstream commit
  `c83e070e` ("scripts: internal: build_flashable_zip.sh: fix zipping
  issues").
- Public Impulse fork: [TomasULR/ImpulseROM](https://github.com/TomasULR/ImpulseROM),
  branch `bringup/oneui85-d2s`.
- Initial public Impulse source snapshot:
  [`a0728717aab8bef2d42f4b0aee88f22defd002a2`](https://github.com/TomasULR/ImpulseROM/commit/a0728717aab8bef2d42f4b0aee88f22defd002a2).
  This publishes the accumulated Impulse changes; it is not an exact
  reconstruction of the earlier dirty-tree Alpha 1 and Alpha 2 builds described below.

## Releases

### Impulse ROM v1.0 — Alpha 1

| Field | Value |
| --- | --- |
| ROM version | `v1.0-oneui85-alpha1` |
| Distributed filename | `ImpulseROM_v1.0-oneui85-alpha1_@c83e070e-dirty_20260824_d2s-sign.zip` |
| Build date | 2026-08-24 |
| ROM SHA-256 | `0727861f7da3b76cf754992e07699db5c322dce7e1c250a4394093e73e1347b6` |
| Upstream EternityROM base commit | `c83e070e` |
| Impulse source commit | **Not available.** The filename's own `-dirty` suffix records that this build was made from an uncommitted working tree on top of `c83e070e`, and no commit or tag was made at build time. |
| Kernel source repository | `https://github.com/Ocin4ever/ExtremeKernel` (see [kernel-source.md](kernel-source.md)) |
| Kernel release used | `v2.0` (commit `f54c88ef6171ff3c4b5067911d5e8e4a0c62ec17`) |
| KernelSU-Next revision | Recorded submodule pointer `eaab98b7ecb2b131f25b11972b49b2106683c6cc`, **not proven** to be what was actually compiled — see [kernel-source.md](kernel-source.md) for why |
| Other submodule revisions | Not recorded at build time; cannot be reconstructed exactly (see below) |

**What can be proven:** the base upstream commit (from the filename and from
`git log`), the kernel release tag and its recorded KernelSU-Next submodule
pointer (verified directly against GitHub — see `kernel-source.md`), and that
the distributed ZIP's `boot.img`/`dtb.img`/`dtbo.img` are byte-for-byte
identical to the `ExtremeKRNL-Nexus-d2s` v2.0 release asset (the release
asset's own SHA-256, `91309ca7b6bce0edd99734b798ef23faf1e0eb2bd34d3055917e39309894eaba`,
was independently recomputed from a locally-held copy of that exact file and
matches the value pinned in
`platform/exynos9825/patches/extremekrnl/customize.sh`).

**What cannot currently be proven:** the exact state of every ROM-side source
file (patches, `unica/` configs, `scripts/`) at the moment this ZIP was
built. The working tree that produced it was never committed or tagged, and
substantial further bring-up work has been committed to the working tree
since 2026-08-24. **Do not tag the current `bringup/oneui85-d2s` working tree
as `v1.0-alpha1`** — it does not represent the tree that actually produced
this artifact. If an exact reconstruction is later needed, the only path is
locating a preserved snapshot of the working tree from on or before
2026-08-24 (none has been found under `/mnt/Bobo/DEV` or the developer's home
directory as part of this audit); absent that, this row's source-side gap is
permanent and should simply be acknowledged rather than papered over.

Earlier, pre-rebrand local iterations exist under the `EternityROM_v5.5-oneui85-alphaN`
naming (alpha1 through at least alpha8, the last of which is explicitly
marked superseded/rejected in `docs/RELEASE_AUDIT_ALPHA8.md`). These predate
the "Impulse ROM" rebrand and are a **different lineage** from
`v1.0-oneui85-alpha1` above — do not conflate the two when citing "Alpha 1."

### Impulse ROM v1.0 — Alpha 2 (September test build)

| Field | Value |
| --- | --- |
| ROM version | `v1.0-oneui85-alpha2` |
| Distributed filename | `ImpulseROM_v1.0-oneui85-alpha2_@c83e070e-dirty_20260901_d2s-sign.zip` |
| Build date | 2026-09-01 |
| ZIP size (Drive metadata) | 5,800,045,146 bytes |
| Published ROM SHA-256 | `14cc19c811d4f0fcb39a429651fc26a17881eab4e233adbc38a9869cccf1504c` |
| Upstream base recorded in filename | `c83e070e` |
| Exact Impulse source commit | Not recorded: the filename and release notes identify an uncommitted working tree. |
| Expected prebuilt kernel input | ExtremeKRNL `v2.0`, as recorded in [kernel-source.md](kernel-source.md); not independently checked against the Drive ZIP in this update. |
| Exact in-kernel KernelSU-Next commit | Unresolved; see [kernel-source.md](kernel-source.md). |
| Runtime status in accompanying notes | Not yet flashed or runtime-tested; offline validation was reported. |

Public download: [Impulse ROM on Google Drive](https://drive.google.com/drive/folders/1BlQ1hBhLhhRsLkH6P1ozAfAJ7xOlbzKK?usp=drive_link),
[Alpha 2 folder](https://drive.google.com/drive/folders/1vFBMG9UuvbmCtLBbB1dLnoBBvsxceyC6).
The checksum and test status above come from its accompanying
[checksum file](https://drive.google.com/file/d/19UiWDayTD0BTfVOGM-QTYUr_uLViPnPz/view?usp=drivesdk)
and [KNOWN_ISSUES.txt](https://drive.google.com/file/d/1sUQ1XYNcOMyJuh9KMnO7xTxLjt6NxAX7/view?usp=drivesdk).
The ZIP has not been downloaded or independently hashed during this update.

The public snapshot `a0728717` was committed after this build. Do not tag it
as `v1.0-alpha2` or claim that it is the exact source of the September ZIP.
The next newly built release should use a distinct version (for example
`v1.0-alpha3`) and record its exact clean source commit and submodule revisions.

### Impulse ROM OneUI9 — Alpha 2

| Field | Value |
| --- | --- |
| ROM version | `OneUI9-alpha2` |
| Distributed filename | `ImpulseROM_d2s_OneUI9-alpha2_20261205.zip` |
| Build date | 2026-12-05 |
| ZIP size | 6,280,151,707 bytes |
| ROM SHA-256 | `8b5279f88f976aa6ce1057a0d3868c913e1518e76e42668a87da863f49fedaca` |
| Impulse source | Tag `v1.0-oneui9-alpha2`, commit `0fdb89ed790755f12e9823b418d5eccdf6675893`, branch `feature/oneui9`. Built from the committed tree in a local checkout, not from the container build. |
| Firmware inputs | Source `S721BXXSFEZJ1`, multilib `S711BXXSGGZF2`, target `N975FXXS9HWHA` |
| Kernel | Rebuilt by Impulse: `Ocin4ever/ExtremeKernel` commit `2e37d06ac7` plus the patches in [kernel-d2s/](kernel-d2s/README.md), inside the ExtremeKRNL `v2.0` `boot.img` (see [kernel-source.md](kernel-source.md)) |
| Device test status | Flashed over `OneUI9-alpha2-rc10-dbg` on the developer's SM-N975F and booted twice; the second boot reused the boot image built on the phone; no app crash, ANR, watchdog or native crash on the checked boots. Camera app opened. Hand tests (photo and rotation, hotspot with a client, KernelSU Superuser, fingerprint, S Pen) were done on rc10-dbg and not repeated on this ZIP. The kernel log of this build cannot be read without root; only the last seconds of one boot were checked. Clean flash not tested. USB adb stops answering about two minutes after boot. |

### Impulse ROM OneUI9 — Alpha 1

| Field | Value |
| --- | --- |
| ROM version | `OneUI9-alpha1` |
| Distributed filename | `ImpulseROM_d2s_OneUI9-alpha1_20261102.zip` |
| Build date | 2026-11-02 |
| ZIP size | 6,141,227,412 bytes |
| ROM SHA-256 | `853f0048296258b35b281332eb456cf18415c8460d98fcc54feb59b81a3d0cd9` |
| Impulse source | Tag `v1.0-oneui9-alpha1`, commit `783909f0bc5854830a9a593c11077cc4e47f2fb7`, branch `feature/oneui9`. Built from the committed tree in a local checkout, not from the container build. |
| Firmware inputs | Source `S721BXXSFEZJ1`, multilib `S711BXXSGGZF2`, target `N975FXXS9HWHA` |
| Kernel release used | ExtremeKRNL `v2.0` (see [kernel-source.md](kernel-source.md)) |
| Exact in-kernel KernelSU-Next commit | Unresolved; see [kernel-source.md](kernel-source.md). |
| Device test status | Booted on the developer's SM-N975F. TWRP printed `Unable to format to remove encryption` during the scripted Format Data, so a boot on freshly formatted data is not confirmed. |

### Future releases

For every release going forward, fill in this table from a clean, tagged
commit — never from a dirty tree:

| ROM version | Source tag/commit | Upstream base commit | Kernel repo | Kernel tag/commit | KernelSU-Next commit | Build date | ROM SHA-256 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| _(next release)_ | | | | | | | |

Suggested process (see [BUILDING.md](../BUILDING.md) for the full build
procedure):

1. Land all intended changes on `bringup/oneui85-d2s` (or its successor
   branch) and commit them — no uncommitted state.
2. Tag the exact clean build-source commit (e.g. `v1.0-alpha3`) and publish
   that tag before distributing the resulting binary. Never move a release
   tag to a later commit.
3. Record the tag, the upstream base commit it's built on, and the kernel
   release/submodule state it will consume, in the table above, **before**
   building.
4. Build from that tag in a clean checkout (the container build in
   `docker/`/`scripts/build_in_container.sh` is the reproducible path).
5. Hash the resulting artifact and add the hash to the table.
6. Publish release notes with the source tag/commit, exact filename, size,
   SHA-256, download link, changes and actual device test status. Only then
   distribute the artifact. For a ZIP too large for a GitHub release asset,
   link to the Drive artifact and keep the source tag and notes on GitHub.
