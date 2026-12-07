#!/usr/bin/env python3
"""Download published catalog data; optionally embed it into PartLab HTML for offline use.
No store scraping, dependencies or API keys. Python 3.9+.
"""
import argparse
import json
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = 'https://raw.githubusercontent.com/docyx/pc-part-dataset/main/data/json/'
CATEGORIES = '''cpu cpu-cooler motherboard memory internal-hard-drive video-card case power-supply monitor wired-network-card wireless-network-card case-fan case-accessory fan-controller thermal-paste external-hard-drive optical-drive ups sound-card headphones keyboard mouse speakers webcam os'''.split()
HERE = Path(__file__).resolve().parent


def get(category):
    url = ROOT + category + '.json'
    with urlopen(Request(url, headers={'User-Agent':'PartLab catalog downloader/7.0'}), timeout=90) as response:
        data = json.load(response)
    if not isinstance(data, list) or not data or not any(isinstance(row, dict) and isinstance(row.get('name'), str) for row in data):
        raise ValueError('Expected non-empty JSON category array')
    return data


def embed(files, output):
    html = (HERE / 'index.html').read_text(encoding='utf-8')
    start, end = '/* FULL_CATALOG_START */', '/* FULL_CATALOG_END */'
    if html.count(start) != 1 or html.count(end) != 1:
        raise ValueError('Missing or ambiguous embed markers in index.html')
    # Escape less-than signs and JS line separators to prevent external text ending the script.
    data = json.dumps(files, ensure_ascii=True, separators=(',', ':')).replace('<', '\\u003c')
    before, rest = html.split(start, 1)
    _, after = rest.split(end, 1)
    tmp = output.with_name(output.name + '.tmp')
    tmp.write_text(before + start + data + end + after, encoding='utf-8')
    tmp.replace(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--embed', action='store_true', help='also make PartLab-full.html with all downloaded records embedded directly')
    args = parser.parse_args()
    files, failed = {}, {}
    with ThreadPoolExecutor(max_workers=4) as executor:
        tasks = {executor.submit(get, cat):cat for cat in CATEGORIES}
        for task in as_completed(tasks):
            cat = tasks[task]
            try:
                files[cat] = task.result()
                print(f'{cat}: {len(files[cat]):,} records')
            except Exception as exc:
                failed[cat] = str(exc)
                print(f'{cat}: FAILED — {exc}')
    if not files:
        raise SystemExit('Nothing downloaded. Check your internet connection and try again.')
    output = HERE / 'partlab-bulk.json'
    output.write_text(json.dumps({'source':'https://github.com/docyx/pc-part-dataset','files':files,'failed':failed},ensure_ascii=False),encoding='utf-8')
    print(f'Wrote {sum(map(len,files.values())):,} raw records to {output}.')
    if args.embed:
        output = HERE / 'PartLab-full.html'
        embed(files, output)
        print(f'Open {output} to use the embedded catalog without importing it.')
    else:
        print('The JSON can be imported in PartLab → Catalog options.')
    if failed:
        print(f'{len(failed)} categories failed. Run the downloader again to retry. The embedded page will also try missing categories automatically.')

if __name__ == '__main__':
    main()
