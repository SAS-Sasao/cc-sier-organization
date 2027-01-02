"""AI の段から書き込む段へ渡す箱（フォルダ）の共通の検査。標準の部品だけで動く。"""
import os
import re
import stat
from pathlib import Path

KEY_SHAPES = re.compile(r"sk-ant-[A-Za-z0-9_-]{12}|\bgh[a-z]_[A-Za-z0-9]{20}|github_pat_\w{20}|\bAKIA[0-9A-Z]{16}\b"
                        r"|-----BEGIN [A-Z ]*PRIVATE KEY")
CONTROL = re.compile(r"[\x00-\x08\x0b-\x1f\x7f\u2028\u2029]")


class Refused(Exception):
    """受け取らない理由。"""


def warn(msg):
    print(f"::warning::{msg}")


def read_box(box, names, optional=(), limit=300_000):
    """決まった名前のふつうのファイルだけが入った箱を読む。ほかの物が 1 つでもあれば受け取らない。"""
    found = sorted(os.listdir(box)) if os.path.isdir(box) else []
    extra = [n for n in found if n not in names]
    if extra:
        raise Refused(f"決まっていないファイルが {len(extra)} 件ある")
    texts = {}
    for n in names:
        p = Path(box) / n
        if n not in found:
            if n in optional:
                continue
            raise Refused(f"ファイルが無い: {n}")
        st = os.lstat(p)
        if not stat.S_ISREG(st.st_mode):
            raise Refused(f"ふつうのファイルではない: {n}")
        if st.st_size > limit:
            raise Refused(f"大きすぎる: {n}（{st.st_size} バイト）")
        try:
            text = p.read_bytes().decode("utf-8")
        except UnicodeDecodeError:
            raise Refused(f"UTF-8 で読めない: {n}") from None
        if KEY_SHAPES.search(text):
            raise Refused(f"鍵の形の文字がある: {n}")
        texts[n] = text
    return texts


def put_outputs(**values):
    """GITHUB_OUTPUT へ書く。値は 1 行の物だけを渡す。"""
    path = os.environ.get("GITHUB_OUTPUT")
    lines = "".join(f"{k}={v}\n" for k, v in values.items())
    if path:
        with open(path, "a", encoding="utf-8") as f:
            f.write(lines)
    print(lines, end="")


def put_text(path, text):
    """リンクの先へ書かない。"""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.is_symlink():
        raise Refused("置き場所がリンクになっている")
    path.write_bytes(text.encode("utf-8"))
