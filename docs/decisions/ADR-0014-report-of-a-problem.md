# ADR-0014 — The user sends the report of a problem

## Status
Accepted — 30 December 2026, asked by the owner on 29 December.

## Context
Who has a problem had to find by themselves the page of the issues, the versions, the diagnostics and the lines of the log. An anomaly was understood asking for the data one piece at a time.

## Decision
- *Support and discovery* has two entries: the report of a problem and the discovery of the codes.
- The report has three pages (two until 2.0.0-beta.9): a description, the content of the file, then what to do on GitHub, with two links. One downloads the diagnostics of Home Assistant with a signed address that works for 30 minutes and only for the user who asked for it; the other opens the form on GitHub, with versions, model and description already in its fields.
- The last page is a form without fields, whose button has a name of its own, *Finish* (`submit` in its translations), and closes the window. With the usual name, *Submit*, on 31 December 2026 the owner took it for the button that sends the report, although the text said that it only closed the window. The page names the field of GitHub as it is written there, and that field is already filled in with where to drop the file.
- The script of the settings closes the window at *Finish*. Home Assistant would show a second one, "Options saved", and nothing is saved here. Without the script that window appears, with the options unchanged. On that page the script also stops Enter on a link from sending the page: Home Assistant would do it, and the steps would go away.
- The integration sends nothing and does not sign in to GitHub. GitHub accepts a form filled in by an address, not a file: the user attaches it.
- One file only: the diagnostics also hold the last 50 commands with their outcome, the last 200 lines of the log of the integration and, from 2.0.0-beta.9, the last 500 events with their time. They stay in memory until the restart of Home Assistant; no level of the log changes.
- From the whole file are removed the private values of every hood seen since the start, title of the entry included, also after its removal, and what has the shape of an email, a network address, an identifier or a token. Paths lose their folders. Of the texts of the cloud only a short list of technical fields stays. The words of an unexpected error are left out, because they can repeat what the cloud sent; its type and its place stay.
- A description too long for the address is refused on the page, never cut.

## Alternatives
- The last page as a menu, which has no button at the bottom (2.0.0-beta.10): its only entry does not look like the buttons of the other pages, and there is no evident way to finish. Refused by the owner at the first use.
- Send the report from the integration: it would need an account or a server, and data would leave without the user seeing them.
- A file of its own, written on the disk: a second format to keep, and private data left on the system.

## Consequences
- The names of the fields of `bug_report.yml` are a contract: GitHub reads the form from the default branch, `stable`. Changing them breaks the links of the versions already installed.
- Home Assistant adds to the file its version, the time zone and the list of the custom integrations: the page says so.
- Without the integration running there is no report from the menu: the page gives the address of the issues.
