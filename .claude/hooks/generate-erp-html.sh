#!/usr/bin/env bash
# generate-erp-html.sh — ERP / GrowthNow ドキュメント MD → HTML 変換（GitHub Pages 用）
#
#   入力: docs/erp/*.md
#   出力: docs/erp/{slug}.html   各ドキュメント
#         docs/erp/index.html    一覧ページ
#         docs/index.html        トップページにカード追記（冪等）
#
# generate-insights-analyses-html.sh の複製。共通化しなかったのは意図的で、
# docs/index.html を書き換えるスクリプトは 4 本あり、1 本の正規表現が別のカードを
# 巻き込んで消した実績があるため（2026-08-16、6 日間検知できず）。
# 動いている側に触れずに増やす方を選んだ。カード文言を変えるときは 4 本すべて確認する。
set -euo pipefail

ERP_DIR="docs/erp"
[[ -d "$ERP_DIR" ]] || { echo "No erp dir: ${ERP_DIR}" >&2; exit 1; }

REPO_BLOB="https://github.com/SAS-Sasao/cc-sier-organization/blob/main"

echo "Generating ERP docs HTML..."

python3 - "$ERP_DIR" "$REPO_BLOB" <<'PYEOF'
import sys, re, html as htmlmod
from pathlib import Path
from datetime import datetime

analyses_dir = Path(sys.argv[1])
repo_blob = sys.argv[2]
now = datetime.now().strftime("%Y-%m-%d %H:%M")

md_files = sorted(analyses_dir.glob("*.md"))
if not md_files:
    print("No analysis reports found.")
    sys.exit(1)

# ============================================================
# Markdown → HTML
# ============================================================

def esc(t):
    return htmlmod.escape(t, quote=False)

CUR_DIR = analyses_dir          # 変換中の MD が置かれているディレクトリ（parse_report が設定）
ERP_ROOT = analyses_dir.resolve()
REPO_ROOT = Path.cwd().resolve()


def fix_link(url, slugs):
    """レポート間リンクは .html へ、組織スコープへのリンクは GitHub blob へ向ける。"""
    if url.startswith(("http://", "https://", "#", "mailto:")):
        return url
    # 相対パスに .companies/ が含まれるものはリポジトリを直接見せる
    if ".companies/" in url:
        return f"{repo_blob}/.companies/" + url.split(".companies/", 1)[1]
    # ディレクトリをまたぐリンク（シリーズ ⇔ 上位文書）。docs/erp 配下の MD は
    # すべて HTML になるので、相対パスを保ったまま拡張子だけ替える。
    # 実測 2026-12-10: basics/ から ../open-questions.md へのリンクが
    # blob/main/open-questions.md（存在しない）になっていた。
    path, _, frag = url.partition('#')
    if path.endswith(".md") and "/" in path:
        tgt = (CUR_DIR / path).resolve()
        suffix = ('#' + frag) if frag else ''
        if tgt.is_relative_to(ERP_ROOT):
            return path[:-3] + ".html" + suffix
        if tgt.is_relative_to(REPO_ROOT):
            return f"{repo_blob}/{tgt.relative_to(REPO_ROOT).as_posix()}{suffix}"
    # 兄弟レポートへのリンク
    base = url.split("/")[-1]
    if base.endswith(".md") and base[:-3] in slugs:
        return base[:-3] + ".html"
    if url.endswith(".md"):
        return f"{repo_blob}/{url.lstrip('./')}"
    return url

def md_inline(text, slugs):
    """インライン記法。コードスパンを先に退避してから他を適用する。"""
    stash = []

    def keep(m):
        stash.append(m.group(1))
        return f"\x00{len(stash)-1}\x00"

    text = re.sub(r'`([^`]+)`', keep, text)
    text = esc(text)
    text = re.sub(r'\*\*\[([^\]]+)\]\(([^)]+)\)\*\*',
                  lambda m: f'<a href="{fix_link(m.group(2), slugs)}"><strong>{m.group(1)}</strong></a>', text)
    text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)',
                  lambda m: f'<a href="{fix_link(m.group(2), slugs)}">{m.group(1)}</a>', text)
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    text = re.sub(r'(?<![\w*])\*([^*\n]+)\*(?![\w*])', r'<em>\1</em>', text)
    for i, code in enumerate(stash):
        text = text.replace(f"\x00{i}\x00", f'<code>{esc(code)}</code>')
    return text

BADGE = {
    "✅":"b-ok", "🟢":"b-ok", "○":"b-info", "◎":"b-key",
    "🔴":"b-ng", "❌":"b-ng", "×":"b-ng",
    "🟡":"b-warn", "🔶":"b-warn", "⚠":"b-warn",
    "⚪":"b-mute", "⬜":"b-mute", "△":"b-mute", "☆":"b-mute", "—":"b-mute",
    "★":"b-info", "★★":"b-key",
}

def badge_cell(raw, rendered):
    """状態・優先度だけのセルをバッジにする。短いセルのみ対象（説明文は触らない）。"""
    t = raw.strip()
    if not t or len(t) > 6:
        return rendered
    key = t.split()[0] if " " in t else t
    cls = BADGE.get(t) or BADGE.get(key)
    if cls is None:
        return rendered
    return f'<span class="badge {cls}">{rendered}</span>'

def convert_table(rows, slugs):
    out = ['<div class="table-wrap"><table>']
    header_done = False
    for line in rows:
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if all(re.match(r'^[-:]+$', c) for c in cells if c):
            header_done = True
            continue
        if not header_done:
            out.append('<thead><tr>' + ''.join(f'<th>{md_inline(c, slugs)}</th>' for c in cells) + '</tr></thead><tbody>')
        else:
            out.append('<tr>' + ''.join(f'<td>{badge_cell(c, md_inline(c, slugs))}</td>' for c in cells) + '</tr>')
    if not header_done:
        out.append('<tbody>')
    out.append('</tbody></table></div>')
    return '\n'.join(out)

def convert_list(items, slugs):
    """字下げで入れ子にする。番号の列は原稿の最初の番号から始める（途中で切れても番号がずれない）。"""
    rows = [re.match(r'^(\s*)([-*]|(\d+)\.)\s+(.*)$', r) for r in items]
    rows = [(len(m.group(1)), m.group(3), m.group(4)) for m in rows]

    def block(k, indent):
        num = rows[k][1]
        tag = 'ol' if num else 'ul'
        start = f' start="{int(num)}"' if num and int(num) != 1 else ''
        out = [f'<{tag}{start}>']
        while k < len(rows) and rows[k][0] >= indent and bool(rows[k][1]) == bool(num):
            item = md_inline(rows[k][2], slugs)
            k += 1
            while k < len(rows) and rows[k][0] > indent:
                sub, k = block(k, rows[k][0])
                item += '\n' + sub
            out.append(f'<li>{item}</li>')
        out.append(f'</{tag}>')
        return '\n'.join(out), k

    parts, k = [], 0
    while k < len(rows):
        h, k = block(k, rows[k][0])
        parts.append(h)
    return '\n'.join(parts)

def md_to_html(body, slugs):
    """見出し・表・リスト・引用・コードブロック・段落を扱う。目次用に h2 を返す。"""
    lines = body.split('\n')
    out, buf, mode = [], [], None
    headings = []
    in_code, code_buf = False, []
    # 図（SVG / figure / style / script）は素通しする。
    # Markdown のインライン処理に通すと esc() でタグが文字列になり、図が出ない
    # （実測 2026-12-07: <svg> が &lt;svg となり図が壊れた）。
    in_raw, raw_buf, raw_end = False, [], None
    # '<!--' は図の再生成マーカーに使う。素通ししないと本文に文字列として出る。
    RAW_OPEN = {'<svg': '</svg>', '<figure': '</figure>',
                '<style': '</style>', '<script': '</script>',
                '<!--': '-->'}
    # <details> / <summary> / </details> は**その行だけ**素通しする。
    # ブロックごと素通しにすると中の Markdown（表・リスト）が変換されない。
    PASS_LINE = ('<details', '</details>', '<summary', '</summary>')

    def flush():
        nonlocal buf, mode
        if not buf:
            mode = None
            return
        if mode == 'table':
            out.append(convert_table(buf, slugs))
        elif mode == 'list':
            out.append(convert_list(buf, slugs))
        elif mode == 'quote':
            inner = ' '.join(re.sub(r'^>\s?', '', b) for b in buf)
            out.append(f'<blockquote>{md_inline(inner, slugs)}</blockquote>')
        elif mode == 'p':
            out.append(f'<p>{md_inline(" ".join(buf), slugs)}</p>')
        buf, mode = [], None

    for line in lines:
        stripped = line.strip()

        # --- 図ブロックの素通し（コードブロックより先に判定する）---
        if in_raw:
            raw_buf.append(line)
            if raw_end in line:
                out.append('\n'.join(raw_buf))
                if raw_end == '</svg>':
                    out.append('</div>')
                raw_buf, in_raw, raw_end = [], False, None
            continue
        # 並べ方の違う図の切り替え（tools/visual/erp_parts.py の switch が書く囲み）。ボタンは頁の JavaScript が付ける
        sw = None if in_code else re.match(r'^<!-- (?:fig-switch: (.+?)|(/fig-switch)) -->$', stripped)
        if sw:
            flush()
            names = '|'.join(n.strip() for n in (sw[1] or '').split('|'))
            out.append('</div>' if sw[2] else f'<div class="fig-switch" data-labels="{esc(names)}">')
            continue
        if not in_code and stripped.startswith(PASS_LINE):
            flush()
            out.append(line)
            continue
        if not in_code:
            opener = next((o for o in RAW_OPEN if stripped.startswith(o)), None)
            if opener is not None:
                flush()
                closer = RAW_OPEN[opener]
                # SVG は横スクロールできる箱に入れる。幅の広い図を画面幅に
                # 押し込むと、縮小されて文字が読めなくなるため（min-width と対で効く）
                if opener == '<svg':
                    # 本文の幅（1084）より横に長い図は、広い画面で本文より広く見せる（FIT_CSS の「広い画面」）
                    vb = re.search(r'viewBox="\S+ \S+ ([\d.]+) ', stripped)
                    wide = vb and 'class="fit"' in stripped and float(vb[1]) > 1084
                    out.append(f'<div class="fig wide" style="--vb:{vb[1]}">' if wide else '<div class="fig">')
                if closer in stripped:          # 1 行で閉じている
                    out.append(line)
                    if opener == '<svg':
                        out.append('</div>')
                else:
                    in_raw, raw_buf, raw_end = True, [line], closer
                continue

        if stripped.startswith('```'):
            if in_code:
                out.append('<pre><code>' + esc('\n'.join(code_buf)) + '</code></pre>')
                code_buf, in_code = [], False
            else:
                flush()
                in_code = True
            continue
        if in_code:
            code_buf.append(line)
            continue

        m = re.match(r'^(#{2,4})\s+(.+)$', stripped)
        if m:
            flush()
            level = len(m.group(1))
            text = md_inline(m.group(2), slugs)
            if level == 2:
                anchor = f'h{len(headings)}'
                headings.append((anchor, re.sub(r'<[^>]+>', '', text)))
                out.append(f'<h2 id="{anchor}">{text}</h2>')
            else:
                out.append(f'<h{level}>{text}</h{level}>')
            continue

        if re.match(r'^---+$', stripped):
            flush()
            out.append('<hr>')
            continue

        if not stripped:
            flush()
            continue

        if stripped.startswith('|') and stripped.endswith('|'):
            if mode != 'table':
                flush(); mode = 'table'
            buf.append(stripped)
            continue

        if stripped.startswith('>'):
            if mode != 'quote':
                flush(); mode = 'quote'
            buf.append(stripped)
            continue

        if re.match(r'^([-*]|\d+\.)\s+', stripped):
            if mode != 'list':
                flush(); mode = 'list'
            buf.append(line.rstrip())
            continue

        if mode != 'p':
            flush(); mode = 'p'
        buf.append(stripped)

    if in_raw and raw_buf:
        out.append('\n'.join(raw_buf))   # 閉じタグが無いまま終端 → そのまま出す
    if in_code and code_buf:
        out.append('<pre><code>' + esc('\n'.join(code_buf)) + '</code></pre>')
    flush()
    return '\n'.join(out), headings

# ============================================================
# メタ情報の抽出
# ============================================================

def parse_report(path, slugs):
    global CUR_DIR
    CUR_DIR = path.parent
    raw = path.read_text(encoding='utf-8')
    title_m = re.search(r'^#\s+(.+)$', raw, re.M)
    title = title_m.group(1).strip() if title_m else path.stem
    body = raw[title_m.end():] if title_m else raw

    meta = {}
    # 管理の表（「文書 ID」の行がある表）は、頁の頭にも末尾にも置ける
    tab = re.search(r'(?m)(?:^\|.*\n)*^\| 文書 ID \|.*\n(?:^\|.*\n?)*', body)
    for k, v in re.findall(r'^\|\s*([^|]+?)\s*\|\s*(.+?)\s*\|$', tab[0] if tab else body, re.M):
        key = k.strip()
        if key in ('ドキュメント種別', '作成日', '作成者', 'ステータス', '対象期間', '母数', '精読', '対象', '依頼', '目的',
                   '文書 ID', '領域', '段階', '成果物'):
            meta.setdefault(key, re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', re.sub(r'\*\*|`', '', v.strip())))

    content, headings = md_to_html(body, slugs)
    return {
        'slug': path.stem,
        'title': title,
        'meta': meta,
        'content': content,
        'headings': headings,
        # 読む字だけを数える（図の中身・コメント・リンクの行き先・記法を除く）
        'chars': len(re.sub(r'(?s)<svg.*?</svg>|<!--.*?-->|\]\([^)]*\)|[\s*`|\-\[\]#]', '', raw)),
    }

STYLE = """
/* ---- パレット（ダーク既定 / ライト上書き）。2026-12-18 B 案「業務アプリ」: 藍の帯・データグリッド・緑と藍 ---- */
:root{
  --bg:#0f1317; --bg2:#161b21; --bg3:#1d232b; --bg4:#252d37;
  --text:#e2e7ee; --muted:#a1acb9; --border:#2b3440; --border2:#3d4857;
  --accent:#4cc09a; --accent2:#7fb0e6; --code:#e9c27a;
  --ok:#4cc09a; --warn:#e8a64a; --ng:#f17c70; --info:#6fb0e0;
  --band:#13263d; --bandtext:#e7eef7; --bandmuted:#a9bbd0;
}
@media (prefers-color-scheme: light){
  :root{
    --bg:#eef1f4; --bg2:#ffffff; --bg3:#f5f7f9; --bg4:#e9edf2;
    --text:#17202c; --muted:#545e6d; --border:#dfe4ea; --border2:#bcc5d0;
    --accent:#14694e; --accent2:#22507f; --code:#8a4b08;
    --ok:#14694e; --warn:#894e09; --ng:#a63225; --info:#22679a;
    --band:#1b3553; --bandtext:#f2f6fb; --bandmuted:#bccbdd;
  }
}
*{box-sizing:border-box;}
body{
  margin:0; color:var(--text); background:var(--bg); line-height:1.75; font-size:14.5px;
  font-family:"BIZ UDPGothic","Hiragino Sans","Noto Sans JP",sans-serif;
  font-feature-settings:"palt" 1; font-variant-numeric:tabular-nums;
}
.wrap{
  max-width:1180px; margin:0 auto; padding:0 32px 56px; min-height:100vh;
  background:var(--bg2); border-left:1px solid var(--border); border-right:1px solid var(--border);
}
a{color:var(--accent);text-decoration:none;}
a:hover{text-decoration:underline;}
a:focus-visible,button:focus-visible,summary:focus-visible{outline:2px solid var(--accent);outline-offset:2px;}

/* ---- 上の帯: 固定のバー（目次ボタン + パンくず）と、題名・メタ情報 ---- */
.topbar{
  position:sticky; top:0; z-index:20; display:flex; align-items:center; gap:14px;
  margin:0 -32px; padding:8px 32px; background:var(--band); color:var(--bandtext);
  border-bottom:1px solid color-mix(in srgb,var(--bandtext) 14%,transparent);
}
.crumb{font-size:12px;color:var(--bandmuted);min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;}
.crumb a{color:var(--bandtext);}
.toc-btn{
  flex:0 0 auto; display:inline-flex; align-items:center; gap:7px; cursor:pointer;
  background:transparent; color:var(--bandtext); font:inherit; font-size:12.5px; font-weight:700;
  border:1px solid color-mix(in srgb,var(--bandtext) 40%,transparent); border-radius:4px; padding:4px 10px;
}
.toc-btn:hover{background:color-mix(in srgb,var(--bandtext) 12%,transparent);}
.toc-btn svg{display:block;}
.band{margin:0 -32px 28px; padding:14px 32px 16px; background:var(--band); color:var(--bandtext);}
.band h1{font-size:24px;line-height:1.45;margin:0;font-weight:700;color:var(--bandtext);}
.metabar{display:flex;flex-wrap:wrap;gap:2px 22px;margin-top:8px;}
.tag{font-size:12px;color:var(--bandmuted);}

/* ---- 目次（ハンバーガーで開く引き出し）---- */
.toc{
  position:fixed; top:0; bottom:0; left:0; z-index:40; width:min(340px,88vw);
  overflow:auto; padding:16px 18px 28px; background:var(--bg2); border-right:1px solid var(--border2);
  transform:translateX(-100%); visibility:hidden; transition:transform .2s ease, visibility 0s linear .2s;
}
.toc.open{transform:none; visibility:visible; transition:transform .2s ease;}
.toc-head{display:flex;align-items:center;justify-content:space-between;margin-bottom:10px;}
.toc-title{font-weight:700;font-size:13px;color:var(--muted);}
.toc-close{background:none;border:1px solid var(--border2);border-radius:4px;color:var(--text);font:inherit;font-size:12px;padding:2px 9px;cursor:pointer;}
.toc ol{list-style:none;margin:0;padding:0;font-size:13.5px;}
.toc li{margin:0;}
.toc a{display:block;padding:7px 10px;border-radius:4px;color:var(--text);line-height:1.5;}
.toc a:hover{background:var(--bg3);text-decoration:none;}
.toc a[aria-current="true"]{background:color-mix(in srgb,var(--accent) 12%,transparent);color:var(--accent);font-weight:700;}
.toc-shade{position:fixed;inset:0;z-index:39;background:rgba(8,12,18,.42);opacity:0;visibility:hidden;transition:opacity .2s, visibility 0s linear .2s;}
.toc-shade.open{opacity:1;visibility:visible;transition:opacity .2s;}
@media (prefers-reduced-motion: reduce){ .toc,.toc.open,.toc-shade,.toc-shade.open{transition:none;} }

/* ---- 見出し・本文 ---- */
h1{font-size:24px;line-height:1.45;}
h2{font-size:19px;margin:44px 0 12px;padding-bottom:8px;border-bottom:1px solid var(--border2);scroll-margin-top:56px;}
h3{font-size:15.5px;margin:28px 0 8px;scroll-margin-top:56px;}
h4{font-size:14px;margin:20px 0 6px;color:var(--muted);}
p{margin:10px 0;}
ul,ol{padding-left:24px;margin:10px 0;}
li{margin:5px 0;}
hr{border:0;border-top:1px solid var(--border);margin:32px 0;}
strong{font-weight:700;}

/* ---- コード ---- */
code{
  font-family:"BIZ UDGothic",ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.88em;
  background:var(--bg4);color:var(--code);padding:1px 5px;border-radius:3px;word-break:break-all;
}
pre{background:var(--bg3);border:1px solid var(--border);border-radius:4px;padding:12px 14px;overflow-x:auto;}
pre code{background:none;padding:0;color:var(--text);font-size:12.5px;line-height:1.7;}

/* ---- 注記 ---- */
blockquote{
  margin:16px 0;padding:10px 14px;color:var(--text);
  background:color-mix(in srgb,var(--info) 8%,var(--bg2));
  border:1px solid color-mix(in srgb,var(--info) 35%,var(--border));border-radius:4px;
}
blockquote p{margin:4px 0;}

/* ---- テーブル（データグリッド）---- */
.table-wrap{margin:16px 0;overflow-x:auto;-webkit-overflow-scrolling:touch;border:1px solid var(--border2);border-radius:4px;}
table{border-collapse:collapse;width:100%;font-size:13px;min-width:520px;}
thead th{
  background:var(--bg4);text-align:left;font-weight:700;font-size:12.5px;color:var(--muted);
  padding:7px 10px;border-bottom:1px solid var(--border2);white-space:nowrap;
}
tbody td{padding:7px 10px;text-align:left;vertical-align:top;border-bottom:1px solid var(--border);}
tbody tr:last-child td{border-bottom:0;}
tbody tr:nth-child(even){background:var(--bg3);}
tbody tr:hover{background:color-mix(in srgb,var(--accent) 7%,transparent);}
tbody td:first-child{font-weight:700;min-width:6em;}

/* ---- バッジ（状態・優先度）---- */
.badge{display:inline-block;font-size:11.5px;font-weight:700;line-height:1.7;padding:0 7px;border-radius:3px;white-space:nowrap;}
.b-ok{color:var(--ok);background:color-mix(in srgb,var(--ok) 15%,transparent);}
.b-ng{color:var(--ng);background:color-mix(in srgb,var(--ng) 15%,transparent);}
.b-warn{color:var(--warn);background:color-mix(in srgb,var(--warn) 15%,transparent);}
.b-info{color:var(--info);background:color-mix(in srgb,var(--info) 15%,transparent);}
.b-key{color:var(--accent2);background:color-mix(in srgb,var(--accent2) 15%,transparent);}
.b-mute{color:var(--muted);background:var(--bg4);}

/* ---- 図（影は CSS で消す。SVG の filter 属性は CSS で上書きできる）---- */
svg{height:auto;}
svg [filter]{filter:none !important;}
.fig{
  position:relative;margin:20px 0;padding:14px;background:var(--bg3);
  border:1px solid var(--border);border-radius:4px;overflow-x:auto;-webkit-overflow-scrolling:touch;
}
.fig>svg{display:block;margin:0 auto;}
.wrap > svg, p > svg{display:block;margin:20px auto;padding:14px;background:var(--bg3);border:1px solid var(--border);border-radius:4px;}
figure{margin:20px 0;}
figcaption{font-size:12px;color:var(--muted);margin-top:6px;}
.fig-zoom{
  position:absolute;top:8px;right:10px;z-index:3;cursor:pointer;font-family:inherit;
  background:var(--bg2);border:1px solid var(--border2);color:var(--muted);
  border-radius:4px;padding:3px 10px;font-size:11.5px;font-weight:700;
}
.fig-zoom:hover{border-color:var(--accent);color:var(--accent);}
#figOverlay{position:fixed;inset:0;z-index:9999;display:none;background:var(--bg);overflow:auto;padding:56px 20px 20px;}
#figOverlay.on{display:block;}
#figOverlay svg{display:block;margin:0 auto;height:auto;width:var(--zw,160%);max-width:none !important;min-width:0 !important;}
#figBar{
  position:fixed;top:0;left:0;right:0;height:46px;z-index:10000;display:none;
  align-items:center;gap:10px;padding:0 18px;background:var(--band);color:var(--bandtext);
}
#figBar.on{display:flex;}
#figBar button{
  background:transparent;border:1px solid color-mix(in srgb,var(--bandtext) 40%,transparent);color:var(--bandtext);
  border-radius:4px;padding:4px 12px;font-size:12.5px;font-weight:700;cursor:pointer;font-family:inherit;
}
#figBar button:hover{background:color-mix(in srgb,var(--bandtext) 12%,transparent);}
#figBar .sp{flex:1;}
#figBar .hint{font-size:11.5px;color:var(--bandmuted);}
#figPct{font-size:12px;font-weight:700;min-width:46px;text-align:center;}

/* ---- 折りたたみ（詳細補足）---- */
details{margin:14px 0;border:1px solid var(--border);border-radius:4px;}
details>summary{cursor:pointer;list-style:none;padding:9px 12px;font-weight:700;font-size:13px;}
details>summary::-webkit-details-marker{display:none;}
details>summary::before{content:"▸ ";color:var(--muted);}
details[open]>summary::before{content:"▾ ";}
details[open]>summary{border-bottom:1px solid var(--border);}
details>*:not(summary){margin-left:12px;margin-right:12px;}
details>*:last-child{margin-bottom:12px;}

/* ---- 一覧カード ---- */
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:12px;margin-top:16px;}
.card{
  display:block;background:var(--bg2);border:1px solid var(--border2);border-top:3px solid var(--accent);
  border-radius:4px;padding:14px 16px;color:var(--text);
}
.card:hover{border-color:var(--accent);text-decoration:none;}
.card-title{font-size:14.5px;font-weight:700;line-height:1.55;margin-bottom:8px;}
.card-meta{font-size:11.8px;color:var(--muted);}
.cid{display:inline-block;font-size:11.5px;font-weight:700;--c:var(--accent2);color:var(--c);
  background:color-mix(in srgb,var(--c) 14%,var(--bg2));border-radius:3px;padding:0 6px;margin-right:8px;vertical-align:1px;}
/* 2026-12-17 オーナー指示: ID の種類で色を分ける（PM 橙 / AR 青 / AI 紫 / LB 緑 / 成果物 灰） */
.card.k-pm{border-top-color:var(--warn);} .card.k-ar{border-top-color:var(--info);} .card.k-ai{border-top-color:var(--accent2);}
.cid.pm{--c:var(--warn);} .cid.ar{--c:var(--info);} .cid.ai{--c:var(--accent2);} .cid.lb{--c:var(--ok);} .cid.dl{--c:var(--muted);}
.ctags{display:flex;flex-wrap:wrap;gap:5px;margin:0 0 8px;}
.ctag{font-size:11px;border-radius:3px;padding:0 7px;color:var(--muted);background:var(--bg4);}
.ctag.dom{color:var(--accent);background:color-mix(in srgb,var(--accent) 12%,transparent);}
.ctag.del{color:var(--ok);background:color-mix(in srgb,var(--ok) 12%,transparent);}
.ctag.st{font-weight:700;}
.sec-h{margin:40px 0 4px;font-size:18px;padding-bottom:6px;border-bottom:1px solid var(--border2);}
.sec-h.sub{margin-top:26px;font-size:15px;border-bottom-style:dashed;}
.sec-d{margin:6px 0 0;font-size:13px;color:var(--muted);}
.sec-links{font-size:13px;color:var(--muted);margin-top:12px;}
.card.dl{border-top-color:var(--border2);padding:12px 14px;}
.card.nolink{cursor:default;border-style:dashed;}
.card.nolink:hover{border-color:var(--border2);}
a.ctag:hover{color:var(--accent);text-decoration:none;}
.card.dl .card-title{font-size:13.5px;margin-bottom:6px;}
.legend{background:var(--bg3);border:1px solid var(--border2);border-radius:4px;padding:10px 14px;margin:18px 0 6px;font-size:13px;}
.legend summary{cursor:pointer;font-weight:700;color:var(--text);}
.legend table{margin:10px 0;font-size:12.5px;}
.updated{margin-top:44px;font-size:12px;color:var(--muted);}

@media(max-width:720px){
  .wrap{padding:0 16px 40px;border:0;}
  .topbar,.band{margin-left:-16px;margin-right:-16px;padding-left:16px;padding-right:16px;}
  .band h1{font-size:20px;}
}

/* ---- 広い画面: 白い紙を画面に合わせて広げる。文章と表は今までの幅のまま、紙の中央に置く ----
   紙は 1180（文章 1114 + 左右 32 + 線 2）から 1780 まで。--side は文章の左右の余白、--edge は横長の図の左右の余白。
   図の無い頁も同じ幅にする（頁を移っても枠が動かない）。1536 より狭い画面は、図の大きさが幅で決まるので余白を詰める */
@media screen and (min-width:1367px){
  .wrap{--sheet:min(100vw - 96px,1780px);--edge:32px;--side:calc((var(--sheet) - 1116px)/2);max-width:var(--sheet);padding-left:var(--side);padding-right:var(--side);}
  .topbar,.band{margin-left:calc(-1*var(--side));margin-right:calc(-1*var(--side));padding-left:var(--side);padding-right:var(--side);}
}
@media screen and (min-width:1367px) and (max-width:1535.98px){
  .wrap{--sheet:calc(100vw - 40px);--edge:8px;}
}

/* ---- 印刷 ---- */
@media print{
  body{background:#fff;}
  .wrap{border:0;max-width:none;margin:0;padding:0;}
  .topbar,.toc,.toc-shade,.fig-zoom,#figOverlay,#figBar{display:none !important;}
  .band{background:none;color:#000;margin:0 0 20px;padding:0;} .band h1,.tag{color:#000;}
  .fig{overflow:visible;} .fig>svg{min-width:0 !important;}
  h2{break-after:avoid;} table,pre,blockquote,svg{break-inside:avoid;}
  details::details-content{content-visibility:visible;block-size:auto;}   /* 閉じたまま刷っても、中身が紙に出る */
}
"""

# ============================================================
# シリーズ（サブディレクトリ）
#   docs/erp/{series}/*.md を 1 つのまとまりとして扱い、
#   docs/erp/index.html にシリーズカードを出す。
#   学習資料のように本数が増えるものを、設計文書と同じ一覧に混ぜないため。
# ============================================================
SERIES = {
    "basics": ("ERP 入門", "初学者向け。GrowthNow を作る立場から必要な範囲に絞った ERP の学習資料。"),
    "architecture": ("アーキテクチャ", "GrowthNow をどう作るか。全体図・製品構成・システム構成・クラウド配置。"),
    "implementation": ("インプリメント設計（サブ）", "開発の仕組みを、ツール（Claude Code・GitHub・AWS）と内容ごとに分けた設計。親はシステムインプリメント設計。"),
}


def build_page(r, crumb):
    sw = 'class="fig-switch"' in r['content']
    fit = re.search(r'<svg\b[^>]* class="fit"', r['content'])
    alone = re.sub(r'<div class="fig-switch".*?</div>\s*</div>', '', r['content'], flags=re.S)      # 切り替えの図は、ボタンの段に「拡大」が出る
    room = re.search(r'<svg viewBox="0 0 [^"]*" class="fit"', alone)
    toc = ''
    if len(r['headings']) >= 3:
        items = ''.join(f'<li><a href="#{a}">{t}</a></li>' for a, t in r['headings'])
        toc = (f'<nav class="toc" id="toc" aria-label="目次"><div class="toc-head"><span class="toc-title">目次</span>'
               f'<button type="button" class="toc-close" aria-label="目次を閉じる">閉じる</button></div><ol>{items}</ol></nav>'
               f'<div class="toc-shade" hidden></div>')
    tags = ''.join(f'<span class="tag">{esc(k)}: {esc(v)}</span>'
                   for k, v in r['meta'].items()
                   if k in ('文書 ID', '領域', '段階', '成果物', '作成日', 'ドキュメント種別', 'ステータス', '対象期間'))
    return f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(r['title'])} | ERP / GrowthNow</title>
<style>{STYLE}{SWITCH_CSS if sw else ""}{FIT_CSS if fit else ""}{ROOM_CSS if room else ""}</style>{SWITCH_ON if sw else ""}
</head>
<body>
<div class="wrap">
  <div class="topbar">{TOC_BTN if toc else ''}<div class="crumb">{crumb}</div></div>
  <header class="band">
    <h1>{esc(r['title'])}</h1>
    <div class="metabar">{tags}</div>
  </header>
  {toc}
  {r['content']}
  <p class="updated">生成: {now}</p>
</div>
{ZOOM_JS}{SWITCH_JS if sw else ''}
{TOC_JS if toc else ''}
</body>
</html>
"""


def card_tags(m):
    """文書 ID・領域・段階・成果物のチップ（2026-12-16 の ID・タグ付け）。"""
    o = []
    if m.get('領域'):
        o.append(f'<span class="ctag dom">{esc(m["領域"])}</span>')
    if m.get('段階'):
        o.append(f'<span class="ctag">{esc(m["段階"])}</span>')
    if m.get('成果物') and not m['成果物'].startswith('—'):
        o.append(f'<span class="ctag del">成果物 {esc(m["成果物"])}</span>')
    return f'<div class="ctags">{"".join(o)}</div>' if o else ''


def cid_kind(doc_id):
    """文書 ID の頭 2 文字から色の種類（.cid.pm など）を返す。"""
    return {'PM': 'pm', 'AR': 'ar', 'AI': 'ai', 'LB': 'lb'}.get(doc_id[:2], '')


def build_cards(reports, href_prefix=""):
    out = []
    for r in reports:
        m = r['meta']
        bits = [b for b in (m.get('作成日'), m.get('ドキュメント種別'), f"{r['chars']:,} 字") if b]
        did = f'<span class="cid {cid_kind(m["文書 ID"])}">{esc(m["文書 ID"])}</span>' if m.get('文書 ID') else ''
        kind = f" k-{cid_kind(m['文書 ID'])}" if cid_kind(m.get('文書 ID', '')) else ''
        out.append(f"""    <a href="{href_prefix}./{r['slug']}.html" class="card{kind}">
      <div class="card-title">{did}{esc(r['title'])}</div>
      {card_tags(m)}
      <div class="card-meta">{esc(' ・ '.join(bits))}</div>
    </a>""")
    return out


# ---- 目次（ハンバーガーで開く引き出し。2026-12-18 オーナー指示）----
TOC_BTN = ('<button type="button" class="toc-btn" aria-controls="toc" aria-expanded="false">'
           '<svg width="16" height="12" viewBox="0 0 16 12" aria-hidden="true"><path d="M0 1h16M0 6h16M0 11h16" '
           'stroke="currentColor" stroke-width="1.8"/></svg>目次</button>')
TOC_JS = """
<script>
(function(){
  var btn = document.querySelector('.toc-btn'), toc = document.getElementById('toc'),
      shade = document.querySelector('.toc-shade');
  if(!btn || !toc) return;
  function setOpen(on){
    toc.classList.toggle('open', on); shade.hidden = false; shade.classList.toggle('open', on);
    btn.setAttribute('aria-expanded', on ? 'true' : 'false');
    if(on){ var cur = toc.querySelector('a[aria-current="true"]') || toc.querySelector('a'); if(cur) cur.focus(); }
    else { btn.focus(); }
  }
  btn.addEventListener('click', function(){ setOpen(!toc.classList.contains('open')); });
  toc.querySelector('.toc-close').addEventListener('click', function(){ setOpen(false); });
  shade.addEventListener('click', function(){ setOpen(false); });
  toc.addEventListener('click', function(e){ if(e.target.closest('a')){ toc.classList.remove('open'); shade.classList.remove('open'); btn.setAttribute('aria-expanded','false'); } });
  document.addEventListener('keydown', function(e){ if(e.key === 'Escape' && toc.classList.contains('open')) setOpen(false); });
  // いま読んでいる章を目次で示す
  var links = Array.prototype.slice.call(toc.querySelectorAll('a[href^="#"]'));
  var heads = links.map(function(a){ return document.getElementById(decodeURIComponent(a.getAttribute('href').slice(1))); });
  function mark(){
    var y = 80, idx = 0;
    heads.forEach(function(h, i){ if(h && h.getBoundingClientRect().top <= y) idx = i; });
    links.forEach(function(a, i){ if(i === idx) a.setAttribute('aria-current','true'); else a.removeAttribute('aria-current'); });
  }
  window.addEventListener('scroll', mark, {passive:true}); mark();
})();
</script>
"""

# ---- 上位のドキュメント ----
ZOOM_JS = """
<div id="figBar">
  <button type="button" data-z="-">− 縮小</button>
  <button type="button" data-z="+">＋ 拡大</button>
  <button type="button" data-z="1">等倍</button>
  <span id="figPct">100%</span>
  <span class="sp"></span>
  <span class="hint">Esc または背景クリックで閉じる</span>
  <button type="button" id="figClose">閉じる</button>
</div>
<div id="figOverlay"></div>
<script>
(function(){
  var ov = document.getElementById('figOverlay'),
      bar = document.getElementById('figBar'), z = 100, vb = 1084,
      pct = document.getElementById('figPct');
  // 100% は、幅 1084 の図を画面の幅いっぱいに出したときの字の大きさ。横長の図も同じ字の大きさで開く（はみ出す分は送って見る）。
  // 狭い画面では図の 1 目盛りを 1.2px より小さくしない。いちばん縮めると、図の全体が画面の幅に入る
  function apply(){
    var room = ov.clientWidth - 40, base = vb * Math.max(room / 1084, 1.2);
    z = Math.max(Math.min(z, 400), Math.min(40, Math.floor(100 * room / base)));
    ov.style.setProperty('--zw', base * z / 100 + 'px'); if(pct) pct.textContent = z + '%';
  }
  function open(svg){
    ov.innerHTML = ''; z = 100; vb = svg.viewBox.baseVal.width || 1084;
    var c = svg.cloneNode(true);
    c.removeAttribute('style');
    ov.appendChild(c);
    ov.classList.add('on'); bar.classList.add('on');
    document.body.style.overflow = 'hidden';
    apply();
  }
  function close(){
    ov.classList.remove('on'); bar.classList.remove('on');
    ov.innerHTML = ''; document.body.style.overflow = '';
  }
  // 各図に拡大ボタンを付ける
  document.querySelectorAll('.fig').forEach(function(f){
    var svg = f.querySelector('svg'); if(!svg) return;
    var b = document.createElement('button');
    b.type = 'button'; b.className = 'fig-zoom'; b.textContent = '⤢ 拡大';
    b.addEventListener('click', function(e){ e.stopPropagation(); open(svg); });
    f.appendChild(b);
    svg.style.cursor = 'zoom-in';
    svg.addEventListener('click', function(){ open(svg); });
  });
  bar.addEventListener('click', function(e){
    var t = e.target.closest('button'); if(!t) return;
    if(t.id === 'figClose'){ close(); return; }
    var d = t.getAttribute('data-z');
    if(d === '+') z += 15;
    else if(d === '-') z -= 15;
    else z = 100;
    apply();
  });
  ov.addEventListener('click', function(e){ if(e.target === ov) close(); });
  document.addEventListener('keydown', function(e){
    if(e.key === 'Escape') close();
    if(!ov.classList.contains('on')) return;
    if(e.key === '+' || e.key === '='){ z += 15; apply(); }
    if(e.key === '-'){ z -= 15; apply(); }
  });
  window.addEventListener('resize', function(){ if(ov.classList.contains('on')) apply(); });
})();
</script>
"""

# ---- 低い画面では図の全体が入るまで縮める（図に class="fit" があるとき。この部品を使う頁にだけ入れる）----
# 画面の高さから引く物: 上の帯 49 + 枠 30 + 上下のすき間 10。切り替えのボタンが付く図は、さらに 28。
# 縮めすぎると読めないので 400px で止める。狭い画面（横に送って見る）・低い画面・印刷・拡大の画面では効かせない。
# ブラウザの倍率を上げると表示域がその分狭く低くなる。縮めたままだと字が大きくならないので、幅 1125・高さ 560 を切ったら縮めるのをやめる
FIT_CSS = """
@media screen and (min-width:1125px) and (min-height:560px){
  .fig>svg.fit{--used:89px;max-height:max(400px,calc(100vh - var(--used)));max-height:max(400px,calc(100dvh - var(--used)));}
  .fig-switch>.fig>svg.fit{--used:117px;}
}
/* 縮めない画面（スマートフォン・低い画面・倍率を上げたとき）: 横長の図も字を小さくせず、横に送って見る。
   全体を 1 枚で見せる図（data-small。字が小さい例外）は、幅 641 以上では本文の幅のまま */
@media screen and (max-width:1124.98px), screen and (max-height:559.98px){
  .fig.wide>svg.fit:not([data-small]){min-width:calc(var(--vb)*1px) !important;max-width:calc(var(--vb)*1px) !important;}
}
/* スマートフォン: どのみち横に送って見るので、全体を 1 枚で見せる図も字を縮めない */
@media screen and (max-width:640px){
  .fig.wide>svg.fit[data-small]{min-width:calc(var(--vb)*1px) !important;max-width:calc(var(--vb)*1px) !important;}
}
/* 広い画面: 広げた白い紙（STYLE の --side・--edge）を、横長の図だけが使う */
@media screen and (min-width:1367px){
  .wrap>.fig.wide,.wrap>.fig-switch:has(>.fig.wide){margin-left:calc(var(--edge) - var(--side));margin-right:calc(var(--edge) - var(--side));}
  .fig.wide>svg.fit{max-width:calc(var(--vb)*1px) !important;}
}
"""

# ---- 上に余白の無い図（viewBox が 0 から始まる）では、狭い画面のときだけ「拡大」のボタンの段を空ける ----
# 横に送って見るので、図の上の端の字がボタンの下に来る。広い画面では右の端を空けて描いてあるので要らない
ROOM_CSS = """
@media screen and (max-width:1124px){.fig:not(.fig-switch>.fig):has(>svg.fit[viewBox^="0 0 "]){padding-top:44px;}}
"""

# ---- 並べ方の違う図の切り替え（この部品を使う頁にだけ入れる）----
SWITCH_CSS = """
/* 図の切り替え。ボタンが動くとき（.js）だけ、2 つ目からを隠す。JavaScript が無いときと印刷では、縦に並べて全部を見せる */
.fig-switch{position:relative;margin:20px 0;}
.fig-switch>.fig{position:static;margin:0;}
/* 「拡大」はボタンの段の右端に置く。図の枠の中に置くと、狭い画面で図の字を隠す */
.fig-switch>.fig>.fig-zoom{top:0;right:0;line-height:16px;}
.js .fig-switch>.fig~.fig{display:none;}
html:not(.js) .fig-switch>.fig~.fig{margin-top:20px;}
.fig-switch>.fig.off{display:none;}
.js .fig-switch>.fig.on{display:block;}
.fig-tabs{display:flex;margin-bottom:4px;}
.fig-tabs button{
  cursor:pointer;font-family:inherit;font-size:11.5px;font-weight:700;line-height:16px;padding:3px 12px;
  background:var(--bg2);border:1px solid var(--border2);color:var(--muted);
}
.fig-tabs button:first-child{border-radius:4px 0 0 4px;}
.fig-tabs button:last-child{border-radius:0 4px 4px 0;}
.fig-tabs button+button{border-left:0;}
.fig-tabs button:hover{color:var(--accent);}
.fig-tabs button[aria-pressed="true"]{background:color-mix(in srgb,var(--accent) 14%,var(--bg2));color:var(--accent);}
@media print{
  .fig-tabs{display:none;}
  .fig-switch>.fig{display:block !important;} .fig-switch>.fig~.fig{margin-top:20px;}
}
"""
SWITCH_ON = "<script>document.documentElement.classList.add('js')</script>"        # 頭で印を付け、開いた直後に 2 枚が見えるちらつきを防ぐ
SWITCH_JS = """
<script>
(function(){
  // 並べ方の切り替え。見えている図の拡大ボタンだけが押せるので、拡大はいま見えている方を開く
  document.querySelectorAll('.fig-switch').forEach(function(w){
    var figs = [].slice.call(w.children).filter(function(c){ return c.classList.contains('fig'); }),
        tabs = document.createElement('div');
    tabs.className = 'fig-tabs';
    tabs.setAttribute('role', 'group'); tabs.setAttribute('aria-label', '図の切り替え');
    function show(k){
      figs.forEach(function(f, i){ f.classList.toggle('on', i === k); f.classList.toggle('off', i !== k); });
      [].forEach.call(tabs.children, function(b, i){ b.setAttribute('aria-pressed', i === k ? 'true' : 'false'); });
    }
    w.getAttribute('data-labels').split('|').forEach(function(name, i){
      var b = document.createElement('button');
      b.type = 'button'; b.textContent = name;
      b.addEventListener('click', function(){ show(i); });
      tabs.appendChild(b);
    });
    w.insertBefore(tabs, w.firstChild);
    show(0);
  });
})();
</script>
"""

slugs = {p.stem for p in md_files}
reports = [parse_report(p, slugs) for p in md_files]
reports.sort(key=lambda r: r['meta'].get('作成日', ''), reverse=True)

TOP_CRUMB = '<a href="../index.html">トップ</a> › <a href="./index.html">ERP / GrowthNow</a>'
for r in reports:
    (analyses_dir / f"{r['slug']}.html").write_text(build_page(r, TOP_CRUMB), encoding='utf-8')

# ---- シリーズ ----
series_cards, series_count = [], 0
series_docs = {}
for sdir, (stitle, sdesc) in SERIES.items():
    d = analyses_dir / sdir
    if not d.is_dir():
        continue
    smds = sorted(d.glob("*.md"))
    if not smds:
        continue
    sslugs = {q.stem for q in smds}
    sreports = [parse_report(q, sslugs) for q in smds]        # ファイル名順＝学習順
    # 2026-12-16: 欠番（統合して移設先の案内だけ残した文書）はページだけ作り、一覧・件数には出さない
    retired = [r for r in sreports if '欠番' in r['meta'].get('文書 ID', '')]
    crumb = ('<a href="../../index.html">トップ</a> › '
             f'<a href="../index.html">ERP / GrowthNow</a> › <a href="./index.html">{stitle}</a>')
    for r in sreports:
        (d / f"{r['slug']}.html").write_text(build_page(r, crumb), encoding='utf-8')
    sreports = [r for r in sreports if r not in retired]
    sidx = f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{stitle} | ERP / GrowthNow</title>
<style>{STYLE}</style>
</head>
<body>
<div class="wrap">
  <div class="topbar"><div class="crumb"><a href="../../index.html">トップ</a> › <a href="../index.html">ERP / GrowthNow</a> › {stitle}</div></div>
  <header class="band"><h1>{stitle}</h1></header>
  <p>{sdesc}</p>
  <div class="grid">
{chr(10).join(build_cards(sreports))}
  </div>
  <p class="updated">{len(sreports)} 本 — 生成: {now}</p>
</div>
</body>
</html>
"""
    (d / "index.html").write_text(sidx, encoding='utf-8')
    series_count += len(sreports)
    series_docs[sdir] = sreports
    series_cards.append(f"""    <a href="./{sdir}/index.html" class="card" style="border-top-color:var(--ok);">
      <div class="card-title">{esc(stitle)}（{len(sreports)} 本）</div>
      <div class="card-meta">{esc(sdesc)}</div>
    </a>""")
    print(f"  series {sdir}: {len(sreports)} docs")

# ---- 一覧ページ ----
# 2026-12-16: 段階で区切る（事前整理 / 要件定義から / 常に使う / 学習）。
# 文書は冒頭の表の「段階」で振り分け、要件定義から作る成果物は成果物一覧（PM-03）の
# <!-- deliverables:rd --> <!-- deliverables:bd --> の表から、文書が無いものもカードにする。
all_docs = [(r, "") for r in reports] + [(r, f"{sd}/") for sd, rs in series_docs.items() for r in rs]

def did_key(r):
    i = r['meta'].get('文書 ID', 'ZZ-99')
    order = {'PM': 0, 'AR': 1, 'AI': 2, 'LB': 3}
    return (order.get(i[:2], 9), i)

def build_cards_any(items):
    out = []
    for r, pre in items:
        c = build_cards([r])[0]
        out.append(c.replace('href="./', f'href="./{pre}', 1))
    return out

KNOWN_STAGES = {'事前整理', '要件定義', '概要設計', '常設'}
for r, _ in all_docs:
    st = r['meta'].get('段階')
    if st not in KNOWN_STAGES:
        print(f"  WARNING: 段階が未定義または不明 → トップに出ない: {r['slug']}（{st}）")

def stage_cards(stage):
    sel = sorted([(r, pre) for r, pre in all_docs
                  if r['meta'].get('段階') == stage
                  and not r['meta'].get('文書 ID', '').startswith(('LB', 'PM', 'AR', 'AI'))],   # PM・AR・AI は種類の区画に出す
                 key=lambda x: did_key(x[0]))
    return build_cards_any(sel)

# 成果物一覧の表から「要件定義から作るもの」を読む
deliv_src = (analyses_dir / "requirements-deliverables.md").read_text(encoding='utf-8')
def deliv_rows(mark):
    m = re.search(rf'<!-- deliverables:{mark} -->(.*?)<!-- /deliverables:{mark} -->', deliv_src, re.S)
    rows = []
    if not m:
        return rows
    for ln in m.group(1).splitlines():
        cells = [c.strip() for c in ln.strip().strip('|').split('|')]
        if len(cells) >= 7 and re.match(r'^[A-G]-\d+$', cells[0]):
            rows.append({'id': cells[0], 'name': re.sub(r'\*\*', '', cells[1]),
                         'stage': cells[4] if mark != 'pre' else '到達: ' + cells[4],
                         'docs': re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', cells[5]), 'state': cells[6]})
    return rows

STATE_LABEL = {'✅': '済', '🟡': '叩き台・材料あり', '⚪': '未着手'}
DOC_HREF = {r['meta'].get('文書 ID'): f"./{pre}{r['slug']}.html" for r, pre in all_docs if r['meta'].get('文書 ID')}

def doc_chips(text):
    """材料欄の文書 ID を、その文書へのリンクにする（ID の無い材料は文字のまま）。"""
    if text in ('—', ''):
        return ''
    ids = re.findall(r'\b(?:PM|AR|AI|LB)-\d{2}\b', text)
    chips = [f'<a class="ctag del" href="{DOC_HREF[i]}">材料 {i}</a>' for i in ids if i in DOC_HREF]
    rest = re.sub(r'\b(?:PM|AR|AI|LB)-\d{2}\b(\s*§\d+)?', '', text).strip('・ ')
    if rest and not ids:
        chips.append(f'<span class="ctag del">材料 {esc(rest)}</span>')
    return ''.join(chips)

def deliv_cards(rows):
    # 2026-12-16: まだ作成できていない成果物はリンクにしない（遷移先が無いため）。
    # 材料になる既存文書だけをチップのリンクにする。一覧へは PM-03 のカードから行く。
    out = []
    for d in rows:
        out.append(f"""    <div class="card dl nolink">
      <div class="card-title"><span class="cid dl">{esc(d['id'])}</span>{esc(d['name'])}</div>
      <div class="ctags"><span class="ctag st">{esc(d['state'])} {STATE_LABEL.get(d['state'], '')}</span><span class="ctag">{esc(d['stage'])}</span>{doc_chips(d['docs'])}</div>
    </div>""")
    return out


rd_rows, bd_rows = deliv_rows('rd'), deliv_rows('bd')
pre_missing = [d for d in deliv_rows('pre') if d['state'] == '⚪']
lb_card = [c for sd, c in zip(SERIES.keys(), series_cards) if sd == 'basics']
LEGEND = """  <details class="legend" open>
  <summary>凡例 — 文書 ID とタグ</summary>
  <div class="table-wrap"><table>
  <thead><tr><th>ID</th><th>意味</th><th>範囲</th></tr></thead>
  <tbody>
  <tr><td><span class="cid pm">PM</span></td><td>PJ 運営（Project Management）。計画・台帳・一覧</td><td>PM-01 運営ガイド / PM-02 事前整理の計画 / PM-03 成果物一覧 / PM-04 未決事項台帳 / PM-05 図の棚卸し / PM-06 改版履歴 / PM-07 確認事項一覧 / PM-08 図の描き方</td></tr>
  <tr><td><span class="cid ar">AR</span></td><td>アーキテクチャ（ARchitecture）。ERP 製品をどう作るか</td><td>AR-00〜AR-06・AR-09〜AR-17（07・08 は欠番）。AR-06 と AR-09〜AR-11 は置き場所はアーキだが領域は AI 駆動開発</td></tr>
  <tr><td><span class="cid ai">AI</span></td><td>AI 駆動開発。開発の仕組み（インプリメント設計）</td><td>AI-00 親 / AI-01〜AI-17 サブ（AI-11〜AI-17 は AI-08 から分けた頁）</td></tr>
  <tr><td><span class="cid lb">LB</span></td><td>学習（ERP 入門。Learning Basics）。番号はファイル名と同じ</td><td>LB-00〜LB-61（LB-61 は LB-60 から分けた頁）</td></tr>
  <tr><td><span class="cid dl">A-1</span></td><td>成果物（成果物一覧の ID）。A 企画 / B 業務 / C 機能 / D 非機能 / E 方式 / F 管理 / G 概要設計（案）</td><td>A-1〜G-5。<strong>図の ID（A-01 など 2 桁）とは別物</strong></td></tr>
  </tbody>
  </table></div>
  <div class="ctags"><span class="ctag dom">領域</span>ERP 製品 / AI 駆動開発 / PJ 運営 / 学習
  &nbsp;<span class="ctag">段階</span>事前整理 / 要件定義 / 概要設計 / 常設
  &nbsp;<span class="ctag del">成果物</span>その文書が受け持つ（材料になる）成果物。正本は成果物一覧の材料列。LB に付くものは材料の意味
  &nbsp;<span class="ctag st">状態</span>✅ 済 / 🟡 叩き台・材料あり / ⚪ 未着手</div>
  <p class="sec-d" style="margin-top:8px">ほかの ID: Q-NN 未決 / D-NN 決定 / N + 番号 未起票の論点（例 N21）/ 図 ID は 2 桁（A-01）。詳しくは <a href="./requirements-deliverables.html">成果物一覧</a>の凡例。</p>
  </details>"""

def section(title, desc, cards, extra='', sub=False):
    tag = 'h3' if sub else 'h2'
    return f"""  <{tag} class="sec-h{' sub' if sub else ''}">{title}</{tag}>
  <p class="sec-d">{desc}</p>{extra}
  <div class="grid">
{chr(10).join(cards)}
  </div>"""

def kind_cards(prefix):
    """文書 ID の頭（PM / AR / AI）で集める。段階はカードのタグで示す。"""
    sel = sorted([(r, pre) for r, pre in all_docs if r['meta'].get('文書 ID', '').startswith(prefix)],
                 key=lambda x: did_key(x[0]))
    return build_cards_any(sel)

def series_link(sd):
    return (f'\n  <p class="sec-links">シリーズの一覧: <a href="./{sd}/index.html">{esc(SERIES[sd][0])}（{len(series_docs[sd])} 本）</a></p>'
            if sd in series_docs else '')

# 2026-12-17 オーナー指示: PM 関連を上に、アーキテクチャとインプリメント設計の区画を作る
sections = "\n".join([
    section("PJ 運営", "運営ガイド・計画・台帳・一覧。段階を問わず更新し続ける。", kind_cards("PM-"),
            '\n  <p class="sec-links">ID なしの材料: <a href="https://github.com/SAS-Sasao/cc-sier-organization/blob/main/.companies/domain-tech-collection/docs/decisions/2026-12-07-growthnow-program-plan.md">プログラム計画（12/07、組織の決定記録）</a> — A-1・B-1・C-5 の材料</p>'),
    section("アーキテクチャ", "ERP 製品をどう作るか。全体像・ビジネス・システム構成・インフラ・データモデル・データの置き場所と管理・AI 駆動開発の将来像。",
            kind_cards("AR-"), series_link('architecture')),
    section("インプリメント設計", "開発の仕組み（AI 駆動開発の標準化）。親 1 本とツール・内容ごとのサブ 9 本・知見集 1 本・エージェントチームとハーネスから分けた 7 本。",
            kind_cards("AI-"), series_link('implementation')),
    section("成果物 — まだ文書が無いもの（〜1/29）",
            f"成果物一覧 §1 の {len(deliv_rows('pre'))} 件のうち {len(pre_missing)} 件。企画の柱はここから書き起こす。",
            deliv_cards(pre_missing)),
    section("成果物 — 要件定義から作るもの（2 月〜）",
            f"成果物一覧 §2 の {len(rd_rows) + len(bd_rows)} 件。まだ文書が無いものも並べている。🟡 は材料となる文書がある。",
            stage_cards("要件定義") + stage_cards("概要設計") + deliv_cards(rd_rows + bd_rows)),
    section("学習", "ERP 入門。GrowthNow を作る立場から必要な範囲に絞った学習資料。", lb_card),
])

index = f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ERP / GrowthNow ドキュメント | cc-sier-organization</title>
<style>{STYLE}</style>
</head>
<body>
<div class="wrap">
  <div class="topbar"><div class="crumb"><a href="../index.html">トップ</a> › ERP / GrowthNow</div></div>
  <header class="band"><h1>ERP / GrowthNow ドキュメント</h1></header>
  <p>データドリブン ERP「GrowthNow」のドキュメント群。<strong>2 月の PJ 開始までは事前整理</strong>
  （企画の素案・アーキテクチャのブループリント・インプリメント設計の素案）を進め、要件定義は 2 月から始める（D-10）。</p>
  <p class="updated" style="margin-top:8px">未決事項は隠さず台帳（PM-04）として公開する方針。「決まっていない」と書いていないものは、決まったものとして扱われるため。</p>
{LEGEND}
{sections}
  <p class="updated">{len(reports)} 件 + シリーズ {series_count} 本 — 生成: {now}</p>
</div>
</body>
</html>
"""
(analyses_dir / "index.html").write_text(index, encoding='utf-8')

total_kb = round(sum((analyses_dir / f"{r['slug']}.html").stat().st_size for r in reports) / 1024, 1)
print(f"Generated: {len(reports)} docs + index ({total_kb} KB) in {analyses_dir}")
PYEOF

# --- docs/index.html にカードを追記（冪等） ---
python3 - <<'PYEOF2'
import re
from pathlib import Path

index_path = Path("docs/index.html")
if not index_path.exists():
    print("docs/index.html not found, skipping card insertion")
    raise SystemExit(0)

html = index_path.read_text(encoding="utf-8", errors="ignore")

# 既存の解析レポートカードがあれば除去してから入れ直す
html = re.sub(r'\s*<a href="\./erp/[^"]*"[^>]*class="card"[^>]*>.*?</a>',
              '', html, flags=re.DOTALL)

card = '''
    <a href="./erp/index.html" class="card" style="border:2px solid #0ea5e9;">
      <div class="org-name">ERP / GrowthNow</div>
      <div class="org-label">ERP 基礎知識・要件定義・未決事項台帳 →</div>
    </a>'''

new_html, n = re.subn(r'(</div>\s*<p class="updated")', f'{card}\n\\1', html, count=1)
if n == 0:
    print("WARNING: グリッド終端を特定できず、カードを挿入できませんでした", flush=True)
    raise SystemExit(1)

index_path.write_text(new_html, encoding="utf-8")
print("Updated: docs/index.html (ERP / GrowthNow card)")
PYEOF2

echo "Done."
