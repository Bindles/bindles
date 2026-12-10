# Quality scorecard

Every public project, scored the same way. The score is out of 100 and it is
measured by a script, not by opinion: [`tools/score.sh`](tools/score.sh).

```sh
bash tools/score.sh
```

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
| Tests | 15 | A `test`/`tests`/`spec` folder, or the README names the test command |
| CI | 10 | At least one GitHub Actions workflow |

A project under 70 has a gap a visitor will notice. A project under 50 is not
ready to show.

## Score on 10 December 2026

| Project | Score | What is missing |
|---|---|---|
| `bindlez/bdo-vision` | **100** | — |
| `bindles/zeta` | **90** | CI for the PowerShell tests |
| `bindlez/codefield-learning` | **90** | CI |
| `bindlez/fairycodex` | **90** | CI for `smoke_test.py` |
| `bindlez/bindlez.github.io` | **80** | Run steps |
| `bindles/iron` | **75** | Live demo of the blog app |
| `bindles/ironauth` | **75** | GitHub Pages for its docs |
| `bindlez/fuel` | **75** | GitHub Pages (it is an installable web app) |
| `bindlez/doubloon` | **75** | Live demo (needs Windows and a screen) |
| `bindlez/bridgebooking` | **70** | Live demo (needs a database) |
| `bindlez/knuth-eye` | **65** | CI |
| `bindlez/zeta-1.0.0` | **65** | Nothing to add: it is an archive |
| `bindles/codefield` | **60** | Demo link, CI |
| `bindlez/keyless` | **60** | Demo, CI |
| `bindlez/aos-build-lab` | **60** | Demo, CI |
| `bindles/contributions` | **55** | Demo, CI (it is a record, not an app) |
| `bindlez/bdo-companion` | **45** | License (blocked by branch protection), tests, demo |

## What changed in this pass

- **`fairycodex`**: a README (what it does, the eight tabs, how to open it, the
  data rules, the limits), a license, a description, six topics and a live site
  at <https://bindlez.github.io/fairycodex/>.
- **`bdo-vision`**: a demo gallery at <https://bindlez.github.io/bdo-vision/>,
  a root page, a demo link and a run block in the README, a license, a
  description and six topics.
- **`bridgebooking`**: the Rails placeholder README replaced with the routes,
  the models, the run steps, the test commands and the deploy note.
- **`bindlez.github.io`**: a README that lists every demo on the site.
- **`zeta-1.0.0`**: marked as an archive that points at the active project.
- **Licenses** added to `fuel`, `codefield-learning`, `aos-build-lab`,
  `codefield`, `keyless`, `contributions` and `bindlez.github.io`.
- **Descriptions and topics** added to `iron`, `ironauth`, `codefield`, `fuel`,
  `codefield-learning`, `aos-build-lab`, `bdo-companion`, `zeta-1.0.0` and
  `bindlez.github.io`.

## What is left, and why

| Gap | Why it is not done | The fix |
|---|---|---|
| No live demo for `iron` | The demo is a Rust server with a database. It needs a host that runs a long-lived process. | Deploy `examples/blog` to a small VPS, Fly.io or Railway, then set the repository homepage. |
| No live demo for `bridgebooking` | Same reason: a Rails app with SQLite. | Deploy with the Kamal setup in the repository. |
| No live demo for `fuel`, `doubloon`, `keyless`, `bdo-vision` app | They are desktop programs. A browser page cannot run them. | Ship a signed build, or record a 30-second clip and link it. |
| `bdo-companion` has no license | `main` is protected: the push needs a pull request and the "Native Windows build" check. | Open a pull request that adds `LICENSE`, let the check pass, then merge. |
| Some projects have no CI | The workflow has to be written and watched once. | Start with `zeta` (`tests/Verify.ps1`), `knuth-eye` (`npm test`) and `fairycodex` (`smoke_test.py`). |
| `CONTRIBUTIONS.md` says 37 open | The file is a snapshot. GitHub now reports 29 open and 51 closed. | Regenerate the table from `gh pr list` before the next application. |

## The rule from now on

A project is publishable when it scores 70 or more. A project is worth pinning
when it scores 90 or more. No new repository goes public under 70.
