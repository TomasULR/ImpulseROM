# Impulse ROM kernel, SM-N975F (d2s)

Source of the kernel in the OneUI9 Alpha 2 `boot.img`: Linux 4.14.356 (GPLv2),
[Ocin4ever/ExtremeKernel](https://github.com/Ocin4ever/ExtremeKernel), branch `sixteen`, commit
`2e37d06ac7`, plus the four patches in this folder.

## Get the source

    git clone -b sixteen https://github.com/Ocin4ever/ExtremeKernel
    cd ExtremeKernel
    git checkout -b impulse-d2s 2e37d06ac7
    git am /path/to/ImpulseROM/docs/kernel-d2s/*.patch

## Changes on top of the base

1. `cgroup: take the cgroup-bpf reference in cgroup_sk_clone()`: one added line. Without it a cloned
   socket drops a cgroup-BPF reference it never took (kernel warnings, memory corruption).
2. KernelSU-Next submodule moved to `89a0d4c5` (tag v1.1.0), the version found in the kernel the phone
   was running.
3. `impulse/ksu_seccomp.diff`: that KernelSU-Next version writes `seccomp.filter_count`, which does not
   exist before Linux 5.9; guarded by a version check. `impulse/build.sh` applies it. `impulse/d2s.config`
   is the configuration read from the previously running ExtremeKRNL v2.0 kernel.
4. Fixed build user and host name.

## Known difference from ExtremeKRNL v2.0

The `anxiety` I/O scheduler of the v2.0 binary is not in the public source, so this build lacks it
(`cfq` is used). A function-by-function comparison found no other missing code.

## Build

AOSP clang `r547379` (from android.googlesource.com, `platform/prebuilts/clang/host/linux-x86`):

    CLANG=/path/to/clang-r547379 impulse/build.sh

Then replace the kernel inside the ExtremeKRNL v2.0 d2s `boot.img` (ramdisk and header unchanged).
