#!/usr/bin/env python3
"""整理政府闢謠開放資料成 gov_rumors.tsv（只用標準函式庫）。

來源（都是政府資料開放授權條款第 1 版，可商用，需註明出處）：
  fda   食藥署 食藥闢謠專區      data.gov.tw 17148
  mohw  衛福部 真相說明          data.gov.tw 43602（只留澄清、闢謠類）
  nhi   健保署 健保闢謠資料      data.gov.tw 43477
  165   警政署 165 詐騙闢謠專區  data.gov.tw 38262

輸出格式（Tab 分隔，UTF-8）：
  version<TAB>YYYYMMDD
  id<TAB>來源<TAB>說法（標題）<TAB>說明摘要<TAB>網址<TAB>日期
某個來源抓不到時沿用舊檔裡該來源的資料，不會整批消失。
內容沒有變（不看 version 那行）就不改檔案。
用法：python3 scripts/build_gov_rumors.py gov_rumors.tsv
"""
import csv, hashlib, html, io, json, re, sys, time, urllib.request, zipfile
import xml.etree.ElementTree as ET

SOURCES = {
    "fda": "https://data.fda.gov.tw/data/opendata/export/159/json",
    "mohw": "https://www.mohw.gov.tw/sp-op-clarify-1.html",
    "nhi": "https://info.nhi.gov.tw/api/iode0000s01/Dataset?rId=A21030000I-G50001-002",
    "165": "https://opdadm.moi.gov.tw/api/v1/no-auth/resource/api/dataset/4F4DF9A5-DF4C-4EE8-A50D-869347D38D9E/resource/5019A058-13C3-407A-A2F4-02BDCDD97A01/download",
}
DATASET_PAGE = {"fda": "https://data.gov.tw/dataset/17148", "nhi": "https://data.gov.tw/dataset/43477",
                "165": "https://data.gov.tw/dataset/38262", "mohw": "https://data.gov.tw/dataset/43602"}
SUMMARY_MAX = 400
MOHW_KEEP = re.compile(r"網傳|謠|不實|錯誤|假|澄清|勿信|詐騙|誤導|並非事實|非事實|闢|冒用|模仿|仿冒")


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "fraud-guard-lists/1.0"})
    for i in range(3):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            err = e
            time.sleep(3 * (i + 1))
    raise err


def clean(s):
    s = html.unescape(re.sub(r"<[^>]+>", " ", s or ""))
    return re.sub(r"\s+", " ", s).strip()


def one_line(s):
    return re.sub(r"[\t\r\n]+", " ", s).strip()


def summary(s):
    s = clean(s)
    s = re.sub(r"^(解答|答)\s*[:：]\s*", "", s)
    return s if len(s) <= SUMMARY_MAX else s[:SUMMARY_MAX].rstrip() + "…"


def rid(src, title):
    return src + "-" + hashlib.sha1(title.encode()).hexdigest()[:10]


def parse_fda(b):
    for d in json.loads(b.decode("utf-8-sig")):
        t = clean(d.get("標題"))
        if t:
            yield t, summary(d.get("內容")), DATASET_PAGE["fda"], clean(d.get("發布日期"))


def parse_mohw(b):
    root = ET.fromstring(b)
    for it in root.iter("item"):
        t = clean(it.findtext("title"))
        if t and MOHW_KEEP.search(t):
            yield t, summary(it.findtext("description")), (it.findtext("link") or "").strip(), clean(it.findtext("pubDate"))


def ods_rows(b):
    t = "urn:oasis:names:tc:opendocument:xmlns:table:1.0"
    x = "urn:oasis:names:tc:opendocument:xmlns:text:1.0"
    root = ET.fromstring(zipfile.ZipFile(io.BytesIO(b)).read("content.xml"))
    for row in root.iter("{%s}table-row" % t):
        cells = []
        for c in row.findall("{%s}table-cell" % t):
            rep = min(int(c.get("{%s}number-columns-repeated" % t, "1")), 8)
            cells += [" ".join("".join(p.itertext()) for p in c.findall("{%s}p" % x))] * rep
        if any(c.strip() for c in cells):
            yield cells


def parse_nhi(b):
    rows = list(ods_rows(b))
    head = rows[0]
    ti, ai, di = head.index("題目"), head.index("答案"), head.index("建立日期")
    for r in rows[1:]:
        if len(r) > ai and r[ti].strip():
            yield clean(r[ti]), summary(r[ai]), DATASET_PAGE["nhi"], clean(r[di])


def parse_165(b):
    for d in csv.DictReader(io.StringIO(b.decode("utf-8-sig"))):
        t = clean(d.get("標題"))
        if t:
            yield t, summary(d.get("發佈內容")), DATASET_PAGE["165"], clean(d.get("發佈時間"))


PARSERS = {"fda": parse_fda, "mohw": parse_mohw, "nhi": parse_nhi, "165": parse_165}


def read_old(path):
    old = {}
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                p = line.rstrip("\n").split("\t")
                if len(p) >= 6 and p[0] != "version" and not p[0].startswith("#"):
                    old.setdefault(p[1], []).append(p)
    except FileNotFoundError:
        pass
    return old


def main(path):
    old = read_old(path)
    rows, failed = [], []
    for src, url in SOURCES.items():
        try:
            got, seen = [], set()
            for t, s, u, d in PARSERS[src](fetch(url)):
                i = rid(src, t)
                if i in seen:
                    continue
                seen.add(i)
                got.append([i, src, one_line(t), one_line(s), one_line(u), one_line(d)])
            if not got:
                raise ValueError("沒有資料")
            print(f"{src}: {len(got)} 則")
            rows += got
        except Exception as e:  # noqa: BLE001
            failed.append(src)
            print(f"{src}: 抓取失敗（{e}），沿用舊資料 {len(old.get(src, []))} 則", file=sys.stderr)
            rows += old.get(src, [])
    if not rows:
        sys.exit("全部來源都失敗")
    rows.sort(key=lambda r: r[0])
    body = "".join("\t".join(r) + "\n" for r in rows)
    try:
        prev = open(path, encoding="utf-8").read()
        prev_body = "".join(l for l in prev.splitlines(True) if not l.startswith(("version\t", "#")))
    except FileNotFoundError:
        prev_body = None
    if prev_body == body:
        print("內容沒有變")
        return
    header = ("# 政府闢謠資料（食藥署、衛福部、健保署、警政署 165），政府資料開放授權條款第 1 版。"
              "欄位：id 來源 說法 說明摘要 網址 日期\n")
    with open(path, "w", encoding="utf-8") as f:
        f.write(header + "version\t" + time.strftime("%Y%m%d%H") + "\n" + body)
    print(f"已更新 {path}：{len(rows)} 則" + (f"（{','.join(failed)} 沿用舊資料）" if failed else ""))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "gov_rumors.tsv")
