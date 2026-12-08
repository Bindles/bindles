# Rust contributions — December 2026

Twenty-three upstream pull requests (eighteen open, one merged, four closed) plus one scoped major
contribution. Every commit is authored as `bindles <bindles@users.noreply.github.com>`. Batch 2 was
checked against repository AI policies and its open PRs disclose the assistance. Batch 1's walkdir
PR predates that check and is in a repository whose maintainer disallows autonomous agents; it
remains open and is noted here for transparency.

## Batch 1

| # | Repository | Change | Kind | Local checks | GitHub status |
| --- | --- | --- | --- | --- | --- |
| [230](https://github.com/BurntSushi/walkdir/pull/230) | `BurntSushi/walkdir` | Fix `st_mode` casts for 32-bit Android | build fix | `cargo test`; armv7 cross-check | open, 22 checks passing |
| [357](https://github.com/dtolnay/semver/pull/357) | `dtolnay/semver` | Document `Comparator` invariants | docs | `cargo test` | open, 13 checks passing |
| [300](https://github.com/matklad/once_cell/pull/300) | `matklad/once_cell` | Document `no_std` support in the README | docs | README-only diff | open, red: pre-existing `reentrant_init` |
| [969](https://github.com/mitsuhiko/insta/pull/969) | `mitsuhiko/insta` | Document collapsing `.snap` files on GitHub | docs | `cargo check` | closed without a review comment |
| [879](https://github.com/tokio-rs/bytes/pull/879) | `tokio-rs/bytes` | Implement `From<Cow<'static, str>> for Bytes` | API | `cargo test --test test_bytes` (124 passed) | open, no check-runs |
| [376](https://github.com/console-rs/dialoguer/pull/376) | `console-rs/dialoguer` | Fix `incides` typo in prompt docs | docs | `cargo test` | open, 9 checks passing |
| [877](https://github.com/console-rs/indicatif/pull/877) | `console-rs/indicatif` | Fix `cluters` typo in style docs | docs | one-line comment diff | open, red: baseline `align_truncation` |
| [1154](https://github.com/rust-itertools/itertools/pull/1154) | `rust-itertools/itertools` | Fix documentation typos | docs | `cargo test` | open, no check-runs |
| [1213](https://github.com/crossterm-rs/crossterm/pull/1213) | `crossterm-rs/crossterm` | Fix changelog and test-name typos | docs | `cargo test --lib` (80 passed) | **merged** (approved by joshka) |
| [321](https://github.com/console-rs/console/pull/321) | `console-rs/console` | Treat an empty `NO_COLOR` as inactive | behavior fix | 40 tests, clippy clean | open, 20 checks passing |

## Batch 2

| # | Repository | Change | Kind | Local checks | GitHub status |
| --- | --- | --- | --- | --- | --- |
| [381](https://github.com/rust-cli/anstyle/pull/381) | `rust-cli/anstyle` | Remove unnecessary `unsafe` from OSC dispatch (`#300`) | cleanup | 23 `anstyle-parse` tests, incl. mixed/trailing/max params | open, no check-runs |
| [358](https://github.com/dtolnay/semver/pull/358) | `dtolnay/semver` | Implement `PartialEq`/`Eq` for `Error` (`#326`) | API | 20 + 4 tests, targeted error test | open, 13 checks passing |
| [359](https://github.com/dtolnay/semver/pull/359) | `dtolnay/semver` | Document `*`/`x`/`X` wildcard aliases (`#322`) | docs | 4 doc tests | open, 13 checks (3 pending) |
| [777](https://github.com/rust-lang/hashbrown/pull/777) | `rust-lang/hashbrown` | Document the same-entry panic in `get_disjoint_mut` (`#775`) | docs | `cargo check` | open, 26 checks passing |
| [778](https://github.com/rust-lang/hashbrown/pull/778) | `rust-lang/hashbrown` | Document that `iter_mut` order is not stable (`#749`) | docs | `cargo check` | open, 3 checks (2 pending) |
| [1271](https://github.com/toml-rs/toml/pull/1271) | `toml-rs/toml` | Document repeated key-prefix formatting loss (`#1214`) | docs | `cargo check -p toml_edit` | open, no check-runs |
| [457](https://github.com/indexmap-rs/indexmap/pull/457) | `indexmap-rs/indexmap` | Add insertion-order README example (`#326`) | docs | example compiled against local crate | open, no check-runs |
| [458](https://github.com/indexmap-rs/indexmap/pull/458) | `indexmap-rs/indexmap` | Document consistency guarantees (`#453`) | docs | `cargo check` | open, no check-runs |
| [72](https://github.com/withoutboats/heck/pull/72) | `withoutboats/heck` | Document number handling in word boundaries (`#58`) | docs | 19 doc tests | open, no check-runs |
| [73](https://github.com/withoutboats/heck/pull/73) | `withoutboats/heck` | Add `ToSpaceCase`/`AsSpaceCase` (`#69`) | API | 127 tests, 18 doc tests | open, no check-runs |

### Closed after duplicate review

| # | Repository | Change | Why closed | Checks before closing |
| --- | --- | --- | --- | --- |
| [880](https://github.com/tokio-rs/bytes/pull/880) | `tokio-rs/bytes` | Optional `StableDeref`/`CloneStableDeref` (`#874`) | A maintainer said the existing optional-dependency precedent is regretted and should not be used to add more. | 124 tests incl. clone-address; no_std check |
| [3139](https://github.com/serde-rs/serde/pull/3139) | `serde-rs/serde` | Cap quoted strings in `Unexpected::Str` (`#3125`) | Third PR for the same issue; #3131 and #3138 were already closed. | 67 `test_de_error` tests; multibyte boundary |
| [1248](https://github.com/pest-parser/pest/pull/1248) | `pest-parser/pest` | Document `PUSH_LITERAL` in `pest_derive` (`#1242`) | The issue author had an identical branch and offered to open a PR; no PR existed yet. | `cargo doc -p pest -p pest_derive` |

Outcome: 18 open, one merged, four closed. No maintainer reviews have been posted on the open PRs
yet. CI on newly opened fork PRs often waits for maintainer approval, which is why several show no
check-runs.

### Notes on checks

- `anstyle`: the change removes a `MaybeUninit` array and two `unsafe` blocks. New coverage exercises
  mixed empty/non-empty OSC parameters and trailing empty parameters; the existing maximum-parameter
  test still passes. The PR credits @godara-alt's earlier exploration of the same approach.
- `semver`: equality compares the private `ErrorKind` (kind plus position); a new integration test
  covers equal and unequal parse errors. A separate docs PR notes that `*`, `x`, and `X` are
  equivalent wildcards.
- `hashbrown`: the panic docs now say two lookups resolving to the same entry panic, not that
  duplicate hashes always do. The second docs PR records that `iter_mut` order is arbitrary and not
  stable across calls.
- `toml` documents the repeated dotted-key/header spelling limitation.
- `indexmap` has a compiled README insertion-order example and a crate-docs section on the
  consistency guarantees lost through `MutableKeys`/`MutableValues` and panics.
- `heck` has two separate PRs: number-boundary docs and the space-case API.
- The three closed PRs were closed rather than left open after duplicates or explicit maintainer
  signals were found. Their local tests still passed.

## Major contribution

[Typed context iteration for `anyhow`](docs/major-contribution.md) is a design and roadmap for
[dtolnay/anyhow#434](https://github.com/dtolnay/anyhow/issues/434): exposing every value added by
`.context()` through a type-erased iterator without changing `Error`'s layout or `chain()`.
