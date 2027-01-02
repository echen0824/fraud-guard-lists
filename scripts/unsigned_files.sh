#!/bin/sh
# 列出簽章和內容不符（需要重新簽章）的清單檔，一行一個。只用公鑰，不需要私鑰。
# 用法：sh scripts/unsigned_files.sh（在儲存庫根目錄執行）
set -e
tmp=$(mktemp); trap 'rm -f "$tmp"' EXIT
for f in *.tsv *.bin; do
  [ -f "$f" ] || continue
  case "$f" in *[!A-Za-z0-9._-]*) echo "檔名含有不允許的字元：$f" >&2; exit 1;; esac
  if [ -f "$f.sig" ] && base64 -d "$f.sig" > "$tmp" 2>/dev/null &&
     openssl dgst -sha256 -verify signing_public.pem -signature "$tmp" "$f" >/dev/null 2>&1; then
    continue
  fi
  echo "$f"
done
