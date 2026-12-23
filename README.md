# Upstream contributions — December 2026

Status checked 23 December 2026 for Ruby and Rails, and 18 December 2026 for Rust. The Rust
batch contains twenty-four upstream pull requests: five open, seven merged, and twelve closed
unmerged, including one replacement PR for a self-closed PR. It also contains one scoped major
design contribution. The twenty-seven Ruby pull requests (twenty open, two merged, five closed
unmerged) and twenty-six Rails-ecosystem pull requests (twenty-four open, two merged) are recorded
in [ruby.md](ruby.md). The six Redis follow-up PRs #1436–#1441 split the work from the closed
#1424; #1444 was later closed unmerged.

All PR descriptions now state AI assistance. Missing disclosures were added on 18 December,
including to merged and closed PRs.

The original local commits use `bindles <bindles@users.noreply.github.com>`. Several older remote
PR heads on Ruby/Rails and semver #357–#359 use `bindlez@gmail.com`; their commits are present,
but the author email was not rewritten in this audit. Batch 2's open PRs are in repositories that
permit AI-assisted contributions. Two early batch-2 PRs were closed by a maintainer as AI-policy
violations. Walkdir's PR was closed later by its maintainer.

## Open and merged Rust PRs

| # | Repository | Change | Kind | Local checks | GitHub status |
| --- | --- | --- | --- | --- | --- |
| [357](https://github.com/dtolnay/semver/pull/357) | `dtolnay/semver` | Document `Comparator` invariants | docs | `cargo test` | open, clean; 11 checks pass, 2 skipped |
| [301](https://github.com/matklad/once_cell/pull/301) | `matklad/once_cell` | Document `no_std` support in the README | docs | README-only diff | open, unstable; existing `reentrant_init` test fails; no review yet |
| [879](https://github.com/tokio-rs/bytes/pull/879) | `tokio-rs/bytes` | Implement `From<Cow<'static, str>> for Bytes` | API | `cargo test --test test_bytes` (124 passed) | open, blocked; no check-runs |
| [376](https://github.com/console-rs/dialoguer/pull/376) | `console-rs/dialoguer` | Fix `incides` typo in prompt docs | docs | `cargo test` | **merged** |
| [877](https://github.com/console-rs/indicatif/pull/877) | `console-rs/indicatif` | Fix `cluters` typo in style docs | docs | one-line comment diff | **merged** |
| [1154](https://github.com/rust-itertools/itertools/pull/1154) | `rust-itertools/itertools` | Fix documentation typos | docs | `cargo test` | **merged** |
| [1213](https://github.com/crossterm-rs/crossterm/pull/1213) | `crossterm-rs/crossterm` | Fix changelog and test-name typos | docs | `cargo test --lib` (80 passed) | **merged** |
| [321](https://github.com/console-rs/console/pull/321) | `console-rs/console` | Treat an empty `NO_COLOR` as inactive | behavior fix | 40 tests, clippy clean | **merged** |
| [358](https://github.com/dtolnay/semver/pull/358) | `dtolnay/semver` | Implement `PartialEq`/`Eq` for `Error` (`#326`) | API | 20 + 4 tests, targeted error test | open, clean; 11 checks pass, 2 skipped |
| [359](https://github.com/dtolnay/semver/pull/359) | `dtolnay/semver` | Document `*`/`x`/`X` wildcard aliases (`#322`) | docs | 4 doc tests | open, clean; 11 checks pass, 2 skipped |
| [457](https://github.com/indexmap-rs/indexmap/pull/457) | `indexmap-rs/indexmap` | Add insertion-order README example (`#326`) | docs | example compiled against local crate | **merged** |
| [72](https://github.com/withoutboats/heck/pull/72) | `withoutboats/heck` | Document number handling in word boundaries (`#58`) | docs | 19 doc tests | **merged** |

## Closed Rust PRs

| # | Repository | Change | Why closed |
| --- | --- | --- | --- |
| [230](https://github.com/BurntSushi/walkdir/pull/230) | `BurntSushi/walkdir` | Fix `st_mode` casts for 32-bit Android | Maintainer BurntSushi closed it without a comment; the repository disallows autonomous agents. 22 checks had passed. |
| [300](https://github.com/matklad/once_cell/pull/300) | `matklad/once_cell` | Document `no_std` support in the README | Self-closed with no reviewer comment. The branch was recreated, so GitHub could not reopen it; replaced by #301. |
| [969](https://github.com/mitsuhiko/insta/pull/969) | `mitsuhiko/insta` | Document collapsing `.snap` files on GitHub | Maintainer max-sixty closed it without a comment; issue #735 remains open. |
| [880](https://github.com/tokio-rs/bytes/pull/880) | `tokio-rs/bytes` | Optional `StableDeref`/`CloneStableDeref` (`#874`) | Self-closed after maintainer seanmonstar said existing optional-dependency precedents are regretted and should not be used to add more. |
| [381](https://github.com/rust-cli/anstyle/pull/381) | `rust-cli/anstyle` | Remove unnecessary `unsafe` from OSC dispatch (`#300`) | Maintainer epage closed it as a violation of the repository AI policy. 23 tests and fmt had passed. |
| [1271](https://github.com/toml-rs/toml/pull/1271) | `toml-rs/toml` | Document repeated key-prefix formatting loss (`#1214`) | Maintainer epage closed it as a violation of the repository AI policy. |
| [777](https://github.com/rust-lang/hashbrown/pull/777) | `rust-lang/hashbrown` | Document the same-entry panic in `get_disjoint_mut` (`#775`) | Maintainer oli-obk suspended the author from the rust-lang org under its AI/slop policy. 26 checks had passed. |
| [778](https://github.com/rust-lang/hashbrown/pull/778) | `rust-lang/hashbrown` | Document that `iter_mut` order is not stable (`#749`) | Maintainer clarfonthey said #750 already covers it and LLM-authored PRs need a pre-arranged reviewer. |
| [458](https://github.com/indexmap-rs/indexmap/pull/458) | `indexmap-rs/indexmap` | Document consistency guarantees (`#453`) | Maintainer cuviper prefers the type-level docs in #454. |
| [73](https://github.com/withoutboats/heck/pull/73) | `withoutboats/heck` | Add `ToSpaceCase`/`AsSpaceCase` (`#69`) | Maintainer jplatte does not intend to add new cases; generic issue #6 is the suggested path. 127 tests and 18 doc tests had passed. |
| [3139](https://github.com/serde-rs/serde/pull/3139) | `serde-rs/serde` | Cap quoted strings in `Unexpected::Str` (`#3125`) | Third PR for the same issue; #3131 and #3138 were already closed. 67 `test_de_error` tests and a multibyte boundary check had passed. |
| [1248](https://github.com/pest-parser/pest/pull/1248) | `pest-parser/pest` | Document `PUSH_LITERAL` in `pest_derive` (`#1242`) | Self-closed because the issue author had an identical branch and offered to open a PR. `cargo doc` had passed. |

Outcome: 5 open, 7 merged, 12 closed unmerged. No maintainer reviews have been posted on the
open Rust PRs. CI on newly opened fork PRs often waits for maintainer approval, which is why
several show no check-runs. The policy closures were not reopened.

## Recovered or preserved work (18 Dec audit)

- **Importmap #339**: the green fork head already includes engine-initializer path support and its
  test. Its PR description still called that case unsupported; it was updated to match the code.
  All 45 checks pass.
- **once_cell #301**: opened from the preserved README commit with the required author email on
  branch `docs/no-std-readme-recovered`. The repository accepted it as a replacement for #300.
  The failing check is the existing `sync_once_cell::reentrant_init` integration test; the base
  branch was not rerun, so this audit does not claim a base failure.
- **Redis #1424**: the five closed commits remain on `Bindles/redis-rb` branch `audit-2026-12` at
  `3e98fe8`. The maintainer asked for separate issues and one PR per issue; splitting was not
  started.
- **Sinatra extra test**: submitted as PR #2221 from fork branch
  `fix/http-origin-missing-origin-spec` at `043da526`; author email normalized and the HttpOrigin
  spec passes with 23 examples and 0 failures.
- **Local clones**: all Rust contribution branches were compared with their PR/fork heads. Where
  SHAs differed, the fork held the same content or later review edits; no unique unpushed local
  commits were found. Some local Ruby branches are older than their force-updated forks.

### Notes on checks

- `semver`: equality compares the private `ErrorKind` (kind plus position); a new integration test
  covers equal and unequal parse errors. A separate docs PR covers wildcard aliases.
- `hashbrown`: the panic docs said two lookups resolving to the same entry panic, not that
  duplicate hashes always do. The closed order-stability PR recorded that `iter_mut` order is
  arbitrary and not stable.
- `indexmap`: the merged README PR adds an insertion-order example. Closed PR #458 covered
  consistency guarantees lost through `MutableKeys`/`MutableValues` and panics.
- `heck`: the number-boundary docs merged. The space-case API PR was closed by the maintainer.
- The closed PRs' local tests passed; closures came from duplicate work, maintainer scope choices,
  or repository AI policies.
- The open Rust PRs with executable code are semver's `Error` equality and `bytes`'
  `From<Cow<'static, str>>` conversion. once_cell #301 is documentation only.

## Ruby and Rails batch

Twenty-one Ruby upstream pull requests and seven Rails-ecosystem pull requests from December 2026
are recorded in [ruby.md](ruby.md), including later merges and closures.

## Major contribution

[Typed context iteration for `anyhow`](docs/major-contribution.md) is a design and roadmap for
[dtolnay/anyhow#434](https://github.com/dtolnay/anyhow/issues/434): exposing every value added by
`.context()` through a type-erased iterator without changing `Error`'s layout or `chain()`.
