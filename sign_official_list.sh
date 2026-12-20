#!/bin/sh
# 簽署官方網域白名單：產生 official_domains.tsv.sig（Base64 的 ECDSA P-256 / SHA-256 簽章）
# 用法：sh training/sign_official_list.sh 私鑰.pem core/src/main/resources/tw/antifraud/core/official_domains.tsv
# 私鑰不要放進程式碼或公開的儲存庫。App 內建的公鑰在 OfficialList.PUBLIC_KEY。
set -e
KEY="$1"; FILE="$2"
openssl dgst -sha256 -sign "$KEY" "$FILE" | base64 -w0 > "$FILE.sig"
echo "已簽署：$FILE.sig"
