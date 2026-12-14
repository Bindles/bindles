# Bindles — a map of my work

Backend and developer tools, mostly Ruby/Rails and Rust. I also build games and
game tools, and I contribute fixes to open-source libraries I use.

The **#rustports** set turns Rails gems into small Rust crates. It is mapped
below and tagged on GitHub.

**Email** bindlez@gmail.com · **LinkedIn** [in/bindles](https://linkedin.com/in/bindles/) ·
**Portfolio** [bindles.github.io](https://bindles.github.io/) ·
**Projects site** [bindlez.github.io](https://bindlez.github.io/)

## Map

**[Iron × Codefield](https://bindles.github.io/iron-core/)** · [Try a Ruby edit](https://bindles.github.io/iron-core/#demo) · [Specification](https://bindles.github.io/iron-core/#spec) · [Build journal](https://bindles.github.io/iron-core/#journal) · [Source and local tests](https://github.com/Bindles/iron/tree/codex/iron-core/tools/iron-core)

My current experiment connects a visual programming workspace to Iron. A small Ruby method can drive a [scene](https://bindles.github.io/iron-core/#demo-7), become editable [UP Lang](https://github.com/Bindles/iron/blob/codex/iron-core/tools/iron-core/UP.md) and compile into a reloadable Rust handler. The public board separates verified experiments from open research.

[Start here](#start-here) · [Rust ports](#rust-ports-rustports) ·
[Websites and writing](#websites-and-writing) ·
[Skills](#skills) ·
[Contribution record](#contribution-record) ·
[Apps and tools](#apps-and-tools-bindlez-account) ·
[Games](#games-and-game-tools) · [Learning](#learning-and-practice) ·
[Quality](#quality) · [Earlier work](#earlier-work-2023-to-2025)

## Start here

Four public projects that show what I do. Each one has a README you can read
in a minute, a way to run it, and tests.

| Project | What it is | Stack |
|---|---|---|
| **[iron](https://github.com/Bindles/iron)** | A web framework that takes Rails' conventions to Rust: `resources` routing, controllers with filters, an ActiveRecord-shaped ORM, migrations, ERB views, sessions and CSRF. A demo blog app runs with `cargo run -p blog`. 2,088 tests and doc examples pass on CI. | Rust, tokio, axum |
| **[ironauth](https://github.com/Bindles/ironauth)** | Devise-shaped authentication for Go's `net/http`: Argon2id passwords, sessions, CSRF, password recovery, lockout, remember-me, magic links and two-factor. | Go |
| **[zeta](https://github.com/Bindles/zeta)** | The oh-my-zsh of PowerShell: 6 themes, 10 plugins, 20 prompt segments, a frecency `z` jump, a Git Bash handoff and a Windows Terminal profile. A prompt takes 2.05 ms on PowerShell 7. | PowerShell, Rust |
| **[knuth-eye](https://github.com/Bindles/knuth-eye)** | A CPU profile atlas: find the critical 3% of slow code, see the 97% coverage set, inspect hot lines and save a reproducible report bundle. [Live demo](https://knuth-eye-x8hmgc.freebuff.site/demo/). | JavaScript |

Not public yet, in progress: **lyra-voice** (a voice SDK: push-to-talk, wake word,
command routing, dictation), **brain** (one local gateway in front of several
model providers), **rapidhub** (a Fortnite UEFN island in Verse) and **coderX**
(the Codefield coding workspace and the voice coding roadmap).

## Rust ports (#rustports)

Tag: `#rustports`. This section belongs to the map (`bindles#map`). Rails
shapes, rebuilt as small Rust crates: one job queue, one flag store, one
inbound mail path, one test-data workspace. Every repository has a README, a
license, tests and CI.

| Project | Version | What it is | Links |
|---|---|---|---|
| [active-job](https://github.com/Bindles/active-job) | 0.1.0 | ActiveJob-shaped jobs on Sidekiq's Redis wire format: retries, a dead set and a dashboard. | [README](https://github.com/Bindles/active-job#readme) · [guide](https://rust-ports-bnb0zs.freebuff.site/docs/active-job) · [overview](https://rust-ports-bnb0zs.freebuff.site/active-job) |
| [toggles](https://github.com/Bindles/toggles) | 0.2.0 | Flipper-shaped flags: boolean, actor and percentage gates; memory, file, SQLite and Postgres. | [README](https://github.com/Bindles/toggles#readme) · [docs](https://rust-ports-bnb0zs.freebuff.site/docs/toggles) · [how and why](https://rust-ports-bnb0zs.freebuff.site/blog/flags-without-a-service) |
| [inbound-email](https://github.com/Bindles/inbound-email) | 0.1.0 | Action Mailbox-shaped inbound mail: Postmark and Mailgun webhooks, MIME parsing, address routes and storage. | [README](https://github.com/Bindles/inbound-email#readme) · [docs](https://rust-ports-bnb0zs.freebuff.site/docs/inbound-email) · [how and why](https://rust-ports-bnb0zs.freebuff.site/blog/webhook-to-inbox) |
| [fictory](https://github.com/Bindles/fictory) | 0.1.0 | FactoryBot, fixtures and faker for Rust: typed factories with overrides, TOML fixtures with named rows and references, and deterministic fake values. | [README](https://github.com/Bindles/fictory#readme) · [guide](https://rust-ports-bnb0zs.freebuff.site/docs/fictory) · [overview](https://rust-ports-bnb0zs.freebuff.site/fictory) |
| [rust-ports](https://github.com/Bindles/rust-ports) | — | The site: landing page, four docs guides and six posts. Page tests and CI. | [live site](https://rust-ports-bnb0zs.freebuff.site) · [docs](https://rust-ports-bnb0zs.freebuff.site/docs/) |

The site is the front door. Blog posts: [the first finished set](https://rust-ports-bnb0zs.freebuff.site/blog/rust-ports-launch),
[why port Rails gems](https://rust-ports-bnb0zs.freebuff.site/blog/why-rust-ports),
[Sidekiq's wire format](https://rust-ports-bnb0zs.freebuff.site/blog/sidekiq-wire-format),
[toggles](https://rust-ports-bnb0zs.freebuff.site/blog/flags-without-a-service),
[inbound-email](https://rust-ports-bnb0zs.freebuff.site/blog/webhook-to-inbox) and
[the Go auth port](https://rust-ports-bnb0zs.freebuff.site/blog/go-auth-port).
All five repositories carry the `rustports` topic: active-job, toggles,
inbound-email, fictory and rust-ports. Each one has tests and CI in its own
repository, and each README links back to this section.

**Not on crates.io yet.** The install docs use git dependencies. The metadata
is ready, and the publish steps are in the [release checklist](RELEASE.md):
name checks, one dry run per crate, publish order, the version-dependency
switch and the map and site updates.

## Websites and writing

| Site | What is on it |
|---|---|
| [bindles.github.io](https://bindles.github.io/) | My portfolio page |
| [bindles.github.io/zeta](https://bindles.github.io/zeta/) | The Zeta project page: what it does, the numbers, how to install it |
| [Zeta blog post](https://github.com/Bindles/zeta/blob/main/docs/BLOG.md) | Why I built it, how the prompt stays fast, and what is still missing |
| [bindlez.github.io](https://bindlez.github.io/) | The projects site for my `bindlez` account |
| [knuth-eye live atlas](https://knuth-eye-x8hmgc.freebuff.site/demo/) | The interactive CPU profile demo: critical set, coverage, timeline, hot lines and quality |
| [knuth-eye launch note](https://knuth-eye-x8hmgc.freebuff.site/blog/) | Why a flamegraph needs a second act, and how the profile atlas works |
| [Codefield preview](https://bindlez.github.io/codefield-learning/) | A learning workspace you can open in the browser |
| [FairyCodex](https://bindlez.github.io/fairycodex/) | The fairy reroll planner, running as a single page |
| [BDO Vision demos](https://bindlez.github.io/bdo-vision/) | A gallery of the BDO Vision tools, with sample data |

## Skills

| Skill | What it does | Open |
|---|---|---|
| [parallel-delivery](https://github.com/Bindles/skills) | Turns independent work into file-disjoint cards, runs flat waves, integrates between waves, and verifies agent claims. | [SKILL.md](https://github.com/Bindles/skills/blob/main/parallel-delivery/SKILL.md) · [web copy](https://bindles.github.io/skills/) |

It is a plain repository file. Freebuff does not auto-load it.

## Contribution record

[**contributions**](https://github.com/Bindles/contributions) lists every pull
request I have open, with the branch, the diff size, the checks I ran and the
result. **38 merged.** The open ones are in
[CONTRIBUTIONS.md](https://github.com/Bindles/contributions/blob/main/CONTRIBUTIONS.md#open-pull-requests).

A few I would show first:

- [BaaRai/ARTEX #1493](https://github.com/BaaRai/ARTEX/pull/1493) and
  [#1496](https://github.com/BaaRai/ARTEX/pull/1496) — a sandbox call that ends
  on its own context no longer pauses the task as a runner outage, and a legacy
  single-host scope row is promoted on approval. Both merged. #1497
  (seed-budget floor) is open with all checks passing.
- [rails/importmap-rails #339](https://github.com/rails/importmap-rails/pull/339) —
  the CLI read one importmap file and ignored the rest. I also diagnosed a test
  engine that loaded its routes twice and failed 34 CI jobs. All 45 checks pass.
- [tokio-rs/bytes #881](https://github.com/tokio-rs/bytes/pull/881) — added
  `Bytes::try_slice`, which returns `None` where `slice` panics. 1,330 tests pass.
- [erkamyaman/rust-anything #1541](https://github.com/erkamyaman/rust-anything/pull/1541), [#1784](https://github.com/erkamyaman/rust-anything/pull/1784) —
  two analyzer fixes, merged after review.

## Apps and tools (`bindlez` account)

| Project | What it is | Stack |
|---|---|---|
| [fuel](https://github.com/bindlez/fuel) | A local-first calorie and training tracker that opens instantly and works offline | TypeScript |
| [doubloon](https://github.com/bindlez/doubloon) | A Fortnite companion that reads your screen: chests, passes and the honest odds. No injection, no game memory touched. | Rust, Win32 |
| [fairycodex](https://github.com/bindlez/fairycodex) | A Black Desert Online fairy planner: skill wishlist, exact roll probabilities and a record of each reroll (version 36.1) | HTML |
| [keyless](https://github.com/bindlez/keyless) | One keyboard and mouse across two Windows PCs: discovery, per-user installers and a portable setup folder | Rust |
| [bdo-vision](https://github.com/bindlez/bdo-vision) | A Black Desert Online companion: craft planner, recipe search, inventory reading and timers | HTML |
| [bdo-companion](https://github.com/bindlez/bdo-companion) | A local C# bridge that serves the BDO Vision planner on `127.0.0.1` | C# |
| [bridgebooking](https://github.com/bindlez/bridgebooking) | A booking app built with Ruby on Rails | Ruby |
| [zeta-1.0.0](https://github.com/bindlez/zeta-1.0.0) | The first public copy of Zeta. The active repository is [Bindles/zeta](https://github.com/Bindles/zeta). | PowerShell |

## Games and game tools

| Project | What it is |
|---|---|
| [aos-build-lab](https://github.com/bindlez/aos-build-lab) | Arena of Solare build lab: two specs, four loadouts, crystals, add-ons and a head-to-head test |
| [fairycodex](https://github.com/bindlez/fairycodex) | Fairy reroll odds for Black Desert Online |
| [bdo-vision](https://github.com/bindlez/bdo-vision) | A craft planner and overlay for Black Desert Online |

## Learning and practice

| Project | What it is |
|---|---|
| [codefield-learning](https://github.com/bindlez/codefield-learning) | An in-browser workspace: an editor, exercises, notes, and Ruby, JavaScript, Rust and C++ you can run |
| [coding-problems-proj-euler-leetcode](https://github.com/Bindles/coding-problems-proj-euler-leetcode) | LeetCode and Project Euler solutions in several languages, plus notes |
| [leetcode-auto](https://github.com/Bindles/leetcode-auto) | Commits each solved LeetCode problem as I solve it |
| [leetcode-elixir](https://github.com/Bindles/leetcode-elixir) | The same practice in Elixir |

## Quality

Every public project is scored out of 100 on nine checks: README, run steps,
demo link, live site, description, topics, license, tests and CI. The scorecard
lists the result for each project and the exact fix for each gap.

[Read the scorecard](QUALITY.md) · [Run the check](tools/score.sh) ·
[Release checklist for the Rust ports](RELEASE.md)

## Earlier work, 2023 to 2025

Rails applications and page layouts: blog engines
([fancy-blog](https://github.com/Bindles/fancy-blog), [superblog](https://github.com/Bindles/superblog)),
product and stock managers ([stockmaster](https://github.com/Bindles/stockmaster),
[product-manager-vapes](https://github.com/Bindles/product-manager-vapes)),
a Shopify scraper and CSV tool in Go
([shopify-scraper-go](https://github.com/Bindles/shopify-scraper-go)),
a Phoenix Instagram clone ([instag-phoenix](https://github.com/Bindles/instag-phoenix)),
a Svelte Pokedex ([pokedex-svelte](https://github.com/Bindles/pokedex-svelte)),
and Rails demos from the Hartl course.

[All repositories, newest first](https://github.com/Bindles?tab=repositories&sort=updated)
· [Forks and contributions](https://github.com/Bindles?tab=repositories&type=fork&sort=updated)
