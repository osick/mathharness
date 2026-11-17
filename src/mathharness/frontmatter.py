"""The small header on top of every Markdown record.

A deliberately tiny subset of YAML, so the harness needs nothing but Python:

    ---
    kind: lemma
    title: "Eigenvalues of the path"
    uses: [adjacency, chebyshev]
    lean:
      - Lattice.path_eigenvalues
    timeout: 600
    ---

One `key: value` per line; a value is a string, an integer, true/false, or a list (inline or as `- item`
lines). Nothing nested, nothing spanning lines. Anything else is an error that names the line.
"""

from __future__ import annotations

import re

_KEY = re.compile(r"^([A-Za-z_][\w-]*)\s*:(?:\s+(.*)|\s*)$")
_PLAIN = re.compile(r"^[A-Za-z0-9_./@+\-][A-Za-z0-9_./@+\- ]*$")


class FrontmatterError(ValueError):
    pass


def split(text: str) -> tuple[str | None, str]:
    """The raw header (None when there is none) and the body."""
    if not text.startswith("---"):
        return None, text
    lines = text.split("\n")
    if lines[0].strip() != "---":
        return None, text
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return "\n".join(lines[1:i]), "\n".join(lines[i + 1 :]).lstrip("\n")
    raise FrontmatterError("the header opens with '---' and never closes")


def _scalar(raw: str) -> object:
    raw = raw.strip()
    if len(raw) >= 2 and raw[0] == raw[-1] and raw[0] in "\"'":
        inner = raw[1:-1]
        if raw[0] == '"':
            inner = inner.replace('\\"', '"').replace("\\\\", "\\")
        return inner
    if raw in ("true", "false"):
        return raw == "true"
    if re.fullmatch(r"-?\d+", raw):
        return int(raw)
    return raw


def _inline_list(raw: str, lineno: int) -> list[object]:
    inner = raw.strip()[1:-1]
    items: list[str] = []
    cur, quote, escaped = "", "", False
    for ch in inner:
        if quote:
            cur += ch
            if escaped:
                escaped = False
            elif ch == "\\" and quote == '"':
                escaped = True
            elif ch == quote:
                quote = ""
        elif ch in "\"'" and not cur.strip():  # a quote opens only at the start of an item: Foo.bar' is a name
            quote = ch
            cur += ch
        elif ch == ",":
            items.append(cur)
            cur = ""
        else:
            cur += ch
    if quote:
        raise FrontmatterError(f"line {lineno}: a quote is never closed")
    if cur.strip():
        items.append(cur)
    return [_scalar(i) for i in items if i.strip()]


def parse_header(header: str) -> dict[str, object]:
    meta: dict[str, object] = {}
    key: str | None = None
    for lineno, line in enumerate(header.split("\n"), start=2):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        item = re.match(r"^\s*-\s+(.*)$", line)
        if item and key is not None and isinstance(meta.get(key), list):
            meta[key].append(_scalar(item.group(1)))  # type: ignore[union-attr]
            continue
        m = _KEY.match(line)
        if not m:
            raise FrontmatterError(f"line {lineno}: expected 'key: value', found {line.strip()!r}")
        key, raw = m.group(1), (m.group(2) or "").strip()
        if key in meta:
            raise FrontmatterError(f"line {lineno}: '{key}' appears twice")
        if raw == "":
            meta[key] = []  # a block list follows, or the value is empty
        elif raw.startswith("["):
            if not raw.endswith("]"):
                raise FrontmatterError(f"line {lineno}: a list must close on the same line")
            meta[key] = _inline_list(raw, lineno)
        elif raw.startswith("{") or raw in ("|", ">", "|-", ">-"):
            raise FrontmatterError(f"line {lineno}: nested or multi-line values are not supported; keep '{key}' on one line")
        else:
            meta[key] = _scalar(raw)
    return meta


def parse(text: str) -> tuple[dict[str, object], str]:
    header, body = split(text)
    return (parse_header(header) if header is not None else {}), body


def _dump_scalar(v: object) -> str:
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, int):
        return str(v)
    s = re.sub(r"\s*[\r\n]+\s*", " ", str(v))  # a header value is one line
    if s and _PLAIN.match(s) and s not in ("true", "false") and not re.fullmatch(r"-?\d+", s) and s == s.strip():
        return s
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def dump(meta: dict[str, object]) -> str:
    out = ["---"]
    for k, v in meta.items():
        if v is None:
            continue
        if isinstance(v, list):
            inline = "[" + ", ".join(_dump_scalar(i) for i in v) + "]"
            if len(inline) <= 96:
                out.append(f"{k}: {inline}")
            else:
                out.append(f"{k}:")
                out.extend(f"  - {_dump_scalar(i)}" for i in v)
        else:
            out.append(f"{k}: {_dump_scalar(v)}")
    out.append("---")
    return "\n".join(out) + "\n"


def as_list(v: object) -> list[str]:
    if v is None or v == "":
        return []
    if isinstance(v, list):
        return [str(i) for i in v]
    return [str(v)]
