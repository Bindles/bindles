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
