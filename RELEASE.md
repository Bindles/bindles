# Release checklist for #rustports

The four Rust ports are ready to publish. Nothing is on crates.io yet, so the
READMEs and the site install from git. This page is the one place to look when
you publish. Follow it top to bottom; each step is one command or one edit.

Part of the [map](README.md#rust-ports-rustports).

## What gets published

| Order | Crate | Repository | Version now | Notes |
|---|---|---|---|---|
| 1 | `active-job` | [Bindles/active-job](https://github.com/Bindles/active-job) | 0.1.0 | Base crate. No path deps. |
| 2 | `active-job-redis` | Bindles/active-job | 0.1.0 | Needs `active-job` on the index first. |
| 3 | `active-job-axum` | Bindles/active-job | 0.1.0 | Needs `active-job` on the index first. |
| 1 | `toggles` | [Bindles/toggles](https://github.com/Bindles/toggles) | 0.2.0 | Base crate. |
| 2 | `toggles-axum` | Bindles/toggles | 0.2.0 | Needs `toggles` first. |
| 2 | `toggles-sqlx` | Bindles/toggles | 0.2.0 | Needs `toggles` first. |
| 2 | `toggles-admin` | Bindles/toggles | 0.2.0 | Needs `toggles` first. |
| — | `toggles-iron` | Bindles/toggles | 0.2.0 | **Never published.** `publish = false`; it takes `iron` from git. |
| 1 | `inbound-email` | [Bindles/inbound-email](https://github.com/Bindles/inbound-email) | 0.1.0 | Base crate. |
| 2 | `inbound-email-axum` | Bindles/inbound-email | 0.1.0 | Needs `inbound-email` first. |
| 1 | `fictory-derive` | [Bindles/fictory](https://github.com/Bindles/fictory) | 0.1.0 | Proc macro. No deps on the other crates. |
| 2 | `fictory` | Bindles/fictory | 0.1.0 | Its default `derive` feature needs `fictory-derive` on the index. |
| 3 | `fictory-fake` | Bindles/fictory | 0.1.0 | Needs `fictory` first. |
| 3 | `fictory-fixtures` | Bindles/fictory | 0.1.0 | Needs `fictory` first. |
| — | `fictory-iron`, `fictory-sqlx`, `fictory-diesel` | Bindles/fictory | 0.1.0 | **Never published.** `publish = false`. |

"First" means a crate that no other crate in its repository depends on. Publish
each first crate before its adapters, and wait about a minute for the index to
catch up between rounds.

## Publication crate repositories (80)

The 41 Rails gems and 39 Python packages in the publication catalog
are each a single-crate repository once created. 66 standalone
repositories are live and 14 are pending GitHub's repository
creation limit; pending entries link their workspace source below. All are
0.1.0, none has `publish = false`, and each README and guide installs from git
until a crates.io release. Publish `inflector` before `friendly-id`, and
`markupsafe` before `markdown`; replace the git dependency with a version
dependency at that point. The source archives on
<https://bindles-rust-ports-7k5h3q.freebuff.site/packages/> match the repository contents.

| Order | Crate | Repository | Version now | Notes |
|---|---|---|---|---|
| 1 | `accept-language` | [https://github.com/Bindles/accept-language](https://github.com/Bindles/accept-language) | 0.1.0 | Independent. No path dependencies. |
| 1 | `blueprinter` | [https://github.com/Bindles/blueprinter](https://github.com/Bindles/blueprinter) | 0.1.0 | Independent. No path dependencies. |
| 1 | `cancan` | [https://github.com/Bindles/cancan](https://github.com/Bindles/cancan) | 0.1.0 | Independent. No path dependencies. |
| 1 | `chronic-duration` | [https://github.com/Bindles/chronic-duration](https://github.com/Bindles/chronic-duration) | 0.1.0 | Independent. No path dependencies. |
| 1 | `data-uri` | [https://github.com/Bindles/data-uri](https://github.com/Bindles/data-uri) | 0.1.0 | Independent. No path dependencies. |
| 1 | `email-address` | [https://github.com/Bindles/email-address](https://github.com/Bindles/email-address) | 0.1.0 | Independent. No path dependencies. |
| 1 | `fastimage` | [https://github.com/Bindles/fastimage](https://github.com/Bindles/fastimage) | 0.1.0 | Independent. No path dependencies. |
| 2 | `friendly-id` | [https://github.com/Bindles/friendly-id](https://github.com/Bindles/friendly-id) | 0.1.0 | Publish `inflector` first; git dependency becomes a version pin. |
| 1 | `fugit` | [https://github.com/Bindles/fugit](https://github.com/Bindles/fugit) | 0.1.0 | Independent. No path dependencies. |
| 1 | `hashid` | [https://github.com/Bindles/hashid](https://github.com/Bindles/hashid) | 0.1.0 | Independent. No path dependencies. |
| 1 | `html-entities` | [https://github.com/Bindles/html-entities](https://github.com/Bindles/html-entities) | 0.1.0 | Independent. No path dependencies. |
| 1 | `icalendar` | [https://github.com/Bindles/icalendar](https://github.com/Bindles/icalendar) | 0.1.0 | Independent. No path dependencies. |
| 1 | `ice-cube` | [https://github.com/Bindles/ice-cube](https://github.com/Bindles/ice-cube) | 0.1.0 | Independent. No path dependencies. |
| 1 | `inflector` | [https://github.com/Bindles/inflector](https://github.com/Bindles/inflector) | 0.1.0 | Independent. No path dependencies. |
| 1 | `interactor` | [https://github.com/Bindles/interactor-rs](https://github.com/Bindles/interactor-rs) | 0.1.0 | Independent. No path dependencies. |
| 1 | `jwt-auth` | [https://github.com/Bindles/jwt-auth](https://github.com/Bindles/jwt-auth) | 0.1.0 | Independent. No path dependencies. |
| 1 | `lockbox` | [https://github.com/Bindles/lockbox](https://github.com/Bindles/lockbox) | 0.1.0 | Independent. No path dependencies. |
| 1 | `mail` | [https://github.com/Bindles/mail](https://github.com/Bindles/mail) | 0.1.0 | Independent. No path dependencies. |
| 1 | `marcel` | [https://github.com/Bindles/marcel](https://github.com/Bindles/marcel) | 0.1.0 | Independent. No path dependencies. |
| 1 | `money` | [https://github.com/Bindles/money](https://github.com/Bindles/money) | 0.1.0 | Independent. No path dependencies. |
| 1 | `pagy` | [https://github.com/Bindles/pagy](https://github.com/Bindles/pagy) | 0.1.0 | Independent. No path dependencies. |
| 1 | `paper-trail` | [https://github.com/Bindles/paper-trail](https://github.com/Bindles/paper-trail) | 0.1.0 | Independent. No path dependencies. |
| 1 | `public-suffix` | [https://github.com/Bindles/public-suffix](https://github.com/Bindles/public-suffix) | 0.1.0 | Independent. No path dependencies. |
| 1 | `pundit` | [https://github.com/Bindles/pundit](https://github.com/Bindles/pundit) | 0.1.0 | Independent. No path dependencies. |
| 1 | `ransack` | [https://github.com/Bindles/ransack](https://github.com/Bindles/ransack) | 0.1.0 | Independent. No path dependencies. |
| 1 | `request-store` | [https://github.com/Bindles/request-store](https://github.com/Bindles/request-store) | 0.1.0 | Independent. No path dependencies. |
| 1 | `rolify` | [https://github.com/Bindles/rolify](https://github.com/Bindles/rolify) | 0.1.0 | Independent. No path dependencies. |
| 1 | `rotp` | [https://github.com/Bindles/rotp](https://github.com/Bindles/rotp) | 0.1.0 | Independent. No path dependencies. |
| 1 | `scientist` | [https://github.com/Bindles/scientist](https://github.com/Bindles/scientist) | 0.1.0 | Independent. No path dependencies. |
| 1 | `secure-headers` | [https://github.com/Bindles/secure-headers](https://github.com/Bindles/secure-headers) | 0.1.0 | Independent. No path dependencies. |
| 1 | `settings` | [https://github.com/Bindles/settings](https://github.com/Bindles/settings) | 0.1.0 | Independent. No path dependencies. |
| 1 | `state-machine` | [https://github.com/Bindles/state-machine](https://github.com/Bindles/state-machine) | 0.1.0 | Independent. No path dependencies. |
| 1 | `strong-password` | [https://github.com/Bindles/strong-password](https://github.com/Bindles/strong-password) | 0.1.0 | Independent. No path dependencies. |
| 1 | `timecop` | [https://github.com/Bindles/timecop](https://github.com/Bindles/timecop) | 0.1.0 | Independent. No path dependencies. |
| 1 | `truncate-html` | [https://github.com/Bindles/truncate-html](https://github.com/Bindles/truncate-html) | 0.1.0 | Independent. No path dependencies. |
| 1 | `turbo-rails` | [https://github.com/Bindles/turbo-rails](https://github.com/Bindles/turbo-rails) | 0.1.0 | Independent. No path dependencies. |
| 1 | `validation` | [https://github.com/Bindles/validation](https://github.com/Bindles/validation) | 0.1.0 | Independent. No path dependencies. |
| 1 | `vcard` | [https://github.com/Bindles/vcard](https://github.com/Bindles/vcard) | 0.1.0 | Independent. No path dependencies. |
| 1 | `wisper` | [https://github.com/Bindles/wisper-rs](https://github.com/Bindles/wisper-rs) | 0.1.0 | Independent. No path dependencies. |
| 1 | `wizard` | [https://github.com/Bindles/wizard](https://github.com/Bindles/wizard) | 0.1.0 | Independent. No path dependencies. |
| 1 | `working-hours` | [https://github.com/Bindles/working-hours](https://github.com/Bindles/working-hours) | 0.1.0 | Independent. No path dependencies. |
| 1 | `babel` | [https://github.com/Bindles/babel](https://github.com/Bindles/babel) | 0.1.0 | Independent. No path dependencies. |
| 1 | `base58` | [https://github.com/Bindles/base58](https://github.com/Bindles/base58) | 0.1.0 | Independent. No path dependencies. |
| 1 | `bleach` | [https://github.com/Bindles/bleach](https://github.com/Bindles/bleach) | 0.1.0 | Independent. No path dependencies. |
| 1 | `cachetools` | [https://github.com/Bindles/cachetools](https://github.com/Bindles/cachetools) | 0.1.0 | Independent. No path dependencies. |
| 1 | `configparser` | [https://github.com/Bindles/configparser](https://github.com/Bindles/configparser) | 0.1.0 | Independent. No path dependencies. |
| 1 | `croniter` | [https://github.com/Bindles/croniter](https://github.com/Bindles/croniter) | 0.1.0 | Independent. No path dependencies. |
| 1 | `dateutil` | [https://github.com/Bindles/dateutil](https://github.com/Bindles/dateutil) | 0.1.0 | Independent. No path dependencies. |
| 1 | `deepdiff` | [https://github.com/Bindles/deepdiff](https://github.com/Bindles/deepdiff) | 0.1.0 | Independent. Uses `serde_json` from crates.io. |
| 1 | `dotenv` | [https://github.com/Bindles/dotenv-rs](https://github.com/Bindles/dotenv-rs) | 0.1.0 | Independent. No path dependencies. |
| 1 | `feedparser` | [https://github.com/Bindles/feedparser](https://github.com/Bindles/feedparser) | 0.1.0 | Independent. No path dependencies. |
| 1 | `fernet` | [workspace source](https://github.com/Bindles/rails-ports/tree/main/python-ports/crates/fernet) (pending; target `https://github.com/Bindles/fernet`) | 0.1.0 | Workspace crate; standalone repository pending GitHub limit. |
| 1 | `filelock` | [workspace source](https://github.com/Bindles/rails-ports/tree/main/python-ports/crates/filelock) (pending; target `https://github.com/Bindles/filelock`) | 0.1.0 | Workspace crate; standalone repository pending GitHub limit. |
| 1 | `glom` | [workspace source](https://github.com/Bindles/rails-ports/tree/main/python-ports/crates/glom) (pending; target `https://github.com/Bindles/glom`) | 0.1.0 | Workspace crate; standalone repository pending GitHub limit. Uses `serde_json` from crates.io. |
| 1 | `humanize` | [https://github.com/Bindles/humanize](https://github.com/Bindles/humanize) | 0.1.0 | Independent. No path dependencies. |
| 1 | `inflect` | [workspace source](https://github.com/Bindles/rails-ports/tree/main/python-ports/crates/inflect) (pending; target `https://github.com/Bindles/inflect`) | 0.1.0 | Workspace crate; standalone repository pending GitHub limit. |
| 1 | `isodate` | [https://github.com/Bindles/isodate](https://github.com/Bindles/isodate) | 0.1.0 | Independent. No path dependencies. |
| 1 | `itsdangerous` | [https://github.com/Bindles/itsdangerous](https://github.com/Bindles/itsdangerous) | 0.1.0 | Independent. Uses `serde_json` from crates.io. |
| 1 | `jsonpatch` | [https://github.com/Bindles/jsonpatch](https://github.com/Bindles/jsonpatch) | 0.1.0 | Independent. Uses `serde_json` from crates.io. |
| 1 | `jsonpointer` | [https://github.com/Bindles/jsonpointer](https://github.com/Bindles/jsonpointer) | 0.1.0 | Independent. Uses `serde_json` from crates.io. |
| 1 | `jsonschema` | [https://github.com/Bindles/jsonschema](https://github.com/Bindles/jsonschema) | 0.1.0 | Independent. Uses `serde_json` from crates.io. |
| 1 | `jwt` | [https://github.com/Bindles/jwt](https://github.com/Bindles/jwt) | 0.1.0 | Independent. Uses `serde_json` from crates.io. |
| 2 | `markdown` | [https://github.com/Bindles/markdown](https://github.com/Bindles/markdown) | 0.1.0 | Publish `markupsafe` first; git dependency becomes a version pin. |
| 1 | `markupsafe` | [https://github.com/Bindles/markupsafe](https://github.com/Bindles/markupsafe) | 0.1.0 | Independent. No path dependencies. |
| 1 | `more-itertools` | [https://github.com/Bindles/more-itertools](https://github.com/Bindles/more-itertools) | 0.1.0 | Independent. No path dependencies. |
| 1 | `nanoid` | [workspace source](https://github.com/Bindles/rails-ports/tree/main/python-ports/crates/nanoid) (pending; target `https://github.com/Bindles/nanoid`) | 0.1.0 | Workspace crate; standalone repository pending GitHub limit. |
| 1 | `num2words` | [workspace source](https://github.com/Bindles/rails-ports/tree/main/python-ports/crates/num2words) (pending; target `https://github.com/Bindles/num2words`) | 0.1.0 | Workspace crate; standalone repository pending GitHub limit. |
| 1 | `passlib` | [workspace source](https://github.com/Bindles/rails-ports/tree/main/python-ports/crates/passlib) (pending; target `https://github.com/Bindles/passlib`) | 0.1.0 | Workspace crate; standalone repository pending GitHub limit. |
| 1 | `pyotp` | [workspace source](https://github.com/Bindles/rails-ports/tree/main/python-ports/crates/pyotp) (pending; target `https://github.com/Bindles/pyotp`) | 0.1.0 | Workspace crate; standalone repository pending GitHub limit. |
| 1 | `pyphen` | [workspace source](https://github.com/Bindles/rails-ports/tree/main/python-ports/crates/pyphen) (pending; target `https://github.com/Bindles/pyphen`) | 0.1.0 | Workspace crate; standalone repository pending GitHub limit. |
| 1 | `requests` | [https://github.com/Bindles/requests](https://github.com/Bindles/requests) | 0.1.0 | Independent. Uses `serde_json` from crates.io. |
| 1 | `schedule` | [https://github.com/Bindles/schedule](https://github.com/Bindles/schedule) | 0.1.0 | Independent. No path dependencies. |
| 1 | `semver-lite` | [https://github.com/Bindles/semver-lite](https://github.com/Bindles/semver-lite) | 0.1.0 | Independent. No path dependencies. |
| 1 | `shortuuid` | [workspace source](https://github.com/Bindles/rails-ports/tree/main/python-ports/crates/shortuuid) (pending; target `https://github.com/Bindles/shortuuid`) | 0.1.0 | Workspace crate; standalone repository pending GitHub limit. |
| 1 | `slugify` | [workspace source](https://github.com/Bindles/rails-ports/tree/main/python-ports/crates/slugify) (pending; target `https://github.com/Bindles/slugify`) | 0.1.0 | Workspace crate; standalone repository pending GitHub limit. |
| 1 | `tabulate` | [https://github.com/Bindles/tabulate](https://github.com/Bindles/tabulate) | 0.1.0 | Independent. No path dependencies. |
| 1 | `tenacity` | [workspace source](https://github.com/Bindles/rails-ports/tree/main/python-ports/crates/tenacity) (pending; target `https://github.com/Bindles/tenacity`) | 0.1.0 | Workspace crate; standalone repository pending GitHub limit. |
| 1 | `titlecase` | [workspace source](https://github.com/Bindles/rails-ports/tree/main/python-ports/crates/titlecase) (pending; target `https://github.com/Bindles/titlecase`) | 0.1.0 | Workspace crate; standalone repository pending GitHub limit. |
| 1 | `transitions` | [workspace source](https://github.com/Bindles/rails-ports/tree/main/python-ports/crates/transitions) (pending; target `https://github.com/Bindles/transitions`) | 0.1.0 | Workspace crate; standalone repository pending GitHub limit. Uses `serde_json` from crates.io. |
| 1 | `werkzeug` | [https://github.com/Bindles/werkzeug](https://github.com/Bindles/werkzeug) | 0.1.0 | Independent. No path dependencies. |

## Additional Rails ports (26)

These Rails ports share the same site, map and documentation set. They
stay at 0.1.0 and install from git until a later crates.io release.

### Standalone Rails repositories (6)

| Crate | Repository | Version now | Notes |
|---|---|---|---|
| `acts-as-list` | [https://github.com/Bindles/acts-as-list](https://github.com/Bindles/acts-as-list) | 0.1.0 | Single-crate repository, independent. |
| `ancestry` | [https://github.com/Bindles/ancestry](https://github.com/Bindles/ancestry) | 0.1.0 | Single-crate repository, independent. |
| `double-entry` | [https://github.com/Bindles/double-entry](https://github.com/Bindles/double-entry) | 0.1.0 | Single-crate repository, independent. |
| `interactor (hooks)` | [https://github.com/Bindles/interactor](https://github.com/Bindles/interactor) | 0.1.0 | Single-crate repository, independent. |
| `taggable` | [https://github.com/Bindles/taggable](https://github.com/Bindles/taggable) | 0.1.0 | Single-crate repository, independent. |
| `wisper (listeners)` | [https://github.com/Bindles/wisper](https://github.com/Bindles/wisper) | 0.1.0 | Single-crate repository, independent. |

### Top-20 Rails workspace crates (20)

These crates live in the `rails-ports` workspace under `crates/<name>` with
README, tests, guide, how-and-why post and source archive. Standalone
repositories are pending GitHub's repository creation limit.

| Crate | Source | Version now | Notes |
|---|---|---|---|
| `carrierwave` | [https://github.com/Bindles/rails-ports/tree/main/crates/carrierwave](https://github.com/Bindles/rails-ports/tree/main/crates/carrierwave) | 0.1.0 | Workspace crate in `rails-ports`; standalone repository pending. |
| `counter-cache` | [https://github.com/Bindles/rails-ports/tree/main/crates/counter-cache](https://github.com/Bindles/rails-ports/tree/main/crates/counter-cache) | 0.1.0 | Workspace crate in `rails-ports`; standalone repository pending. |
| `doorkeeper` | [https://github.com/Bindles/rails-ports/tree/main/crates/doorkeeper](https://github.com/Bindles/rails-ports/tree/main/crates/doorkeeper) | 0.1.0 | Workspace crate in `rails-ports`; standalone repository pending. |
| `dry-monads` | [https://github.com/Bindles/rails-ports/tree/main/crates/dry-monads](https://github.com/Bindles/rails-ports/tree/main/crates/dry-monads) | 0.1.0 | Workspace crate in `rails-ports`; standalone repository pending. |
| `dry-types` | [https://github.com/Bindles/rails-ports/tree/main/crates/dry-types](https://github.com/Bindles/rails-ports/tree/main/crates/dry-types) | 0.1.0 | Workspace crate in `rails-ports`; standalone repository pending. |
| `enumerize` | [https://github.com/Bindles/rails-ports/tree/main/crates/enumerize](https://github.com/Bindles/rails-ports/tree/main/crates/enumerize) | 0.1.0 | Workspace crate in `rails-ports`; standalone repository pending. |
| `httparty` | [https://github.com/Bindles/rails-ports/tree/main/crates/httparty](https://github.com/Bindles/rails-ports/tree/main/crates/httparty) | 0.1.0 | Workspace crate in `rails-ports`; standalone repository pending. |
| `impressionist` | [https://github.com/Bindles/rails-ports/tree/main/crates/impressionist](https://github.com/Bindles/rails-ports/tree/main/crates/impressionist) | 0.1.0 | Workspace crate in `rails-ports`; standalone repository pending. |
| `jbuilder` | [https://github.com/Bindles/rails-ports/tree/main/crates/jbuilder](https://github.com/Bindles/rails-ports/tree/main/crates/jbuilder) | 0.1.0 | Workspace crate in `rails-ports`; standalone repository pending. |
| `lograge` | [https://github.com/Bindles/rails-ports/tree/main/crates/lograge](https://github.com/Bindles/rails-ports/tree/main/crates/lograge) | 0.1.0 | Workspace crate in `rails-ports`; standalone repository pending. |
| `meta-tags` | [https://github.com/Bindles/rails-ports/tree/main/crates/meta-tags](https://github.com/Bindles/rails-ports/tree/main/crates/meta-tags) | 0.1.0 | Workspace crate in `rails-ports`; standalone repository pending. |
| `mobility` | [https://github.com/Bindles/rails-ports/tree/main/crates/mobility](https://github.com/Bindles/rails-ports/tree/main/crates/mobility) | 0.1.0 | Workspace crate in `rails-ports`; standalone repository pending. |
| `noticed` | [https://github.com/Bindles/rails-ports/tree/main/crates/noticed](https://github.com/Bindles/rails-ports/tree/main/crates/noticed) | 0.1.0 | Workspace crate in `rails-ports`; standalone repository pending. |
| `omniauth` | [https://github.com/Bindles/rails-ports/tree/main/crates/omniauth](https://github.com/Bindles/rails-ports/tree/main/crates/omniauth) | 0.1.0 | Workspace crate in `rails-ports`; standalone repository pending. |
| `public-activity` | [https://github.com/Bindles/rails-ports/tree/main/crates/public-activity](https://github.com/Bindles/rails-ports/tree/main/crates/public-activity) | 0.1.0 | Workspace crate in `rails-ports`; standalone repository pending. |
| `rack-cors` | [https://github.com/Bindles/rails-ports/tree/main/crates/rack-cors](https://github.com/Bindles/rails-ports/tree/main/crates/rack-cors) | 0.1.0 | Workspace crate in `rails-ports`; standalone repository pending. |
| `strong-migrations` | [https://github.com/Bindles/rails-ports/tree/main/crates/strong-migrations](https://github.com/Bindles/rails-ports/tree/main/crates/strong-migrations) | 0.1.0 | Workspace crate in `rails-ports`; standalone repository pending. |
| `useragent` | [https://github.com/Bindles/rails-ports/tree/main/crates/useragent](https://github.com/Bindles/rails-ports/tree/main/crates/useragent) | 0.1.0 | Workspace crate in `rails-ports`; standalone repository pending. |
| `vcr` | [https://github.com/Bindles/rails-ports/tree/main/crates/vcr](https://github.com/Bindles/rails-ports/tree/main/crates/vcr) | 0.1.0 | Workspace crate in `rails-ports`; standalone repository pending. |
| `view-component` | [https://github.com/Bindles/rails-ports/tree/main/crates/view-component](https://github.com/Bindles/rails-ports/tree/main/crates/view-component) | 0.1.0 | Workspace crate in `rails-ports`; standalone repository pending. |

Each crate has a README, tests, CI or workspace tests, a guide, a how-and-why
post and a source archive on <https://bindles-rust-ports-7k5h3q.freebuff.site/packages/>. Every port, pending
straggler included, is also on the unified detailed catalog:
<https://bindles-rust-ports-7k5h3q.freebuff.site/catalog> and
<https://github.com/Bindles/rails-ports/blob/main/docs/PORT_CATALOG.md>.

## Before the first release (once)

1. **Get a token.** Create a crates.io account with bindlez@gmail.com, verify
   the email, then create an API token at <https://crates.io/settings/tokens>.
   Give it the `publish-new` and `publish-update` scopes.
2. **Log in.** `cargo login` and paste the token. It goes to
   `~/.cargo/credentials.toml`. Keep it out of the repositories.
3. **Check the names.** Search each name at <https://crates.io/search>. The
   public API answers `403` for scripted requests, so use the site, not `curl`.
   `toggles-iron` is not needed. If a name is taken, stop and pick a new name
   in the manifest, the README and the site.
4. **Run the full check once per repository.** See [Checks](#checks).

## Each release

1. **Start clean.** `git status` shows nothing, and `git pull` is current.
2. **Bump the version in one place.** Edit `[workspace.package] version` in the
   root `Cargo.toml`. Then edit every `version = "x.y.z"` inside a
   `{ path = "../<crate>", version = "x.y.z" }` dependency so the pins match.
   All crates in a repository share one version, so the pins are the only
   other place.
3. **Run the checks.** See [Checks](#checks).
4. **Dry run each crate, in publish order.**
   ```sh
   cargo publish --dry-run -p active-job
   cargo publish --dry-run -p active-job-redis
   cargo publish --dry-run -p active-job-axum
   ```
   `--dry-run` builds the package, checks the metadata and stops before upload.
   It does not need a token.
5. **Publish, in the same order.**
   ```sh
   cargo publish -p active-job
   # wait until the crate page loads
   cargo publish -p active-job-redis
   cargo publish -p active-job-axum
   ```
   To skip the wait: `cargo publish -p active-job-redis --no-verify`. The
   build was already checked in step 4.
6. **Tag the repository.** `git tag -a v0.1.0 -m "active-job 0.1.0"` then
   `git push origin v0.1.0`. Repeat the number for the tag that matches.
7. **Switch the install docs.** See [Switch to version deps](#switch-to-version-deps).
8. **Update the map and the site.** See [After the publish](#after-the-publish).

## Checks

Run these in each repository before a publish. CI runs the same set.

```sh
cargo fmt --check
cargo clippy --workspace --all-targets -- -D warnings
cargo test --workspace
```

`inbound-email` tests the provider features, so use:

```sh
cargo test --workspace --all-features
```

Redis tests skip when no server is running. Start one to include them:

```sh
docker run --rm -p 6379:6379 redis:7
ACTIVE_JOB_TEST_REDIS=redis://127.0.0.1/ cargo test --workspace
```

CI runs a Redis 7 service, so a skip fails the active-job job.

Then look inside the package, so no file is missing:

```sh
cargo package -p <crate> --no-verify --allow-dirty --list
```

The listing must contain `README.md`, `LICENSE`, `src/` and `tests/`.
`LICENSE` comes from the repository root through `license-file`.

A full `cargo package` or `cargo publish --dry-run` on an adapter fails while
its base crate is not on the index:

```text
no matching package named `fictory` found
location searched: crates.io index
```

That is expected, not a defect. Cargo drops the `path` and looks on crates.io.
Use `cargo package --list` to check the adapter's files before the first
publish, then run the dry run again after the base crate lands.

## Cargo metadata: already done

These are set, so publishing does not need a metadata pass:

- `[workspace.package]` holds one version, edition 2021, `rust-version = "1.89"`,
  `license = "MIT"`, authors, repository and homepage.
- Every crate sets `description`, `keywords` (5 or fewer) and `categories`.
- Every crate in active-job, toggles and inbound-email sets
  `license-file = "../../LICENSE"`, so the packed file is named `LICENSE`. The
  `license = "MIT"` field stays for the SPDX filter. The fictory crates carry
  their own `LICENSE` file, so they need no `license-file`.
- fictory sets `repository` and `homepage` in `[workspace.package]`, and every
  crate inherits them.
- Cross-crate deps carry both `path` and `version`. Cargo drops the `path` on
  publish and keeps the version, so the published crate resolves from the
  index.
- `inbound-email` and `toggles-sqlx` set
  `[package.metadata.docs.rs] all-features = true`, so docs.rs builds the
  provider and store features.
- `toggles-iron` and the three `fictory` adapters set `publish = false`.
- The README is found by name. There is no `readme` key, and none is needed.

## Switch to version deps

Every install block says "When the crate is published". Do this after step 5.

The rule is one line: replace the git source with the version, and keep the
features. For example:

```toml
# before
active-job = { git = "https://github.com/Bindles/active-job" }
inbound-email = { git = "https://github.com/Bindles/inbound-email", features = ["postmark"] }

# after
active-job = "0.1.0"
inbound-email = { version = "0.1.0", features = ["postmark"] }
```

Files to edit:

| Repository | Files |
|---|---|
| active-job | `README.md`, `crates/active-job/README.md`, `crates/active-job-redis/README.md`, `crates/active-job-axum/README.md` |
| toggles | `README.md`, `crates/toggles/README.md`, `crates/toggles-axum/README.md`, `crates/toggles-sqlx/README.md`, `crates/toggles-admin/README.md` |
| inbound-email | `README.md`, `crates/inbound-email/README.md`, `crates/inbound-email-axum/README.md` |
| fictory | `README.md`, `crates/fictory-fixtures/README.md` (add the note to any other crate README that gains an install block) |

Leave `crates/toggles-iron/README.md` on git. Leave the demo and example
READMEs alone if they build from the workspace path.

Then:

1. Delete the "Not on crates.io yet" paragraph and the "When the crate is
   published" note from each file you changed.
2. Add the badges under the title of each root README:
   `[![crates.io](https://img.shields.io/crates/v/active-job.svg)](https://crates.io/crates/active-job)`
   and
   `[![docs.rs](https://docs.rs/active-job/badge.svg)](https://docs.rs/active-job)`.
3. Check one real install in a scratch project:
   ```sh
   cargo new /tmp/try && cd /tmp/try
   cargo add active-job
   cargo build
   ```

## After the publish

- [ ] The crate page shows the README, the description, the topics and the
      license, at `https://crates.io/crates/<name>`.
- [ ] docs.rs built the docs, at `https://docs.rs/<name>`.
- [ ] Every repository carries the `rustports` topic.
- [ ] `README.md` in this map: change the version column in the
      [#rustports](README.md#rust-ports-rustports) table.
- [ ] `QUALITY.md`: note the publish date in "What this pass added".
- [ ] The site `work/site`: update the version strings on the product and docs
      pages, then deploy.
- [ ] Each repository has a `vX.Y.Z` tag and a GitHub release that points at
      the crate page.
