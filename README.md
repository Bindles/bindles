# Upstream contributions — December 2026

Status checked 18 December 2026. The Rust batch contains twenty-four upstream pull requests
(five open, seven merged, twelve closed unmerged), including one replacement PR for a self-closed
PR, plus one scoped major contribution. The nine Ruby pull requests (five open, two merged, two
closed unmerged) and three Rails-ecosystem pull requests (all open) are recorded in
[ruby.md](ruby.md).

The original commits use `bindles <bindles@users.noreply.github.com>`. Several older remote PR
heads on Ruby/Rails and one preserved Sinatra branch were force-pushed with another email; their
commits are present, but the author email was not rewritten in this audit. Batch 2's open PRs are
in repositories that permit AI-assisted contributions; two early batch-2 PRs were closed by a
maintainer as AI-policy violations. Walkdir's PR was closed later by its maintainer.

## Batch 1

| # | Repository | Change | Kind | Local checks | GitHub status |
| --- | --- | --- | --- | --- | --- |
| [230](https://github.com/BurntSushi/walkdir/pull/230) | `BurntSushi/walkdir` | Fix `st_mode` casts for 32-bit Android | build fix | `cargo test`; armv7 cross-check | **closed unmerged**; maintainer closed without comment; 22 checks had passed |
| [357](https://github.com/dtolnay/semver/pull/357) | `dtolnay/semver` | Document `Comparator` invariants | docs | `cargo test` | open, clean; 11 checks pass, 2 skipped |
| [300](https://github.com/matklad/once_cell/pull/300) | `matklad/once_cell` | Document `no_std` support in the README | docs | README-only diff | **closed unmerged**; self-closed, cannot reopen; replaced by #301 |
| [301](https://github.com/matklad/once_cell/pull/301) | `matklad/once_cell` | Document `no_std` support in the README | docs | README-only diff | open, unstable; known base `reentrant_init` test fails; no review yet |
| [969](https://github.com/mitsuhiko/insta/pull/969) | `mitsuhiko/insta` | Document collapsing `.snap` files on GitHub | docs | `cargo check` | **closed unmerged**; maintainer closed without comment |
| [879](https://github.com/tokio-rs/bytes/pull/879) | `tokio-rs/bytes` | Implement `From<Cow<'static, str>> for Bytes` | API | `cargo test --test test_bytes` (124 passed) | open, blocked; no check-runs |
| [376](https://github.com/console-rs/dialoguer/pull/376) | `console-rs/dialoguer` | Fix `incides` typo in prompt docs | docs | `cargo test` | **merged** |
| [877](https://github.com/console-rs/indicatif/pull/877) | `console-rs/indicatif` | Fix `cluters` typo in style docs | docs | one-line comment diff | **merged** |
| [1154](https://github.com/rust-itertools/itertools/pull/1154) | `rust-itertools/itertools` | Fix documentation typos | docs | `cargo test` | **merged** |
| [1213](https://github.com/crossterm-rs/crossterm/pull/1213) | `crossterm-rs/crossterm` | Fix changelog and test-name typos | docs | `cargo test --lib` (80 passed) | **merged** |
| [321](https://github.com/console-rs/console/pull/321) | `console-rs/console` | Treat an empty `NO_COLOR` as inactive | behavior fix | 40 tests, clippy clean | **merged** |

## Batch 2

| # | Repository | Change | Kind | Local checks | GitHub status |
| --- | --- | --- | --- | --- | --- |
| [358](https://github.com/dtolnay/semver/pull/358) | `dtolnay/semver` | Implement `PartialEq`/`Eq` for `Error` (`#326`) | API | 20 + 4 tests, targeted error test | open, clean; 11 checks pass, 2 skipped |
| [359](https://github.com/dtolnay/semver/pull/359) | `dtolnay/semver` | Document `*`/`x`/`X` wildcard aliases (`#322`) | docs | 4 doc tests | open, clean; 11 checks pass, 2 skipped |
| [777](https://github.com/rust-lang/hashbrown/pull/777) | `rust-lang/hashbrown` | Document the same-entry panic in `get_disjoint_mut` (`#775`) | docs | `cargo check` | **closed unmerged**; maintainer suspended the author under rust-lang AI/slop policy |
| [778](https://github.com/rust-lang/hashbrown/pull/778) | `rust-lang/hashbrown` | Document that `iter_mut` order is not stable (`#749`) | docs | `cargo check` | **closed unmerged**; duplicate of #750; LLM-authored PR needs pre-arranged reviewer |
| [457](https://github.com/indexmap-rs/indexmap/pull/457) | `indexmap-rs/indexmap` | Add insertion-order README example (`#326`) | docs | example compiled against local crate | **merged** |
| [458](https://github.com/indexmap-rs/indexmap/pull/458) | `indexmap-rs/indexmap` | Document consistency guarantees (`#453`) | docs | `cargo check` | **closed unmerged**; maintainer prefers type-level docs in #454 |
| [72](https://github.com/withoutboats/heck/pull/72) | `withoutboats/heck` | Document number handling in word boundaries (`#58`) | docs | 19 doc tests | **merged** |
| [73](https://github.com/withoutboats/heck/pull/73) | `withoutboats/heck` | Add `ToSpaceCase`/`AsSpaceCase` (`#69`) | API | 127 tests, 18 doc tests | **closed unmerged**; maintainer does not intend to add new cases |

### Closed after review

| # | Repository | Change | Why closed | Checks before closing |
| --- | --- | --- | --- | --- |
| [230](https://github.com/BurntSushi/walkdir/pull/230) | `BurntSushi/walkdir` | Fix `st_mode` casts for 32-bit Android | Maintainer BurntSushi closed it without a comment. The repository disallows autonomous agents. | 22 checks passed |
| [300](https://github.com/matklad/once_cell/pull/300) | `matklad/once_cell` | Document `no_std` support in the README | Self-closed; no reviewer comment. The branch was recreated, so GitHub could not reopen it. Replaced by #301. | README-only diff |
| [969](https://github.com/mitsuhiko/insta/pull/969) | `mitsuhiko/insta` | Document collapsing `.snap` files on GitHub | Maintainer max-sixty closed it without a comment. The issue remains open. | `cargo check` |
| [880](https://github.com/tokio-rs/bytes/pull/880) | `tokio-rs/bytes` | Optional `StableDeref`/`CloneStableDeref` (`#874`) | Self-closed after a maintainer said existing optional-dependency precedents are regretted and should not be used to add more. | 124 tests incl. clone-address; no_std check |
| [381](https://github.com/rust-cli/anstyle/pull/381) | `rust-cli/anstyle` | Remove unnecessary `unsafe` from OSC dispatch (`#300`) | Maintainer epage closed it as a violation of the repository AI policy. | 23 tests, fmt clean |
| [1271](https://github.com/toml-rs/toml/pull/1271) | `toml-rs/toml` | Document repeated key-prefix formatting loss (`#1214`) | Maintainer epage closed it as a violation of the repository AI policy. | `cargo check -p toml_edit` |
| [777](https://github.com/rust-lang/hashbrown/pull/777) | `rust-lang/hashbrown` | Document the same-entry panic in `get_disjoint_mut` (`#775`) | Maintainer oli-obk suspended the author from the rust-lang org under its AI/slop policy. | 26 checks passed |
| [778](https://github.com/rust-lang/hashbrown/pull/778) | `rust-lang/hashbrown` | Document that `iter_mut` order is not stable (`#749`) | Maintainer clarfonthey said #750 already covers it and LLM-authored PRs need a pre-arranged reviewer. | 3 checks |
| [458](https://github.com/indexmap-rs/indexmap/pull/458) | `indexmap-rs/indexmap` | Document consistency guarantees (`#453`) | Maintainer cuviper prefers the type-level docs in #454. | no check-runs |
| [73](https://github.com/withoutboats/heck/pull/73) | `withoutboats/heck` | Add `ToSpaceCase`/`AsSpaceCase` (`#69`) | Maintainer jplatte does not intend to add new cases; generic issue #6 is the suggested path. | 127 tests, 18 doc tests |
| [3139](https://github.com/serde-rs/serde/pull/3139) | `serde-rs/serde` | Cap quoted strings in `Unexpected::Str` (`#3125`) | Third PR for the same issue; #3131 and #3138 were already closed. | 67 `test_de_error` tests; multibyte boundary |
| [1248](https://github.com/pest-parser/pest/pull/1248) | `pest-parser/pest` | Document `PUSH_LITERAL` in `pest_derive` (`#1242`) | Self-closed because the issue author had an identical branch and offered to open a PR. | `cargo doc -p pest -p pest_derive` |

Outcome: 5 open, 7 merged, 12 closed unmerged. No maintainer reviews have been posted on the open
PRs yet. CI on newly opened fork PRs often waits for maintainer approval, which is why several show
no check-runs. The policy closures were not reopened.

## Recovered or preserved work (18 Dec audit)

- **Importmap #339**: the green fork head already includes engine-initializer path support and its
  test. The PR description still called that case unsupported; it was updated to match the code.
  All 45 checks pass.
- **once_cell #301**: opened from the preserved README commit with the required author email
  (`docs/no-std-readme-recovered`). This replaces #300. The failing check is the known base
  `sync_once_cell::reentrant_init` test.
- **Redis #1424**: the five closed commits remain on `Bindles/redis-rb` branch `audit-2026-12` at
  `3e98fe8`. The maintainer asked for separate issues and one PR per issue; splitting was not
  started.
- **Sinatra extra branch**: `bindles/sinatra-http-origin-spec` at `51e94e7e` keeps one RSpec case
  for requests without an Origin. No PR was opened; its old author email needs correction first.
- **Local clones**: all Rust contribution branches were compared with their PR/fork heads. Where
  SHAs differed, the fork held the same content or later review edits; no unique unpushed local
  commits were found. Some Ruby local branches are older than their force-updated forks.

### Notes on checks

- `semver`: equality compares the private `ErrorKind` (kind plus position); a new integration test
  covers equal and unequal parse errors. A separate docs PR notes that `*`, `x`, and `X` are
  equivalent wildcards.
- `hashbrown`: the panic docs say two lookups resolving to the same entry panic, not that duplicate
  hashes always do. The second docs PR records that `iter_mut` order is arbitrary and not stable.
- `indexmap`: the merged README example has an insertion-order example; the closed docs PR covered
  consistency guarantees lost through `MutableKeys`/`MutableValues` and panics.
- `heck`: the number-boundary docs merged. The space-case API PR was closed by the maintainer.
- The closed PRs' local tests passed; closures came from duplicate work, maintainer scope choices,
  or repository AI policies.
- The executable coverage in the still-open batch is semver's error equality, `bytes`' `From<Cow>`
  conversion, and once_cell's README-only documentation.

## Ruby and Rails batch

Nine Ruby upstream pull requests and three Rails-ecosystem pull requests from December 2026 are
recorded in [ruby.md](ruby.md), including later merges and closures.

## Major contribution

[Typed context iteration for `anyhow`](docs/major-contribution.md) is a design and roadmap for
[dtolnay/anyhow#434](https://github.com/dtolnay/anyhow/issues/434): exposing every value added by
`.context()` through a type-erased iterator without changing `Error`'s layout or `chain()`.
