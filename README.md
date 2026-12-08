# Rust contributions — December 2026

Ten small upstream pull requests plus one scoped major contribution. Every commit is authored as
`bindles <bindles@users.noreply.github.com>`.

## Pull requests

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

Outcome: eight open, one merged, one closed without comment. No maintainer reviews have been posted
on the open PRs yet.

### Notes on CI

- `walkdir`: 32-bit Android cross-check passes locally after `rustup target add
  armv7-linux-androideabi`.
- `once_cell`: the repository's `sync_once_cell::reentrant_init` test spawns an example binary that
  `cargo test --workspace` does not build. The PR changes only `README.md`.
- `indicatif`: the failing `style::tests::align_truncation` job is unaffected by a one-line comment
  change; the diff is visible in the PR.
- Four PRs have no check-runs (fork workflows awaiting approval or not configured for forks); their
  local checks are listed in the table.
- `bytes`: zero-copy for `Cow::Borrowed`, allocation reuse for `Cow::Owned`; no further
  optimization is available without changing the conversion semantics, and no benchmark claim is
  made.
- The other changes are documentation, a mechanical cast, or one startup-time environment check;
  there is no hot path to optimize, so no before/after measurement applies.

## Major contribution

[Typed context iteration for `anyhow`](docs/major-contribution.md) is a design and roadmap for
[dtolnay/anyhow#434](https://github.com/dtolnay/anyhow/issues/434): exposing every value added by
`.context()` through a type-erased iterator without changing `Error`'s layout or `chain()`.
