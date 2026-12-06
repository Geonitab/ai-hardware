#!/usr/bin/env bash
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 GEON IT AB
# Installs the house font of the charts (Inter 4.0, the release zip of github.com/rsms/inter) so that
# `check_charts` renders the same bytes as the committed files. Run by the content-validation workflow
# (input setup_script) and by hand before regenerating the charts.
set -euo pipefail
VERSION=4.0
SHA256=ff970a5d4561a04f102a7cb781adbd6ac4e9b6c460914c7a101f15acb7f7d1a4
tmp=$(mktemp -d)
curl -sSL -o "$tmp/inter.zip" "https://github.com/rsms/inter/releases/download/v${VERSION}/Inter-${VERSION}.zip"
echo "${SHA256}  $tmp/inter.zip" | sha256sum -c -
mkdir -p "$HOME/.fonts"
unzip -qo "$tmp/inter.zip" -d "$HOME/.fonts/inter-${VERSION}"
fc-cache -f >/dev/null 2>&1 || true
fc-list :family=Inter family | head -3
