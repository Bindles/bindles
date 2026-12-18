# Nicholas Turner · Bindles

Backend and developer-tools engineer. I build web frameworks, authentication systems and small, tested tools in **Rust, Go and Ruby/Rails**.

[Portfolio](https://bindles.github.io/) · [LinkedIn](https://www.linkedin.com/in/bindles/) · [Email](mailto:bindlez@gmail.com) · [Full project map](https://github.com/Bindles/bindles/blob/main/PROJECT_MAP.md) · [Engineering checks](https://github.com/Bindles/bindles/blob/main/QUALITY.md)

## Selected work

| Project | What it is | Evidence |
|---|---|---|
| **[Iron](https://github.com/Bindles/iron)** | Rails-style web framework for Rust on tokio and axum: `resources` routing, controllers, an ActiveRecord-shaped ORM, migrations, ERB views, sessions and CSRF. | [Live site](https://iron.freebuff.site) · 3,971 tests and doc examples in 145 suites (14 Dec 2026) · [CI](https://github.com/Bindles/iron/actions) |
| **[Ironauth](https://github.com/Bindles/ironauth)** | Devise-shaped authentication for Go's `net/http`: Argon2id passwords, sessions, CSRF, recovery, lockout, magic links, 2FA and API tokens. | [v0.2.2](https://github.com/Bindles/ironauth/releases/tag/v0.2.2) · `gofmt`, `go vet`, `go test` and race detector on [CI](https://github.com/Bindles/ironauth/actions) |
| **[Rust ports](https://github.com/Bindles/rust-ports)** | 111 Rust ports of Rails gems, Python packages and earlier crates, plus the Go auth port. Each new crate has a README, guide, how-and-why post, tests and CI. | [Live catalog](https://bindles-rust-ports-7k5h3q.freebuff.site/catalog) · 111 guides · 112 posts · [CI](https://github.com/Bindles/rust-ports/actions) |
| **[Zeta](https://github.com/Bindles/zeta)** | The oh-my-zsh of PowerShell, now 2.1.2 NOVA: 8 themes, 10 plugins, 20 prompt segments, gradient prompts, shell integration, a Git Bash handoff and a command deck. | [Project page](https://bindles.github.io/zeta/) · [v2.1.2](https://github.com/Bindles/zeta/releases/tag/v2.1.2) · 86 checks on PowerShell 5.1 and 7 · 8 Rust tests · [CI](https://github.com/Bindles/zeta/actions) |
| **[railui](https://github.com/Bindles/railui)** | Rails-like native desktop CRUD framework in Rust and GPUI: one schema gives SQLite tables, generated screens, relations, soft delete and trash, weighted CJK search, Studio screen/schema editing with real table rename, and live screen reload. 170 tests; Linux, single-user 1.0 + post-1.0 waves. | [Live site](https://railui-z11tqg.freebuff.site/) · [Live demo](https://railui-z11tqg.freebuff.site/demo) · [How & why](https://railui-z11tqg.freebuff.site/how-and-why) · [Blog](https://railui-z11tqg.freebuff.site/blog) · [Project page](https://bindles.github.io/railui.html) · [v1.0.0](https://github.com/Bindles/railui/releases/tag/v1.0.0) · [CI](https://github.com/Bindles/railui/actions) |
| **[knuth-eye](https://github.com/Bindles/knuth-eye)** | Zero-dependency Node CLI that turns a CPU profile into a flamegraph and finds the critical 3% worth optimizing. | [Live demo](https://knuth-eye-x8hmgc.freebuff.site/demo/) · 55 tests on Node 22 and 24 · [CI](https://github.com/Bindles/knuth-eye/actions) |
| **[Contributions](https://github.com/Bindles/contributions)** | Pull requests I send to open-source libraries I use, with checks and notes. | **163 merged** · 23 open (18 Dec 2026) · [record](https://github.com/Bindles/contributions/blob/main/CONTRIBUTIONS.md) |

## Rust ports

<a name="rust-ports"></a>
<a name="rust-ports-rustports"></a>

`#rustports` is the largest part of my work: 67 Rails gems and 39 Python packages rebuilt as small Rust crates, plus five earlier crates and the Go auth port [ironauth](https://github.com/Bindles/ironauth). Each new crate has a README, tests, CI, a full guide and a how-and-why post.

[Live catalog](https://bindles-rust-ports-7k5h3q.freebuff.site/catalog) · [Port map](https://bindles-rust-ports-7k5h3q.freebuff.site/map) · [Docs](https://bindles-rust-ports-7k5h3q.freebuff.site/docs/) · [Blog](https://bindles-rust-ports-7k5h3q.freebuff.site/blog/) · [Full list](https://github.com/Bindles/bindles/blob/main/PROJECT_MAP.md#rust-ports-rustports)

## Open source

I send small fixes with tests to projects I use. Recent merged work:

- [zed-industries/gpui #716](https://github.com/zed-industries/gpui/pull/716) — reopen a window that straddles two displays on the display that holds most of its saved bounds (approved and merged 17 Dec 2026).
- [redis/redis-rb #1421](https://github.com/redis/redis-rb/pull/1421) and [#1425](https://github.com/redis/redis-rb/pull/1425) — document that pub/sub needs a dedicated connection, with a subscriber example that waits for the subscription acknowledgement; bump redis-client to 0.32.0.
- [jpechaves/steam_api #196](https://github.com/jpechaves/steam_api/pull/196) to [#199](https://github.com/jpechaves/steam_api/pull/199) and [#204](https://github.com/jpechaves/steam_api/pull/204) to [#208](https://github.com/jpechaves/steam_api/pull/208) — gemspec metadata, CLI parsing, error mapping, response parsing and malformed-payload hardening.
- [BaaRai/ARTEX #1496](https://github.com/BaaRai/ARTEX/pull/1496), [#1497](https://github.com/BaaRai/ARTEX/pull/1497) and [#1579](https://github.com/BaaRai/ARTEX/pull/1579) — host scope normalization, sandbox timeout handling and OpenAI-compatible content chunk lists.
- [erkamyaman/rust-anything #1541](https://github.com/erkamyaman/rust-anything/pull/1541) — analyzer fix for calls with a space before the parenthesis.

Open now: five [BaaRai/ARTEX](https://github.com/BaaRai/ARTEX/pulls?q=is%3Apr+author%3ABindles+is%3Aopen) pull requests under review ([#1569](https://github.com/BaaRai/ARTEX/pull/1569) RTL logical CSS, [#1570](https://github.com/BaaRai/ARTEX/pull/1570) finding archive, [#1577](https://github.com/BaaRai/ARTEX/pull/1577) template goals, [#1580](https://github.com/BaaRai/ARTEX/pull/1580) lease holder summaries, [#1627](https://github.com/BaaRai/ARTEX/pull/1627) structured affected URLs; latest review fixes pushed 18 Dec 2026); [rails/importmap-rails #339](https://github.com/rails/importmap-rails/pull/339) (read every configured importmap path; 45 checks pass), [tokio-rs/bytes #881](https://github.com/tokio-rs/bytes/pull/881) (`Bytes::try_slice`), [sinatra/sinatra #2207](https://github.com/sinatra/sinatra/pull/2207) (allow any host when protection is disabled) and [bkeepers/dotenv #554](https://github.com/bkeepers/dotenv/pull/554) (quoted values in command substitutions), plus a draft [helix-editor/helix #16566](https://github.com/helix-editor/helix/pull/16566) (opt-in conceal mode with LaTeX queries).

[All contributions](https://github.com/Bindles/contributions)

## More things I build

- [Bufferx](https://buffer.freebuff.site) — local-first control room for Freebuff work across your own accounts and PCs: Home first, Drive lanes across paired PCs, Network, Work, Recap and Fleet. Rust. [Launch note](https://bindles.github.io/bufferx.html).
- [Desk Launcher](https://github.com/Bindles/desk-launcher) — one launcher for Lan Mouse, BuffDeck and ProjMap: status, open and update to the latest build on every PC. Bash, PowerShell.
- [Filex](https://github.com/Bindles/filex) — local-first Windows workspace that warns before work goes missing. Rust, SQLite, GPUI.
- [Keyflow](https://github.com/Bindles/keyflow) — local-only typing course with 45 lessons, three tracks and a live finger guide. TypeScript, React.
- [Trainer Companion](https://github.com/Bindles/trainer-companion) — offline-first Pokémon GO companion for iOS, Android and web. TypeScript.
- [RaidHuddle](https://github.com/Bindles/raidhuddle) — offline-first raid companion: IV calculator, league ranks, raid counters, evolution chains and a private party room. Final snapshot, prepared for retirement. [Live site](https://raidhuddle.freebuff.site). TypeScript.
- [bdo-vision](https://github.com/Bindles/bdo-vision) — Black Desert Online craft planner and overlay. It reads the screen, not game memory. HTML.

Earlier Rails apps, games, learning projects and forks are in the [project map](https://github.com/Bindles/bindles/blob/main/PROJECT_MAP.md). The [engineering checks](https://github.com/Bindles/bindles/blob/main/QUALITY.md) show how I test and ship.
