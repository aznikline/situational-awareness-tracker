#!/usr/bin/env python3
"""Parse downloaded situational-awareness.ai HTML pages into clean markdown.
Usage: python3 html2md.py raw/ out/
"""
import os, re, sys
from html.parser import HTMLParser

IN_DIR, OUT_DIR = sys.argv[1], sys.argv[2]

SKIP = {'script','style','nav','noscript','svg','form','iframe','button'}

class EntryContentParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_entry = False
        self.div_depth = 0
        self.skip_depth = 0
        self.in_blockquote = 0
        self.in_pre = 0
        self.blocks = []          # (kind, text)
        self.cur = []             # current inline buffer
        self.cur_kind = None
        self.link_href = None
        self.link_open = False    # '[' emitted for current link
        # table state
        self.cur_row = None
        self.cur_cell = None      # (header: bool, buffer)
        self.table_rows = []

    # ---- helpers ----
    def _flush(self):
        text = ''.join(self.cur)
        text = text.strip()
        text = re.sub(r'\s+', ' ', text) if not self.in_pre else text
        if self.cur_kind == 'cell':
            if self.cur_cell:
                self.cur_cell[1].append(text)
            self.cur = []
            self.cur_kind = None
            return
        if text:
            self.blocks.append((self.cur_kind or 'p', text))
        self.cur = []
        self.cur_kind = None
        self.link_href = None
        self.link_open = False

    def _emit(self, text):
        if self.cur_kind is None:
            self.cur_kind = 'p'
        self.cur.append(text)

    # ---- handlers ----
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = a.get('class', '')

        if not self.in_entry:
            if tag == 'div' and 'entry-content' in cls.split():
                self.in_entry = True
                self.div_depth = 1
            return

        if tag in SKIP:
            self.skip_depth += 1
            return
        if self.skip_depth:
            return

        if tag == 'div':
            self.div_depth += 1
            if 'wp-block-group' in cls:
                self._flush()
            return
        if tag == 'a':
            self.link_href = a.get('href')
            self.link_open = False
            return
        if tag == 'br':
            self._emit('\n')
            return
        if tag == 'strong' or tag == 'b':
            self._emit('**')
            return
        if tag == 'em' or tag == 'i':
            self._emit('*')
            return
        if tag == 'code':
            self._emit('`')
            return
        if tag == 'sup':
            return

        if tag in ('h1','h2','h3','h4','h5','h6'):
            self._flush(); self.cur_kind = tag
        elif tag == 'p':
            self._flush(); self.cur_kind = 'p'
        elif tag == 'blockquote':
            self._flush(); self.in_blockquote += 1; self.cur_kind = 'blockquote'
        elif tag == 'li':
            self._flush(); self.cur_kind = 'li'
        elif tag == 'figcaption':
            self._flush(); self.cur_kind = 'figcaption'
        elif tag == 'table':
            self._flush(); self.table_rows = []
        elif tag == 'tr':
            self.cur_row = []
        elif tag in ('th','td'):
            self._flush()
            self.cur_cell = [tag == 'th', []]
        elif tag == 'hr':
            self._flush(); self.blocks.append(('hr', ''))
        elif tag == 'pre':
            self._flush(); self.in_pre += 1; self.cur_kind = 'pre'
        elif tag == 'img':
            alt = a.get('alt', '')
            if alt:
                self._emit(f'[{alt}]')

    def handle_endtag(self, tag):
        if not self.in_entry:
            return
        if tag in SKIP:
            if self.skip_depth:
                self.skip_depth -= 1
            return
        if self.skip_depth:
            return

        if tag == 'a':
            href = self.link_href
            if href and self.cur:
                self._emit(f']({href})')
            else:
                pass  # 空链接忽略
            self.link_href = None
            self.link_open = False
            return
        if tag == 'strong' or tag == 'b':
            self._emit('**')
            return
        if tag == 'em' or tag == 'i':
            self._emit('*')
            return
        if tag == 'code':
            self._emit('`')
            return
        if tag == 'sup':
            return
        if tag == 'div':
            self._flush()
            self.div_depth -= 1
            if self.div_depth == 0:
                self.in_entry = False
            return
        if tag in ('h1','h2','h3','h4','h5','h6','p','blockquote','figcaption'):
            self._flush()
            if tag == 'blockquote' and self.in_blockquote:
                self.in_blockquote -= 1
        elif tag == 'pre':
            self._flush(); self.in_pre = max(0, self.in_pre - 1)
        elif tag == 'li':
            self._flush()
        elif tag in ('th','td'):
            if self.cur_cell:
                self.cur_cell[1].append(''.join(self.cur))
                joined = ' '.join(''.join(self.cur_cell[1]).split())
                joined = joined.replace('**', '').replace('*', '')
                self.cur_cell[1] = [joined]
            if self.cur_row is not None:
                self.cur_row.append((''.join(self.cur_cell[1]) if self.cur_cell else '', self.cur_cell[0] if self.cur_cell else False))
            self.cur = []
            self.cur_kind = None
            self.cur_cell = None
        elif tag == 'tr':
            if self.cur_row is not None:
                self.table_rows.append(self.cur_row)
                self.cur_row = None
        elif tag == 'table':
            self._flush()
            if self.table_rows:
                # markdown 表格
                if not self.table_rows[0]:
                    self.table_rows.pop(0)
                md = ['\n']
                header = [c for c, _ in self.table_rows[0]]
                md.append('| ' + ' | '.join(header) + ' |')
                md.append('|' + '---|' * len(header))
                for row in self.table_rows[1:]:
                    cells = [c for c, _ in row]
                    cells += [''] * (len(header) - len(cells))
                    md.append('| ' + ' | '.join(cells[:len(header)]) + ' |')
                md.append('\n')
                self.blocks.append(('table', '\n'.join(md)))
                self.table_rows = []
            self.cur_row = None

    def handle_data(self, data):
        if not (self.in_entry and not self.skip_depth):
            return
        if self.cur_cell is not None:
            self.cur_cell[1].append(data)
        else:
            if self.link_href and not self.link_open:
                self._emit('[')
                self.link_open = True
            self._emit(data)


def render(blocks):
    out = []
    for kind, text in blocks:
        if kind == 'hr':
            out.append('\n---\n')
        elif kind.startswith('h') and kind[1:].isdigit():
            lvl = int(kind[1])
            out.append(f"\n{'#' * lvl} {text}\n")
        elif kind == 'li':
            out.append(f"- {text}")
        elif kind == 'blockquote':
            out.append(f"> {text}")
        elif kind == 'figcaption':
            out.append(f"*{text}*")
        elif kind == 'table':
            out.append(text)
        elif kind == 'pre':
            out.append(f"```\n{text}\n```")
        else:
            out.append(text)
    return '\n'.join(out)


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    files = sorted(f for f in os.listdir(IN_DIR) if f.endswith('.html'))
    for fn in files:
        html = open(os.path.join(IN_DIR, fn), encoding='utf-8').read()
        p = EntryContentParser()
        p.feed(html)
        md = render(p.blocks)
        md = re.sub(r'\n{3,}', '\n\n', md)
        out_path = os.path.join(OUT_DIR, fn.replace('.html', '.md'))
        open(out_path, 'w', encoding='utf-8').write(md)
        print(f"{fn} -> {out_path}  {len(md)} chars")

if __name__ == '__main__':
    main()
