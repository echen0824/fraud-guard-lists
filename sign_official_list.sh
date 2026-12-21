#!/bin/sh
# 簽署清單檔：產生 <檔名>.sig（Base64 的 ECDSA P-256 / SHA-256 簽章）
# 用法：sh sign_official_list.sh 私鑰.pem official_domains.tsv（或 list_sources.tsv）
# 私鑰不要放進程式碼或公開的儲存庫。App 內建的公鑰在 OfficialList.PUBLIC_KEY。
set -e
KEY="$1"; FILE="$2"
openssl dgst -sha256 -sign "$KEY" "$FILE" | base64 -w0 > "$FILE.sig"
echo "已簽署：$FILE.sig"
