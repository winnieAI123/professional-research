#!/usr/bin/env python3
"""港股 Euroland IR 公告直连获取（通用版）

很多港股公司的官网 IR 页由 Euroland 建站，"公告及通函"区块实为 iframe，
背后是统一的 GetNews API + ea-cdn.eurolandir.com 附件 CDN。本脚本绕过网页
直接拉公告列表并下载附件 PDF，无需浏览器、无需登录。

如何判断一家港股公司是否适用：
  打开其官网 IR 页，View Source 搜 "euroland"（iframe src 或 JS bundle 里
  出现 asia.tools.euroland.com 即适用），iframe URL 里 companycode=HK-XXXX
  就是本脚本的 --company 参数。

用法:
  python3 fetch_euroland_ir.py --company hk-2513 --results          # 只拉业绩类公告(中期/年度业绩)并下载最新一条的PDF
  python3 fetch_euroland_ir.py --company hk-2513 --results --list   # 只看业绩类公告列表
  python3 fetch_euroland_ir.py --company hk-2513 --list             # 看最近全部公告
  python3 fetch_euroland_ir.py --company hk-2513                    # 下载最新公告(不限类型)的PDF
  可选: --year 2026 (默认当年)

实测案例(2026-09-01, 智谱 2513.HK):
  43 条公告过滤出 2 条业绩公告(8/31 中期 + 3/31 年度)，附件秒下

已知的坑(重要):
  - lang 必须=en，zh/cht/chi 均返回空列表
  - strDateFrom 格式为 DD/MM/YYYY；strYears 参数无效
  - asia.tools.euroland.com 对 Python urllib 的 TLS 指纹敏感(SSL EOF)，
    必须走 curl 子进程(本脚本已内置)
  - 同一公告可能有多个附件且 atID 相邻(如智谱中期业绩: 繁体/中文两个版本)，
    API 的 Attachments 只关联第一个；需要其他语言版本可试 atID+1、filename 尾号+1
  - 业绩公告发布当晚即入 API，隔天获取无压力
"""
import json
import subprocess
import sys

API = "https://asia.tools.euroland.com/tools/Pressreleases/Main/GetNews/"
CDN = "https://ea-cdn.eurolandir.com/press-releases-attachments"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/126.0.0.0 Safari/537.36"
RESULTS_PAT = ("INTERIM RESULTS", "ANNUAL RESULTS", "FINAL RESULTS")


def curl_txt(args, retries=3):
    for _ in range(retries):
        r = subprocess.run(["curl", "-s", "-m", "30", "-A", UA] + args, capture_output=True)
        if r.returncode == 0 and r.stdout:
            return r.stdout.decode("utf-8", "replace")
    raise RuntimeError(f"curl failed: {args[:3]}")


def get_news(company, year, page_size=50):
    body = (
        f"strDateFrom=01%2F01%2F{year}&strDateTo=&typeFilter=&orderBy=0"
        f"&pageIndex=0&pageJummp={page_size}&hasTypeFilter=false&searchPhrase="
        f"&companyCode={company}&onlyInsiderInfo=false&lang=en&v="
        f"&alwaysIncludeInsiders=false&strYears="
    )
    txt = curl_txt(["-X", "POST", API,
                    "-H", "Content-Type: application/x-www-form-urlencoded; charset=UTF-8",
                    "-H", "X-Requested-With: XMLHttpRequest",
                    "-H", f"Referer: https://asia.tools.euroland.com/tools/pressreleases/?companycode={company}&lang=en",
                    "--data", body])
    return json.loads(txt)


def download(url, out):
    for _ in range(3):
        r = subprocess.run(["curl", "-s", "-m", "60", "-A", UA, "-o", out, "-w", "%{http_code}", url],
                           capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip() == "200":
            return
    raise RuntimeError(f"download failed: {url}")


def main():
    args = sys.argv[1:]
    company = year = None
    for i, a in enumerate(args):
        if a == "--company":
            company = args[i + 1]
        elif a == "--year":
            year = args[i + 1]
    if not company:
        sys.exit("需要 --company hk-XXXX (IR 页 iframe 的 companycode 参数)")
    year = year or "2026"
    results_only = "--results" in args
    download_files = "--list" not in args

    data = get_news(company, year)
    news, atts = data.get("News") or [], data.get("Attachments") or []
    print(f"[{company}] total={data.get('total')}  period={data.get('period')}")
    if not news:
        print("该年份无公告；试试 --year 换年份")
        return
    if results_only:
        news = [n for n in news if any(p in n["title"].upper() for p in RESULTS_PAT)]
        print(f"业绩类公告 {len(news)} 条:")
    for n in news[:10]:
        print(f"  {n['formatedDate']:32s} ID={n['ID']}  {n['title'][:70]}")
    if not download_files or not news:
        return
    latest = news[0]
    files = [a for a in atts if a.get("prID") == latest["ID"]]
    print(f"\n目标公告: {latest['title']}  ({latest['formatedDate']})")
    for a in files:
        url = f"{CDN}/{a['atID']}/{a['filename']}"
        print(f"下载 {url} -> {a['filename']}")
        download(url, a["filename"])
        print(f"  OK  {a['filename']}")


if __name__ == "__main__":
    main()
