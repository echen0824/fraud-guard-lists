# fraud-guard-lists

FishyGuard 防詐守門魚 App 使用的公開清單。App 每天從這裡抓最新版，驗證數位簽章後才採用；抓不到或驗證失敗時使用 App 內建的清單。

## 授權

這個儲存庫公開，是為了讓 App 下載更新、讓大家查看內容，**不是開源授權**。我們自己完成的模型微調成果、規則、清單編排與程式保留權利，未經書面授權不得拿去用在其他產品或再散布，詳見 [LICENSE.md](LICENSE.md)。第三方與政府開放資料依原本的授權，不受這項限制，出處見 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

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
- `endpoint`：factcheck（Cofacts API）、official_list（官方網域白名單）、rule_pack（規則更新）、report_web（線上通報頁）、rumor_report（假訊息送查證）、gov_rumors（政府闢謠資料）、classifier（AI 文字分類器）、language_model（語言模型說明檔，測試版用）的網址。
- `param`：cofacts_app_id，向 Cofacts 申請到的 app-id。沒填之前 App 不會自動呼叫 Cofacts API。

## gov_rumors.tsv：政府闢謠資料

食藥署「食藥闢謠專區」、衛福部「真相說明」（只留澄清類）、健保署「健保闢謠資料」、警政署「165 詐騙闢謠專區」整理成一份，政府資料開放授權條款第 1 版。App 下載後驗章，只在手機上比對：訊息裡有政府澄清過的說法時標黃框「建議查證」，不判定為假訊息。

由 `.github/workflows/gov_rumors.yml` 每週一自動執行 `scripts/build_gov_rumors.py` 重新整理，內容有變時，經維護者核准才簽章並提交；某個來源抓不到時沿用上次的資料。也可以在 Actions 頁手動執行。

## PRIVACY.md：隱私權政策

App 內「隱私與關於」連到這份文件，也是 Google Play Console 要填的隱私權政策網址。

## TERMS.md：使用條款與免責聲明

App 內「隱私與關於」的免責聲明連到這份文件。設定精靈第一頁會顯示重點摘要和全文連結，使用者要勾選「我已閱讀並同意」才能繼續；App 記錄同意的時間和版本。條款或隱私權政策有實質變更時，App 的 `TERMS_VERSION` 要加一，使用者下次開 App 會被要求重新同意。

## 簽章

每個 tsv 旁邊的 `.sig` 是對檔案原始位元組做的 ECDSA P-256 / SHA-256 簽章（Base64）。私鑰不放在這裡。App 只採用簽章正確、版本較新的檔案。

更新流程有兩種：

1. **核准後簽章（建議）**：在 GitHub 改 tsv、調大 version 並合併到 `main` 後，`.github/workflows/sign.yml` 會列出改了什麼並暫停。維護者到 Actions 頁打開那次執行，看過內容後按 Review deployments → Approve and deploy，才會簽章並提交 `.sig`。核准前 App 會繼續用手機上的舊版。每週的政府闢謠更新也一樣要核准。
   - 私鑰放在 Settings → Environments → `signing` 的環境祕密 `SIGNING_KEY`（PEM 全文），並設定 Required reviewers、只允許 `main` 分支。**不要**放在 Actions 的儲存庫祕密，否則不經核准也讀得到。
   - 測試設定：Actions → sign lists → Run workflow，勾選 test_key，只檢查核准流程和私鑰，不改檔案。
   - `signing_public.pem` 是 App 內建的公鑰，用來檢查簽章，可以公開。
2. **自己簽**：修改 tsv → 調大 version → `sh sign_official_list.sh 私鑰.pem 檔名.tsv` → 兩個檔案一起上傳。

## 回報錯誤

如果你是清單上業者的人員，或發現網域有誤，請開 Issue 並附上官方公告的網址。

## classifier.bin：AI 文字分類器模型

App（0.9.40 起）在規則判斷的灰色地帶用來複判的文字分類器（字元 1–3 gram 特徵雜湊＋邏輯迴歸，int8 量化，約 128 KB）。格式 `FGC2`，檔頭含版本號（訓練日期）。

- App 每天檢查一次，必須有正確的 `classifier.bin.sig` 簽章、格式正確、版本比手機上的新，並通過內建的明顯案例自我檢查才採用；失敗時繼續用 App 內建版。
- 訓練程式與資料在 App 原始碼的 `training/`（`train.py` 會輸出新的 `classifier.bin`）。訓練資料含 Cofacts 開放資料：This data by Cofacts message reporting chatbot and crowd-sourced fact-checking community is licensed under CC BY-SA 4.0.
- 換模型：用 `MODEL_VERSION=yyyymmdd python train.py` 重新訓練，把產生的 `classifier.bin` 放到這裡；核准後會簽章，也可以自己用 `sh sign_official_list.sh 私鑰.pem classifier.bin`。

## 支持這個專案

防詐守門魚免費、無廣告，也不追蹤使用者。如果它幫到你或家人，歡迎贊助開發與清單維護的費用：

- **方格子沙龍**：（沙龍網址待補）
  可用 LINE Pay（可綁信用卡）或 PayPal 付款。

為了安全，我們**不會**請你直接匯款到任何個人銀行帳戶。看到自稱「防詐守門魚」要你匯款、轉帳或提供驗證碼的訊息，都是詐騙，請撥 165 查證。
