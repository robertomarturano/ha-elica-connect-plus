# Contributing to Elica Connect Plus

Thanks for your interest: contributions of any size are welcome.

## Tell us about your hood

Only one model has been verified on a real hood. The most useful contribution is a report on another one:

1. Find the model: download the diagnostics (*Settings → Devices & services → Elica Connect Plus → ⋮ → Download diagnostics*) and read `index` under `model`.
2. Say which functions work, and find the missing codes with the [discovery guide](custom_components/elica_connect_plus/DISCOVERY.md).
3. Open an issue with the **Capability report** form.

## Report a bug

Look at the [known bugs](docs/releases/known-bugs.md) first, then open an issue with the **Bug report** form. Attach the diagnostics: they hide the account, the identifiers and every free text. For more detail in the log use *Enable debug logging* on the page of the integration.

## Report a security problem

Not in a public issue: see the [security policy](SECURITY.md).

## Correct a translation

German, Spanish, French, Dutch and Portuguese have not been read by a native speaker yet. Open an issue with the present text and the one you propose.

## Pull requests

- Start from `beta` and target `beta`: `stable` receives only stable releases ([why](docs/decisions/ADR-0001-release-channels.md)).
- One topic for each pull request, with how you tested it. The complete tests are outside the public repository: the maintainer runs them.
- Before you open it: `pip install ruff`, then `ruff check custom_components`.
- A new text goes in `strings.json` and in every file of `translations`. A new code goes in the discovery guide of every language too.
- Add a line to the first section of the [changelog](CHANGELOG.md).
- New code files start with the copyright and licence lines of the others. Name the source and the licence of code that is not yours.
- **Rights.** You keep the copyright of what you write. By opening a pull request you confirm that you may contribute it, and you allow Roberto Marturano to distribute it with the project under its [licence](LICENSE), under a different licence later, and in commercial permissions given to others.
- Never include credentials, serial numbers or diagnostics that are not redacted.

The [documentation index](docs/README.md) lists every page. Be kind: this is a hobby project, kept in spare time.
