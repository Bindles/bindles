from pathlib import Path

p = Path('PROJECT_MAP.md')
t = p.read_text()
old = '[Bindles map](https://bindles-rust-ports-7k5h3q.freebuff.site/map).\n'
assert t.count(old) == 1, t.count(old)
new = old + (
    '\nThe next wave plan (JavaScript ecosystem, 20 candidates with free crate names): '
    '[TOP20-JS.md](https://github.com/Bindles/rust-ports/blob/main/TOP20-JS.md). '
    'The 2026-12-17 live-site audit of the 20 Rails crates (all external links HTTP 200, map and docs-index fixes, '
    'original-gem links, test summaries and post copy) is recorded in '
    '[TOP20.md](https://github.com/Bindles/rust-ports/blob/main/TOP20.md).\n'
)
t = t.replace(old, new, 1)
p.write_text(t)
print('PROJECT_MAP.md updated')
