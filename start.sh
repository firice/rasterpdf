#!/bin/sh
set -eu
SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" 2>/dev/null && pwd) || { echo "无法定位工具目录。" >&2; exit 1; }
cd "$SCRIPT_DIR" || { echo "无法进入工具目录：$SCRIPT_DIR" >&2; exit 1; }
command -v python3 >/dev/null 2>&1 || { echo "找不到 Python 3。请安装 Python 3.7 或更高版本后重试。" >&2; exit 1; }
exec python3 start.py "$@"
