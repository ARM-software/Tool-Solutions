#!/usr/bin/env python3

# SPDX-FileCopyrightText: Copyright 2026 Arm Limited and affiliates.
#
# SPDX-License-Identifier: Apache-2.0

"""Upgrade installed and ensurepip-bundled pip for CVE-2026-133949."""

import ensurepip
import hashlib
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request

PIP_VERSION = "26.2.2"
PIP_WHEEL = f"pip-{PIP_VERSION}-py3-none-any.whl"
# PyPI's published checksum, also documented in the Python security advisory:
# https://discuss.python.org/t/109576
PIP_SHA256 = "fd7f4dfa8190e014013b9f08f3e973f4e4c26ffd179a204895533a7254813a70"
PIP_URL = (
    "https://files.pythonhosted.org/packages/3f/06/"
    "3e4420302363fbb71be3c7f35ce042f54bfca330e3e66b3a2e3c4cca579f/"
    f"{PIP_WHEEL}"
)


def main():
    ensurepip_source = Path(ensurepip.__file__)
    updated_source, replacements = re.subn(
        r'^_PIP_VERSION = "[^"]+"$',
        f'_PIP_VERSION = "{PIP_VERSION}"',
        ensurepip_source.read_text(),
        flags=re.MULTILINE,
    )
    if replacements != 1:
        raise RuntimeError("Unsupported ensurepip layout: expected one _PIP_VERSION")

    with tempfile.TemporaryDirectory() as directory:
        wheel = Path(directory) / PIP_WHEEL
        with urllib.request.urlopen(PIP_URL, timeout=60) as response:
            data = response.read()
        # Verify before executing pip or opening the wheel.
        if hashlib.sha256(data).hexdigest() != PIP_SHA256:
            raise RuntimeError("Downloaded pip wheel failed SHA-256 verification")
        wheel.write_bytes(data)

        subprocess.run(
            [
                sys.executable,
                "-m",
                "pip",
                "--disable-pip-version-check",
                "install",
                "--no-index",
                "--no-deps",
                "--no-cache-dir",
                "--upgrade",
                str(wheel),
            ],
            check=True,
        )

        bundled = ensurepip_source.parent / "_bundled"
        shutil.copyfile(wheel, bundled / PIP_WHEEL)
        ensurepip_source.write_text(updated_source)
        # Remove stale seed wheels and bytecode after updating the expected version.
        for old_wheel in bundled.glob("pip-*.whl"):
            if old_wheel.name != PIP_WHEEL:
                old_wheel.unlink()
        for bytecode in (ensurepip_source.parent / "__pycache__").glob("__init__.*.pyc"):
            bytecode.unlink()

    print(f"Installed pip and ensurepip seed upgraded to {PIP_VERSION}")


if __name__ == "__main__":
    main()
