"""Paste work/classes.md (written by gen.py --emit) into result.md between the CLASS_TABLE markers.

usage: python3 mkresult.py
"""
import os

here = os.path.dirname(os.path.abspath(__file__))
res = os.path.join(here, '..', 'result.md')
s = open(res).read()
t = open(os.path.join(here, 'classes.md')).read().split('\nUncovered')[0].strip().replace('| 1q', '| q')
b, e = '<!-- CLASS_TABLE_BEGIN -->', '<!-- CLASS_TABLE_END -->'
i, j = s.index(b), s.index(e)
s = s[:i + len(b)] + '\n' + t + '\n' + s[j:]
open(res, 'w').write(s)
print('table rows:', t.count('\n') - 1)
