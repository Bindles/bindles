# Quality scorecard

Every public project with code, scored the same way. The score is out of 100
and a script measures it: [`tools/score.sh`](tools/score.sh).

```sh
bash tools/score.sh <owner>/<repo> ...
```

The script reads the GitHub API. It checks that a test folder or a test file
exists in the file tree; it does not take the README's word for it.

Scope: the 20 public repositories with code that I keep current. The 40+
repositories from 2023 and 2024 are not scored. They are learning work and old
layouts; they stay public as history, not as a portfolio.

## The nine checks

| Check | Points | What counts |
|---|---|---|
| README | 10 | The repository has a README |
| Run steps | 5 | The README has a command block you can copy |
| Demo link | 5 | The README links a demo or shows a screenshot |
| Live site | 25 | GitHub Pages is on for the repository |
| Description | 10 | The repository has a one-line description |
| Topics | 10 | Three or more topics |
| License | 10 | A recognized license file |
| Tests | 15 | A `tests`, `test` or `spec` folder, or a test file, in the repository |
| CI | 10 | At least one GitHub Actions workflow |

Under 70: a visitor will notice the gap. Under 50: not ready to show.

## Score on 12 December 2026

| Project | README 10 | Run 5 | Demo link 5 | Live site 25 | Description 10 | Topics 10 | License 10 | Tests 15 | CI 10 | Score |
|---|---|---|---|---|---|---|---|---|---|---|
| bindles/iron | yes | yes | yes | no | yes | yes | yes | yes | yes | **75** |
| bindles/ironauth | yes | yes | yes | no | yes | yes | yes | yes | yes | **75** |
| bindles/zeta | yes | yes | yes | yes | yes | yes | yes | yes | no | **90** |
| bindles/contributions | yes | no | no | no | yes | yes | yes | no | no | **40** |
| bindlez/fuel | yes | yes | yes | no | yes | yes | yes | yes | yes | **75** |
| bindlez/codefield-learning | yes | yes | yes | yes | yes | yes | yes | yes | no | **90** |
| bindlez/doubloon | yes | yes | yes | no | yes | yes | yes | yes | yes | **75** |
| bindlez/knuth-eye | yes | yes | yes | no | yes | yes | yes | yes | no | **65** |
| bindlez/bdo-vision | yes | yes | yes | yes | yes | yes | yes | yes | yes | **100** |
| bindlez/keyless | yes | yes | no | no | yes | yes | yes | no | no | **45** |
| bindlez/fairycodex | yes | yes | yes | yes | yes | yes | yes | no | no | **75** |
| bindlez/bridgebooking | yes | yes | no | no | yes | yes | yes | yes | yes | **70** |
| bindlez/aos-build-lab | yes | yes | no | no | yes | yes | yes | no | no | **45** |
| bindlez/bdo-companion | yes | yes | no | no | yes | yes | no | no | yes | **45** |
| bindlez/zeta-1.0.0 | yes | yes | yes | no | yes | yes | yes | yes | no | **65** |
| bindlez/bindlez.github.io | yes | no | yes | yes | yes | yes | yes | no | yes | **80** |
| bindles/active-job | yes | yes | yes | no | yes | yes | yes | yes | yes | **75** |
| bindles/toggles | yes | yes | yes | no | yes | yes | yes | yes | yes | **75** |
| bindles/inbound-email | yes | yes | yes | no | yes | yes | yes | yes | yes | **75** |
| bindles/rust-ports | yes | yes | yes | no | yes | yes | yes | yes | yes | **75** |

Average: 70.5. Best: `bdo-vision`, 100. Weakest: `contributions`, 40 — it is a
record, not an app, so it cannot earn the demo and test points.

"Live site" means GitHub Pages, because the script checks the Pages API.
`rust-ports` is live on `freebuff.site`; the row does not get the 25 points, by
design. The table follows the output of `tools/score.sh` on 12 December 2026.

## What this pass added

- **The Rust ports**: mapped as `#rustports` in the README, with a row for
  `active-job`, `toggles`, `inbound-email` and the `rust-ports` site. All four
  carry the `rustports` topic. The site got page tests and CI, so it scores 75.
- **The Rust ports docs**: every crate and adapter has a detailed README, the
  site has three guides and five posts, and each README links back to the map.
- **`fairycodex`**: a README, a license, a description, six topics and a live
  site at <https://bindlez.github.io/fairycodex/>.
- **`bdo-vision`**: a demo gallery at <https://bindlez.github.io/bdo-vision/>,
  a run block and a demo link at the top of the README, a license, six topics.
- **`bridgebooking`**: the Rails placeholder README replaced with the routes,
  the models, the run steps, the test commands and the deploy note.
- **`bindlez.github.io`**: a README that lists every demo on the site.
- **`zeta-1.0.0`**: marked as an archive that points at the active project.
- **Licenses** added to `fuel`, `codefield-learning`, `aos-build-lab`,
  `keyless`, `contributions` and `bindlez.github.io`.
- **Descriptions and topics** added to `iron`, `ironauth`, `fuel`,
  `codefield-learning`, `aos-build-lab`, `bdo-companion`, `zeta-1.0.0` and
  `bindlez.github.io`.

- **Publication pass (16 December 2026)**: 106 newly documented Rust
  ports (67 Rails gems including 6 extra Rails ports, and 39
  Python packages), plus the four earlier guides, with README, guide, how-and-why
  post, source archive and map entry. 60 Rails ports and
  39 Python ports have live standalone repositories; the other
  7 standalone repositories await
  GitHub's repository creation limit and link their workspace source. Live
  standalone repositories carry MIT licenses and CI/sync workflows (see
  `docs/PUBLICATION.md` in the `rails-ports` workspace). All 111 ports,
  including every pending straggler, are on the unified catalog
  (`docs/PORT_CATALOG.md` and https://bindles-rust-ports-7k5h3q.freebuff.site/catalog). The `rust-ports` site has
  231 pages including `/map` and `/catalog`, and the README map has a row
  for every crate plus the site. Name overlaps with unrelated newer repos use
  `wisper-rs`, `interactor-rs`, `dotenv-rs` and `jbuilder-rs`.

## The five biggest gaps, in order

1. **`iron` and `ironauth` have no live site.** Both are servers, so GitHub
   Pages cannot run them. A small VPS or Fly.io machine would fix it and add 25
   points to each.
2. **Four projects have no CI.** `zeta` (`tests/Verify.ps1`), `knuth-eye`
   (`npm test`), `fairycodex` (no test suite yet) and `codefield-learning`.
   `zeta` is the one to fix first: it has 51 checks and no badge.
3. **`bdo-companion` has no license.** `main` is protected: the change needs a
   pull request and the "Native Windows build" check. Open the pull request, let
   the check pass, merge.
4. **`keyless` has no tests and no CI.** The code is Rust; `cargo test` plus a
   Windows workflow is a day's work.
5. **`CONTRIBUTIONS.md` says 37 open.** The live count is 29 open and 51 closed.
   Regenerate the table from `gh pr list` before the next application.

## The rule from now on

- A project is publishable at 70 or more.
- A project is worth pinning at 90 or more.
- No new public repository starts under 70.
