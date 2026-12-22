# The Ruvelo standard

Ruvelo packages should be the ones you'd want to read before installing: small, fast, current, and easy to change. Every package aims for these rules, and every pull request is held to them.

## Lightweight

- **Nothing beyond the platform.** A package needs PHP and its framework (Laravel, Symfony, WordPress, Magento…), and nothing else, unless its README says why. Today 10 of the 19 Laravel packages need nothing beyond Laravel, and the rest add one library Laravel already ships or one that does the core job (a QR encoder, a device database, an image library).
- **No build step.** No npm, no compiled assets to publish: views and styles ship ready to use.
- **Nothing to configure first.** Install, and it works. A config file is there to change defaults, not to get started.
- **Nothing runs that wasn't asked for.** No work at boot that a request doesn't need, no queries on pages that don't use the package, lazy aliases for old class names.

Dependencies are checked every week: [`standard/dependencies.json`](standard/dependencies.json) lists what each package may require, and why. A new one fails the check until it's added there, with its reason.

## Current

- **The supported versions only:** PHP 8.3+ with Laravel 12 and 13, Filament 4 and 5, WordPress 7 with PHP 8.2+. When a new major ships, packages support it within weeks, not years.
- **CI on every supported combination, every week,** so a new release that breaks a package shows up before a user reports it. Dependabot keeps the tooling current.
- **Successors, not forks.** When a popular package stops at an old Laravel, a Ruvelo successor keeps its API, class names included, so moving is `composer remove` and `composer require`.

## Solid

- **PHPStan level 8**, Pint, and real tests for every behaviour: `composer check` runs exactly what CI runs.
- **Small readable source.** A newcomer should find where something lives in a minute: each `CONTRIBUTING.md` has a "Where things live" table.
- **Typed APIs and real docs.** The README shows the code you'll write; a CHANGELOG says what changed and why.
- **Improve, don't revolutionize.** Changes to a package people already use keep their code working. New behaviour is opt-in.

## Open

- **Every repo welcomes contributions.** Issues labelled [good first issue](https://github.com/search?q=org%3ARuvelo+label%3A%22good+first+issue%22+state%3Aopen&type=issues) are small and come with pointers to the code; [help wanted](https://github.com/search?q=org%3ARuvelo+label%3A%22help+wanted%22+state%3Aopen&type=issues) ones are bigger.
- **We reply within three working days** to issues, discussions and pull requests.
- **Free, with no upsells**, under the licence of the package it continues, or MIT.
