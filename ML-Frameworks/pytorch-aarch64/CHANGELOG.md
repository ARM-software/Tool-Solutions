<!--
SPDX-FileCopyrightText: Copyright 2022-2026 Arm Limited and affiliates.

SPDX-License-Identifier: Apache-2.0
-->

# Changelog
All significant changes to the PyTorch container builds in
docker/pytorch-aarch64 will be noted in this log.

Monthly increments are tagged `rYY.MM`,
where `YY` is the year, and `MM` the month of the increment.

## [unreleased]

### Added

### Changed

### Removed

### Fixed

## [r26.12.1] 2026-12-16

### Added

### Changed

### Removed

### Fixed
 - Fixes PyTorch AArch64 image builds by downloading the pinned `torchvision` 0.30.0.dev20261007 CPU wheel directly and verifying its SHA-256 checksum.

## [r26.12] 2026-12-16

### Added

### Changed
 - Updates `torchao` from 0.19.0.dev20260928 to 0.19.0.dev20261124.
 - Updates `torchvision` from 0.30.0.dev20260927 to 0.30.0.dev20261007.
 - Updates hashes for:
   - `PYTORCH_HASH=68f0e54fd5ad3d7ceba57b36a5c2ebbacd3d6756`, 2.16.0.dev20261116 from viable/strict, November 16th, 2026.
   - `IDEEP_HASH=788fed8c794f1e934b1c2330b69de3fed3905bec`, from ideep_pytorch, October 30th, 2026.
   - `ONEDNN_HASH=9c7a3b6d6cf4e4068a16a30f65e4c5f7b0539c78`, from main, November 24th, 2026.
   - `KLEIDIAI_HASH=2b0c108eb6a19e12e1e57cb84a2ce1773aa8b3ae`, v1.34.0 from main, November 24th, 2026.
 - Updates patches from PyTorch:
   - [PR #193369](https://github.com/pytorch/pytorch/pull/193369),
   - [PR #184372](https://github.com/pytorch/pytorch/pull/184372),
   - [PR #196435](https://github.com/pytorch/pytorch/pull/196435).
 - Updates patches from oneDNN:
   - [PR #5156](https://github.com/uxlfoundation/oneDNN/pull/5156).

### Removed
 - Disables the patch for PyTorch [PR #196237](https://github.com/pytorch/pytorch/pull/196237), which is already included upstream.
 - Disables the patch for PyTorch [PR #200595](https://github.com/pytorch/pytorch/pull/200595), superseded by the already-included [PR #200653](https://github.com/pytorch/pytorch/pull/200653).
 - Disables the redundant ideep update from PyTorch [PR #184372](https://github.com/pytorch/pytorch/pull/184372), since `IDEEP_HASH` and `ONEDNN_HASH` explicitly select the dependency revisions.

### Fixed
 - Upgrades system pip, the application virtual environment, and the ensurepip seed to 26.2.2 for [CVE-2026-133949](https://nvd.nist.gov/vuln/detail/cve-2026-133949).
 - Preserves copy-on-write storage for read-only oneDNN Linear weights and biases with [PR #206798](https://github.com/pytorch/pytorch/pull/206798), fixing the regression introduced by PyTorch [PR #196435](https://github.com/pytorch/pytorch/pull/196435).
 - Fixes oneDNN GELU backward failures with zero-stride gradients from `sum().backward()` by applying PyTorch [PR #206684](https://github.com/pytorch/pytorch/pull/206684).

## [r26.10] 2026-10-30

### Added
 - Adds PyTorch [PR #196237](https://github.com/pytorch/pytorch/pull/196237), to support Triton module globals in user-defined kernels.
 - Adds PyTorch [PR #196435](https://github.com/pytorch/pytorch/pull/196435), to replace linear inner-product calls with matrix multiplication.
 - Adds PyTorch [PR #193369](https://github.com/pytorch/pytorch/pull/193369), to enable a reference CPU MXFP scaled_mm path.
 - Adds PyTorch [PR #200595](https://github.com/pytorch/pytorch/pull/200595), to remove redundant python3.15 installation from aarch64 builder image.

### Changed
 - Updates `build-wheel.sh` to use PyTorch's new `.ci/wheel/linux/build.sh` instead of the now-removed `.ci/docker/manywheel/build.sh`.
 - Updates `OPENBLAS_VERSION` from v0.3.33 to v0.3.34.
 - Updates `torchao` from 0.18.0.dev20260726 to 0.19.0.dev20260928.
 - Updates `torchvision` from 0.29.0.dev20260726 to 0.30.0.dev20260927.
 - Updates hashes for:
   - `PYTORCH_HASH=01949e998f4ecac6f0e3661285bbd12ce1467779`, 2.15.0.dev20261001 from viable/strict, October 1st, 2026.
   - `IDEEP_HASH=3d5a3a466de3952f4aa56632c23660243da1802d`, from ideep_pytorch, September 27th, 2026.
   - `ONEDNN_HASH=3618ea62a9f1ccd98bacb2c683296c08c1e87b96`, from main, September 27th, 2026.
   - `KLEIDIAI_HASH=f68e4feebff1599632cdd900d1acf3ba9808aece`, v1.31.0 from main, September 25th, 2026.

### Removed
 - Removes the obsolete workaround that disabled `sudo` in PyTorch's manywheel build because upstream [PR #189837](https://github.com/pytorch/pytorch/pull/189837) removed the Docker-daemon restart commands during its migration to remote BuildKit.
 - Removes obsolete oneDNN KleidiAI submodule setup now that PR #5156 adds KleidiAI as a regular directory.
 - Removes the KleidiAI [MR #763](https://gitlab.arm.com/kleidi/kleidiai/-/merge_requests/763) that has already been merged.
 - Removes `uv` in favour of `pip` to simplify licensing.

### Fixed
 - Upgrades librsvg in the final image and requires version 2.60.0+dfsg-1+deb13u1 or later for CVE-2026-96889, using the existing runtime `RUN` instruction to preserve the final layer count.
 - Updates `fsspec` from 2024.9.0 to 2026.6.0 for CVE-2026-104851.
 - Updates `urllib3` from the 2.7 series to the 2.8 series for CVE-2026-97687, CVE-2026-97688 and CVE-2026-97689.
 - Updates `transformers` from the 5.3 series to the 5.20 series to address CVE-2026-9856, CVE-2026-80047 and CVE-2026-75104, and raises the compatible dependency requirements to `huggingface_hub>=1.31.0,<3.0`, `tokenizers~=0.23.1`, `safetensors>=0.8.0` and `regex>=2025.10.22`.
 - Upgrades pillow to 13.0.0 and filelock to 4.2.1 to address several CVEs.
 - Updates `certifi` from 2024.8.30 to 2026.10.19 for a security fix.
 - Updates `uv` from 0.9.29 to 0.13.4 for a security fix.

## [r26.08] 2026-08-03

### Added

### Changed
 - Updates `huggingface_hub` to 1.3.0.
 - Updates `safetensors` to 0.5.0.
 - Updates `tokenizers` to 0.22.0.
 - Updates `transformers` to 5.3.0.
 - Updates `pillow` to 12.3.0.
 - Updates `torchao` from 0.18.0.dev20260528 to 0.18.0.dev20260726.
 - Updates `torchvision` from 0.28.0.dev20260527 to 0.29.0.dev20260726.
 - Updates hashes for:
   - `PYTORCH_HASH=e89c5aa724af75b3d439f7237d8815de19f284a3`, 2.14.0.dev20260707 from viable/strict, July 7th, 2026.
   - `IDEEP_HASH=78d0ba267580381a4efa7344d97091499d978de4`, from ideep_pytorch, July 2th, 2026.
   - `ONEDNN_HASH=47b2bf4f4df49310a7b81e848d85a0c6ac737a22`, From main, July 14th, 2026.
   - `KLEIDIAI_HASH=13cd35993d8439143aff1e756a862d366acded0d`, v1.29.0 from main, July 22th, 2026.

### Removed

### Fixed
 - Prevents KAI fixed-format weights from breaking FP32 linear operations using BF16 fast math.

## [r26.06] 2026-06-19

### Added
 - Adds PyTorch [PR #184372](https://github.com/pytorch/pytorch/pull/184372).
 - Adds oneDNN [PR #5156](https://github.com/uxlfoundation/oneDNN/pull/5156).
 - TorchAO installation via nightly AArch64 wheel (0.18.0.dev20260528) in Dockerfile
 - Adds a `--source-variant {upstream,pinned,patched}` option to `build.sh` and
   `get-source.sh` to select PyTorch's upstream submodule hashes, repo-pinned
   component hashes without patches, or the default repo-pinned patched source tree.
 - Adds the installation of `torchao` via nightly AArch64 wheels in Dockerfile.

### Changed
 - Update Dockerfile to use `3.12-trixie` (instead of `3.12-slim`) for the base image.
 - Updates `filelock` from 3.16.1 to 3.20.3.
 - Updates `pillow` from 12.1.1 to 12.2.0.
 - Updates `protobuf` from 5.29.5 to 5.29.6.
 - Updates `requests` from 2.32.3 to 2.33.0.
 - Updates `urllib3` from 2.2.3 to 2.6.3.
 - Updates the build to use Docker layer caching for PyTorch builder image.
 - Updates hashes for:
   - `PYTORCH_HASH=c230e6986c6aaee101e24ca14813c21add0b148f`, 2.13.0.dev20260528 from viable/strict, May 28th, 2026.
   - `IDEEP_HASH=e087b6e4b32a7ba684db82231d1558123968ac1d`, from ideep_pytorch, May 11th, 2026.
   - `ONEDNN_HASH=3004f0a1d9cf92c06eaaca57840aaa2149ebba85`, from main, May 27th, 2026.
   - `KLEIDIAI_HASH=5866364d3bc079d2d6cae5f0acf6d076594bc7a7`, v1.25.0 from main, May 28th, 2026.
 - Updates `OPENBLAS_VERSION` from `d26960a21ec5da7f77377f28bd6e230060841ae0` to v0.3.33, from main, Apr 23rd.
 - Updates `torchvision` from 0.26.0.dev20260329 to 0.28.0.dev20260527.

### Removed
 - Removes `ACL_VERSION` which references library that is no longer present.
 - Disables PyTorch [PR #182655](https://github.com/pytorch/pytorch/pull/182655), to update the PyTorch CI build scripts.
 - Disables PyTorch [PR #170600](https://github.com/pytorch/pytorch/pull/170600), to gate deletion of clean-up steps in build_common.sh.
 - Disables PyTorch [PR #167328](https://github.com/pytorch/pytorch/pull/167328), to build cpuinfo into c10 shared library.
 - Removes the `scripts/` directory containing retired helper scripts.
 - Removes TorchAO wheel build from source.
 - Removes PRs that have already been merged.

### Fixed
 - Disables `sudo` commands in PyTorch scripts used to build wheel.
 - Constrains `pytest` to the 8.4 series to keep PyTorch's copied unit tests compatible with pytest hook deprecation handling.

## [r26.04] 2026-04-10

### Added
 - Adds PyTorch [PR #177009](https://github.com/pytorch/pytorch/pull/177009), to accelerate SDPA on Arm CPUs.
 - Adds oneDNN [PR #4911](https://github.com/uxlfoundation/oneDNN/pull/4911), to add LUT-based `gelu_erf` JIT implementations.

### Changed
 - Updates hashes for:
   - `PYTORCH_HASH` to `fb69aa6b76c7ddbcac13ac3dd8b14625f4352ffd`, 2.12.0.dev20260328 from viable/strict, Mar 28th.
   - `IDEEP_HASH` to `cbbfd4ad7c5ac6d7683af571055e95c948d8cf54`, from ideep_pytorch, Mar 17th.
   - `ONEDNN_HASH` to `abc14842394f985313191bc1e3c69bb7f8cecd23`, from main, Mar 27th.
   - `TORCH_AO_HASH` to `d5814ae2edf434bb7927d3d992b33239e6e2aa1b`, from main, Mar 29th.
   - `KLEIDIAI_HASH` to `6c544373d1731d2b74435fc02f8bad5f4631b0b1`, v1.23.0 from main, Mar 25th.
 - Updates `OPENBLAS_VERSION` from v0.3.30 to `d26960a21ec5da7f77377f28bd6e230060841ae0` from main, Mar 27th.
 - Updates `torchvision` from 0.25.0.dev20260130 to 0.26.0.dev20260329.

### Removed
 - Removes PyTorch [PR #159859](https://github.com/pytorch/pytorch/pull/159859), which added PoC LUT optimisation for GELU bf16 operators.

### Fixed

## [r26.03] 2026-03-16
https://github.com/ARM-software/Tool-Solutions/tree/r26.03

### Added

### Changed
 - Updates hashes for:
   - `PYTORCH_HASH` to `434b8cfdfac8ef7c741385561e340781ad76512f`, 2.12.0.dev20260227 from viable/strict, Feb 27th.
   - `IDEEP_HASH` to `bbb9ffb9e0c401ca058b7f35a6ebe7d0e08ffd34`, from ideep_pytorch, Jan 16th.
   - `ONEDNN_HASH` to `a83f8b4c7ca45fb339f3ecdf82895bc496941808`, from main, Feb 27th.
   - `TORCH_AO_HASH` to `9bdc0ca87c1134b7c1dedaa9512233b726f22955`, from main, Feb 27th.
   - `KLEIDIAI_HASH` to `98a6df72bdbb566bc7d8ba13d71991bcd94a8393`, v1.22.0 from main, Feb 19th.
 - Updates `pillow` from 11.1.0 to 12.1.1.

### Removed
 - Removes pytorch/pull/167720 as it has been merged upstream.
 - Removes `pip` in favour of `uv`.

### Fixed

## [r26.02] 2026-02-11
https://github.com/ARM-software/Tool-Solutions/tree/r26.02

### Added
 - Adds PyTorch [PR #170600](https://github.com/pytorch/pytorch/pull/170600), to patch incremental build support.
 - Adds PyTorch [PR #170062](https://github.com/pytorch/pytorch/pull/170062), to add ccache support to ACL/OpenBLAS and manywheel build script.

### Changed
 - Updates hashes for:
   - `PYTORCH_HASH` to `77da53a7356e033e3fc1e03fdd960fc4ad117882`, 2.11.0.dev20260129 from viable/strict, Jan 29th.
   - `IDEEP_HASH` to `bbb9ffb9e0c401ca058b7f35a6ebe7d0e08ffd34`, from ideep_pytorch, Jan 30th.
   - `ONEDNN_HASH` to `804f364c04ad8a763d534abaabc99bf99c2754e0`, from main, Jan 30th.
   - `TORCH_AO_HASH` to `30fcb156945ecacd515775414d37c09bfe60727e`, from main, Jan 30th.
   - `KLEIDIAI_HASH` to `5addaad73ebbb02e7dde6c50fff3bdb2ae8c407f`, v1.20.0 from main, Jan 30th.
 - Replaces `ACL_VERSION=v52.6.0` with `ACL_VERSION=v52.8.0`, from main, Jan 30th.
 - Updates `torchvision` from 0.25.0.dev20251104 to 0.25.0.dev20260130.
 - Updates PyTorch and TorchAO manylinux AArch64 builder image from `cpu-aarch64-d8be0384e085f551506bd739678109fa0f5ee7ac`
   to `cpu-aarch64-69d4c1f80b5e7da224d4f9c2170ef100e75dfe03`.
 - Updates the URL used to download weights for ResNet50 used by `classify_image.py`.
 - Updates Ubuntu and Python version to 24.04 and 3.12, respectively.

### Removed
- Removes patches which are no longer required or have landed upstream.

### Fixed

## [r25.12] 2025-12-15
https://github.com/ARM-software/Tool-Solutions/tree/r25.12

### Added
 - Adds oneDNN [PR](https://github.com/uxlfoundation/oneDNN/pull/4377) optimize brgemm.

### Changed
 - Updates hashes for:
   - `PYTORCH_HASH` to `93fef4bd1dd265588863929e35d9ac89328d5695`, 2.10.0.dev20251124 from viable/strict, Nov 24th.
   - `IDEEP_HASH` to `3724bec97a77ce990e8c6dc5e595bb3beee75257`, from ideep_pytorch, Nov 24th.
   - `ONEDNN_HASH` to `0b8a866c009b03f322e6526d7c33cfec84a4a97a`, from main, Nov 25th.
   - `TORCH_AO_HASH` to `ab6bc89512d912c17a79ed8d4d709612d3e32884`, from main, Nov 25th.
   - `KLEIDIAI_HASH` to `94d6cc40689f44d308dbd57cb842e335fdd958f1`, v1.17.0 from main, Nov 17th.

### Removed

### Fixed

## [r25.11] 2025-11-21
https://github.com/ARM-software/Tool-Solutions/tree/r25.11

### Added
 - Adds PyTorch [PR #167720](https://github.com/pytorch/pytorch/pull/167720), to allow missing cutlass file
   if CUDA disabled.
 - Adds oneDNN [PR #4237](https://github.com/uxlfoundation/oneDNN/pull/4237), which improves cache
   blocking 4/8 inner blocks.
 - Adds PyTorch [PR](https://github.com/pytorch/pytorch/pull/167328) Build cpuinfo into c10 shared library.
 - Adds PyTorch [PR](https://github.com/pytorch/pytorch/pull/144992) Enable fp16 linear layers in PyTorch via ACL.

### Changed
 - Now building ACL with PyTorch `install_acl.sh` script.
 - PyTorch manylinux AArch64 builder image from `cpu-aarch64-a040006da76a51c4f660331e9abd3affe5a4bd81`
   to `cpu-aarch64-d8be0384e085f551506bd739678109fa0f5ee7ac`
 - Updates hashes for:
   - `PYTORCH_HASH` to `5ce4a8b49f9986b050a9f6fcc7dd4cf999baa509`, 2.10.0.dev20251112 from viable/strict, Nov 12th.
   - `IDEEP_HASH` to `927570638b237b0e39fb0626a868adffdbf70bbb`, from ideep_pytorch, October 20th.
   - `ONEDNN_HASH` to `80886d0559482dfe2019c2ae83eebd6d0d3a17d4`, from main, Nov 9th.
   - `TORCH_AO_HASH` to `17867e6788e4889b294449770f0275045384eab2`, from main, Nov 8th.
   - `KLEIDIAI_HASH` to `7bf4de9a56106f0fb0d57dfabeb4c7a2668deaf6`, v1.16.0 from main, Nov 10th.
 - Replaced `ACL_HASH=007264fa740de5723ebddef16b7bb3657692c088` with `ACL_VERSION=v52.6.0`, from main, October 31st.
 - Update `torchvision` from 0.25.0.dev20250923 to 0.25.0.dev20251104.

### Removed
 - Removes patches which are no longer required.

### Fixed

## [r25.10] 2025-10-15
https://github.com/ARM-software/Tool-Solutions/tree/r25.10

### Added
 - Adds PyTorch [PR](https://github.com/pytorch/pytorch/pull/164741) to enable mimalloc by default on AArch64 build:
   - Yields ~28% and ~20% mean improvement for fp32 and bf16 respectively.

### Changed

### Removed
 - Completely removes unnecessary python packages, including setuptools, from PyTorch Docker image.
 - Delete unused submodules of PyTorch's third-party modules.
 - Removed all references to tcmalloc as the default build now uses mimalloc.

### Fixed

## [r25.09] 2025-09-29
https://github.com/ARM-software/Tool-Solutions/tree/r25.09

### Added
 - Adds `SECURITY.md` to built image.

### Changed
 - Updates ACL URL from [ML Platform](https://review.mlplatform.org/ml/ComputeLibrary) to [GitHub](https://github.com/ARM-software/ComputeLibrary.git).
 - Updates hashes for:
   - PYTORCH_HASH to 45d9dcccc5bfb46a9eaca037270278bc3d7c95ea, 2.10.0.dev20250923 from viable/strict, September 23rd.
   - IDEEP_HASH to fd11055f4800ac89291e30b5387a79a1e6496aa6, from ideep_pytorch, September 10th.
   - ONEDNN_HASH to 9e8f619477469ed75d323d4915bf7a2513f01713, from main, September 23rd.
   - ACL_HASH to 531a4968cecb7b4fc0a3b65482e2c524289e087e, from main, September 23rd.
   - TORCH_AO_HASH to 8e2ca35ea603349e71c2467e10fd371e34bf52bc, from main, September 23rd.
   - KLEIDIAI_HASH to bd2e6ae060014035e25bf4986be682762c446c2d, v1.14 from main.
 - Update torchvision from 0.23.0 to a nightly build, 0.25.0.dev20250923.
 - Change of flag name in `./build.sh` from `--force` to `--fresh`
 - Add `intx_packing_format="opaque_aten_kleidiai"` to `Int8DynamicActivationIntxWeightConfig` due to torchao API change
 - Updates `dockerize.sh` build to use BuildKit (to add extra build contexts).

### Removed
 - Removes WIP ComputeLibrary patch https://review.mlplatform.org/c/ml/ComputeLibrary/+/12818/1.
 - Removed unused dependencies:
   - Delete unused submodules to avoid fetching.
   - Replace google-perftool bundle with specific libtcmalloc-minimal4 and add symlink so that you can still use it with `LD_PRELOAD=/usr/lib/aarch64-linux-gnu/libtcmalloc.so.4`.
   - Remove unused git apt package.
   - Remove outdated versions of pip/setuptools/wheel from image after pip updates itself.
   - Remove manual install of transformers in `transformers_llm_text_gen.py`, we now use a single version everywhere.
   - Remove unused pip packages: datasets, omegaconf, psutil, tiktoken, torchaudio, torchdata and torchtune.

### Fixed

## [r25.08] 2025-08-28
https://github.com/ARM-software/Tool-Solutions/tree/r25.08

### Added
 - Adds https://github.com/pytorch/pytorch/pull/159859, a WIP LUT implmentation of bf16 GELU
   this gives an ~8x speedup on GELU and an ~1.8x speedup for attention for llama3.2 11B Vision (both on 16 threads).
 - Adds https://github.com/pytorch/pytorch/pull/158250, to integrate INT4->BF16 via KleidiAI, with fallback.
 - Adds https://github.com/pytorch/pytorch/pull/160080, a VLA PoC for PyTorch, and
   https://github.com/pytorch/pytorch/pull/161049, an optimised SVE exp_u20 implementation,
   Note: there may be some regressions on Neoverse-V1 with this WIP patch.
 - Adds a new example script llama_vision_instruct.py to run and benchmark
   Llama-3.2-11B-Vision-Instruct using text + image input and text output.

### Changed
 - Updates hashes for:
   - PYTORCH_HASH to 4e2ddb5db67617f9f5309c8bba0c17adc84cadbc, 2.9.0.dev20250808 from viable/strict, August 8th.
   - IDEEP_HASH to 3527b0bf2127aa2de93810feb6906d173c24037f, from ideep_pytorch, August 1st.
   - ONEDNN_HASH to 7e85b94b5f6be27b83c5435603ab67888b99da32, from main, August 1st.
   - ACL_HASH to 3c32d706d0245dcb55181c8ced526eab05e2ff8d, from main, August 1st.
   - TORCH_AO_HASH to 8d4a5d83d7be4d7807feabe38d37704c92d40900, from main, August 1st.
   - KLEIDIAI_HASH to 8ca226712975f24f13f71d04cda039a0ee9f9e2f, v1.12 from main.
 - Update the examples/transformers_llm_text_gen.py to use the new quantizer api Int8DynamicActivationIntxWeightConfig.
 - Deleted torchchat_llm_text_gen.py.
 - Removed Dockerfile lines cloning TorchChat repo and setting safe.directory.
 - Updates huggingface_hub to 0.34.0.

### Removed
 - https://github.com/pytorch/pytorch/pull/151547, to update OpenBLAS commit as this has been merged upstream.
 - Temporarily removed --compile flag from transformers_llm_text_gen.py example as there is an unresolved issue with torch compile support in this case.

### Fixed
 - Updates various Python packages to address known vulnerabilies with a high CVSS score:
   - Updates Transformers to 4.55.2, this also provides a mitigation for CVE-2025-2099.
   - Updates Wheel version to 0.38.0 as a mitigation for CVE-2022-40898.
   - Updates setup-tools to 78.1.1 as a mitigation for CVE-2025-47273 and CVE-2024-6345.
   - Updates Torchvison to 0.23 to avoid the need to use `--extra-index-url`
     this is the recomended mitgation against CVE-2018-20225, affecting all versions of pip.

## [r25.07] 2025-07-11
https://github.com/ARM-software/Tool-Solutions/tree/r25.07

### Added

### Changed
 - Updates Dockerfile to minimise layers in the final image.
 - Updates hashes for:
   - PyTorch to 5dfd8a9c7a464bb42e81b8594eefd2fa865e5423, to 2.9.0.dev20250703 from viable/strict
   - ideep to 6eb12eaad5e0f7d8c8613c744ac8ba5a0843cb99, from ideep_pytorch, July 3rd
   - oneDNN to 0abfca1947b53c03ee74207e4710941ab6456f3b, from main, July 3rd
   - Compute Library to f69b48afcc59f1b3b0d4544289249bebba489f0a, from main, June 26th

### Removed

### Fixed

## [r25.06] 2025-06-20
https://github.com/ARM-software/Tool-Solutions/tree/r25.06

### Added
 - Adds WIP patch to update the OpenBLAS commit - https://github.com/pytorch/pytorch/pull/151547.
   - Speedups across most of the HF models via significant boost to SDPA layers.
   - Overall torchbench pass-rate increased.
 - Adds support in `github-apply-patch` for local caching of patches.

### Changed
 - Updates protobuf from 5.29.2 to 5.29.5 in response to CVE-2025-4565.
 - Updates hashes for:
   - PyTorch to 3040ca6d0f8558e39919b14eebeacc34ddf980f5 2.8.0.dev20250611 from viable/strict.
   - ideep to 2ef932a861439e4cc9bb8baee8424b57573de023 from ideep_pytorch, June 10.
   - oneDNN to 106a7b41bc4156297b8a88cd1951304b739cc427 from main, June 10th.
   - Compute Library to 6bc1c7b8d0756272e2a97a7489e13de90f864326 from main, June 9th.

### Removed
 - Removes patches which are no longer required.

## [r25.05] 2025-05-16
https://github.com/ARM-software/Tool-Solutions/tree/r25.05

### Added
 - WIP patch to build a newer version of libgomp from source - https://github.com/pytorch/pytorch/pull/152361
   Improve scaling for >16 threads.
 - Support for authenticated GitHub access in apply-github-patch

### Changed
 - Updates hashes for:
   - PyTorch e872bf8f888bdbb27a03e03935db61babf7180b8, 2.8.0.dev20250430 from viable/strict
   - ideep to 2ef932a861439e4cc9bb8baee8424b57573de023 from ideep_pytorch
   - oneDNN to 69150ce5fe1f453af9125ca42a921e017092ccf7 from main
   - Compute Library to 334108c0efc512efdc9576ba957dbcf5b7ee168a, rc_25_04_29_0
 - Updates existing WIP patches.

### Removed
 - Removes WIP patches which have now landed in the upstream nightly PyTorch builds.

### Fixed
 - Reverted this [commit](https://github.com/ARM-software/Tool-Solutions/commit/65dbd3bea401fc6cb170a937581427eaee3be086) to add back `--compile` option. The issue was fixed upstream and is included in the bumped hash

## [r25.04] 2025-04-16
https://github.com/ARM-software/Tool-Solutions/tree/r25.04

### Added
 - Work in progress oneDNN patch, [Enable jit conv for 128](https://github.com/uxlfoundation/oneDNN/pull/3022) with ~30% speed up for backward convolutions
 - Add `--wheel-only` flag for only building the torch wheel
 - [Work in progress PyTorch patch for pinning the major versions of build dependencies](https://github.com/pytorch/pytorch/pull/150833)

### Changed
 - Updates hashes for:
   - PyTorch fc674b45d4d8edfd4c630d89f71ea9f85a2f61f2, 2.8.0.dev20250403 from viable/strict
   - ideep to 719d8e6cd7f7a0e01b155657526d693acf97c2b3 from ideep_pytorch
   - oneDNN to 5de25f354afee38bf2db61f485c729d30f62c611 from main
   - Compute Library to 9033bdacdc3840c80762bc56e8facb87b0e1048e, 25.03 release
   - OpenBLAS to edef2e4441e50e3a2da1920fdbde09101087c43d from main
 - Updates existing WIP patches.
 - Update torchvision from 0.22.0.dev20250305 to a more recent nightly build, 0.22.0.dev20250403

### Removed
 - Removes WIP patches which have now landed in the upstream nightly PyTorch builds.
 - Removes `--tags --force` from git clone command, and adds `--depth=1` to speedup the checkout.
 - Temporarily removes `--compile` option from some examples due to an issue with https://github.com/pytorch/pytorch/pull/147151
   the compile path does not work as expected in these cases.

### Fixed

## [r25.03.1] 2025-03-26
https://github.com/ARM-software/Tool-Solutions/tree/r25.03.1

### Added

### Changed
 -Move torch packages to latest stable to fix build error.
  - torchaudio==2.6.0.dev20250305 -> 2.6.0
  - torchdata~=0.7.1 -> 0.11.0
  - torchvision~=0.22.0.dev20250305 -> 0.21.0
  - torchtune==0.6.0.dev20250115 -> 0.5.0

### Removed

### Fixed
- Fix build error due to missing torchtune nightly build
- Fix build error due to auditwheel version change by applying commits from https://github.com/pytorch/pytorch/pull/149471

## [r25.03] 2025-03-14
https://github.com/ARM-software/Tool-Solutions/tree/r25.03

### Added
- Adds work-in-progress PyTorch PRs:
  - https://github.com/pytorch/pytorch/pull/148542 - Enables direct use Compute Library in ATen.
  - https://github.com/pytorch/pytorch/pull/147337 - Enables a fast path for static qlinear via Compute Library directly.
  - https://github.com/pytorch/pytorch/pull/146620 - Enables qint8 and quint8 add via Compute Library directly. Speedup for OMP_NUM_THREADS=1 is ~15x, and ~5.4x for 32 threads.
  - https://github.com/pytorch/pytorch/pull/148197 - Enables oneDNN dispatch for GEMM bf16bf16->bf16.
  - https://github.com/pytorch/pytorch/pull/140159 - Enables gemm-bf16f32/
- Adds work-in-progress oneDNN PRs:
  - https://github.com/uxlfoundation/oneDNN/pull/2838 - Dispatches fpmath_mode::bf16 conv to Compute Library.

### Changed
- Updates hashes for:
  - PyTorch to e555c4d (2.7.0.dev20250305) from viable/strict branch.
  - ideep to 719d8e6  from ideep_pytorch branch.
  - oneDNN to 321c452 from main branch.
  - Compute Library to v25.02.1.
  - OpenBLAS to ef9e3f7 from main.
- Updates work-in-progress PyTorch PRs.
- Updates torchaudio to 2.6.0.dev20250305.
- Updates torchvision to 0.22.0.dev20250305.
- Dockerfile now upgrades pip before installing Python packages.
- git-shallow-clone function now supports cloning by tag as well as hash.

### Removed
- Removes patches which have now been merged into the upstream branches.
- Removes static_quantize_conv example since https://github.com/pytorch/pytorch/pull/141127 is no longer included in the build.

### Fixed

## [r25.02] 2025-02-11
https://github.com/ARM-software/Tool-Solutions/tree/pytorch-aarch64--r25.02

### Added
- Adds work-in-progress PyTorch PRs:
  - https://github.com/pytorch/pytorch/pull/145942 - Enable qlinear_dynamic path for AArch64 through Arm Compute Library directly. Gives ~15% speed up on approach in Tool Solutions 24.12.
  - https://github.com/pytorch/pytorch/pull/146476 - Improve KleidiAI 4 bit kernel performance. Greater than 10% performance improvment when calling INT4 KleidiAI kernels
  - https://github.com/pytorch/pytorch/pull/143666 - Extend Vec backend with SVE BF16 (gives ~2.8x improvement for aten::addmm in autocast=bf16 mode).
- Adds work-in-progress oneDNN PRs:
  - https://github.com/oneapi-src/oneDNN/pull/2502 - cpu: aarch64: ip: Allow bf16 for ACL inner product. Gives speedups of ~170x for BERT_pytorch and ~160x for alexnet using bf16 compile mode.
- Minor improvements to build process and logging.
- OpenBLAS build from source at 1b85b6a396c94e78c9ba14aafcdfd5c5da5a8bb2 from develop branch.
  This includes https://github.com/OpenMathLib/OpenBLAS/pull/5108 to add SBGEMM support for 256bit SVE.

### Changed
- Updates hashes for:
  - PyTorch to 8d4926e30a944320adf434016129cb6788eff79b (2.7.0.dev20250115), from viable/strict
  - ideep to e026f3b0318087fe19e2b062e8edf55bfe7a522c, from ideep_pytorch
  - oneDNN to 0fd3b73a25d11106e141ddefd19fcacc74f8bbfe, from main
  - Arm Compute Library to 6acccf1730b48c9a22155998fc4b2e0752472148. from main
  - Torchao to 2e032c6b0de960dee554dcb08126ace718b14c6d, from main
- Updates work-in-progress PyTorch PRs:
  - Replaces https://github.com/pytorch/pytorch/pull/139753 with https://github.com/pytorch/pytorch/pull/145486
- Updates transformers to version 4.48.2 and tokenizers to version 0.21
- Updates KleidiAI submodule to ef685a13cfbe8d418aa2ed34350e21e4938358b6, from main.
- Removed packed linear function as this is now done automatically with `with torch.no_grad()`

### Removed
- Removes patches that are now merged upstream.
- Removes https://github.com/pytorch/pytorch/pull/139387 - Add prepacking for linear weights. Performance gains better realised by ideep reorder caching.

### Fixed
- Addition of https://github.com/pytorch/pytorch/pull/145486 fixes illigal instruction on non-SVE targets.

## [r24.12] 2024-12-20
https://github.com/ARM-software/Tool-Solutions/tree/pytorch-aarch64--r24.12

### Added
- Adds torchao.
- Adds work-in-progress PyTorch PRs:
  - 142391 8373846f441381a56e7abd905af84102aa52fc7b - parallelize sort;
  - 139387 e5e5d29d6bab882540e36e44a3a75bd187fcbb62 - Add prepacking for linear weights;
  - 139387 19423aaa1af154e1d47d8acf1e677dff727da5aa - Add prepacking for linear weights;
  - 140159 9463c3261f57c42a952f1ba95633833cb1c561fc - cpu: aarch64: enable gemm-bf16f32.
  - 134124 1c0ef38138d8621ab4a044860404fbf01c7504a6
          80d263f5343806d3169f5c180f23cfe975264bdf
          3c10c2b55eecd2f9316b845ff697519639601527
          6d178afd7d82d2ed12b7734e7e2b350a2d332e1c - 4 bit dynamic quantization matmuls & KleidiAI Backend.
- Adds libtbb to Docker to support parallel sort optimisations.
- Adds 4bit LLM Torchchat and Transformers examples.

### Changed
- Renames `docker` folder to `ML-Frameworks` as part of the removal of legacy content from the repo.
- Updates apply-github-patch to make it more tollerant of upstream changes.
- Removed the dependency on pytorch/builder and use pytorch/.ci scripts for building pytorch.
- Updates hashes for:
  - PyTorch, to 8d4926e30a944320adf434016129cb6788eff79b (from viable/strict branch);
  - iDeep, to e026f3b0318087fe19e2b062e8edf55bfe7a522c (from ideep_pytorch branch);
  - oneDNN, to 0fd3b73a25d11106e141ddefd19fcacc74f8bbfe (from main branch);
  - Arm Compute Library, to 6acccf1730b48c9a22155998fc4b2e0752472148 (from main branch).
- Updates PyTorch dependencies:
  - torchvision updated to 0.22.0.dev20241218;
  - torchaudio updated to 2.6.0.dev20241218.
- Updates build environment to manylinux2_28_aarch64.
  Note: this updates the GCC version from 10 to 11 with performance improvements of 5-10% in many cases.
- Add examples/pack_linear_weights.py.

### Removed

### Fixed

## [r24.11] 2024-11-15
https://github.com/ARM-software/Tool-Solutions/tree/pytorch-aarch64--r24.11/docker/pytorch-aarch64

### Added
- Optimizations for dynamic and static quantization
- Caching of reordered weights in eager mode
- Improved multithreading for interleaved kernels

### Changed
- Now tracking close to the main of the whole stack
- Updated ComputeLibrary to 24.11.dev-fa7806d
- Updated oneDNN to 3.7.dev-dd33e126
- Updated iDeep to 3.7.dev-77d4b35
- Updated PyTorch to 2.6.dev-3179eb1
- Updated OpenBLAS to 0.3.28

### Removed
- Removed MLCommons examples and patches
- Removed torchtext example
- Removed RetinaNet object detection
- Removed all inline patches, work in progress features should now be applied
  from PRs using wget. Removed patches have been merged upstream (and now picked
  up by new versions of software components) or are now included via wget in
  `./get-source.sh`

## [r24.08] 2024-08-05
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r24.08/docker/pytorch-aarch64

### Added
- Build with tcmalloc
- PoC SVE implementation for embedding_lookup_idx
- Relaxed precision float32 matmul fixes
- Patch to remove matmul primitive caching in ideep

## [r24.07] 2024-07-01
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r24.07/docker/pytorch-aarch64

### Added
- ACL and oneDNN patches to enable PyTorch static quantization for convolution.
- ACL patch for mixed sign GEMM support
- Modified oneDNN to v3.5
- oneDNN patch for tanh based GELU on aarch64

### Changed
- Update ACL to Git hash: c2237ec
- Added stateless matmul APIs to ACL and oneDNN
- Added .gitignore

### Removed
- Removed fixed cython versions in Dockerfile

## [r24.06] 2024-06-01
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r24.06/docker/pytorch-aarch64

### Added

### Changed
- Updated PyTorch to v2.3.0
- Updated ideep to Git Hash: 55ca019
- Updated oneDNN to Git Hash: eb013e3, which includes among other things:
    - Removing fall through to oneDNN reference implementation for depthwise convolution when padding greater than kernel
- Updated ACL to Git Hash: 4c3f716
- Updated torchtext to v0.18.0
- Updated OpenBLAS to v0.3.27

### Removed
- All patches that were merged upstream:
  - acl_bf16_dispatch.patch
  - acl_dynamic_quantization.patch
  - acl_in_place_sum.patch
  - acl_parallelize_im2col.patch
  - onednn_acl_fp32_bf16_reorder.patch
  - onednn_acl_reorder.patch
  - onednn_add_Acdb8a_and_Acdb4a_acl_reorders.patch
  - onednn_bf16_matmul_kernel.patch
  - onednn_dynamic_quantization.patch
  - onednn_fp32_bf16_reorder.patch
  - onednn_in_place_sum.patch
  - onednn_stop_linking_to_arm_core_library.patch
  - onednn_update_conv2dinfo_constructor.patch

### Fixed

## [r24.03] 2024-04-04
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r24.03/docker/pytorch-aarch64

### Added
- oneDNN patch for indirect conv enablement
- TorchAudio version 2.2.1
- Simple quantized example: `quantized_linear.py`
- BERT Large and dynamic quantization flag to `answer_questions.py`

### Changed
- Updated oneDNN version to v3.3.5
- Updated PyTorch version to v2.2.1
- Updated Compute Libray to v24.02
- Updated TorchVision version to v0.17.1
- Updated TorchData version to v0.7.1
- Updated TorchText version to v0.17.1
- Updated ideep to pytorch-rls-v3.3.5
- Updated build scripts for: TorchData, TorchText
- ACL patch for im2col parallelization
- ACL patch which adds a new NEON fixed format hybrid kernel
  with max height of 6 for accumulation and updates heuristics
- Acdb8a/Acdb4a reorders

### Removed
- XLA option
- acl_fp32_bf16_reorder patch as it's in ACL v24.02

### Fixed

## [r24.02.1] 2024-03-06
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r24.02.1/docker/pytorch-aarch64

### Added

### Changed
- Downgrade OpenBLAS version to v0.3.24

### Removed

### Fixed

## [r24.02] 2024-02-28
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r24.02/docker/pytorch-aarch64

### Added
- ACL and oneDNN patches to add matmul kernel to enable bf16 to bf16 operations
  via PyTorch® autocast() function.

### Changed
- Updated OpenBLAS version to v0.3.26

### Removed

### Fixed

## [r24.01] 2024-01-23
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r24.01/docker/pytorch-aarch64

### Added
- ACL and oneDNN patches for in place sum

### Changed
- Updated oneDNN version to v3.3.4
- Updated pytorch version to v2.2.0-rc8
- Updated ideep to Git Hash: 087f41a

### Removed
 - onednn_acl_threadcap.patch as it causes a regression

### Fixed

## [r23.12] 2023-12-15
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r23.12/docker/pytorch-aarch64

### Added
- ACL-based FP32 to BF16 reorders for select shapes
- Support for dynamic quantisation
- Parallelisation of depthwise convolution when batch size is greater than one and width is narrow

### Changed
- Updated oneDNN to v3.3
- Updated Compute Library to v23.08
- Updated ideep to Git Hash: d0c2278
- Refreshed oneDNN patches to be consistent with TensorFlow build.

### Removed

### Fixed
- `nn.Linear.forward` error when `out_features` equals to 1

## [r23.11] 2023-11-08
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r23.11/docker/pytorch-aarch64

### Added

### Changed
 - Updated pytorch to version 2.1.0.
 - Updated torchxla to version 2.1.0.
 - Updated torchtext to version 0.16.0.
 - Updated torchvision to version 0.16.0.
 - Updated torchdata to version 0.7.0.
 - Updated oneDNN to version 3.1.1.
 - Updated the list/content of oneDNN patches for version 3.1.1:
    - Remove the jit_unit_reorder patches as they were merged upstream;
    - Updated content of onednn_acl_fixed_format patch;
    - Updated content of the onednn_acl_remove_winograd patch.
 - Pinned onnx package to version 1.15.0 to avoid
   error in numpy due to unsupported method, support
   stopped in numpy 1.23.4.

### Removed

### Fixed

## [r23.10] 2023-10-11
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r23.10/docker/pytorch-aarch64

### Added

### Changed
 - Replaced numpy/scipy builds with pip installed versions.
 - Updates numpy to v1.25.2.
 - Updates scipy to v1.10.1.

### Removed

### Fixed
 - Fixes numpy array load bug in MLCommons vision examples.

## [r23.09] 2023-09-14
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r23.09/docker/pytorch-aarch64

### Added

### Changed

### Removed

### Fixed
 - Fixed a bug in the build.sh script to use the `tag` argument when building any pytorch image.
 - Pins transformers to v4.32.1 to avoid runtime failure when built with `--xla`.

## [r23.08] 2023-08-16
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r23.08/docker/pytorch-aarch64

### Added
- Adds support for the RetinaNet model to ML Commons.

### Changed
- Increments ML Commons from v0.7 to v2.1.

### Removed
- Support for ssd-resnet34 model in ML Commons removed, due to deprication by ML Commons.

### Fixed

## [r23.07] 2023-07-04
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r23.07/docker/pytorch-aarch64

### Added

### Changed

### Removed

### Fixed

## [r23.06] 2023-06-08
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r23.06/docker/pytorch-aarch64

### Added
- Adds tensor dilation parameter configuration for acl depthwise convolution.

### Changed
- Updates the Compute Library version to 23.05.
- Refreshes oneDNN patches to be consistent with TensorFlow build.

### Removed

### Fixed

## [r23.05] 2023-05-09
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r23.05/docker/pytorch-aarch64

### Added

### Changed
- Increments PyTorch version from 1.13 to 2.0.
- Increments PyTorch XLA version from 1.13 to 2.0.

### Removed
- MLCommons RNNT example removed from examples/README.md due to incompatability with PyTorch 2.0.

### Fixed

## [r23.04] 2023-04-13
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r23.04/docker/pytorch-aarch64

### Added

### Changed
- Updates base OS image to Ubuntu 22.04.
- Updates Python version from 3.8 to 3.10.
- Updates GCC to v11.

### Removed

### Fixed

## [r23.03] 2023-03-14
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r23.03/docker/pytorch-aarch64

## [r23.02] 2023-02-14
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r23.02/docker/pytorch-aarch64

## [r23.01] 2023-01-17
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r23.01/docker/pytorch-aarch64

### Added
 - Fixed format kernels in oneDNN and ACL.
 - Convolution caching at PyTorch level.
 - Call oneDNN matrix multiplication for BLAS operation when LHS is transposed, but not RHS.
 - Jitted reorder when destination tensor is BF16.

## [r22.12] 2022-12-06
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r22.12/docker/pytorch-aarch64

### Changed
 - Updates Compute Library version to 22.11.

## [r22.11] 2022-11-18
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r22.11/docker/pytorch-aarch64

### Changed
- Updates PyTorch and PyTorch-xla to v1.13.
- Updates oneDNN to v2.7.
- Updates TorchVision to v0.14.
- Updates TorchText to v0.14.
- Updates TorchData to v0.5.

### Fixed
 - Adds patch to fix an issue in ACL when workload sizes are smaller than available threads

## [r22.10] 2022-10-21
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r22.10/docker/pytorch-aarch64

## [r22.09] 2022-09-16
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r22.09/docker/pytorch-aarch64

### Added

### Changed
- Updates Compute Library to v22.08.

### Removed

### Fixed

## [r22.08] 2022-08-12
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r22.08/docker/pytorch-aarch64

## [r22.07] 2022-07-15
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r22.07/docker/pytorch-aarch64

### Added
- Adds torchdata build script.
- Adds --xla build option to include torch-xla wheel in pytorch image (experimental).

### Changed
- Updates the Compute Library version used for PyTorch builds from 22.02 to 22.05.
- Updates PyTorch to v1.12.0, torchvision to v0.13.0, torchtext to v0.13.0 and torchdata to 0.4.0.
- Updates cmake version to 3.23.2.

## [r22.06] 2022-06-17
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r22.06/docker/pytorch-aarch64

### Added
- Adds torchdata package.

### Changed
- Updates PyTorch to v1.11.0, torchvision to v0.12.0, and torchtext to v0.12.0.

### Removed
- Removes dependency on Arm Optimized Routines from PyTorch image.
- Removes GCC 7 from PyTorch image.
- Removes GCC 9 from PyTorch image.

### Fixed

## [r22.05] 2022-05-06
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r22.05/docker/pytorch-aarch64

### Added
- Python vision examples updated to allow use of a local image file.

### Changed

### Removed

### Fixed
- Python vision examples will not download labels and images if they are already present.

## [r22.04] 2022-04-08
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r22.04/docker/pytorch-aarch64

### Added
- Adds docker/pytorch-aarch64/CHANGELOG.md.

### Changed
- Updates oneDNN to v2.6.
- Does not download model in example scripts if it was downloaded already.

### Fixed
- Fixes git submodule init in SciPy build.

## [r22.03] 2022-03-18
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r22.03/docker/pytorch-aarch64

### Added
- Retains finished wheel for easy extraction from final image.

### Changed
- Updates build to use Compute Library 22.02.
- Updates build to use prebuilt wheel for OpenCV-headless.
- Updates the OpenBLAS version.

### Fixed
- Fixes a bug in the question answering examples.

## [r22.02] 2022-02-11
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r22.02/docker/pytorch-aarch64

### Added
- Adds Neoverse-V1 and N2 build options.

### Changed
- Updates oneDNN version to 2.5.
- Updates OpenBLAS, NumPy and SciPy versions.

## [r22.01] 2022-01-17
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r22.01/docker/pytorch-aarch64

### Changed
- Significant changes to the README documentation.
  Restructures READMEs and adds Getting Started section with more emphasis on
  using pre-built images from Docker Hub.

## [r21.12] 2021-12-20
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r21.12/docker/pytorch-aarch64

### Changed
- Updates Compute Library version to 21.11.

### Fixed
- Various improvements and corrections to the documentation.

## [r21.11] 2021-11-18
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r21.11/docker/pytorch-aarch64
### Changed
- Updates PyTorch version to v1.10.0.
- Includes working RNNT example based on MLCommons.

## [r21.10] 2021-10-21
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r21.10/docker/pytorch-aarch64

### Added
- Includes support for torch.fft with pocketFFT backend.
- Adds torchaudio module.

### Changed
- Updates oneDNN to v2.4.
- Updates Compute Library to 21.08.

## [r21.09] 2021-09-17
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r21.09/docker/pytorch-aarch64

### Added
- Adds support for pytorch native ResNet50 model.
- Adds torchtext, with example.

### Changed
- Assorted updates to the README files.
- Sets default OpenBLAS build to use a thread limit of 64 threads
  rather than the number of threads available on the host.
  Controlled via parameter in `cpu_info.sh`.
- Assorted minor corrections and improvements.

## [r21.08] 2021-08-20
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r21.08/docker/pytorch-aarch64

### Changed
- Updates oneDNN version to 2.3.

## [r21.07] 2021-07-16
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r21.07/docker/pytorch-aarch64

### Changed
- Updates PyTorch to version 1.9.
- Updates Compute Library to version 21.05.

## [r21.06] 2021-06-18
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r21.06/docker/pytorch-aarch64

### Added
- Adds ML Commons BERT benchmarks.
- Adds simple DistilBERT examples.
- Adds C++ API examples.

## [r21.05] 2021-05-14
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r21.05/docker/pytorch-aarch64

### Added
- Adds object detection example.

### Changed
- Updates OS to Ubuntu 20.04.
- Update to Python 3.8.

## [r21.04] 2021-04-22
https://github.com/ARM-software/Tool-Solutions/tree/tensorflow-pytorch-aarch64--r21.04/docker/pytorch-aarch64
This tag marks the first monthly increment of the PyTorch container build.

### Added
- Adds vision examples.

### Changed
- Updates oneDNN to v2.2.
- Updates Compute Library to v21.02.
