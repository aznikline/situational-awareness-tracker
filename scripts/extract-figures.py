#!/usr/bin/env python3
"""Extract figures from raw HTML and download them into public/images/<chapter>/.

Output: src/data/figures.json  [{chapter, title_en, figures: [{src, file, caption, credit}]}]
Run from repo root: python3 scripts/extract-figures.py
"""
import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, 'raw')
IMG_DIR = os.path.join(ROOT, 'public', 'images')
OUT = os.path.join(ROOT, 'src', 'data', 'figures.json')

CHAPTERS = [
    ('00-introduction', '00-introduction.html', 'Introduction'),
    ('01-counting-the-ooms', 'from-gpt-4-to-agi.html', 'From GPT-4 to AGI'),
    ('02-intelligence-explosion', 'from-agi-to-superintelligence.html', 'Intelligence Explosion'),
    ('03a-trillion-dollar-cluster', 'racing-to-the-trillion-dollar-cluster.html', 'Trillion-Dollar Cluster'),
    ('03b-lock-down-the-labs', 'lock-down-the-labs.html', 'Lock Down the Labs'),
    ('03c-superalignment', 'superalignment.html', 'Superalignment'),
    ('03d-free-world-must-prevail', 'the-free-world-must-prevail.html', 'Free World'),
    ('04-the-project', 'the-project.html', 'The Project'),
    ('05-parting-thoughts', 'parting-thoughts.html', 'Parting Thoughts'),
]

IMG_RE = re.compile(r'<img[^>]*>')
SRC_RE = re.compile(r'src="([^"]*)"')
ALT_RE = re.compile(r'alt="([^"]*)"')
FIGCAP_RE = re.compile(r'<figcaption[^>]*>(.*?)</figcaption>', re.S)
TAG_RE = re.compile(r'<[^>]+>')
WIDTH_RE = re.compile(r'-\d+x\d+(\.\w+)$')


def strip_tags(s):
    return TAG_RE.sub('', s).replace('&nbsp;', ' ').strip()


def original_src(src):
    """Try to derive the original (unscaled) image URL."""
    return WIDTH_RE.sub(r'\1', src)


def extract_figures(html_path):
    html = open(html_path, encoding='utf-8').read()
    # Collect figures in document order: img entries with nearby figcaption
    items = []
    # Simple approach: walk through all img tags in order; attach the closest
    # following figcaption if one appears within 3000 chars.
    for m in IMG_RE.finditer(html):
        tag = m.group(0)
        if any(x in tag for x in ('emoji', 'avatar', 'wp-smiley', '1x1', 'bilmur', 'gtag')):
            continue
        src_m = SRC_RE.search(tag)
        if not src_m or 'wp-content' not in src_m.group(1):
            continue
        src = src_m.group(1)
        alt_m = ALT_RE.search(tag)
        alt = alt_m.group(1).strip() if alt_m else ''
        # look for a figcaption in the following 3000 chars (first occurrence)
        tail = html[m.end():m.end() + 3000]
        cap_m = FIGCAP_RE.search(tail)
        caption = strip_tags(cap_m.group(1)) if cap_m else ''
        items.append({'src': src, 'alt': alt, 'caption': caption})
    return items


def download(src, dest):
    if os.path.exists(dest):
        return True
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    candidates = [original_src(src), src] if original_src(src) != src else [src]
    for url in candidates:
        r = subprocess.run(['curl', '-sL', '--max-time', '30', '-o', dest, url],
                           capture_output=True)
        if r.returncode == 0 and os.path.exists(dest) and os.path.getsize(dest) > 1000:
            return True
    return False


def main():
    chapters = []
    total = 0
    for slug, fname, title in CHAPTERS:
        path = os.path.join(RAW, fname)
        if not os.path.exists(path):
            print(f'  SKIP {fname} (missing)')
            continue
        figs = extract_figures(path)
        out_figs = []
        for i, f in enumerate(figs, 1):
            ext = os.path.splitext(f['src'].split('?')[0])[1] or '.png'
            local = f'{slug}_{i}{ext}'
            dest = os.path.join(IMG_DIR, slug, local)
            ok = download(f['src'], dest)
            out_figs.append({
                'src': f['src'],
                'file': f'{slug}/{local}',
                'caption': f['caption'],
                'alt': f['alt'],
                'downloaded': ok,
            })
            total += 1
        chapters.append({'chapter': slug, 'title': title, 'figures': out_figs})
        print(f'  {slug}: {len(out_figs)} figures ({sum(1 for f in out_figs if f["downloaded"])} downloaded)')
    json.dump(chapters, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'-> {OUT} ({total} figures total)')


if __name__ == '__main__':
    main()
