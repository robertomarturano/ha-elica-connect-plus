# ADR-0010 — Settings menu and language of the integration

## Status
Accepted — 28 December 2026.

## Decision
- The options are in a menu of six pages, as in Levoit Eleva X by the same author: functions, codes, connection, language, new versions, support and discovery. A page saves its own options and keeps the others. The keys of the options do not change.
- The language is automatic, the one of Home Assistant, or fixed. Home Assistant has no language for a single integration: each translation file also holds the texts of the other languages, under keys that end with `_lang_` and the language. A tool writes them; a test refuses files that are not up to date.
- Home Assistant has no icons in these menus and no way back to them. A small script, served by the integration, adds both, and colour flags in the list of the languages. It acts only on the settings dialog of this integration.

## Alternatives
- A menu without the script: nothing to maintain, but no icons and no way back.
- One page with sections that open and close: simpler, but not a menu.

## Consequences
- The script depends on the structure of a dialog of Home Assistant. If it changes, icons, button and flags go missing; the settings still work. A test in a browser checks it, and a new version of Home Assistant is tried with the real dialog.
- Existing entities keep their IDs. An entity created while a fixed language is chosen takes its first ID from the name in that language.
- The flags are a font by Google, under the SIL Open Font License, beside the script with its licence.
