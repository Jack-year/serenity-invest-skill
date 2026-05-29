#!/usr/bin/env bash
set -euo pipefail
"$(dirname "${BASH_SOURCE[0]}")/install_codex.sh"
"$(dirname "${BASH_SOURCE[0]}")/install_claude_code.sh"
