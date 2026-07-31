#!/usr/bin/env python3
"""Build site data from source markdown files.
- translations/*.zh.md  -> src/data/chapters.json (en/zh pairs per chapter)
- prediction-ledger.md  -> src/data/ledger.json (records with status/group)
Run from repo root: python3 scripts/build-data.py
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, 'src', 'data')
os.makedirs(OUT_DIR, exist_ok=True)

CHAPTERS = [
    ('00-introduction', '00-introduction', 'Introduction', '引言'),
    ('01-counting-the-ooms', '01-counting-the-ooms', 'I. From GPT-4 to AGI', 'I. 从 GPT-4 到 AGI'),
    ('02-intelligence-explosion', '02-intelligence-explosion', 'II. From AGI to Superintelligence', 'II. 从 AGI 到超级智能'),
    ('03a-trillion-dollar-cluster', '03a-trillion-dollar-cluster', 'IIIa. Racing to the Trillion-Dollar Cluster', 'IIIa. 奔向万亿美元集群'),
    ('03b-lock-down-the-labs', '03b-lock-down-the-labs', 'IIIb. Lock Down the Labs', 'IIIb. 封锁实验室'),
    ('03c-superalignment', '03c-superalignment', 'IIIc. Superalignment', 'IIIc. 超级对齐'),
    ('03d-free-world-must-prevail', '03d-free-world-must-prevail', 'IIId. The Free World Must Prevail', 'IIId. 自由世界必须获胜'),
    ('04-the-project', '04-the-project', 'IV. The Project', 'IV. 计划'),
    ('05-parting-thoughts', '05-parting-thoughts', 'V. Parting Thoughts', 'V. 临别感想'),
]


def is_cn(b):
    return bool(re.search(r'[\u4e00-\u9fff]', b))


def is_meta(b):
    return (b.startswith('#') or b.startswith('|') or b == '---'
            or re.match(r'^\[\^?', b) or b.startswith('[')
            or b.startswith('*"') or b.startswith('*“'))


def split_pairs(text):
    """Split paragraph-alternating bilingual md into (en, zh) pairs."""
    blocks = [b.strip() for b in re.split(r'\n\s*\n', text) if b.strip()]
    pairs, cur_en, cur_zh = [], [], []
    for b in blocks:
        if is_cn(b):
            if cur_zh:  # 前一个中文块还没配英文（异常），先闭合
                pairs.append((' '.join(cur_en), ' '.join(cur_zh)))
                cur_en, cur_zh = [], []
            cur_zh.append(b)
            if cur_en:
                pairs.append((' '.join(cur_en), ' '.join(cur_zh)))
                cur_en, cur_zh = [], []
        elif is_meta(b):
            if cur_zh:
                pairs.append(('', ' '.join(cur_zh)))
                cur_zh = []
            # 元块（标题/表格）中文版：作为单独 zh-only pair
            if is_cn(b):
                pairs.append(('', b))
            else:
                pairs.append((b, ''))
        else:
            if cur_zh:  # 异常：中文后跟英文
                pairs.append(('', ' '.join(cur_zh)))
                cur_zh = []
            cur_en.append(b)
    if cur_en:
        pairs.append((' '.join(cur_en), ' '.join(cur_zh)))
    elif cur_zh:
        pairs.append(('', ' '.join(cur_zh)))
    return pairs


def build_chapters():
    chapters = []
    for slug, fname, en_title, zh_title in CHAPTERS:
        path = os.path.join(ROOT, 'translations', f'{fname}.zh.md')
        if not os.path.exists(path):
            print(f'  MISSING: {path}')
            continue
        text = open(path, encoding='utf-8').read()
        pairs = split_pairs(text)
        chapters.append({
            'id': slug,
            'title_en': en_title,
            'title_zh': zh_title,
            'pairs': pairs,
        })
        print(f'  {slug}: {len(pairs)} pairs')
    out = os.path.join(OUT_DIR, 'chapters.json')
    json.dump(chapters, open(out, 'w', encoding='utf-8'), ensure_ascii=False)
    print(f'-> {out}')


GROUP_RE = re.compile(r'^## ([A-F])\.\s+(.*)$')
ROW_RE = re.compile(r'^\|\s*(\d+)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*(✅|⚠️|❌|⏳)\s*\|\s*(.*?)\s*\|')


def build_ledger():
    path = os.path.join(ROOT, 'prediction-ledger.md')
    text = open(path, encoding='utf-8').read()
    records, group, group_title = [], 'A', '能力时间线'
    for line in text.split('\n'):
        m = GROUP_RE.match(line.strip())
        if m:
            group, group_title = m.group(1), m.group(2)
            continue
        m = ROW_RE.match(line.strip())
        if m:
            records.append({
                'id': int(m.group(1)),
                'group': group,
                'group_title': group_title,
                'prediction': m.group(2).strip(),
                'anchor': m.group(3).strip(),
                'source': m.group(4).strip(),
                'status': m.group(5),
                'note': m.group(6).strip(),
            })
    out = os.path.join(OUT_DIR, 'ledger.json')
    json.dump(records, open(out, 'w', encoding='utf-8'), ensure_ascii=False)
    print(f'ledger: {len(records)} records -> {out}')



if __name__ == '__main__':
    print('building chapters.json...')
    build_chapters()
    print('building ledger.json...')
    build_ledger()
