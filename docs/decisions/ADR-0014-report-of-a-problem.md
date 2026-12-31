# ADR-0014 — The user sends the report of a problem

## Status
Accepted — 30 December 2026, asked by the owner on 29 December.

## Context
Who has a problem had to find by themselves the page of the issues, the versions, the diagnostics and the lines of the log. An anomaly was understood asking for the data one piece at a time.

## Decision
- *Support and discovery* has two entries: the report of a problem and the discovery of the codes.
- The report has two pages: a description, then the content of the file with two links. One downloads the diagnostics of Home Assistant with a signed address that works for 30 minutes and only for the user who asked for it; the other opens the form on GitHub, with versions, model and description already in its fields.
- The integration sends nothing and does not sign in to GitHub. GitHub accepts a form filled in by an address, not a file: the user attaches it.
- One file only: the diagnostics also hold the last 50 commands with their outcome and the last 200 lines of the log of the integration. They stay in memory until the restart of Home Assistant; no level of the log changes.
- From the whole file are removed the private values of every hood seen since the start, title of the entry included, also after its removal, and what has the shape of an email, a network address, an identifier or a token. Paths lose their folders. Of the texts of the cloud only a short list of technical fields stays. The words of an unexpected error are left out, because they can repeat what the cloud sent; its type and its place stay.
- A description too long for the address is refused on the page, never cut.

## Alternatives
- Send the report from the integration: it would need an account or a server, and data would leave without the user seeing them.
- A file of its own, written on the disk: a second format to keep, and private data left on the system.

## Consequences
- The names of the fields of `bug_report.yml` are a contract: GitHub reads the form from the default branch, `stable`. Changing them breaks the links of the versions already installed.
- Home Assistant adds to the file its version, the time zone and the list of the custom integrations: the page says so.
- Without the integration running there is no report from the menu: the page gives the address of the issues.
