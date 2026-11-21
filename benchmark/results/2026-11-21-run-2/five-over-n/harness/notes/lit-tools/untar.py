"""Unpack an arXiv e-print (gzip of a tar, or gzip of a single TeX file) safely.

Usage: python3 -I untar.py EPRINT OUTDIR

Only regular files are written, under OUTDIR, with path components sanitised
(no absolute paths, no '..'). Nothing is executed.
"""
import gzip
import io
import os
import sys
import tarfile


def safe_name(name: str) -> str:
    parts = [p for p in name.replace("\\", "/").split("/") if p not in ("", ".", "..")]
    return "/".join(parts)


def main() -> int:
    src, outdir = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    with open(src, "rb") as f:
        raw = f.read()
    try:
        data = gzip.decompress(raw)
    except OSError:
        data = raw
    try:
        tf = tarfile.open(fileobj=io.BytesIO(data), mode="r:")
    except tarfile.TarError:
        out = os.path.join(outdir, "main.tex")
        with open(out, "wb") as f:
            f.write(data)
        print("single file ->", out, len(data))
        return 0
    for m in tf.getmembers():
        if not m.isfile():
            continue
        name = safe_name(m.name)
        if not name:
            continue
        dest = os.path.join(outdir, name)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        fobj = tf.extractfile(m)
        if fobj is None:
            continue
        with open(dest, "wb") as f:
            f.write(fobj.read())
        print(name, m.size)
    return 0


if __name__ == "__main__":
    sys.exit(main())
