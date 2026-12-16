import re
import urllib.request
from pathlib import Path

SLUGS = [
    "omniauth",
    "doorkeeper",
    "jbuilder",
    "httparty",
    "carrierwave",
    "public-activity",
    "enumerize",
    "view-component",
    "rack-cors",
    "impressionist",
    "useragent",
    "noticed",
    "lograge",
    "meta-tags",
    "strong-migrations",
    "counter-cache",
    "dry-types",
    "mobility",
    "dry-monads",
    "vcr",
]
SITE = "https://bindles-rust-ports-7k5h3q.freebuff.site"
SOURCE = "https://github.com/Bindles/rails-ports/tree/main/crates"

path = Path("README.md")
s = path.read_text(encoding="utf-8")


def description(slug):
    url = f"https://raw.githubusercontent.com/Bindles/rails-ports/main/crates/{slug}/Cargo.toml"
    with urllib.request.urlopen(url, timeout=30) as response:
        cargo = response.read().decode("utf-8")
    match = re.search(r'^description\s*=\s*"([^"]*)"', cargo, re.M)
    if not match:
        raise SystemExit(f"missing description for {slug}")
    return match.group(1)


if f"{SOURCE}/{SLUGS[0]}" not in s:
    rows = []
    for slug in SLUGS:
        desc = description(slug)
        rows.append(
            f"| [{slug}]({SOURCE}/{slug}) | 0.1.0 | {desc} | "
            f"[README]({SOURCE}/{slug}) · [docs]({SITE}/docs/{slug}) · "
            f"[how and why]({SITE}/blog/{slug}-how-and-why) |"
        )
    lines = s.splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith("### Rails gems"))
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("### ")), len(lines))
    row_positions = [i for i in range(start, end) if lines[i].startswith("| [")]
    if not row_positions:
        raise SystemExit("no Rails gem table rows found")
    last_row = row_positions[-1]
    lines[last_row + 1:last_row + 1] = rows
    s = "\n".join(lines) + "\n"

s = s.replace("### Rails gems — 43 new ports", "### Rails gems — 63 new ports")
s = re.sub(r"plus the 78 new\s+how-and-why posts listed below\.", "plus the 98 new\nhow-and-why posts listed below.", s, count=1)
s = re.sub(
    r"Rails and\s+Python shapes, rebuilt as small Rust crates: one package per repository, with a\s+"
    r"README, MIT license, tests, CI, a full docs guide, a how-and-why post and a\s+map entry\.",
    "Rails and\nPython shapes, rebuilt as small Rust crates: one package per crate, with a\n"
    "README, MIT license, tests, CI, a full docs guide, a how-and-why post and a\n"
    "map entry. The first 78 new crates live in standalone repositories; the 20\n"
    "newest live in the rails-ports workspace.",
    s,
    count=1,
)
s = re.sub(
    r"All 83 repositories carry the `rustports` topic: the 78 new crates, the four\s+"
    r"earlier crate repositories and `rust-ports`\. Each has tests and CI in its own\s+"
    r"repository, and each README, guide and post links back to this section\.",
    "All 84 repositories carry the `rustports` topic: the 78 standalone new crate\n"
    "repositories, `rails-ports` (which holds the 20 newest crates), the four earlier\n"
    "crate repositories and `rust-ports`. Each has tests and CI, and each README,\n"
    "guide and post links back to this section.",
    s,
    count=1,
)

path.write_text(s, encoding="utf-8")
print("updated README map")
for hit in re.findall(r".{0,40}\b(?:43|78|83|84)\b.{0,40}", s):
    print("CHECK:", hit.replace("\n", " "))
