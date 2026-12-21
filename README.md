# fraud-guard-lists

防詐守門員 App 使用的公開清單。App 每天從這裡抓最新版，驗證數位簽章後才採用；抓不到或驗證失敗時使用 App 內建的清單。

## official_domains.tsv：官方網域白名單

銀行、證券、電信、超商、物流、公用事業的官方網域（含自有短網址），每一行都附查證方式和來源網址。

- `version`：版本號（例如 20261220），每次更新都要變大，App 只採用比目前新的版本。
- `brand`：品牌名稱、網址裡常見的品牌字（用來辨識仿冒）、類別、是否視為可信金融網域。
- `domain`：品牌、網域、查證方式、來源網址。
  - 公告：官網公告或防詐頁明列
  - 官網連結：官網首頁或公告頁實際連到的網域
  - 短網址：官網使用的自有短網址
  - 憑證紀錄：crt.sh 公開憑證紀錄中，憑證上的公司名稱是該業者

## list_sources.tsv：防護清單目錄

App 裡「防護清單」頁有哪些清單、各自的下載網址與說明，以及其他線上服務的網址，都由這份檔案決定。新增清單、換網址或換 API 只要改這裡，不必出新版 App。使用者改過的網址和勾選不會被蓋掉。

- `list`：id、種類（DOMAINS／LINE_IDS）、預設開關（on／off）、下載網址（只接受 https，空白代表請使用者自己貼）、中英文名稱、中英文說明、中英文授權。
- `endpoint`：factcheck（Cofacts API）、official_list（官方網域白名單）、rule_pack（規則更新）的網址。
- `param`：cofacts_app_id，向 Cofacts 申請到的 app-id。沒填之前 App 不會自動呼叫 Cofacts API。

## PRIVACY.md：隱私權政策

App 內「隱私與關於」連到這份文件，也是 Google Play Console 要填的隱私權政策網址。

## TERMS.md：使用條款與免責聲明

App 內「隱私與關於」的免責聲明連到這份文件，設定精靈第一頁也會提到。

## 簽章

每個 tsv 旁邊的 `.sig` 是對檔案原始位元組做的 ECDSA P-256 / SHA-256 簽章（Base64）。私鑰不放在這裡。App 只採用簽章正確、版本較新的檔案。

更新流程有兩種：

1. **自動簽章（建議）**：在 Settings → Secrets and variables → Actions 新增祕密 `SIGNING_KEY`，內容是私鑰 PEM 全文。之後直接在 GitHub 網頁改 tsv、調大 version，`.github/workflows/sign.yml` 會自動簽好並提交 `.sig`。
2. **自己簽**：修改 tsv → 調大 version → `sh sign_official_list.sh 私鑰.pem 檔名.tsv` → 兩個檔案一起上傳。

## 回報錯誤

如果你是清單上業者的人員，或發現網域有誤，請開 Issue 並附上官方公告的網址。

## 支持這個專案

防詐守門員免費、無廣告，也不追蹤使用者。如果它幫到你或家人，歡迎贊助開發與清單維護的費用：

- **方格子沙龍**：（沙龍網址待補）
  可用 LINE Pay（可綁信用卡）或 PayPal 付款。

為了安全，我們**不會**請你直接匯款到任何個人銀行帳戶。看到自稱「防詐守門員」要你匯款、轉帳或提供驗證碼的訊息，都是詐騙，請撥 165 查證。
