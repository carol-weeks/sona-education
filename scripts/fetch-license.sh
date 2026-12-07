#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
# Download the official, complete GPL-3.0 text into LICENSE.
set -euo pipefail
cd "$(dirname "$0")/.."
curl -fsSL https://www.gnu.org/licenses/gpl-3.0.txt -o LICENSE
echo "LICENSE updated with the full GPL-3.0 text."
