# 第三方出處與授權

這裡列出本儲存庫的檔案用到的第三方內容。它們依各自的授權條款，不受 [LICENSE.md](LICENSE.md) 的限制。使用這些內容不代表提供者推薦、合作或背書 FishyGuard 防詐守門魚。

## 語言模型（`lm/`）與文字分類器（`classifier.bin`）

| 來源 | 用在哪裡 | 授權 |
| --- | --- | --- |
| [BAAI/bge-small-zh-v1.5](https://huggingface.co/BAAI/bge-small-zh-v1.5) | 語言模型的底模，經我們微調並轉成 LiteRT int8 格式 | MIT |
| [Cofacts 真的假的開放資料](https://github.com/cofacts/opendata) | 語言模型與文字分類器的訓練資料，經篩選、遮蔽個資 | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.zh-hant) |
| [Amazon MASSIVE 1.1](https://github.com/alexa/massive)（zh-TW，FitzGerald et al., 2022） | 語言模型的訓練資料，抽樣 3,000 則 | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.zh-hant) |
| [LCCC](https://github.com/thu-coai/CDial-GPT)（base 驗證集） | 語言模型的訓練資料，抽樣 4,000 則，簡體轉繁體 | MIT |
| [moztw/cc0-sentences](https://github.com/moztw/cc0-sentences) | 語言模型的訓練資料，抽樣 3,000 則 | CC0 1.0 |

MASSIVE 顯名聲明：Copyright Amazon.com Inc. or its affiliates，採 CC BY 4.0 授權。該資料集翻譯自 [SLURP](https://github.com/pswietojanski/slurp)（CC BY 4.0）。訓練時經過抽樣與文字正規化。

Cofacts 顯名聲明：

> 本編輯資料取自「Cofacts 真的假的」訊息回報機器人與查證協作社群，採 CC BY-SA 4.0 授權提供。若欲補充資訊請訪問 Cofacts LINE bot https://line.me/ti/p/@cofacts

## 政府開放資料

| 提供機關 | 年份 | 資料集 | 用在哪裡 |
| --- | --- | --- | --- |
| 衛生福利部食品藥物管理署 | 2026 | [食藥闢謠專區資料集](https://data.gov.tw/dataset/17148) | `gov_rumors.tsv` |
| 衛生福利部 | 2026 | [衛生福利部真相說明](https://data.gov.tw/dataset/43602) | `gov_rumors.tsv` |
| 衛生福利部中央健康保險署 | 2026 | [健保闢謠資料](https://data.gov.tw/dataset/43477) | `gov_rumors.tsv` |
| 內政部警政署 | 2026 | [165 反詐騙諮詢專線－詐騙闢謠專區](https://data.gov.tw/dataset/38262) | `gov_rumors.tsv` |
| 金融監督管理委員會銀行局 | 2025 | [信用卡各項費用及客服電話等資訊](https://data.gov.tw/dataset/11711) | `rule_pack.tsv` 的官方客服電話 |

此開放資料依政府資料開放授權條款 (Open Government Data License) 進行公眾釋出，使用者於遵守本條款各項規定之前提下，得利用之。

政府資料開放授權條款：https://data.gov.tw/license

## App 另外下載的清單

`list_sources.tsv` 只列出下載網址。清單由 App 直接向各提供者下載，不放在這個儲存庫，各清單的授權寫在該檔案的授權欄。

## 授權全文

### BAAI/bge-small-zh-v1.5（FlagEmbedding）

```text
MIT License

Copyright (c) 2022 staoxiao

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

### LCCC（CDial-GPT）

```text
MIT License

Copyright (c) 2020 lemon234071

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
