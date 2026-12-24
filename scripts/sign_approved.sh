#!/bin/sh
# 在核准後的 signing 環境裡簽章。私鑰從環境變數 SIGNING_KEY 讀，必須和 signing_public.pem 是同一對。
# 用法：sh scripts/sign_approved.sh 檔名…（不給檔名時只檢查私鑰對不對）
set -e
if [ -z "$SIGNING_KEY" ]; then echo "::error::signing 環境沒有設定 SIGNING_KEY"; exit 1; fi
umask 077
dir=$(mktemp -d); trap 'rm -rf "$dir"' EXIT
printf '%s\n' "$SIGNING_KEY" > "$dir/key.pem"
openssl pkey -in "$dir/key.pem" -pubout -outform DER > "$dir/a.der" 2>/dev/null || { echo "::error::SIGNING_KEY 不是有效的私鑰 PEM"; exit 1; }
openssl pkey -pubin -in signing_public.pem -outform DER > "$dir/b.der"
cmp -s "$dir/a.der" "$dir/b.der" || { echo "::error::SIGNING_KEY 和 App 內建的公鑰不是同一對"; exit 1; }
echo "私鑰正確"
umask 022
for f in "$@"; do
  openssl dgst -sha256 -sign "$dir/key.pem" -out "$dir/sig" "$f"
  openssl dgst -sha256 -verify signing_public.pem -signature "$dir/sig" "$f" >/dev/null
  base64 -w0 "$dir/sig" > "$f.sig"
  echo "已簽署 $f"
done
