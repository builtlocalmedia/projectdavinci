"""Recalculate atlas chart snapshot and check baseline assets (stdlib Python)."""
import gzip
import json
import math
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
with gzip.open(HERE / 'atlas-data.json.gz', 'rt', encoding='utf8') as f:
    data = json.load(f)
assert len(data) == 58
for name, record in data.items():
    e = record['econ']
    idx = 100.0
    for i, (year, growth, pop, total, per) in enumerate(zip(e['years'], e['growth'], e['pop'], e['total'], e['per'])):
        if i:
            idx *= 1 + growth / 100
        assert math.isclose(idx, total, rel_tol=1e-12), (name, year)
        assert math.isclose(idx * e['pop'][0] / pop, per, rel_tol=1e-12), (name, year)
    cities = record['maps']['cities']
    assert cities and all(c['population'] >= 50000 for c in cities), name
    assert cities == sorted(cities, key=lambda c: c['population'], reverse=True), name
    assert len(record['trade']) == 2
    for _, shares in record['trade']:
        assert 0 < sum(v for _, v in shares) <= 101
    manifest = json.loads((ROOT / 'courses' / ('atlas-' + name) / 'course.json').read_text())
    for visual in ('output', 'prices', 'population', 'corridors', 'partners'):
        p = f'courses/atlas-{name}/assets/{visual}.png'
        assert p in manifest['assets'] and (ROOT / p).read_bytes().startswith(b'\x89PNG\r\n\x1a\n'), p
print(f'PASS {len(data)} country graphics and index calculations')
