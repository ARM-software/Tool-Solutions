# SPDX-FileCopyrightText: Copyright 2020-2026 Arm Limited and affiliates.
# SPDX-FileCopyrightText: Copyright 2022 Amazon.com, Inc. or its affiliates. All Rights Reserved.
#
# SPDX-License-Identifier: Apache-2.0

# Specify DOCKER_IMAGE_MIRROR if you want to use a mirror of hub.docker.com
ARG BASE_IMAGE=python:3.12-trixie
ARG DOCKER_IMAGE_MIRROR=""

# ============================
# Workshop
# ============================
FROM ${DOCKER_IMAGE_MIRROR}${BASE_IMAGE} AS workshop

ARG TORCH_WHEEL
ARG TORCHAO_NIGHTLY
ARG TORCHVISION_NIGHTLY
ARG TORCHVISION_NIGHTLY_SHA256

# Make sure build args are provided
RUN test -n "${TORCH_WHEEL}"
RUN test -n "${TORCHAO_NIGHTLY}" && test -n "${TORCHVISION_NIGHTLY}" && test -n "${TORCHVISION_NIGHTLY_SHA256}"

ENV DEBIAN_FRONTEND=noninteractive
ENV DOCKER_USER=debian

RUN test "$(arch)" = "aarch64"

# Install OS dependencies
RUN apt-get update && apt-get install -y --no-install-recommends curl && rm -rf /var/lib/apt/lists/*

# Upgrade system pip and its ensurepip seed before creating the application venv.
RUN --mount=type=bind,source=upgrade-pip.py,target=/tmp/upgrade-pip.py \
    python3 /tmp/upgrade-pip.py

# Create user
RUN set -eux && id "$DOCKER_USER" >/dev/null 2>&1 || useradd --create-home -s /bin/bash "$DOCKER_USER"

# Copy bash profile and welcome text into user home
COPY --chown=$DOCKER_USER:$DOCKER_USER bash_profile /home/$DOCKER_USER/.bash_profile
COPY --chown=$DOCKER_USER:$DOCKER_USER welcome.txt /home/$DOCKER_USER/welcome.txt

# Switch to userland
USER $DOCKER_USER
WORKDIR /home/$DOCKER_USER

# Create virtual environment with pip
RUN python3 -m venv /home/$DOCKER_USER/.venv
ENV PATH="/home/$DOCKER_USER/.venv/bin:${PATH}"
ENV PIP_NO_CACHE_DIR=1

# Update setuptools/wheel (setuptools >= 70.0.0 due to CVE-2024-6345
# and CVE-2025-47273, wheel >= 0.38.0 due to CVE-2022-40898)
RUN python3 -m pip install --upgrade setuptools~=78.1.1 wheel~=0.45.1

# Install non-torch requirements
COPY --chown=$DOCKER_USER:$DOCKER_USER requirements.txt .
RUN python3 -m pip install -r requirements.txt

# Bring wheels into image
COPY --chown=$DOCKER_USER:$DOCKER_USER ${TORCH_WHEEL} /home/$DOCKER_USER/

# Install wheels
RUN set -eux && python3 -m pip install --no-deps "$(basename "$TORCH_WHEEL")" && rm "$(basename "$TORCH_WHEEL")"
RUN python3 -m pip install --pre torchao==${TORCHAO_NIGHTLY} --index-url https://download.pytorch.org/whl/nightly/cpu --no-deps
RUN python3 -m pip install --no-index --no-deps \
    "https://download.pytorch.org/whl/nightly/cpu/torchvision-${TORCHVISION_NIGHTLY}%2Bcpu-cp312-cp312-manylinux_2_28_aarch64.whl#sha256=${TORCHVISION_NIGHTLY_SHA256}"

# Copy examples/tests into image
COPY --chown=$DOCKER_USER:$DOCKER_USER examples/ /home/$DOCKER_USER/
COPY --chown=$DOCKER_USER:$DOCKER_USER pytorch/test /home/$DOCKER_USER/pytorch/test

# ============================
# Final flat image
# ============================
FROM ${DOCKER_IMAGE_MIRROR}${BASE_IMAGE}

ENV DEBIAN_FRONTEND=noninteractive
ENV DOCKER_USER=debian

# Upgrade the final base's pip without adding a filesystem layer.
# Runtime OS bits + UI
RUN --mount=type=bind,source=upgrade-pip.py,target=/tmp/upgrade-pip.py \
    set -eux && \
    python3 /tmp/upgrade-pip.py && \
    if ! id "$DOCKER_USER" >/dev/null 2>&1; then useradd --create-home -s /bin/bash "$DOCKER_USER"; fi && \
    echo '[ -n "$TERM" -a -r "$HOME/welcome.txt" ] && cat "$HOME/welcome.txt"' >> /etc/bash.bashrc && \
    echo 'export PATH="$HOME/.local/bin:$HOME/.venv/bin:$PATH"' >> /etc/bash.bashrc

# Bring in prepped env + code
COPY --from=workshop --chown=$DOCKER_USER:$DOCKER_USER /home/$DOCKER_USER /home/$DOCKER_USER

USER $DOCKER_USER
WORKDIR /home/$DOCKER_USER

ENV PATH="/home/$DOCKER_USER/.local/bin:/home/$DOCKER_USER/.venv/bin:$PATH"

CMD ["bash", "-l"]
