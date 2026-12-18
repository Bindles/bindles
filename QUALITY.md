# Engineering checks

I use one short checklist for every project that other people are meant to run or read. The checklist is a prompt for review, not a grade.

## The nine checks

| Check | What counts |
|---|---|
| README | A README that says what the project is and who it is for |
| Run steps | A command block a reader can copy |
| Demo link | A live demo, screenshot or sample output |
| Live site | A working project page or hosted demo |
| Description | A one-line repository description |
| Topics | Three or more topics that match the project |
| License | A recognized license file where the project allows reuse |
| Tests | A test folder or test files in the repository |
| CI | A GitHub Actions workflow that runs the checks |

## Flagship evidence (16 December 2026)

| Project | Tests and checks | CI |
|---|---|---|
| [Iron](https://github.com/Bindles/iron) | 3,971 tests and doc examples in 145 suites (14 Dec 2026); site link check; audit and SBOM jobs | [CI](https://github.com/Bindles/iron/actions/workflows/ci.yml) · [supply chain](https://github.com/Bindles/iron/actions/workflows/supply-chain.yml) · [bench](https://github.com/Bindles/iron/actions/workflows/bench.yml) · [site links](https://github.com/Bindles/iron/actions/workflows/site-links.yml) |
| [Ironauth](https://github.com/Bindles/ironauth) | `gofmt`, `go vet`, `go test ./...` and `go test -race ./...` | [test](https://github.com/Bindles/ironauth/actions/workflows/test.yml) |
| [Rust ports](https://github.com/Bindles/rust-ports) | Site tests and link checks across 111 guides and 112 posts | [CI](https://github.com/Bindles/rust-ports/actions/workflows/ci.yml) |
| [Zeta](https://github.com/Bindles/zeta) | 86 prompt, theme, plugin, Bash parity and contrast checks on PowerShell 5.1 and 7; 8 Rust sensor tests | [CI](https://github.com/Bindles/zeta/actions/workflows/ci.yml) |
| [knuth-eye](https://github.com/Bindles/knuth-eye) | 55 Node tests on Node 22 and 24 | [CI](https://github.com/Bindles/knuth-eye/actions/workflows/ci.yml) |

The Rust ports also carry per-crate tests and CI; the site job checks the generated pages and links.

## Run the checklist

```sh
bash tools/score.sh <owner>/<repo> ...
```

The script reads the GitHub API and prints yes/no for each check. It looks for a test folder or test file in the repository tree; it does not take the README's word for it. Use it as a first pass, then read the code.

## Before publishing

- Put the run steps and a demo link at the top of the README.
- Add a description, topics and a license where the project allows reuse.
- Run the tests locally and add a CI workflow that runs them on push.
- Link the live site or demo from the repository homepage.
- Record the test count and the date in the README when it changes.

[Release checklist for the Rust ports](RELEASE.md) · [Profile README](README.md) · [Project map](PROJECT_MAP.md)
