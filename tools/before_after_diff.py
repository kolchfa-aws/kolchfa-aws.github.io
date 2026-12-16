"""Generate word-level before/after diff HTML for the Editing page.

Edit tools/edit_sources.json, then run:
    python3 tools/before_after_diff.py
The output goes to _data/before_after.json, which _includes/before_after.html reads.
"""
import difflib
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "tools" / "edit_sources.json"
OUT = ROOT / "_data" / "before_after.json"

# Equal runs shorter than this between two changes are treated as changed,
# so heavily rewritten text doesn't turn into confetti of matched "the" and "a".
MIN_EQUAL = 2


BOLD_OPEN, BOLD_CLOSE = "\x01", "\x02"


def mark_bold(text):
    # Mark each word inside **bold** separately so bold survives word-level diffing.
    def words(m):
        return " ".join(BOLD_OPEN + w + BOLD_CLOSE for w in m.group(1).split())
    return re.sub(r"\*\*(.+?)\*\*", words, text)


def render(token):
    token = html.escape(token, quote=False)
    token = re.sub(r"`([^`]+)`", r"<code>\1</code>", token)
    return re.sub(BOLD_OPEN + "(.*?)" + BOLD_CLOSE, r"<strong>\1</strong>", token)


def opcodes(a, b):
    ops = difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()
    merged = []
    for i, (tag, i1, i2, j1, j2) in enumerate(ops):
        short = tag == "equal" and (i2 - i1) < MIN_EQUAL
        inner = 0 < i < len(ops) - 1
        if short and inner:
            tag = "replace"
        if merged and tag != "equal" and merged[-1][0] != "equal":
            _, pi1, _, pj1, _ = merged[-1]
            merged[-1] = ("replace", pi1, i2, pj1, j2)
        else:
            merged.append((tag, i1, i2, j1, j2))
    return merged


def mark(tokens, start, end, cls, el):
    text = " ".join(render(t) for t in tokens[start:end])
    if not text:
        return ""
    return f'<{el} class="{cls}">{text}</{el}>'


def tokens(text):
    # Keep code spans that contain spaces, such as `a AS b`, as one token.
    return re.findall(r"`[^`]*`\S*|\S+", mark_bold(text))


def diff(before, after):
    a, b = tokens(before), tokens(after)
    left, right = [], []
    for tag, i1, i2, j1, j2 in opcodes(a, b):
        if tag == "equal":
            left.append(" ".join(render(t) for t in a[i1:i2]))
            right.append(" ".join(render(t) for t in b[j1:j2]))
        else:
            left.append(mark(a, i1, i2, "ba-del", "del"))
            right.append(mark(b, j1, j2, "ba-ins", "ins"))
    join = lambda parts: " ".join(p for p in parts if p)
    return join(left), join(right)


def outline(items, other, side):
    """Render an outline as nested lists.

    Each item is [level, text, status]. Status "" means unchanged, "del" or
    "ins" means the whole heading was removed or added, and any other value
    pairs the heading with the item on the other side that has the same key,
    which is then diffed word by word.
    """
    pairs = {status: text for _, text, status in other if status not in ("", "del", "ins")}
    cls, el = ("ba-del", "del") if side == "before" else ("ba-ins", "ins")

    def body(text, status):
        if status == "":
            return render_text(text)
        if status in ("del", "ins"):
            return f'<{el} class="{cls}">{render_text(text)}</{el}>'
        b, a = (text, pairs[status]) if side == "before" else (pairs[status], text)
        return diff(b, a)[0 if side == "before" else 1]

    # Build nested lists with each sublist inside its parent <li>.
    out, depth = ["<ul>"], 0
    for n, (level, text, status) in enumerate(items):
        if n:
            if level > depth:
                out.append("<ul>")
            else:
                out.append("</li>")
                for _ in range(depth - level):
                    out.append("</ul></li>")
        depth = level
        out.append(f"<li>{body(text, status)}")
    out.append("</li>")
    out.extend("</ul></li>" for _ in range(depth))
    out.append("</ul>")
    return "".join(out)


def document(items, other, side):
    """Render a document excerpt as headings, paragraphs, and code placeholders.

    Each item is [kind, text, key], where kind is "h" (heading), "p"
    (paragraph), or "code" (a labeled placeholder for an omitted code block).
    Items with the same key on both sides are diffed word by word, so moved
    paragraphs still compare against their counterparts. Items without a
    partner are highlighted as wholly removed or added.
    """
    partners = {key: text for kind, text, key, *_ in other if key and kind != "code"}
    snippets = {key: rest[0] for kind, _, key, *rest in other if kind == "code" and key and rest}
    cls, el = ("ba-del", "del") if side == "before" else ("ba-ins", "ins")
    out = []
    for kind, text, key, *rest in items:
        if kind == "code":
            # An optional fourth element is a key line from the omitted code block.
            # Lines with the same key on both sides are diffed word by word.
            line = ""
            if rest:
                snippet = rest[0]
                if key in snippets:
                    b, a = (snippet, snippets[key]) if side == "before" else (snippets[key], snippet)
                    body = diff(b, a)[0 if side == "before" else 1]
                else:
                    body = html.escape(snippet)
                line = f'<span class="ba-code__line">{body}</span>'
            out.append(f'<div class="ba-code"><span class="ba-code__label">{html.escape(text)}</span>{line}</div>')
            continue
        if key in partners:
            b, a = (text, partners[key]) if side == "before" else (partners[key], text)
            body = diff(b, a)[0 if side == "before" else 1]
        else:
            body = f'<{el} class="{cls}">{render_text(text)}</{el}>'
        tag_cls = "ba-heading" if kind == "h" else "ba-para"
        out.append(f'<p class="{tag_cls}">{body}</p>')
    return "".join(out)


def render_text(text):
    # Render the whole string at once so code spans that contain spaces work.
    return render(" ".join(mark_bold(text).split()))


def main():
    sources = json.loads(SRC.read_text())
    out = {}
    for key, item in sources.items():
        if item.get("type") == "document":
            before_html = document(item["before"], item["after"], "before")
            after_html = document(item["after"], item["before"], "after")
        elif item.get("type") == "outline":
            before_html = outline(item["before"], item["after"], "before")
            after_html = outline(item["after"], item["before"], "after")
        else:
            before_html, after_html = diff(item["before"], item["after"])
        out[key] = {"before_html": before_html, "after_html": after_html}
    OUT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n")
    print(f"Wrote {len(out)} entries to {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
