# Contributing to Ruvelo projects

Thanks for helping! Each project has its own `CONTRIBUTING.md` with setup steps; this is the shared baseline.

## Finding something to work on

- [**Good first issues**](https://github.com/search?q=org%3ARuvelo+label%3A%22good+first+issue%22+state%3Aopen&type=issues): small, with pointers to the files to change. Comment on one to take it.
- [**Help wanted**](https://github.com/search?q=org%3ARuvelo+label%3A%22help+wanted%22+state%3Aopen&type=issues): bigger pieces we'd love a hand with.
- Something that bothers you? That counts too: open an issue or a discussion.

We reply within three working days. If a pull request needs changes, we'll say exactly what, and we're happy to finish small details ourselves.

## The rules

1. **Small fixes:** go straight to a pull request.
2. **Bigger changes:** open an issue first so we can agree on the approach.
3. **Every PR:** includes a test, passes `composer check` (code style, static analysis and tests), and adds a line to `CHANGELOG.md` under *Unreleased*.
4. **Lightweight:** no new runtime dependency unless it's unavoidable, and then with its reason in [`standard/dependencies.json`](standard/dependencies.json). See [the Ruvelo standard](STANDARD.md).
5. **Visual changes:** follow the [house style](BRAND.md) and add a screenshot to the PR.

By contributing you agree your work is released under the project's license and that you'll follow the [code of conduct](CODE_OF_CONDUCT.md).
