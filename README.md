# Bindles — a map of my work

Backend and developer tools, mostly Ruby/Rails and Rust. I also build games and
game tools, and I contribute fixes to open-source libraries I use.

**Email** bindlez@gmail.com · **LinkedIn** [in/bindles](https://linkedin.com/in/bindles/) ·
**Portfolio** [bindles.github.io](https://bindles.github.io/) ·
**Projects site** [bindlez.github.io](https://bindlez.github.io/)

## Map

[Start here](#start-here) · [Websites and writing](#websites-and-writing) ·
[Contribution record](#contribution-record) ·
[Apps and tools](#apps-and-tools-bindlez-account) ·
[Games](#games-and-game-tools) · [Learning](#learning-and-practice) ·
[Earlier work](#earlier-work-2023-to-2025)

## Start here

Five projects that show what I do. Each one has a README you can read in a
minute, a way to run it, and tests.

| Project | What it is | Stack |
|---|---|---|
| **[iron](https://github.com/Bindles/iron)** | A web framework that takes Rails' conventions to Rust: `resources` routing, controllers with filters, an ActiveRecord-shaped ORM, migrations, ERB views, sessions and CSRF. A demo blog app runs with `cargo run -p blog`. 2,086 tests and doc examples. | Rust, tokio, axum |
| **[ironauth](https://github.com/Bindles/ironauth)** | Devise-shaped authentication for Go's `net/http`: Argon2id passwords, sessions, CSRF, password recovery, lockout, remember-me, magic links and two-factor. | Go |
| **[zeta](https://github.com/Bindles/zeta)** | The oh-my-zsh of PowerShell: 6 themes, 10 plugins, 20 prompt segments, a frecency `z` jump, a Git Bash handoff and a Windows Terminal profile. A prompt takes 2.0 ms on PowerShell 7. | PowerShell, Rust |
| **[lyra-voice](https://github.com/Bindles/lyra-voice)** | A voice SDK for apps: push-to-talk, wake word, fuzzy command routing, code-aware dictation and streaming speech. A headless core plus a React UI. | TypeScript |
| **[brain](https://github.com/Bindles/brain)** | One local gateway for every app that wants a model. Each tool points at one base URL and one token; the gateway picks the provider that works today. | TypeScript |

## Websites and writing

| Site | What is on it |
|---|---|
| [bindles.github.io](https://bindles.github.io/) | My portfolio page |
| [bindles.github.io/zeta](https://bindles.github.io/zeta/) | The Zeta project page: what it does, the numbers, how to install it |
| [Zeta blog post](https://github.com/Bindles/zeta/blob/main/docs/BLOG.md) | Why I built it, how the prompt stays fast, and what is still missing |
| [bindlez.github.io](https://bindlez.github.io/) | The projects site for my `bindlez` account |
| [Codefield preview](https://bindlez.github.io/codefield-learning/) | A learning workspace you can open in the browser |

## Contribution record

[**contributions**](https://github.com/Bindles/contributions) lists every pull
request I have open, with the branch, the diff size, the checks I ran and the
result. **8 merged, 29 open.**

The three I would show first:

- [rails/importmap-rails #339](https://github.com/rails/importmap-rails/pull/339) —
  the CLI read one importmap file and ignored the rest. I also diagnosed a test
  engine that loaded its routes twice and failed 34 CI jobs. 45 checks pass.
- [tokio-rs/bytes #881](https://github.com/tokio-rs/bytes/pull/881) — added
  `Bytes::try_slice`, which returns `None` where `slice` panics. 1,330 tests pass.
- [erkamyaman/rust-anything #1541](https://github.com/erkamyaman/rust-anything/pull/1541), [#1784](https://github.com/erkamyaman/rust-anything/pull/1784) —
  two analyzer fixes, merged after review.

## Apps and tools (`bindlez` account)

| Project | What it is | Stack |
|---|---|---|
| [fuel](https://github.com/bindlez/fuel) | A local-first calorie and training tracker that opens instantly and works offline | TypeScript |
| [doubloon](https://github.com/bindlez/doubloon) | A Fortnite companion that reads your screen: chests, passes and the honest odds. No injection, no game memory touched. | Rust, Win32 |
| [knuth-eye](https://github.com/bindlez/knuth-eye) | Finds the critical 3% of slow code in a flamegraph | JavaScript |
| [codefield-learning](https://github.com/bindlez/codefield-learning) | The Codefield learning workspace: editor, exercises, Ruby in WebAssembly, notes | JavaScript |
| [coderX](https://github.com/Bindles/coderX) | The Codefield coding workspace and the mobile-first voice coding roadmap | Docs, archives |
| [fairycodex](https://github.com/bindlez/fairycodex) | A Black Desert Online fairy planner: skill wishlist, exact roll probabilities and a record of each reroll (version 36.1) | HTML |
| [keyless](https://github.com/bindlez/keyless) | One keyboard and mouse across two Windows PCs: discovery, per-user installers and a portable setup folder | Rust |
| [bdo-vision](https://github.com/bindlez/bdo-vision) | A Black Desert Online companion: craft planner, recipe search, inventory reading and timers | HTML |
| [bdo-companion](https://github.com/bindlez/bdo-companion) | A local C# bridge that serves the BDO Vision planner on `127.0.0.1` | C# |
| [bridgebooking](https://github.com/bindlez/bridgebooking) | A booking app built with Ruby on Rails | Ruby |
| [zeta-1.0.0](https://github.com/bindlez/zeta-1.0.0) | The first public copy of Zeta. The active repository is [Bindles/zeta](https://github.com/Bindles/zeta). | PowerShell |

## Games and game tools

| Project | What it is |
|---|---|
| [rapidhub](https://github.com/Bindles/rapidhub) | A Fortnite UEFN island: 20 players duel across 10 Zero Build courts while 12 fight in warmup. Written in Verse. |
| [doubloon](https://github.com/bindlez/doubloon) | A Fortnite screen companion, in Rust |
| [aos-build-lab](https://github.com/bindlez/aos-build-lab) | Arena of Solare build lab: two specs, four loadouts, crystals, add-ons and a head-to-head test |

## Learning and practice

| Project | What it is |
|---|---|
| [codefield-learning](https://github.com/bindlez/codefield-learning) | An in-browser workspace: exercises, notes, and Ruby, JavaScript, Rust and C++ you can run |
| [coding-problems-proj-euler-leetcode](https://github.com/Bindles/coding-problems-proj-euler-leetcode) | LeetCode and Project Euler solutions in several languages, plus notes |
| [leetcode-auto](https://github.com/Bindles/leetcode-auto) | Commits each solved LeetCode problem as I solve it |
| [leetcode-elixir](https://github.com/Bindles/leetcode-elixir) | The same practice in Elixir |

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
