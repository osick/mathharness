"""The page: the whole research as one self-contained, offline HTML page (`mh view`).

`build` writes `index.html` and a `katex/` folder; everything else - the data, the styles, the script, the graph -
is inside the page. It makes no request to anywhere: KaTeX and its fonts are vendored beside it.
`serve` serves the page on localhost and rebuilds it when the project changes; the page follows by itself.
"""

from __future__ import annotations

import base64
import hashlib
import html
import http.server
import json
import re
import shutil
import socketserver
import threading
import unicodedata
from datetime import UTC, datetime
from http.server import SimpleHTTPRequestHandler
from pathlib import Path

from . import __version__, mdlite
from .model import snapshot
from .project import Project
from .status import GLYPH, STATUSES

KATEX_SRC = Path(__file__).parent / "data" / "katex"

KIND_WORD = {
    "definition": "Definition", "lemma": "Lemma", "proposition": "Proposition", "theorem": "Theorem",
    "corollary": "Corollary", "conjecture": "Conjecture", "computation": "Computation", "cited": "Cited result",
}
STATUS_PLAIN = {
    "open": "stated, no proof yet",
    "claimed": "a proof is written, nobody else has checked it",
    "gap": "a check found a hole, or its Lean build or computation fails",
    "reviewed": "an independent review of the present text passed",
    "verified": "reviewed, and machine-checked by Lean or a computation that re-runs",
    "refuted": "shown to be false",
    "cited": "taken from the literature, with its source",
    "definition": "a definition",
}
ACTION_WORD = {"plan": "Plan", "prove": "Prove", "fix": "Fix", "review": "Review", "verify": "Verify",
               "reroute": "Reroute"}
LONG_PROOF = 1400  # characters: a longer proof starts collapsed

e = lambda s: html.escape(str(s if s is not None else ""), quote=True)  # noqa: E731


# =====================================================================================================
# entry points
# =====================================================================================================
def version_of(snap: dict) -> str:
    """A fingerprint of what the page shows; the time the snapshot was taken does not count."""
    snap = {k: v for k, v in snap.items() if k not in ("generated_at", "_generated")}
    blob = json.dumps(snap, sort_keys=True, ensure_ascii=False, default=str)
    return hashlib.sha256((__version__ + blob).encode("utf-8")).hexdigest()[:16]


def build(project: Project, out: Path | None = None, single: bool = False) -> Path:
    """Write the page into `out`, or .mh/view; return the path of index.html.

    By default the page is index.html with a katex/ folder beside it. With `single`, it is one self-contained
    index.html - KaTeX's script and styles inside, its fonts as data: URIs - to mail or attach."""
    snap = snapshot(project)
    return _write(snap, Path(out) if out else project.state_dir / "view", single=single)


def _write(snap: dict, out_dir: Path, live: bool = False, single: bool = False) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    if not single:
        _copy_katex(out_dir / "katex")
    page = out_dir / "index.html"
    tmp = out_dir / ".index.html.tmp"
    tmp.write_text(render(snap, version=version_of(snap), live=live, inline_katex=single), encoding="utf-8")
    tmp.replace(page)
    return page


_FONT_FALLBACK = re.compile(r',\s*url\(fonts/[^)]+\.(?:woff|ttf)\)\s*format\("[^"]+"\)')
_FONT_WOFF2 = re.compile(r"url\((fonts/[^)]+\.woff2)\)")


def _katex_inline() -> tuple[str, str]:
    """KaTeX's styles with the woff2 fonts as data: URIs (the woff/ttf fallbacks dropped), and its script."""
    css_path, js_path = KATEX_SRC / "katex.min.css", KATEX_SRC / "katex.min.js"
    if not (css_path.is_file() and js_path.is_file()):
        return "", ""
    css = _FONT_FALLBACK.sub("", css_path.read_text(encoding="utf-8"))

    def embed(m: re.Match[str]) -> str:
        font = KATEX_SRC / m.group(1)
        if not font.is_file():
            return m.group(0)
        return "url(data:font/woff2;base64," + base64.b64encode(font.read_bytes()).decode("ascii") + ")"

    css = _FONT_WOFF2.sub(embed, css).replace("</style", "<\\/style")
    js = js_path.read_text(encoding="utf-8").replace("</script", "<\\/script")
    return css, js


def _copy_katex(dest: Path) -> None:
    if not KATEX_SRC.is_dir():
        return
    for src in KATEX_SRC.rglob("*"):
        if src.is_file():
            target = dest / src.relative_to(KATEX_SRC)
            if target.is_file() and target.stat().st_size == src.stat().st_size:
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, target)


class ThreadingHTTPServer(http.server.ThreadingHTTPServer):
    """Python's server without one thing: at start it asks the network for the name of this machine, which on
    some systems takes many seconds. The page is served on 127.0.0.1 and needs no name."""

    def server_bind(self) -> None:
        socketserver.TCPServer.server_bind(self)
        self.server_name, self.server_port = str(self.server_address[0]), int(self.server_address[1])


def serve(project: Project, port: int = 8377) -> int:
    """Serve the page on 127.0.0.1; rebuild it whenever the project changed. Runs until Ctrl-C."""
    out_dir = project.state_dir / "view"
    lock = threading.Lock()
    current = {"version": ""}

    def refresh() -> str:
        with lock:
            snap = snapshot(project)
            v = version_of(snap)
            if v != current["version"] or not (out_dir / "index.html").is_file():
                _write(snap, out_dir, live=True)
                current["version"] = v
            return v

    refresh()

    class Handler(SimpleHTTPRequestHandler):
        def __init__(self, *a, **kw):
            super().__init__(*a, directory=str(out_dir), **kw)

        def log_message(self, format, *args):  # quiet
            pass

        def end_headers(self):
            self.send_header("Cache-Control", "no-store")
            super().end_headers()

        def do_GET(self):
            path = self.path.split("?", 1)[0]
            if path == "/version":
                try:
                    v = refresh()
                except Exception as ex:  # a half-written file: say so, keep serving
                    body = json.dumps({"error": str(ex)}).encode()
                    self.send_response(500)
                else:
                    body = json.dumps({"version": v}).encode()
                    self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
                return
            if path in ("/", "/index.html"):
                try:
                    refresh()
                except Exception:
                    pass
            if not self._served(path):
                self.send_error(404)
                return
            super().do_GET()

        def do_HEAD(self):
            if not self._served(self.path.split("?", 1)[0]):
                self.send_error(404)
                return
            super().do_HEAD()

        @staticmethod
        def _served(path: str) -> bool:
            """The page and the files of KaTeX, by their plain names: nothing else, and no way round by `..`."""
            if path in ("/", "/index.html"):
                return True
            return bool(re.fullmatch(r"/katex/[A-Za-z0-9_.\-]+(/[A-Za-z0-9_.\-]+)*", path)) and ".." not in path

    if not 0 <= port <= 65535:  # 0 lets the system choose
        print("Choose a port between 1 and 65535 with --port.")
        return 2
    server = None
    for p in range(port, min(port + 10, 65536)):
        try:
            server = ThreadingHTTPServer(("127.0.0.1", p), Handler)
            break
        except OSError:
            print(f"Port {p} is taken" + ("; trying the next one." if p < port + 9 else "."))
    if server is None:
        print(f"No free port between {port} and {port + 9}. Choose another with --port.")
        return 1
    url = f"http://127.0.0.1:{server.server_address[1]}/"
    print(f"The page: {url}\nIt follows the work: change a file and the page updates itself. Ctrl-C stops.",
          flush=True)
    try:
        server.serve_forever(poll_interval=0.5)
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        server.server_close()
    return 0


# =====================================================================================================
# the graph: a layered drawing, dependencies above, the goal below
# =====================================================================================================
BOX_W, BOX_H, GAP_X, GAP_Y, DUMMY_W, MARGIN = 216, 64, 26, 54, 12, 20


def _bit_inversions(seq: list[int]) -> int:
    if not seq:
        return 0
    size = max(seq) + 2
    tree = [0] * (size + 1)
    inv = 0
    for i, v in enumerate(seq):
        k, seen = v + 1, 0
        j = k
        while j > 0:
            seen += tree[j]
            j -= j & -j
        inv += i - seen
        j = k
        while j <= size:
            tree[j] += 1
            j += j & -j
    return inv


def _isotonic_place(desired: list[float], seps: list[float]) -> list[float]:
    """Least-squares positions in the given order with x[i] - x[i-1] >= seps[i] (pool adjacent violators)."""
    off = [0.0] * len(desired)
    for i in range(1, len(desired)):
        off[i] = off[i - 1] + seps[i]
    blocks: list[list[float]] = []
    for d, o in zip(desired, off, strict=True):
        blocks.append([d - o, 1.0])
        while len(blocks) > 1 and blocks[-2][0] / blocks[-2][1] > blocks[-1][0] / blocks[-1][1]:
            s, c = blocks.pop()
            blocks[-1][0] += s
            blocks[-1][1] += c
    flat: list[float] = []
    for s, c in blocks:
        flat += [s / c] * int(c)
    return [f + o for f, o in zip(flat, off, strict=True)]


def layout(ids: list[str], deps: dict[str, list[str]]) -> dict:
    """Positions for a layered drawing. Returns {"nodes": {id: (cx, top)}, "edges": [(dep, user, points)],
    "w", "h"}. Edges point from a dependency down to the statement that uses it."""
    present = set(ids)
    index = {n: i for i, n in enumerate(ids)}
    adj = {n: [d for d in dict.fromkeys(deps.get(n, [])) if d in present and d != n] for n in ids}

    # 1. an acyclic version of the graph (a circular argument still draws)
    back: set[tuple[str, str]] = set()
    state: dict[str, int] = {}
    post: list[str] = []
    for root in ids:
        if root in state:
            continue
        state[root] = 1
        stack = [(root, iter(adj[root]))]
        while stack:
            n, it = stack[-1]
            nxt = next(it, None)
            if nxt is None:
                state[n] = 2
                post.append(n)
                stack.pop()
                continue
            s = state.get(nxt)
            if s == 1:
                back.add((n, nxt))
            elif s is None:
                state[nxt] = 1
                stack.append((nxt, iter(adj[nxt])))
    dag = {n: [d for d in adj[n] if (n, d) not in back] for n in ids}
    users: dict[str, list[str]] = {n: [] for n in ids}
    for n in ids:
        for d in dag[n]:
            users[d].append(n)

    connected = [n for n in ids if dag[n] or users[n]]
    loose = [n for n in ids if not dag[n] and not users[n]]

    # 2. layers: a statement sits just above the highest statement that uses it
    rank: dict[str, int] = {}
    for n in reversed(post):  # users before what they use
        rank[n] = 1 + max((rank[u] for u in users[n]), default=-1)
    top = max((rank[n] for n in connected), default=0)
    layer_of = {n: top - rank[n] for n in connected}
    nlayers = top + 1 if connected else 0

    # 3. long edges get a chain of invisible way-points, one per layer they cross
    vlayer: dict[object, int] = {n: k for n, k in layer_of.items()}
    width: dict[object, float] = {n: BOX_W for n in connected}
    up: dict[object, list[object]] = {n: [] for n in connected}
    down: dict[object, list[object]] = {n: [] for n in connected}
    chains: list[tuple[str, str, list[object]]] = []
    for u in connected:
        for d in dag[u]:
            chain: list[object] = [d]
            for k in range(layer_of[d] + 1, layer_of[u]):
                w = ("~", d, u, k)
                vlayer[w], width[w], up[w], down[w] = k, DUMMY_W, [], []
                chain.append(w)
            chain.append(u)
            for a, b in zip(chain, chain[1:], strict=False):
                down[a].append(b)
                up[b].append(a)
            chains.append((d, u, chain))

    layers: list[list[object]] = [[] for _ in range(nlayers)]
    for v, k in vlayer.items():
        layers[k].append(v)

    def key0(v: object) -> float:
        if isinstance(v, tuple):
            return (index[v[1]] + index[v[2]]) / 2
        return float(index[v])  # type: ignore[index]

    for L in layers:
        L.sort(key=key0)

    # 4. order within layers: barycentre sweeps, keeping the order with the fewest crossings
    def crossings(ls: list[list[object]]) -> int:
        total = 0
        for k in range(len(ls) - 1):
            pos = {v: i for i, v in enumerate(ls[k + 1])}
            pairs = sorted((i, pos[b]) for i, a in enumerate(ls[k]) for b in down[a])
            total += _bit_inversions([b for _, b in pairs])
        return total

    best = [list(L) for L in layers]
    best_c = crossings(best)
    for sweep in range(14):
        pos = {v: i for L in layers for i, v in enumerate(L)}
        rng = range(1, nlayers) if sweep % 2 == 0 else range(nlayers - 2, -1, -1)
        for k in rng:
            nb = up if sweep % 2 == 0 else down
            for v in layers[k]:
                ns = nb[v]
                pos[v] = sum(pos[w] for w in ns) / len(ns) if ns else pos[v]  # type: ignore[assignment]
            layers[k].sort(key=lambda v: pos[v])
            for i, v in enumerate(layers[k]):
                pos[v] = i
        c = crossings(layers)
        if c < best_c:
            best, best_c = [list(L) for L in layers], c
        if best_c == 0:
            break
    layers = best

    # 5. x positions: each vertex near the mean of its neighbours, in order, never overlapping
    def sep(a: object, b: object) -> float:
        real = not isinstance(a, tuple) and not isinstance(b, tuple)
        return (width[a] + width[b]) / 2 + (GAP_X if real else 8)

    x: dict[object, float] = {}
    for L in layers:
        acc = 0.0
        for i, v in enumerate(L):
            acc += sep(L[i - 1], v) if i else 0
            x[v] = acc
    for sweep in range(16):
        if sweep % 3 == 2:
            order_ = list(range(nlayers))
        elif sweep % 3 == 0:
            order_ = list(range(1, nlayers))
        else:
            order_ = list(range(nlayers - 2, -1, -1))
        for k in order_:
            L = layers[k]
            desired = []
            for v in L:
                ns = up[v] if sweep % 3 == 0 else down[v] if sweep % 3 == 1 else up[v] + down[v]
                desired.append(sum(x[w] for w in ns) / len(ns) if ns else x[v])
            seps = [0.0] + [sep(L[i - 1], L[i]) for i in range(1, len(L))]
            for v, nx in zip(L, _isotonic_place(desired, seps), strict=True):
                x[v] = nx
    if x:
        left = min(x[v] - width[v] / 2 for v in x)
        for v in x:
            x[v] += MARGIN - left
    graph_w = max((x[v] + width[v] / 2 for v in x), default=0) + MARGIN
    graph_h = MARGIN + nlayers * (BOX_H + GAP_Y) - (GAP_Y if nlayers else 0) + (MARGIN if nlayers else 0)

    def top_of(k: int) -> float:
        return MARGIN + k * (BOX_H + GAP_Y)

    nodes: dict[str, tuple[float, float]] = {n: (x[n], top_of(layer_of[n])) for n in connected}

    # 6. ports: the edges leave a box spread along its lower side, and enter spread along its upper side
    out_port: dict[tuple[str, str], float] = {}
    in_port: dict[tuple[str, str], float] = {}
    for n in connected:
        outs = sorted((x[c[2][1]], c[0], c[1]) for c in chains if c[0] == n)
        ins = sorted((x[c[2][-2]], c[0], c[1]) for c in chains if c[1] == n)
        for group, store in ((outs, out_port), (ins, in_port)):
            m = len(group)
            for i, (_, a, b) in enumerate(group):
                frac = 0.5 if m == 1 else 0.18 + 0.64 * i / (m - 1)
                store[(a, b)] = x[n] - BOX_W / 2 + BOX_W * frac
    edges = []
    for d, u, chain in chains:
        pts = [(out_port[(d, u)], top_of(layer_of[d]) + BOX_H)]
        for point in chain[1:-1]:
            k = vlayer[point]
            pts += [(x[point], top_of(k)), (x[point], top_of(k) + BOX_H)]
        pts.append((in_port[(d, u)], top_of(layer_of[u]) - 3))
        edges.append((d, u, pts))
    for a, b in back:  # an edge that closes a cycle: drawn, but not laid out
        if a in nodes and b in nodes:
            edges.append((b, a, [(nodes[b][0], nodes[b][1] + BOX_H), (nodes[a][0], nodes[a][1] - 3)]))

    # 7. statements connected to nothing (the caller normally lays these out itself): a row below
    for i, n in enumerate(loose):
        nodes[n] = (MARGIN + BOX_W / 2 + i * (BOX_W + GAP_X), graph_h + (GAP_Y if connected else MARGIN))
    if loose:
        graph_w = max(graph_w, 2 * MARGIN + len(loose) * (BOX_W + GAP_X) - GAP_X)
        graph_h += (GAP_Y if connected else MARGIN) + BOX_H + MARGIN
    return {"nodes": nodes, "edges": edges, "w": graph_w, "h": graph_h}


HUB_USERS = 8  # a definition used by more statements than this is a term of the whole text: no arrows from it


def arrange(ids: list[str], deps: dict[str, list[str]], kinds: dict[str, str]) -> dict:
    """The whole drawing: definitions used throughout in a row on top (their arrows left out), then each group of
    connected statements laid out on its own and packed in rows, the goal's group first, then the statements
    connected to nothing else shown. Returns {"nodes", "edges", "w", "h", "labels": [(x, y, text)], "hubs"}."""
    present = set(ids)
    adj = {n: [d for d in dict.fromkeys(deps.get(n, [])) if d in present and d != n] for n in ids}
    n_users: dict[str, int] = {n: 0 for n in ids}
    for n in ids:
        for d in adj[n]:
            n_users[d] += 1
    hubs = [n for n in ids if kinds.get(n) == "definition" and n_users[n] > HUB_USERS]
    hub_set = set(hubs)
    rest = [n for n in ids if n not in hub_set]
    adj2 = {n: [d for d in adj[n] if d not in hub_set] for n in rest}

    parent = {n: n for n in rest}

    def find(a: str) -> str:
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    for n in rest:
        for d in adj2[n]:
            ra, rb = find(n), find(d)
            if ra != rb:
                parent[ra] = rb
    groups: dict[str, list[str]] = {}
    for n in rest:  # in the given order: the route first, dependencies first
        groups.setdefault(find(n), []).append(n)
    comps = [g for g in groups.values() if len(g) > 1]
    singles = [g[0] for g in groups.values() if len(g) == 1]

    nodes: dict[str, tuple[float, float]] = {}
    edges: list[tuple[str, str, list[tuple[float, float]]]] = []
    labels: list[tuple[float, float, str]] = []
    parts = [layout(c, adj2) for c in comps]
    widest = max((p["w"] for p in parts), default=0)
    limit = max(widest, 5 * (BOX_W + GAP_X) + 2 * MARGIN, min(2600.0, 1.6 * (sum(p["w"] * p["h"] for p in parts) ** 0.5)))

    def grid(items: list[str], top: float, cols: int) -> float:
        for i, n in enumerate(items):
            r, c = divmod(i, cols)
            nodes[n] = (MARGIN + BOX_W / 2 + c * (BOX_W + GAP_X), top + r * (BOX_H + 22))
        rows = (len(items) + cols - 1) // cols
        return top + rows * (BOX_H + 22) - 22

    y: float = MARGIN
    total_w = 0.0
    cols_for = lambda k: max(1, min(k, int((limit - 2 * MARGIN + GAP_X) // (BOX_W + GAP_X))))  # noqa: E731
    if hubs:
        labels.append((MARGIN, y + 10, "Definitions used throughout - their arrows are left out; point at one to see"))
        bottom = grid(hubs, y + 24, cols_for(len(hubs)))
        total_w = max(total_w, 2 * MARGIN + cols_for(len(hubs)) * (BOX_W + GAP_X) - GAP_X)
        y = bottom + BOX_H + GAP_Y * 0.6
    # shelf packing of the groups
    x0, shelf_h, first = 0.0, 0.0, True
    for p in parts:
        w, h = p["w"], p["h"]
        if not first and x0 + w > limit:
            y += shelf_h + 10
            x0, shelf_h = 0.0, 0.0
        first = False
        for n, (cx, top) in p["nodes"].items():
            nodes[n] = (cx + x0, top + y - MARGIN)
        for d, u, pts in p["edges"]:
            edges.append((d, u, [(px + x0, py + y - MARGIN) for px, py in pts]))
        x0 += w
        shelf_h = max(shelf_h, h)
        total_w = max(total_w, x0)
    if parts:
        y += shelf_h - MARGIN + 10
    if singles:
        if parts or hubs:
            labels.append((MARGIN, y + 12, "Connected to nothing else shown"))
            y += 28
        cols = cols_for(len(singles)) if (parts or hubs) else min(len(singles), 5)
        y = grid(singles, y, cols) + BOX_H
        total_w = max(total_w, 2 * MARGIN + cols * (BOX_W + GAP_X) - GAP_X)
    if hubs:  # the row of definitions sits centred above the drawing
        row_w = 2 * MARGIN + cols_for(len(hubs)) * (BOX_W + GAP_X) - GAP_X
        dx = max(0.0, (total_w - row_w) / 2)
        for n in hubs:
            nodes[n] = (nodes[n][0] + dx, nodes[n][1])
        labels[0] = (labels[0][0] + dx, labels[0][1], labels[0][2])
    return {"nodes": nodes, "edges": edges, "w": max(total_w, 2 * MARGIN + BOX_W), "h": y + MARGIN,
            "labels": labels, "hubs": hub_set}


def _wrap(text: str, width: int, lines: int) -> list[str]:
    words = text.split()
    out: list[str] = []
    cur = ""
    for w in words:
        while len(w) > width:  # a very long word
            if cur:
                out.append(cur)
                cur = ""
            out.append(w[: width - 1] + "-")
            w = w[width - 1:]
        if not cur:
            cur = w
        elif len(cur) + 1 + len(w) <= width:
            cur += " " + w
        else:
            out.append(cur)
            cur = w
    if cur:
        out.append(cur)
    if len(out) > lines:
        last = out[lines - 1]
        out = out[: lines - 1] + [(last[: width - 1].rstrip() if len(last) >= width else last) + "…"]
    return out


def _path(pts: list[tuple[float, float]]) -> str:
    (x0, y0), rest = pts[0], pts[1:]
    d = [f"M{x0:.1f},{y0:.1f}"]
    px, py = x0, y0
    for i, (x1, y1) in enumerate(rest):
        vertical_run = i % 2 == 1 and i < len(rest) - 1 and abs(x1 - px) < 0.01  # through a way-point
        if vertical_run:
            d.append(f"L{x1:.1f},{y1:.1f}")
        else:
            dy = max(18.0, (y1 - py) * 0.5)
            d.append(f"C{px:.1f},{py + dy:.1f} {x1:.1f},{y1 - dy:.1f} {x1:.1f},{y1:.1f}")
        px, py = x1, y1
    return "".join(d)


def graph_svg(ids: list[str], info: dict[str, dict], mode: str) -> str:
    """The SVG of the statements `ids` (with `info[id]` from the page) and the edges among them."""
    lay = arrange(ids, {n: info[n]["uses"] for n in ids}, {n: info[n]["kind"] for n in ids})
    W, H = max(lay["w"], 240), max(lay["h"], 80)
    parts = [
        f'<svg class="graph-svg" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.0f} {H:.0f}" '
        f'width="{W:.0f}" height="{H:.0f}" data-w="{W:.0f}" data-h="{H:.0f}" role="img" '
        f'aria-label="{"The route to the goal" if mode == "route" else "All statements"}: '
        f'{len(ids)} statements; dependencies above, what uses them below">',
        f'<defs><marker id="ah-{mode}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" '
        'orient="auto-start-reverse"><path d="M0,0.6 L7.4,4 L0,7.4 z" class="ah"/></marker></defs>',
        '<g class="edges">',
    ]
    for d, u, pts in lay["edges"]:
        parts.append(f'<path class="e" data-s="{e(d)}" data-t="{e(u)}" d="{_path(pts)}" marker-end="url(#ah-{mode})"/>')
    parts.append("</g>")
    for lx, ly, text in lay["labels"]:
        parts.append(f'<text class="loose-label" x="{lx:.0f}" y="{ly:.0f}">{e(text)}</text>')
    parts.append('<g class="nodes">')
    for n in ids:
        cx, top = lay["nodes"][n]
        i = info[n]
        st = i["status"] if i["status"] in STATUSES else "invalid"
        cls = ["node", f"st-{st}"]
        if i["solid"]:
            cls.append("solid")
        if i["goal"]:
            cls.append("goal")
        if not i["on_route"]:
            cls.append("off")
        if n in lay["hubs"]:
            cls.append("hub")
        kick = ("Goal · " if i["goal"] else "") + f'{i["kind_word"]} {i["num"]}'
        lines = _wrap(i["plain_title"], 29, 2)
        x0 = cx - BOX_W / 2
        parts.append(
            f'<g class="{" ".join(cls)}" data-id="{e(n)}" transform="translate({x0:.1f},{top:.1f})" tabindex="0" '
            f'role="link" aria-label="{e(kick)}: {e(i["plain_title"])}, {e(i["status_text"])}">'
            f'<title>{e(kick)}: {e(i["plain_title"])}\n{e(GLYPH.get(st, "?"))} {e(i["status_text"])}'
            f'{" · solid" if i["solid"] else ""}</title>'
        )
        if i["goal"]:
            parts.append(f'<rect class="halo" x="-4" y="-4" width="{BOX_W + 8}" height="{BOX_H + 8}" rx="9"/>')
        parts.append(f'<rect class="box" width="{BOX_W}" height="{BOX_H}" rx="6"/>')
        parts.append(f'<rect class="acc" x="0" y="0" width="5" height="{BOX_H}" rx="2"/>')
        parts.append(f'<text class="kick" x="14" y="17">{e(kick)}</text>')
        parts.append(f'<text class="stw" x="{BOX_W - 10}" y="17" text-anchor="end">'
                     f'<tspan class="gl">{e(GLYPH.get(st, "?"))}</tspan> {e(st)}</text>')
        parts.append('<text class="ttl" x="14" y="36">' + "".join(
            f'<tspan x="14" dy="{0 if k == 0 else 15}">{e(t)}</tspan>' for k, t in enumerate(lines)) + "</text>")
        parts.append("</g>")
    parts.append("</g></svg>")
    return "".join(parts)


# =====================================================================================================
# the page
# =====================================================================================================
def _date(at: str, with_time: bool = False) -> str:
    if not at:
        return ""
    try:
        dt = datetime.fromisoformat(at.replace("Z", "+00:00"))
    except ValueError:
        return at
    s = f"{dt.day} {dt:%b %Y}"
    return s + (f", {dt:%H:%M} UTC" if with_time else "")


def _qed(body: str) -> str:
    """The end-of-proof mark, set at the end of the last paragraph when there is one."""
    mark = '<span class="qed" aria-label="end of proof">∎</span>'
    if body.endswith("</p>"):
        return body[:-4] + mark + "</p>"
    return body + f'<p class="qed-line">{mark}</p>'


def _chip(status: str, text: str = "", solid: bool = False) -> str:
    st = status if status in STATUSES else "invalid"
    word = text or status
    return (f'<span class="chip st-{st}{" solid" if solid else ""}" title="{e(STATUS_PLAIN.get(st, ""))}">'
            f'<span class="gl" aria-hidden="true">{e(GLYPH.get(st, "?"))}</span>{e(word)}</span>')


class Page:
    def __init__(self, snap: dict, version: str, live: bool, inline_katex: bool = False):
        self.s = snap
        self.version = version
        self.live = live
        self.inline_katex = inline_katex
        self.mh_version = str(snap.get("version") or __version__)
        self.nodes: list[dict] = [n for n in (snap.get("nodes") or []) if isinstance(n, dict) and n.get("id")]
        self.by_id = {n["id"]: n for n in self.nodes}
        route = [r for r in (snap.get("route") or []) if r in self.by_id]
        on = set(route)
        # the order of the argument: the route first, then the rest; both dependencies first
        self.route_nodes = [n for n in self.nodes if n["id"] in on]
        self.off_nodes = [n for n in self.nodes if n["id"] not in on]
        self.num = {n["id"]: i + 1 for i, n in enumerate(self.route_nodes + self.off_nodes)}
        self.goals = [g for g in (snap.get("goals") or [])]
        self.links: dict[str, dict[str, str]] = {}
        for n in self.nodes:
            kw = self.kind_word(n)
            if n.get("kind") == "definition":
                tip = f'{kw} {self.num[n["id"]]}: {mdlite.tex_to_text(n.get("title") or "")}'
                stmt = mdlite.tex_to_text(n.get("statement") or "")
                if stmt:
                    tip += " - " + (stmt if len(stmt) < 240 else stmt[:239] + "…")
            else:
                tip = f'{kw} {self.num[n["id"]]} · {n.get("status_text") or n.get("status")}'
            self.links[n["id"]] = {"kind": n.get("kind") or "", "title": n.get("title") or n["id"], "tip": tip}

    # --- helpers ----------------------------------------------------------------------------------
    def kind_word(self, n: dict) -> str:
        k = n.get("kind") or ""
        return KIND_WORD.get(k, k.capitalize() if k else "Statement")

    def md(self, text: str, shift: int = 2) -> str:
        return mdlite.to_html(text or "", links=self.links, level_shift=shift)

    def title_html(self, n: dict) -> str:
        return mdlite.inline(n.get("title") or n["id"], links=self.links)

    def ref(self, node_id: str, glyph: bool = False) -> str:
        n = self.by_id.get(node_id)
        if n is None:
            return f'<a class="ref missing" href="#s-{e(node_id)}" data-ref="{e(node_id)}" title="not in the blueprint">{e(node_id)}</a>'
        g = f'<span class="gl st-{e(n["status"])}" aria-hidden="true">{e(GLYPH.get(n["status"], "?"))}</span>' if glyph else ""
        return (f'<a class="ref" href="#s-{e(node_id)}" data-ref="{e(node_id)}" title="{e(self.links[node_id]["tip"])}">'
                f'{g}{self.title_html(n)}</a>')

    # --- sections ---------------------------------------------------------------------------------
    def header(self) -> str:
        s = self.s
        title = s.get("title") or s.get("name") or "Untitled problem"
        out = ['<header class="top" id="top">',
               f'<p class="eyebrow">Research blueprint · {e(s.get("name") or "")}</p>',
               f'<h1>{mdlite.inline(title)}</h1>']
        prog = s.get("progress") or {}
        solid, total = int(prog.get("solid") or 0), int(prog.get("total") or 0)
        goals_here = [g for g in self.goals if g in self.by_id]
        if s.get("goal_reached"):
            out.append('<p class="reached"><span class="gl">✔</span> The goal is solid: it and everything it rests on '
                       "is checked.</p>")
        for g in goals_here:
            n = self.by_id[g]
            out.append(f'<section class="goal-box st-{e(n["status"])}" aria-label="The goal">'
                       f'<div class="goal-head"><span class="label">The goal</span>'
                       f'{_chip(n["status"], n.get("status_text") or "", bool(n.get("solid")))}</div>'
                       f'<h2><a class="ref plain" href="#s-{e(g)}" data-ref="{e(g)}">{self.title_html(n)}</a></h2>'
                       f'<div class="prose statement">{self.md(n.get("statement") or "") or "<p class=empty>No statement written yet.</p>"}</div>'
                       "</section>")
        for g in self.goals:
            if g not in self.by_id:
                out.append(f'<section class="goal-box missing"><div class="goal-head"><span class="label">The goal</span></div>'
                           f'<p>Not written yet: the statement that answers the problem belongs in '
                           f'<code>blueprint/{e(g)}.md</code>.</p></section>')
        if total:
            route_states = [n for n in self.route_nodes]
            not_solid: dict[str, int] = {}
            for n in route_states:
                if not n.get("solid"):
                    not_solid[n["status"]] = not_solid.get(n["status"], 0) + 1
            segs = [f'<span class="seg solid" style="flex:{solid}" title="{solid} solid"></span>'] if solid else []
            legend = [f'<span><i class="sw solid"></i>{solid} solid</span>'] if solid else []
            for st in STATUSES:
                k = not_solid.get(st)
                if k:
                    segs.append(f'<span class="seg st-{st}" style="flex:{k}" title="{k} {st}"></span>')
                    word = st + (" (not yet solid)" if st in ("reviewed", "verified", "cited") else "")
                    legend.append(f'<span><i class="sw st-{st}"></i>{k} {e(word)}</span>')
            out.append(
                '<div class="progress">'
                f'<p class="progress-line"><strong>{solid} of {total}</strong> statements on the route to the goal are '
                f'solid.</p><div class="bar" role="img" aria-label="{solid} of {total} solid">{"".join(segs)}</div>'
                f'<p class="bar-legend">{"".join(legend)}</p></div>')
        elif self.nodes:
            out.append('<p class="progress-line">No route to the goal yet: no statement on it.</p>')
        meta = [f'Generated {e(_date(s.get("generated_at") or "", True))}']
        sp = s.get("spent") or {}
        if sp.get("runs"):
            meta.append(f'Unattended runs: {int(sp["runs"])}, {float(sp.get("hours") or 0):.1f} h, '
                        f'${float(sp.get("usd") or 0):.2f}')
        if self.live:
            meta.append('<span class="live" title="This page reloads itself when the project changes.">live</span>')
        out.append(f'<p class="meta-line">{" · ".join(meta)}</p>')
        out.append("</header>")
        return "".join(out)

    def nav(self, has: dict[str, int]) -> str:
        items = [("needs", "Needs you"), ("next", "Next"), ("route", "The route"), ("statements", "Statements"),
                 ("dead-ends", "Dead ends"), ("journal", "Journal"), ("problem", "The problem"), ("runs", "Runs")]
        links = []
        for key, word in items:
            if key in has:
                count = has[key]
                c = f' <span class="n">{count}</span>' if count >= 0 and key in ("needs", "statements", "dead-ends") else ""
                links.append(f'<a href="#{key}">{word}{c}</a>')
        return '<nav class="toc" aria-label="Sections">' + "".join(links) + "</nav>"

    def needs(self) -> str:
        qs = [j for j in (self.s.get("journal") or []) if j.get("open")]
        if not qs:
            return ""
        out = [f'<section id="needs" class="block needs"><h2>Needs you <span class="n">{len(qs)}</span></h2>',
               '<p class="lede">Only you can settle these. The agents go on with other work meanwhile.</p>']
        for i, q in enumerate(qs, 1):
            cmd = f'mh answer {i} "..."'
            block = ('<p class="blocking"><span class="gl" aria-hidden="true">■</span> An unattended run waits for '
                     "this: <code>mh run</code> stops until it is answered.</p>") if q.get("blocking") else ""
            out.append(f'<article class="question{" is-blocking" if q.get("blocking") else ""}" id="j-{e(q["id"])}">'
                       f'<p class="qnum">Question {i}</p><h3>{mdlite.inline(q.get("title") or q["id"])}</h3>'
                       f'<p class="when">asked {e(_date(q.get("at") or ""))}</p>{block}'
                       + (f'<div class="prose">{self.md(q.get("body") or "", 3)}</div>' if (q.get("body") or "").strip() else "")
                       + self.related(q)
                       + f'<div class="cmd"><code>{e(cmd)}</code><button type="button" class="copy" data-copy="{e(cmd)}">'
                         "Copy</button></div></article>")
        out.append("</section>")
        return "".join(out)

    def related(self, j: dict) -> str:
        ns = [n for n in (j.get("nodes") or []) if n]
        if not ns:
            return ""
        return '<p class="related">About: ' + ", ".join(self.ref(n) for n in ns) + "</p>"

    def next_block(self) -> str:
        steps = self.s.get("next") or []
        if not steps:
            return ""
        out = ['<section id="next" class="block"><h2>Next</h2>',
               '<p class="lede">What is worth doing on the route, most valuable first.</p><ol class="next">']
        for i, st in enumerate(steps):
            hidden = ' class="more" hidden' if i >= 6 else ""
            act = st.get("action") or ""
            node = st.get("node") or ""
            target = self.ref(node, glyph=True) if node else ""
            out.append(f'<li{hidden}><span class="act act-{e(act)}">{e(ACTION_WORD.get(act, act.capitalize()))}</span>'
                       f'<span class="what">{target}<span class="why">{mdlite.inline(st.get("why") or "", links=self.links)}</span></span></li>')
        out.append("</ol>")
        if len(steps) > 6:
            out.append(f'<button type="button" class="linkish" id="more-next">and {len(steps) - 6} more</button>')
        out.append("</section>")
        return "".join(out)

    def node_info(self) -> dict[str, dict]:
        info = {}
        for n in self.nodes:
            info[n["id"]] = {
                "uses": [u for u in (n.get("uses") or []) if u in self.by_id],
                "status": n.get("status") or "open", "status_text": n.get("status_text") or n.get("status") or "",
                "solid": bool(n.get("solid")), "goal": bool(n.get("is_goal")), "on_route": bool(n.get("on_route")),
                "kind": n.get("kind") or "", "kind_word": self.kind_word(n), "num": self.num[n["id"]],
                "plain_title": mdlite.tex_to_text(n.get("title") or n["id"]) or n["id"],
            }
        return info

    def route_block(self, info: dict[str, dict]) -> str:
        if not self.nodes:
            return ""
        route_ids = [n["id"] for n in self.route_nodes]
        all_ids = [n["id"] for n in self.route_nodes + self.off_nodes]
        # A goal that nothing is linked to yet (a fresh import, a goal just stated) has no route to draw: a lone
        # box would hide everything that exists. Show it all, and say why.
        bare = bool(route_ids) and bool(self.off_nodes) and all(n.get("is_goal") for n in self.route_nodes)
        has_route = bool(route_ids) and not bare
        out = ['<section id="route" class="block wide"><div class="narrow"><h2>The route</h2>']
        if bare:
            out.append(f'<p class="lede">The goal has no route yet: none of the {len(self.off_nodes)} statements below is '
                       "linked from it, so nothing says how the goal would follow. Here is everything that has been "
                       "written; the goal is the box marked GOAL. To build the route, link the statements the goal "
                       "rests on in its plan, as <code>[[their-id]]</code>.</p>")
        elif has_route:
            out.append('<p class="lede">What the goal rests on. Each box is a statement; an arrow runs from a statement '
                       "to one that uses it, so the foundations are at the top and the goal at the bottom. Click a box "
                       "to read it.</p>")
        else:
            out.append('<p class="lede">The goal is not in the blueprint yet, so there is no route; here is everything '
                       "that has been written.</p>")
        out.append("</div>")
        tools = ['<div class="graph-tools">']
        if has_route and len(all_ids) > len(route_ids):
            tools.append('<div class="seg-ctl" role="group" aria-label="Which statements">'
                         f'<button type="button" data-mode="route" aria-pressed="true">Route to the goal <span class="n">{len(route_ids)}</span></button>'
                         f'<button type="button" data-mode="all" aria-pressed="false">Everything <span class="n">{len(all_ids)}</span></button></div>')
        tools.append('<div class="zoom" role="group" aria-label="Zoom"><button type="button" data-zoom="out" aria-label="Zoom out">−</button>'
                     '<button type="button" data-zoom="fit">Fit</button><button type="button" data-zoom="in" aria-label="Zoom in">+</button></div></div>')
        out += tools
        first = "route" if has_route else "all"
        out.append(f'<div class="graph" id="graph" data-mode="{first}" tabindex="-1">')
        out.append(graph_svg(route_ids if has_route else all_ids, info, first))
        out.append("</div>")
        if has_route and len(all_ids) > len(route_ids):
            # everything else is laid out now but only put into the page when asked for
            out.append(f'<template id="graph-all">{graph_svg(all_ids, info, "all")}</template>')
        out.append('<p class="graph-legend">' + "".join(
            f'<span class="lg st-{st}"><i class="mini"></i><span class="gl">{e(GLYPH[st])}</span> {st}</span>' for st in STATUSES)
            + '<span class="lg solid-lg"><i class="mini solid"></i>filled: solid</span></p>')
        out.append("</section>")
        return "".join(out)

    def card(self, n: dict) -> str:
        nid = n["id"]
        st = n.get("status") or "open"
        num = self.num[nid]
        cls = ["card", f"st-{st}"]
        if n.get("solid"):
            cls.append("solid")
        if n.get("is_goal"):
            cls.append("goal")
        if n.get("error"):
            cls.append("broken")
        q = " ".join([nid, n.get("title") or "", mdlite.tex_to_text(n.get("statement") or ""),
                      n.get("kind") or ""]).lower()
        q = "".join(c for c in unicodedata.normalize("NFKD", q) if not unicodedata.combining(c))
        kw = self.kind_word(n)
        out = [f'<article class="{" ".join(cls)}" id="s-{e(nid)}" data-id="{e(nid)}" data-status="{e(st)}" '
               f'data-kind="{e(n.get("kind") or "")}" data-route="{1 if n.get("on_route") else 0}" data-q="{e(q)}">',
               '<header class="card-head"><div class="kicker">'
               f'<span class="kind">{"<b>Goal</b> · " if n.get("is_goal") else ""}{e(kw)} {num}</span>'
               f'<a class="id" href="#s-{e(nid)}" title="{e(n.get("file") or "")}">{e(nid)}</a></div>'
               f'<h3 class="title">{self.title_html(n)}</h3>'
               f'<div class="status-line">{_chip(st, n.get("status_text") or "", bool(n.get("solid")))}'
               + ('<span class="solid-word">solid</span>' if n.get("solid") else "")
               + "</div></header>"]
        if n.get("error"):
            out.append('<div class="broken-note"><p><b>This file could not be read as a statement.</b> Repair it and '
                       f'run <code>mh check</code>.</p><pre><code>{e(n.get("file") or "")}: {e(n["error"])}</code></pre></div>')
        reasons = [f"<li>{mdlite.inline(t)}</li>" for t in (n.get("notes") or []) if t and t != n.get("error")]
        weak = [w for w in (n.get("weak") or []) if w]
        if weak:
            reasons.append('<li>rests on what is not solid yet: ' + ", ".join(self.ref(w, glyph=True) for w in weak) + "</li>")
        if reasons:
            out.append(f'<ul class="why">{"".join(reasons)}</ul>')
        stmt = self.md(n.get("statement") or "", 3)
        out.append(f'<div class="prose statement">{stmt or "<p class=empty>No statement written yet.</p>"}</div>')
        if n.get("kind") == "cited" and n.get("source"):
            out.append(f'<p class="source"><span class="k">Source</span> {mdlite.inline(n["source"])}</p>')
        proof = n.get("proof") or ""
        if proof.strip():
            is_open = len(proof) <= LONG_PROOF
            words = len(proof.split())
            out.append(f'<details class="proof" id="p-{e(nid)}"{" open" if is_open else ""}>'
                       f'<summary><span class="sum-t">Proof</span><span class="sum-m">{words} word{"s" if words != 1 else ""}</span></summary>'
                       f'<div class="prose">{_qed(self.md(proof, 3))}</div></details>')
        for k, (title, text) in enumerate((n.get("sections") or {}).items()):
            if not (text or "").strip():
                continue
            is_open = len(text) <= LONG_PROOF
            out.append(f'<details class="section sec-{e(re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-"))}" id="x-{e(nid)}-{k}"{" open" if is_open else ""}>'
                       f'<summary><span class="sum-t">{mdlite.inline(title)}</span></summary>'
                       f'<div class="prose">{self.md(text, 3)}</div></details>')
        rows = []
        uses = [u for u in (n.get("uses") or [])]
        if uses:
            rows.append(("Uses", ", ".join(self.ref(u, glyph=True) for u in uses)))
        missing = [m for m in (n.get("missing_uses") or []) if m]
        if missing:
            rows.append(("Missing", '<span class="missing-list">' + ", ".join(
                f'<span class="ref missing" title="not in the blueprint: write blueprint/{e(m)}.md">{e(m)}</span>'
                for m in missing) + '</span> <span class="hint">used, but not in the blueprint</span>'))
        if n.get("used_by"):
            rows.append(("Used by", ", ".join(self.ref(u, glyph=True) for u in n["used_by"])))
        if n.get("source") and n.get("kind") != "cited":
            rows.append(("Source", mdlite.inline(n["source"])))
        if n.get("lean"):
            rows.append(("Lean", " ".join(f"<code>{e(d)}</code>" for d in n["lean"])))
        if n.get("check"):
            rows.append(("Computation", f'<code>{e(n["check"])}</code>'))
        if n.get("bounds"):
            rows.append(("Bounds", f'<span class="bounds">{mdlite.inline(n["bounds"])}</span>'))
        rows.append(("File", f'<code class="file">{e(n.get("file") or "")}</code>'))
        out.append('<dl class="facts">' + "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in rows) + "</dl>")
        checks = [c for c in (n.get("checks") or []) if isinstance(c, dict)]
        if checks:
            last = checks[-1]
            items = []
            for i, c in reversed(list(enumerate(checks))):
                v = c.get("verdict") or ""
                older = "" if c.get("current", True) else '<span class="older">of an older text</span>'
                model = f' · {e(c["model"])}' if c.get("model") else ""
                body = (c.get("body") or "").strip()
                inner = (f'<div class="prose report">{self.md(body, 3)}</div>' if body else '<p class="empty">No report.</p>')
                items.append(
                    f'<li><details id="c-{e(nid)}-{i}"><summary><span class="verdict v-{e(v)}">{e(v)}</span>'
                    f'<span class="ck">{e(c.get("kind") or "")}</span> by {e(c.get("by") or "someone")}{model}'
                    f'<span class="when">{e(_date(c.get("at") or "", True))}</span>{older}</summary>'
                    f'{inner}<p class="file"><code>{e(c.get("file") or "")}</code></p></details></li>')
            out.append(f'<details class="checks" id="c-{e(nid)}"><summary><span class="sum-t">Checks</span>'
                       f'<span class="sum-m">{len(checks)} · latest: {e(last.get("kind") or "")} '
                       f'<span class="v-{e(last.get("verdict") or "")}">{e(last.get("verdict") or "")}</span>, '
                       f'{e(_date(last.get("at") or ""))}{"" if last.get("current", True) else ", of an older text"}</span></summary>'
                       f'<ol class="checklist">{"".join(items)}</ol></details>')
        out.append("</article>")
        return "".join(out)

    def statements(self) -> str:
        if not self.nodes:
            return ('<section id="statements" class="block empty-state"><h2>Nothing yet</h2>'
                    "<p>This project has no statements yet. Open your agent program in this folder (for example "
                    "<code>claude</code> or <code>codex</code>) and say:</p>"
                    '<p class="say">set up the problem with me</p>'
                    "<p>It interviews you, writes the problem down in your words and sketches a first route to the goal. "
                    "This page fills in as the work goes on.</p></section>")
        counts: dict[str, int] = {}
        kinds: dict[str, int] = {}
        for n in self.nodes:
            counts[n["status"]] = counts.get(n["status"], 0) + 1
            kinds[n.get("kind") or ""] = kinds.get(n.get("kind") or "", 0) + 1
        chips = "".join(
            f'<button type="button" class="fchip st-{st}" data-status="{st}" aria-pressed="false">'
            f'<span class="gl">{e(GLYPH[st])}</span>{st} <span class="n">{counts[st]}</span></button>'
            for st in STATUSES if counts.get(st))
        for st in counts:
            if st not in STATUSES:
                chips += (f'<button type="button" class="fchip st-invalid" data-status="{e(st)}" aria-pressed="false">'
                          f'{e(st)} <span class="n">{counts[st]}</span></button>')
        kind_opts = "".join(f'<option value="{e(k)}">{e(KIND_WORD.get(k, k or "no kind"))} ({c})</option>'
                            for k, c in sorted(kinds.items(), key=lambda kv: list(KIND_WORD).index(kv[0])
                                               if kv[0] in KIND_WORD else 99))
        route_toggle = ""
        if self.route_nodes and self.off_nodes:
            route_toggle = ('<label class="check"><input type="checkbox" id="f-route"> only the route to the goal</label>')
        out = ['<section id="statements" class="block"><h2>Statements</h2>',
               '<p class="lede">In the order of the argument: what a statement uses comes before it.</p>',
               '<div class="filters" role="search">'
               '<input type="search" id="f-q" placeholder="Search titles, ids, statements" aria-label="Search statements">'
               f'<select id="f-kind" aria-label="Kind"><option value="">all kinds</option>{kind_opts}</select>'
               f'{route_toggle}<div class="fchips" role="group" aria-label="Status">{chips}</div>'
               '<p class="fcount" id="f-count" aria-live="polite"></p></div>']
        if self.route_nodes:
            out.append('<div class="group" data-group="route">')
            if self.off_nodes:
                out.append('<h3 class="group-h">On the route to the goal</h3>')
            out += [self.card(n) for n in self.route_nodes]
            out.append("</div>")
        if self.off_nodes:
            out.append('<div class="group" data-group="off">')
            if self.route_nodes:
                out.append('<h3 class="group-h">Not on the route to the goal</h3>'
                           '<p class="lede small">Written, but the goal does not rest on them (yet).</p>')
            out += [self.card(n) for n in self.off_nodes]
            out.append("</div>")
        out.append('<p class="none-shown" id="f-none" hidden>No statement matches. '
                   '<button type="button" class="linkish" id="f-reset">Show all</button></p>')
        out.append("</section>")
        return "".join(out)

    def dead_ends(self) -> str:
        dead = [j for j in (self.s.get("journal") or []) if j.get("kind") == "dead-end"]
        if not dead:
            return ""
        out = [f'<section id="dead-ends" class="block dead"><h2>Dead ends <span class="n">{len(dead)}</span></h2>',
               '<p class="lede">Approaches that were tried and did not work, and why. They are kept so that nobody '
               "pays for the same failure twice, and so that each can be taken up again if what killed it changes.</p>"]
        for d in reversed(dead):
            body = (d.get("body") or "").strip()
            out.append(f'<article class="dead-end" id="j-{e(d["id"])}"><h3>{mdlite.inline(d.get("title") or d["id"])}</h3>'
                       f'<p class="when">{e(_date(d.get("at") or ""))}</p><dl>'
                       + (f'<dt>Why it died</dt><dd>{mdlite.inline(d["why"], links=self.links)}</dd>' if d.get("why") else "")
                       + (f'<dt>Would reopen it</dt><dd>{mdlite.inline(d["reopen_if"], links=self.links)}</dd>' if d.get("reopen_if") else "")
                       + "</dl>"
                       + (f'<div class="prose">{self.md(body, 3)}</div>' if body else "")
                       + self.related(d) + "</article>")
        out.append("</section>")
        return "".join(out)

    def journal(self) -> str:
        rest = [j for j in (self.s.get("journal") or []) if j.get("kind") != "dead-end" and not j.get("open")]
        if not rest:
            return ""
        mark = {"note": "·", "decision": "!", "question": "?"}
        word = {"note": "note", "decision": "decision", "question": "answered"}
        out = ['<section id="journal" class="block"><h2>Journal</h2><ol class="journal">']
        for j in sorted(rest, key=lambda j: (j.get("at") or "", j.get("id") or ""), reverse=True):
            body = (j.get("body") or "").strip()
            k = j.get("kind") or "note"
            head = (f'<span class="jdate">{e(_date(j.get("at") or ""))}</span>'
                    f'<span class="jkind jk-{e(k)}" title="{e(word.get(k, k))}">{e(mark.get(k, "·"))} {e(word.get(k, k))}</span>'
                    f'<span class="jtitle">{mdlite.inline(j.get("title") or j["id"])}</span>')
            answer = (j.get("answer") or "").strip() if k == "question" else ""
            if answer:
                who = j.get("answered_by") or ""
                who = "you" if who.startswith("human:") or not who else who
                when = _date(j.get("answered_at") or "")
                out.append(f'<li id="j-{e(j["id"])}"><div class="jrow">{head}</div>'
                           f'<div class="answer"><p class="ans-h">{e(who.capitalize() if who == "you" else who)} answered'
                           f'{" on " + e(when) if when else ""}:</p><div class="prose">{self.md(answer, 3)}</div>'
                           + (f'<details class="ctx"><summary>the question\'s context</summary><div class="prose">'
                              f'{self.md(body, 3)}</div></details>' if body else "")
                           + f'{self.related(j)}</div></li>')
            elif body or j.get("nodes"):
                out.append(f'<li><details id="j-{e(j["id"])}"><summary>{head}</summary>'
                           f'<div class="prose">{self.md(body, 3)}</div>{self.related(j)}</details></li>')
            else:
                out.append(f'<li id="j-{e(j["id"])}"><div class="jrow">{head}</div></li>')
        out.append("</ol></section>")
        return "".join(out)

    def problem(self) -> str:
        text = self.s.get("problem") or ""
        lines = text.strip().split("\n")
        if lines and lines[0].startswith("# "):
            lines = lines[1:]
        body = "\n".join(lines).strip()
        frozen = self.s.get("problem_frozen")
        state = ('<span class="pstate ok">accepted as written</span>' if frozen else
                 '<span class="pstate">not accepted yet, or changed since: <code>mh problem accept</code></span>')
        if not body:
            return ('<section id="problem" class="block"><h2>The problem</h2>'
                    "<p class=\"empty\">PROBLEM.md is empty: the problem has not been written down yet.</p></section>")
        return (f'<section id="problem" class="block"><details class="problem" id="d-problem"><summary><h2>The problem</h2>'
                f'{state}<span class="sum-m">in the mathematician\'s words, from PROBLEM.md</span></summary>'
                f'<div class="prose">{self.md(body, 1)}</div></details></section>')

    def runs(self) -> str:
        rows = [r for r in (self.s.get("runs") or []) if isinstance(r, dict)]
        if not rows:
            return ""

        def pair(v: object) -> tuple[str, str]:
            if isinstance(v, list | tuple) and len(v) == 2:
                return str(v[0]), str(v[1])
            return "", ""

        body = []
        tot_usd = tot_s = 0.0
        for r in rows:
            sb, sa = pair(r.get("solid"))
            rb, ra = pair(r.get("route"))
            usd = float(r.get("usd") or 0)
            secs = float(r.get("seconds") or 0)
            tot_usd += usd
            tot_s += secs
            model = " · ".join(x for x in (str(r.get("host") or ""), str(r.get("model") or "")) if x)
            moved = sb != sa and sb != ""
            err = f'<span class="err">{e(r["error"])}</span>' if r.get("error") else ""
            # a cycle of `mh run` moved the route; a referee started with `mh review --via` is named by what it read
            change = f"{e(sb)}/{e(rb)} → {e(sa)}/{e(ra)}" if sb != "" else e(str(r.get("what") or ""))
            body.append(f'<tr title="{e((r.get("summary") or "")[-400:])}"><td>{e(_date(r.get("at") or "", True))}</td>'
                        f"<td>{e(model)}{err}</td><td class=num>{secs / 60:.0f}</td><td class=num>${usd:.2f}</td>"
                        f'<td class="num{" moved" if moved else ""}">{change}</td></tr>')
        return ('<section id="runs" class="block"><h2>Runs</h2><p class="lede">Every run the harness started: the cycles of '
                '<code>mh run</code> and the referees of <code>mh review --via</code>, one row each.</p><div class="table"><table class="runs"><thead><tr><th>Date</th><th>Model</th>'
                '<th class=num>Minutes</th><th class=num>Cost</th><th class=num>Solid before → after</th></tr></thead>'
                f'<tbody>{"".join(body)}</tbody><tfoot><tr><td>{len(rows)} run{"" if len(rows) == 1 else "s"}</td><td></td>'
                f'<td class=num>{tot_s / 60:.0f}</td><td class=num>${tot_usd:.2f}</td><td></td></tr></tfoot></table></div></section>')

    def footer(self) -> str:
        legend = " · ".join(f'<span class="lg st-{st}"><span class="gl">{e(GLYPH[st])}</span> <b>{st}</b>: {e(STATUS_PLAIN[st])}</span>'
                            for st in STATUSES)
        return ('<footer class="foot"><p class="legend"><b>How to read the statuses.</b> ' + legend +
                ". A statement is <b>solid</b> when it is reviewed, verified, cited or a definition, and everything it "
                "uses is solid. Nobody writes a status down: it is computed from the checks on record.</p>"
                f'<p class="colophon">mathharness {e(self.mh_version)} · generated {e(_date(self.s.get("generated_at") or "", True))}'
                "</p></footer>")

    def data_json(self, info: dict[str, dict]) -> str:
        data = {
            "version": self.version, "live": self.live,
            "nodes": {nid: {"t": i["plain_title"], "k": i["kind_word"], "kind": self.by_id[nid].get("kind") or "",
                            "s": i["status"], "d": i["uses"], "n": i["num"]} for nid, i in info.items()},
        }
        raw = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
        return raw.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")

    def html(self) -> str:
        info = self.node_info()
        parts = {
            "needs": self.needs(), "next": self.next_block(), "route": self.route_block(info),
            "statements": self.statements(), "dead-ends": self.dead_ends(), "journal": self.journal(),
            "problem": self.problem(), "runs": self.runs(),
        }
        counts = {"needs": sum(1 for j in (self.s.get("journal") or []) if j.get("open")),
                  "statements": len(self.nodes),
                  "dead-ends": sum(1 for j in (self.s.get("journal") or []) if j.get("kind") == "dead-end")}
        has = {k: counts.get(k, -1) for k, v in parts.items() if v}
        title = mdlite.tex_to_text(self.s.get("title") or self.s.get("name") or "mathharness")
        katex_css = '<link rel="stylesheet" href="katex/katex.min.css">'
        katex_js = '<script src="katex/katex.min.js"></script>'
        if self.inline_katex:
            css, js = _katex_inline()
            katex_css, katex_js = f"<style>{css}</style>", f"<script>{js}</script>"
        return (
            "<!doctype html>\n"
            f'<html lang="en" data-version="{e(self.version)}"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            '<meta name="color-scheme" content="light dark">'
            f'<meta name="generator" content="mathharness {e(self.mh_version)}">'
            f"<title>{e(title)}</title>"
            + katex_css
            + f"<style>{CSS}</style></head><body>"
            '<a class="skip" href="#statements">Skip to the statements</a>'
            f'<div class="page">{self.header()}{self.nav(has)}<main>'
            + "".join(parts.values())
            + f"</main>{self.footer()}</div>"
            f'<script type="application/json" id="mh-data">{self.data_json(info)}</script>'
            + katex_js
            + f"<script>{JS}</script></body></html>\n"
        )


def render(snap: dict, version: str = "", live: bool = False, inline_katex: bool = False) -> str:
    """The page for a snapshot (see model.snapshot), as one HTML string."""
    snap = dict(snap)
    if not snap.get("generated_at"):
        snap["generated_at"] = datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
    return Page(snap, version or version_of(snap), live, inline_katex=inline_katex).html()


# =====================================================================================================
# style
# =====================================================================================================
CSS = r"""
:root{
  --paper:#fbfaf7; --card:#ffffff; --tint:#f4f2ec; --ink:#1e2126; --ink2:#454a52; --muted:#6f747c; --rule:#e3dfd6;
  --rule2:#d3cec3; --link:#2f5788; --focus:#2f5788; --flash:#fff3c4; --shadow:0 1px 2px rgba(30,30,30,.04);
  --c-open:#7b818a; --c-claimed:#a76a12; --c-gap:#b33a2c; --c-reviewed:#2c7a4b; --c-verified:#17663b;
  --c-refuted:#8e2323; --c-cited:#2e649a; --c-definition:#5a6776; --c-invalid:#8a3b8f;
  --serif:"Iowan Old Style","Palatino Linotype",Palatino,"Book Antiqua","URW Palladio L",Charter,"Bitstream Charter",Cambria,Georgia,"Liberation Serif",serif;
  --sans:system-ui,-apple-system,"Segoe UI",Inter,Roboto,"Helvetica Neue",Arial,sans-serif;
  --mono:ui-monospace,"SF Mono",Menlo,"JetBrains Mono",Consolas,"Liberation Mono",monospace;
  --measure:44rem; color-scheme:light;
}
@media (prefers-color-scheme:dark){:root{
  --paper:#141619; --card:#1a1d21; --tint:#21252a; --ink:#e6e3dc; --ink2:#c4c1ba; --muted:#8f949b; --rule:#2b3036;
  --rule2:#3a4047; --link:#93b4e3; --focus:#93b4e3; --flash:#3b3420; --shadow:none;
  --c-open:#9aa1aa; --c-claimed:#d8a54a; --c-gap:#e8705f; --c-reviewed:#62bf88; --c-verified:#7fd9a2;
  --c-refuted:#e46d6d; --c-cited:#7eb0e3; --c-definition:#a6b0bd; --c-invalid:#d08ad4; color-scheme:dark;
}}
.st-open{--st:var(--c-open)} .st-claimed{--st:var(--c-claimed)} .st-gap{--st:var(--c-gap)}
.st-reviewed{--st:var(--c-reviewed)} .st-verified{--st:var(--c-verified)} .st-refuted{--st:var(--c-refuted)}
.st-cited{--st:var(--c-cited)} .st-definition{--st:var(--c-definition)} .st-invalid{--st:var(--c-invalid)}
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-padding-top:12px}
body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.55 var(--sans);text-rendering:optimizeLegibility}
a{color:var(--link);text-decoration:none} a:hover{text-decoration:underline}
:focus-visible{outline:2px solid var(--focus);outline-offset:2px;border-radius:3px}
code{font:.86em/1.4 var(--mono);background:var(--tint);border-radius:3px;padding:.08em .3em;overflow-wrap:anywhere}
pre{background:var(--tint);border-radius:5px;padding:.7rem .9rem;overflow:auto;font:.84em/1.45 var(--mono)}
pre code{background:none;padding:0;font-size:inherit}
button{font:inherit;color:inherit}
.skip{position:absolute;left:-999px}.skip:focus{left:8px;top:8px;background:var(--card);padding:.4rem .6rem;z-index:9}
.page{max-width:var(--measure);margin:0 auto;padding:0 16px 3rem}
h1,h2,h3{font-family:var(--serif);font-weight:600;letter-spacing:.005em;line-height:1.25;color:var(--ink)}
.n{font:500 .72rem/1 var(--sans);color:var(--muted);background:var(--tint);border-radius:999px;padding:.2em .5em;
  vertical-align:.15em;margin-left:.25em;font-variant-numeric:tabular-nums}
.lede{color:var(--ink2);margin:.2rem 0 1rem;max-width:40rem}.lede.small{font-size:.92rem}
.empty{color:var(--muted);font-style:italic}

/* header */
.top{padding:2.6rem 0 1.2rem;border-bottom:1px solid var(--rule)}
.eyebrow{margin:0 0 .4rem;font:600 .72rem/1.2 var(--sans);letter-spacing:.09em;text-transform:uppercase;color:var(--muted)}
.top h1{font-size:clamp(1.65rem,4.2vw,2.35rem);margin:0 0 1.2rem;font-weight:600}
.goal-box{border:1px solid var(--rule2);border-left:4px solid var(--st,var(--rule2));background:var(--card);
  border-radius:6px;padding:.9rem 1.1rem .4rem;margin:0 0 1.1rem;box-shadow:var(--shadow)}
.goal-box.missing{border-left-color:var(--c-open);border-left-style:dashed}
.goal-head{display:flex;align-items:center;gap:.6rem;flex-wrap:wrap}
.goal-head .label,.kicker .kind,.group-h{font:600 .7rem/1.2 var(--sans);letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.goal-box h2{font-size:1.25rem;margin:.35rem 0 .2rem}
.goal-box h2 a{color:inherit}
.reached{background:color-mix(in srgb,var(--c-verified) 10%,var(--card));border:1px solid color-mix(in srgb,var(--c-verified) 40%,transparent);
  border-radius:6px;padding:.6rem .9rem;color:var(--ink)}
.reached .gl{color:var(--c-verified);margin-right:.3rem}
.progress{margin:.4rem 0 .2rem}
.progress-line{margin:.2rem 0 .45rem;font-size:1rem}
.bar{display:flex;height:9px;border-radius:5px;overflow:hidden;background:var(--tint);gap:2px}
.seg{min-width:3px}
.seg.solid{background:var(--c-verified)}
.seg[class*="st-"]{background:repeating-linear-gradient(135deg,color-mix(in srgb,var(--st) 55%,transparent) 0 3px,
  color-mix(in srgb,var(--st) 22%,transparent) 3px 6px)}
.bar-legend{display:flex;flex-wrap:wrap;gap:.25rem 1rem;margin:.45rem 0 0;font-size:.82rem;color:var(--ink2)}
.sw{display:inline-block;width:.75rem;height:.55rem;border-radius:2px;margin-right:.35rem;vertical-align:.05em}
.sw.solid{background:var(--c-verified)}
.sw[class*="st-"]{background:repeating-linear-gradient(135deg,color-mix(in srgb,var(--st) 60%,transparent) 0 2px,color-mix(in srgb,var(--st) 25%,transparent) 2px 4px)}
.meta-line{margin:.9rem 0 0;font-size:.8rem;color:var(--muted)}
.live{color:var(--c-reviewed);font-weight:600}
.live::before{content:"";display:inline-block;width:.45rem;height:.45rem;border-radius:50%;background:currentColor;margin-right:.3rem;vertical-align:.05em}

/* contents */
.toc{display:flex;flex-wrap:wrap;gap:.15rem 1.1rem;padding:.7rem 0;border-bottom:1px solid var(--rule);font-size:.86rem}
.toc a{color:var(--ink2)} .toc a:hover{color:var(--link)}
@media (min-width:1220px){
  .toc{position:fixed;top:2.6rem;left:max(16px,calc((100vw - var(--measure))/2 - 13.5rem));width:11rem;flex-direction:column;
    border:0;gap:.35rem;padding:0;font-size:.84rem}
  .toc a{display:flex;justify-content:space-between;align-items:baseline}
}

/* sections */
.block{padding:2.2rem 0 .6rem;border-bottom:1px solid var(--rule)}
.block>h2,.block .narrow>h2{font-size:1.45rem;margin:0 0 .3rem}
.block.wide{width:min(76rem,calc(100vw - 32px));margin-left:50%;transform:translateX(-50%)}
.block.wide .narrow{max-width:calc(var(--measure) - 32px);margin:0 auto}
@media (min-width:1220px){
  .block.wide{margin-left:0;transform:none;width:min(84rem,calc(50vw + var(--measure)/2 - 56px))}
  .block.wide .narrow{margin:0}
}
@media (max-width:calc(44rem + 1px)){.block.wide .narrow{max-width:none}}

/* needs you */
.question{background:var(--card);border:1px solid var(--rule2);border-left:4px solid var(--c-claimed);border-radius:6px;padding:.9rem 1.1rem;margin:0 0 1rem}
.question h3{font-size:1.12rem;margin:0}
.when{margin:.1rem 0 .4rem;font-size:.8rem;color:var(--muted)}
.cmd{display:flex;align-items:stretch;gap:.5rem;margin:.6rem 0 .1rem;flex-wrap:wrap}
.cmd code{flex:1 1 16rem;padding:.45rem .6rem;font-size:.84rem;display:flex;align-items:center}
.copy,.zoom button,.seg-ctl button,.fchip,.linkish{cursor:pointer}
.copy{border:1px solid var(--rule2);background:var(--card);border-radius:5px;padding:.3rem .8rem;font-size:.84rem}
.copy:hover{border-color:var(--link);color:var(--link)} .copy.ok{color:var(--c-reviewed);border-color:var(--c-reviewed)}
.related{font-size:.86rem;color:var(--ink2);margin:.3rem 0}

.qnum{margin:0 0 .1rem;font:600 .7rem/1.2 var(--sans);letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.question.is-blocking{border-left-color:var(--c-gap)}
.blocking{margin:.3rem 0 .4rem;font-size:.86rem;color:var(--c-gap);font-weight:600}
.blocking .gl{font-size:.7em;vertical-align:.12em;margin-right:.3rem}
.blocking code{font-weight:400}

/* next */
.next{list-style:none;padding:0;margin:0;counter-reset:nx}
.next li{display:flex;gap:.8rem;align-items:baseline;padding:.5rem 0;border-top:1px solid var(--rule)}
.next li:first-child{border-top:0}
.act{flex:0 0 4.6rem;font:600 .72rem/1.6 var(--sans);letter-spacing:.06em;text-transform:uppercase;color:var(--ink2)}
.act-fix,.act-reroute{color:var(--c-gap)} .act-review,.act-verify{color:var(--c-claimed)}
.what{display:flex;flex-direction:column}
.why{color:var(--muted);font-size:.88rem}
.linkish{background:none;border:0;padding:.3rem 0;color:var(--link);font-size:.9rem}
.gl,.graph-svg .gl{font-family:"Segoe UI Symbol","Apple Symbols","DejaVu Sans","Noto Sans Symbols 2",var(--sans);font-style:normal}
.ref>.gl{color:var(--st);margin-right:.28em;font-size:.85em}
.ref.term{color:inherit;text-decoration:underline dotted color-mix(in srgb,var(--ink) 45%,transparent);text-underline-offset:.18em;text-decoration-thickness:1px}
.ref.term:hover{color:var(--link)}
.ref.missing{color:var(--c-gap);text-decoration:underline wavy;text-decoration-thickness:1px}

/* graph */
.graph-tools{display:flex;justify-content:space-between;align-items:center;gap:.6rem;flex-wrap:wrap;margin:.4rem 0 .5rem}
.seg-ctl,.zoom{display:inline-flex;border:1px solid var(--rule2);border-radius:6px;overflow:hidden;background:var(--card)}
.seg-ctl button,.zoom button{border:0;background:none;padding:.32rem .75rem;font-size:.84rem;color:var(--ink2)}
.seg-ctl button+button,.zoom button+button{border-left:1px solid var(--rule2)}
.seg-ctl button[aria-pressed="true"]{background:var(--tint);color:var(--ink);font-weight:600}
.zoom{margin-left:auto} .zoom button{min-width:2.2rem}
.graph{border:1px solid var(--rule);border-radius:8px;background:var(--card);overflow:auto;max-height:74vh;
  overscroll-behavior:contain;position:relative;cursor:grab;touch-action:pan-x pan-y}
.graph.dragging{cursor:grabbing;user-select:none}
.graph-svg{display:block;margin:0 auto;font-family:var(--sans)}
.graph-svg .e{fill:none;stroke:color-mix(in srgb,var(--muted) 50%,var(--card));stroke-width:1.3;transition:stroke .12s,opacity .12s}
.graph-svg .ah{fill:color-mix(in srgb,var(--muted) 60%,var(--card))}
.graph-svg .node{cursor:pointer}
.graph-svg .box{fill:var(--card);stroke:var(--st);stroke-width:1.3}
.graph-svg .acc{fill:var(--st)}
.graph-svg .node.solid .box{fill:color-mix(in srgb,var(--st) 13%,var(--card))}
.graph-svg .st-open .box{stroke-dasharray:5 4}
.graph-svg .st-gap .box{stroke-width:2.4}
.graph-svg .st-refuted .box{stroke-width:2.4;stroke-dasharray:2 3}
.graph-svg .st-refuted .ttl{text-decoration:line-through}
.graph-svg .st-claimed .box{stroke-dasharray:1.5 2.5;stroke-width:1.8;stroke-linecap:round}
.graph-svg .halo{fill:none;stroke:var(--ink);stroke-width:1.2}
.graph-svg .kick{font-size:10.5px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;fill:var(--muted)}
.graph-svg .goal .kick{fill:var(--ink)}
.graph-svg .stw{font-size:10.5px;fill:var(--st);font-weight:600}
.graph-svg .ttl{font-size:12.5px;fill:var(--ink)}
.graph-svg .off .box{stroke-opacity:.75}
.graph-svg .loose-label{font-size:11px;fill:var(--muted);letter-spacing:.06em;text-transform:uppercase}
.graph-svg .node:hover .box,.graph-svg .node:focus .box{stroke-width:2.6}
.graph-svg .node:focus{outline:none}
.graph-svg.hl .node:not(.on){opacity:.28}
.graph-svg.hl .e{opacity:.12}
.graph-svg.hl .e.on{opacity:1;stroke:var(--ink2);stroke-width:1.8}
.graph-svg.hl .e.on.up{stroke:var(--link)}
.graph-svg .node.cur .box{stroke-width:3}
.graph-legend{display:flex;flex-wrap:wrap;gap:.25rem 1rem;font-size:.8rem;color:var(--ink2);margin:.6rem 0 0}
.graph-legend .lg{color:var(--st)} .graph-legend .lg.solid-lg{color:var(--ink2)}
.mini{display:inline-block;width:1.1rem;height:.7rem;border:1.3px solid var(--st,var(--ink2));border-radius:2px;margin-right:.35rem;vertical-align:-.05em;background:var(--card)}
.lg.st-open .mini{border-style:dashed}.lg.st-claimed .mini{border-style:dotted;border-width:1.8px}.lg.st-gap .mini,.lg.st-refuted .mini{border-width:2.4px}
.mini.solid{background:color-mix(in srgb,var(--c-verified) 18%,var(--card));border-color:var(--c-verified)}

/* filters */
.filters{display:flex;flex-wrap:wrap;gap:.5rem .7rem;align-items:center;margin:.4rem 0 1.2rem;
  background:var(--paper);padding:.6rem 0;border-bottom:1px solid var(--rule)}
.filters input[type=search]{flex:1 1 14rem;min-width:0;font:inherit;font-size:.9rem;padding:.38rem .6rem;border:1px solid var(--rule2);
  border-radius:6px;background:var(--card);color:var(--ink)}
.filters select{font:inherit;font-size:.86rem;padding:.35rem .4rem;border:1px solid var(--rule2);border-radius:6px;background:var(--card);color:var(--ink)}
.check{font-size:.86rem;color:var(--ink2);display:inline-flex;gap:.35rem;align-items:center;white-space:nowrap}
.fchips{display:flex;flex-wrap:wrap;gap:.35rem;flex-basis:100%}
.fchip{border:1px solid var(--rule2);background:var(--card);border-radius:999px;padding:.12rem .6rem;font-size:.8rem;color:var(--ink2)}
.fchip .gl{color:var(--st);margin-right:.3em}
.fchip[aria-pressed="true"]{border-color:var(--st);background:color-mix(in srgb,var(--st) 12%,var(--card));color:var(--ink)}
.fcount{margin:0;font-size:.8rem;color:var(--muted);flex-basis:100%}
.fcount:empty{display:none}
.group-h{margin:1.8rem 0 .8rem}
.none-shown{color:var(--muted)}

/* cards */
.card{background:var(--card);border:1px solid var(--rule);border-radius:8px;padding:1.05rem 1.25rem .6rem;margin:0 0 1.1rem;
  box-shadow:var(--shadow);scroll-margin-top:1rem;position:relative}
.card::before{content:"";position:absolute;left:-1px;top:-1px;bottom:-1px;width:4px;border-radius:8px 0 0 8px;background:var(--st)}
.card.st-open::before{background:repeating-linear-gradient(180deg,var(--st) 0 6px,transparent 6px 10px)}
.card.goal{border-color:var(--ink2);box-shadow:0 0 0 1px var(--ink2) inset,var(--shadow)}
.card.flash{animation:flash 1.8s ease-out}
@keyframes flash{0%,35%{background:var(--flash)}100%{background:var(--card)}}
.kicker{display:flex;justify-content:space-between;gap:1rem;align-items:baseline}
.kicker .kind b{color:var(--ink)}
.kicker .id{font:.76rem var(--mono);color:var(--muted);overflow-wrap:anywhere;text-align:right}
.card h3.title{font-size:1.22rem;margin:.2rem 0 .45rem;overflow-wrap:anywhere}
.status-line{display:flex;gap:.6rem;align-items:center;flex-wrap:wrap}
.chip{display:inline-flex;align-items:center;gap:.35em;font:600 .78rem/1.2 var(--sans);color:var(--st);
  border:1px solid color-mix(in srgb,var(--st) 55%,transparent);border-radius:999px;padding:.18rem .6rem .2rem .5rem;background:var(--card)}
.chip.st-open{border-style:dashed}
.chip.solid{background:color-mix(in srgb,var(--st) 12%,var(--card))}
.solid-word{font-size:.78rem;color:var(--muted)}
.solid-word::before{content:"✔ ";color:var(--c-verified)}
.why{margin:.55rem 0 0;padding:0 0 0 1.1rem;font-size:.9rem;color:var(--ink2)}
.why li{margin:.1rem 0}
.card .why{list-style:"–  "}
.prose{font-family:var(--serif);font-size:1.08rem;line-height:1.6;overflow-wrap:break-word}
.prose p{margin:.55rem 0}
.prose ul,.prose ol{padding-left:1.4rem;margin:.5rem 0}
.prose li{margin:.2rem 0}
.prose blockquote{margin:.6rem 0;padding:.1rem 0 .1rem 1rem;border-left:3px solid var(--rule2);color:var(--ink2)}
.prose h1,.prose h2,.prose h3,.prose h4,.prose h5,.prose h6{font-size:1.05rem;margin:1rem 0 .3rem}
.prose hr{border:0;border-top:1px solid var(--rule);margin:1rem 0}
.prose code{font-size:.8em}
.statement{margin:.5rem 0 .3rem}
.math.display{display:block;overflow-x:auto;overflow-y:hidden;margin:.5rem 0;padding:.1rem 0}
div.math.display{margin:.7rem 0}
.katex{font-size:1.06em}
.katex-display{margin:0}
.table{overflow-x:auto;margin:.6rem 0}
table{border-collapse:collapse;font-size:.92rem}
th,td{border-bottom:1px solid var(--rule);padding:.35rem .7rem .35rem 0;text-align:left;vertical-align:top}
th{font:600 .78rem var(--sans);color:var(--muted);letter-spacing:.03em}
.num{text-align:right;font-variant-numeric:tabular-nums}
.source{font-size:.95rem;margin:.4rem 0;font-family:var(--serif);font-style:italic;color:var(--ink2)}
.source .k,.facts dt{font:600 .7rem/1.6 var(--sans);font-style:normal;letter-spacing:.07em;text-transform:uppercase;color:var(--muted);margin-right:.5rem}
details>summary{cursor:pointer;list-style:none}
details>summary::-webkit-details-marker{display:none}
.card details{border-top:1px solid var(--rule);margin:.6rem 0 0;padding:.35rem 0 0}
.card details>summary{display:flex;align-items:baseline;gap:.6rem;padding:.15rem 0}
.card details>summary::before,.journal details>summary::before{content:"";flex:0 0 auto;width:.4rem;height:.4rem;border-right:1.5px solid var(--muted);
  border-bottom:1.5px solid var(--muted);transform:rotate(-45deg);margin-right:.15rem;position:relative;top:-.08rem;transition:transform .12s}
.card details[open]>summary::before,.journal details[open]>summary::before{transform:rotate(45deg);top:-.18rem}
.sum-t{font:italic 600 1rem var(--serif);color:var(--ink)}
.sum-m{font-size:.78rem;color:var(--muted)}
.proof .prose{position:relative}
.qed{float:right;margin-left:1rem;color:var(--ink2)}.qed-line{text-align:right;margin:0}.proof .prose::after{content:"";display:block;clear:both}
.sec-notes .prose,.sec-plan .prose{font-size:1rem}
.facts{display:grid;grid-template-columns:max-content 1fr;gap:.25rem .9rem;margin:.8rem 0 .4rem;font-size:.88rem;border-top:1px solid var(--rule);padding-top:.6rem}
.facts dt{margin:0;line-height:1.9}
.facts dd{margin:0;color:var(--ink2);overflow-wrap:anywhere}
.facts dd a.ref{white-space:normal}
.facts code.file{background:none;padding:0;color:var(--muted)}
.bounds{font-family:var(--serif)}
.checklist{list-style:none;padding:0;margin:.3rem 0 .4rem}
.checklist li{border-top:1px dotted var(--rule2)}
.checklist li:first-child{border-top:0}
.checklist details{border:0;margin:0;padding:.1rem 0}
.checklist summary{font-size:.86rem;color:var(--ink2);flex-wrap:wrap}
.checklist summary::before{display:none}
.verdict{font:700 .7rem/1.5 var(--sans);letter-spacing:.06em;text-transform:uppercase;border-radius:3px;padding:0 .4rem;min-width:3.2rem;text-align:center;
  color:var(--muted);border:1px solid var(--rule2)}
.verdict.v-pass{color:var(--c-reviewed);border-color:color-mix(in srgb,var(--c-reviewed) 50%,transparent)}
.verdict.v-gap{color:var(--c-gap);border-color:color-mix(in srgb,var(--c-gap) 50%,transparent)}
.verdict.v-false{color:#fff;background:var(--c-refuted);border-color:var(--c-refuted)}
.v-pass{color:var(--c-reviewed)} .v-gap{color:var(--c-gap)} .v-false{color:var(--c-refuted)}
.ck{font-weight:600;color:var(--ink)}
.checklist .when{margin:0 0 0 auto;font-size:.78rem}
.older{font-size:.74rem;color:var(--c-claimed);border:1px solid color-mix(in srgb,var(--c-claimed) 45%,transparent);border-radius:3px;padding:0 .35rem}
.report{font-size:.95rem;background:var(--tint);border-radius:6px;padding:.3rem .9rem;margin:.3rem 0}
.report h4,.report h5{font:600 .74rem var(--sans);letter-spacing:.06em;text-transform:uppercase;color:var(--muted);margin:.8rem 0 .2rem}
p.file{margin:.2rem 0 .5rem;font-size:.76rem}
p.file code{background:none;color:var(--muted);padding:0}

.card.broken{--st:var(--c-gap);border-style:dashed;border-color:color-mix(in srgb,var(--c-gap) 55%,transparent)}
.card.broken::before{background:repeating-linear-gradient(180deg,var(--c-gap) 0 4px,transparent 4px 8px)}
.broken-note{margin:.6rem 0;padding:.5rem .8rem;border-radius:6px;background:color-mix(in srgb,var(--c-gap) 8%,var(--card));font-size:.9rem}
.broken-note p{margin:0 0 .3rem}.broken-note pre{margin:0;background:none;padding:0;white-space:pre-wrap}
.missing-list .ref.missing{font-family:var(--mono);font-size:.84rem}
.hint{color:var(--muted);font-size:.8rem}

/* dead ends */
.dead .lede{font-family:var(--serif);font-style:italic;font-size:1.02rem}
.dead-end{border-left:3px double var(--c-gap);padding:.15rem 0 .2rem 1.1rem;margin:0 0 1.5rem}
.dead-end h3{font-size:1.15rem;margin:0}
.dead-end dl{margin:.3rem 0;display:grid;grid-template-columns:max-content 1fr;gap:.2rem 1rem}
.dead-end dt{font:600 .7rem/1.9 var(--sans);letter-spacing:.07em;text-transform:uppercase;color:var(--muted)}
.dead-end dd{margin:0;font-family:var(--serif);font-size:1.04rem}
@media (max-width:520px){.dead-end dl,.facts{grid-template-columns:1fr}.dead-end dt,.facts dt{line-height:1.3;margin-top:.35rem}}

/* journal */
.journal{list-style:none;padding:0;margin:0}
.journal li{border-top:1px solid var(--rule);padding:.35rem 0}
.journal summary,.jrow{display:flex;gap:.8rem;align-items:baseline;font-size:.92rem}
.journal summary::before{margin-right:-.3rem}
.jdate{flex:0 0 6.2rem;color:var(--muted);font-size:.8rem;font-variant-numeric:tabular-nums}
.jkind{flex:0 0 6rem;font-size:.75rem;color:var(--muted)}
.jk-decision{color:var(--c-cited)} .jk-question{color:var(--c-claimed)}
.journal .prose{font-size:.98rem;padding-left:7rem}
@media (max-width:600px){.jkind{display:none}.jdate{flex-basis:4.8rem}.journal .prose{padding-left:0}}

.jrow{padding-left:22px}
.answer .prose{padding-left:0!important}
.answer{margin:.3rem 0 .4rem 242px;padding:.1rem 0 .1rem .9rem;border-left:2px solid var(--c-cited)}
.ans-h{margin:0;font-size:.8rem;color:var(--c-cited);font-weight:600}
.answer .prose{font-size:1rem}.answer .prose p{margin:.2rem 0}
.answer .ctx summary{font-size:.8rem;color:var(--muted)}
@media (max-width:600px){.answer{margin-left:0}}

/* problem, runs */
.problem>summary{display:flex;flex-wrap:wrap;align-items:baseline;gap:.3rem .9rem}
.problem>summary h2{display:inline;font-size:1.45rem;margin:0}
.problem>summary::after{content:"show";font-size:.8rem;color:var(--link);margin-left:auto}
.problem[open]>summary::after{content:"hide"}
.pstate{font-size:.78rem;color:var(--c-claimed)} .pstate.ok{color:var(--c-reviewed)}
.problem .prose{margin-top:.8rem}
.runs .err{display:block;color:var(--c-gap);font-size:.78rem}
.runs td.moved{color:var(--c-reviewed);font-weight:600}
.runs tfoot td{font-weight:600;border-bottom:0}

/* empty project */
.empty-state{text-align:left}
.empty-state .say{font:italic 1.35rem var(--serif);margin:1rem 0;padding:.6rem 1rem;border-left:3px solid var(--link);background:var(--card)}

/* footer */
.foot{padding:1.6rem 0 0;font-size:.8rem;color:var(--muted);line-height:1.6}
.foot .lg{white-space:normal} .foot .lg b{color:var(--st);font-weight:600}
.colophon{margin-top:.8rem}

@media (max-width:600px){
  body{font-size:15px}
  .card{padding:.9rem .9rem .5rem}
  .prose{font-size:1.04rem}
  .next li{flex-direction:column;gap:.15rem}
  .act{flex:none}
  .filters{position:static}
}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
@media print{
  :root{--paper:#fff;--card:#fff;--tint:#f3f3f3;--ink:#1e2126;--ink2:#454a52;--muted:#6f747c;--rule:#e3dfd6;--rule2:#d3cec3;
    --link:#2f5788;--c-open:#7b818a;--c-claimed:#a76a12;--c-gap:#b33a2c;--c-reviewed:#2c7a4b;--c-verified:#17663b;
    --c-refuted:#8e2323;--c-cited:#2e649a;--c-definition:#5a6776;--c-invalid:#8a3b8f;color-scheme:light}
  html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
  body{font-size:11pt}
  .toc,.filters,.graph-tools,.copy,.zoom,.seg-ctl,#more-next,.skip,.live{display:none!important}
  .next li.more{display:flex!important}
  .block.wide{width:auto;margin:0;transform:none}
  .graph{max-height:none;overflow:visible;border:0}
  .graph-svg{max-width:100%;height:auto!important}
  .card{box-shadow:none}.card-head,.goal-box,.dead-end,.question{break-inside:avoid}h2,h3{break-after:avoid}
  .card[hidden],.group[hidden]{display:block!important}
  details>summary::before{display:none!important}
  .problem>summary::after{display:none}
  a{color:inherit}
}
"""

# =====================================================================================================
# behaviour
# =====================================================================================================
JS = r"""
(function(){
'use strict';
var D = JSON.parse(document.getElementById('mh-data').textContent);
var NODES = D.nodes || {};
var KEY = 'mh-view:' + location.pathname;
var reduced = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
function $(s, r){ return (r || document).querySelector(s); }
function $$(s, r){ return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
function store(){ try { return window.sessionStorage; } catch (e) { return null; } }

/* ---- mathematics ---- */
var MACROS = {'\\N':'\\mathbb{N}','\\Z':'\\mathbb{Z}','\\Q':'\\mathbb{Q}','\\R':'\\mathbb{R}','\\C':'\\mathbb{C}','\\F':'\\mathbb{F}'};
function renderMath(done){
  var els = $$('.math:not(.k)');
  if (!window.katex) { document.documentElement.classList.add('no-katex'); if (done) done(); return; }
  var i = 0;
  function step(){
    var end = Math.min(i + 120, els.length);
    for (; i < end; i++) {
      var el = els[i], src = el.textContent, tex = src, disp = false;
      if (src.slice(0, 2) === '$$' || src.slice(0, 2) === '\\[') { tex = src.slice(2, -2); disp = true; }
      else if (src.slice(0, 2) === '\\(') { tex = src.slice(2, -2); }
      else if (src.charAt(0) === '$') { tex = src.slice(1, -1); }
      try {
        katex.render(tex, el, {displayMode: disp, throwOnError: false, strict: 'ignore', macros: MACROS});
        el.classList.add('k');
      } catch (err) { el.classList.add('k', 'math-error'); el.title = String(err && err.message || err); }
    }
    if (i < els.length) setTimeout(step, 0);
    else { document.documentElement.classList.add('math-done'); if (done) done(); }
  }
  step();
}

/* ---- [[id]] links written without a title (mdlite without a link table) ---- */
$$('a.ref[data-bare]').forEach(function(a){
  var n = NODES[a.getAttribute('data-ref')];
  if (!n) { a.classList.add('missing'); a.title = 'not in the blueprint'; return; }
  if (n.kind === 'definition') { a.textContent = a.getAttribute('data-ref').replace(/-/g, ' '); a.classList.add('term'); }
  else a.textContent = n.t;
});

/* ---- filters ---- */
var F = {st: {}, kind: '', route: false, q: ''};
var cards = $$('.card');
function filtersActive(){ return Object.keys(F.st).length || F.kind || F.route || F.q; }
function applyFilters(){
  var words = F.q.toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g, '').split(/\s+/).filter(Boolean), shown = 0;
  var nst = Object.keys(F.st).length;
  cards.forEach(function(c){
    var ok = (!nst || F.st[c.dataset.status]) && (!F.kind || c.dataset.kind === F.kind) &&
             (!F.route || c.dataset.route === '1');
    if (ok && words.length) { var q = c.dataset.q; ok = words.every(function(w){ return q.indexOf(w) >= 0; }); }
    c.hidden = !ok; if (ok) shown++;
  });
  $$('.group').forEach(function(g){ g.hidden = !g.querySelector('.card:not([hidden])'); });
  var cnt = $('#f-count'); if (cnt) cnt.textContent = filtersActive() ? ('Showing ' + shown + ' of ' + cards.length + ' statements') : '';
  var none = $('#f-none'); if (none) none.hidden = shown > 0 || !cards.length;
  $$('.fchip').forEach(function(b){ b.setAttribute('aria-pressed', F.st[b.dataset.status] ? 'true' : 'false'); });
}
function resetFilters(){
  F = {st: {}, kind: '', route: false, q: ''};
  var q = $('#f-q'); if (q) q.value = '';
  var k = $('#f-kind'); if (k) k.value = '';
  var r = $('#f-route'); if (r) r.checked = false;
  applyFilters();
}
$$('.fchip').forEach(function(b){ b.addEventListener('click', function(){
  var s = b.dataset.status; if (F.st[s]) delete F.st[s]; else F.st[s] = 1; applyFilters(); }); });
var qi = $('#f-q'); if (qi) qi.addEventListener('input', function(){ F.q = qi.value; applyFilters(); });
var ki = $('#f-kind'); if (ki) ki.addEventListener('change', function(){ F.kind = ki.value; applyFilters(); });
var ri = $('#f-route'); if (ri) ri.addEventListener('change', function(){ F.route = ri.checked; applyFilters(); });
var rs = $('#f-reset'); if (rs) rs.addEventListener('click', resetFilters);

/* ---- going to a statement ---- */
function goto(id){
  var c = document.getElementById('s-' + id);
  if (!c) return false;
  if (c.hidden) resetFilters();
  c.scrollIntoView({behavior: reduced ? 'auto' : 'smooth', block: 'start'});
  c.classList.remove('flash'); void c.offsetWidth; c.classList.add('flash');
  try { history.replaceState(null, '', '#s-' + id); } catch (e) {}
  return true;
}
document.addEventListener('click', function(ev){
  var a = ev.target.closest && ev.target.closest('a.ref, a.id');
  if (!a || ev.metaKey || ev.ctrlKey || ev.shiftKey) return;
  var id = a.getAttribute('data-ref') || (a.getAttribute('href') || '').replace(/^#s-/, '');
  if (goto(id)) ev.preventDefault();
});

/* ---- next: more ---- */
var mn = $('#more-next');
if (mn) mn.addEventListener('click', function(){ $$('.next li.more').forEach(function(li){ li.hidden = false; }); mn.remove(); });

/* ---- copy ---- */
$$('.copy').forEach(function(b){ b.addEventListener('click', function(){
  var text = b.getAttribute('data-copy');
  function ok(){ b.textContent = 'Copied'; b.classList.add('ok'); setTimeout(function(){ b.textContent = 'Copy'; b.classList.remove('ok'); }, 1600); }
  function fallback(){
    var t = document.createElement('textarea'); t.value = text; t.setAttribute('readonly', ''); t.style.position = 'fixed'; t.style.opacity = '0';
    document.body.appendChild(t); t.select(); try { document.execCommand('copy'); ok(); } catch (e) {} t.remove();
  }
  if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(text).then(ok, fallback); else fallback();
}); });

/* ---- the graph ---- */
var gwrap = $('#graph'), svg = null, gw = 0, gh = 0, scale = 1, users = {};
Object.keys(NODES).forEach(function(id){ users[id] = users[id] || []; (NODES[id].d || []).forEach(function(d){ (users[d] = users[d] || []).push(id); }); });
function closure(id, next){
  var seen = {}, stack = [id];
  while (stack.length) { var n = stack.pop(); (next(n) || []).forEach(function(m){ if (!seen[m]) { seen[m] = 1; stack.push(m); } }); }
  return seen;
}
function setScale(s){
  if (!svg) return;
  scale = Math.max(0.2, Math.min(2.5, s));
  svg.setAttribute('width', Math.round(gw * scale)); svg.setAttribute('height', Math.round(gh * scale));
}
function fit(){
  if (!svg) return;
  var cw = gwrap.clientWidth - 2;
  setScale(gw > cw ? Math.max(cw / gw, 0.55) : 1);
}
function mount(mode){
  if (!gwrap) return;
  if (mode === 'all') {
    var t = $('#graph-all');
    if (t) { if (!gwrap._route) gwrap._route = gwrap.querySelector('svg'); gwrap.innerHTML = ''; gwrap.appendChild(document.importNode(t.content, true)); }
  } else if (gwrap._route) { gwrap.innerHTML = ''; gwrap.appendChild(gwrap._route); }
  gwrap.dataset.mode = mode;
  svg = gwrap.querySelector('svg');
  gw = +svg.getAttribute('data-w'); gh = +svg.getAttribute('data-h');
  fit();
  gwrap.scrollLeft = Math.max(0, (gwrap.scrollWidth - gwrap.clientWidth) / 2); gwrap.scrollTop = 0;
  $$('.seg-ctl button').forEach(function(b){ b.setAttribute('aria-pressed', b.dataset.mode === mode ? 'true' : 'false'); });
}
function highlight(id){
  if (!svg) return;
  if (!id) { svg.classList.remove('hl'); $$('.on,.cur,.up', svg).forEach(function(x){ x.classList.remove('on', 'cur', 'up'); }); return; }
  var up = closure(id, function(n){ return (NODES[n] || {}).d; });
  var down = closure(id, function(n){ return users[n]; });
  svg.classList.add('hl');
  $$('.node', svg).forEach(function(g){ var n = g.getAttribute('data-id'); g.classList.toggle('on', n === id || !!up[n] || !!down[n]); g.classList.toggle('cur', n === id); });
  $$('.e', svg).forEach(function(p){
    var s = p.getAttribute('data-s'), t = p.getAttribute('data-t');
    var isUp = (up[s] || s === id) && (up[t] || t === id);
    var isDown = (down[s] || s === id) && (down[t] || t === id);
    p.classList.toggle('on', !!(isUp || isDown)); p.classList.toggle('up', !!isUp);
  });
}
if (gwrap) {
  mount(gwrap.dataset.mode || 'route');
  $$('.seg-ctl button').forEach(function(b){ b.addEventListener('click', function(){ mount(b.dataset.mode); }); });
  $$('.zoom button').forEach(function(b){ b.addEventListener('click', function(){
    var z = b.dataset.zoom; if (z === 'fit') fit(); else setScale(scale * (z === 'in' ? 1.25 : 0.8)); }); });
  gwrap.addEventListener('mouseover', function(ev){ var g = ev.target.closest('.node'); highlight(g ? g.getAttribute('data-id') : null); });
  gwrap.addEventListener('mouseleave', function(){ highlight(null); });
  gwrap.addEventListener('focusin', function(ev){ var g = ev.target.closest('.node'); if (g) highlight(g.getAttribute('data-id')); });
  gwrap.addEventListener('focusout', function(){ highlight(null); });
  var drag = null, moved = false;
  gwrap.addEventListener('pointerdown', function(ev){
    if (ev.pointerType !== 'mouse' || ev.button !== 0) return;
    drag = {x: ev.clientX, y: ev.clientY, l: gwrap.scrollLeft, t: gwrap.scrollTop}; moved = false;
  });
  window.addEventListener('pointermove', function(ev){
    if (!drag) return;
    var dx = ev.clientX - drag.x, dy = ev.clientY - drag.y;
    if (!moved && Math.abs(dx) + Math.abs(dy) < 5) return;
    moved = true; gwrap.classList.add('dragging');
    gwrap.scrollLeft = drag.l - dx; gwrap.scrollTop = drag.t - dy;
  });
  window.addEventListener('pointerup', function(){ drag = null; gwrap.classList.remove('dragging'); });
  gwrap.addEventListener('click', function(ev){
    if (moved) { moved = false; return; }
    var g = ev.target.closest('.node'); if (g) goto(g.getAttribute('data-id'));
  });
  gwrap.addEventListener('keydown', function(ev){
    if (ev.key !== 'Enter' && ev.key !== ' ') return;
    var g = ev.target.closest && ev.target.closest('.node'); if (g) { ev.preventDefault(); goto(g.getAttribute('data-id')); }
  });
  var rt; window.addEventListener('resize', function(){ clearTimeout(rt); rt = setTimeout(fit, 150); });
}

/* ---- print: everything open ---- */
var wasClosed = [];
window.addEventListener('beforeprint', function(){
  wasClosed = $$('details:not([open])'); wasClosed.forEach(function(d){ d.open = true; });
});
window.addEventListener('afterprint', function(){ wasClosed.forEach(function(d){ d.open = false; }); wasClosed = []; });

/* ---- state across a reload (the live page) ---- */
function saveState(){
  var s = store(); if (!s) return;
  var open = {}; $$('details[id]').forEach(function(d){ open[d.id] = d.open; });
  var st = {y: window.scrollY, open: open, f: {st: F.st, kind: F.kind, route: F.route, q: F.q},
            mode: gwrap ? gwrap.dataset.mode : '', scale: scale, gl: gwrap ? gwrap.scrollLeft : 0, gt: gwrap ? gwrap.scrollTop : 0};
  try { s.setItem(KEY, JSON.stringify(st)); } catch (e) {}
}
function restoreState(){
  var s = store(); if (!s) return;
  var raw = null; try { raw = s.getItem(KEY); s.removeItem(KEY); } catch (e) {}
  if (!raw) return;
  try { var st = JSON.parse(raw); } catch (e) { return; }
  Object.keys(st.open || {}).forEach(function(id){ var d = document.getElementById(id); if (d) d.open = st.open[id]; });
  if (st.f) {
    F = {st: st.f.st || {}, kind: st.f.kind || '', route: !!st.f.route, q: st.f.q || ''};
    if (qi) qi.value = F.q; if (ki) ki.value = F.kind; if (ri) ri.checked = F.route;
  }
  if (gwrap && st.mode && st.mode !== gwrap.dataset.mode && (st.mode !== 'all' || $('#graph-all'))) mount(st.mode);
  if (gwrap && st.scale) { setScale(st.scale); gwrap.scrollLeft = st.gl || 0; gwrap.scrollTop = st.gt || 0; }
  applyFilters();
  window.scrollTo(0, st.y || 0);
  return true;
}

applyFilters();
var restored = restoreState();
renderMath(function(){
  if (!restored && location.hash && location.hash.indexOf('#s-') === 0) {
    var c = document.getElementById(location.hash.slice(1)); if (c) c.scrollIntoView();
  }
});

if (D.live && /^https?:$/.test(location.protocol)) {
  var busy = false;
  setInterval(function(){
    if (busy || document.hidden) return; busy = true;
    fetch('version', {cache: 'no-store'}).then(function(r){ return r.ok ? r.json() : null; }).then(function(j){
      busy = false;
      if (j && j.version && j.version !== D.version) { saveState(); location.reload(); }
    }).catch(function(){ busy = false; });
  }, 2500);
}
})();
"""
