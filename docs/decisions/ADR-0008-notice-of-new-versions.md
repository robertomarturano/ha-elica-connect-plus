# ADR-0008 — Notice of new versions

## Status
Accepted — 28 December 2026.

## Decision
- For those who copy the files by hand the integration asks GitHub, without an account, whether there is a new full release: once a day, and when Home Assistant is asked to check for updates. It only tells: it downloads and installs nothing.
- On at first; an option turns it off. With HACS or the Marketplace, which tell already, it does nothing.
- The module `release_check.py` is one file, the same in Levoit Eleva X by the same author. A correction goes into both.

## Consequences
GitHub sees the internet address of the home: the disclaimer says so. A beta is told about its final version, not about the next beta.
