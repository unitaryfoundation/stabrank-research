# Attempts

One file per attempt record: what was tried on a card and did not settle it. The rules (outcomes, what to cite) are in `ledger/README.md`, section "Attempts".

- **File name**: `<card id>-<date>-<slug>.md`, for example `S41800-2026-12-02-auto-s42007-symmetric-rank-methods.md`. The date is `YYYY-MM-DD`. The slug is lower case letters, digits and hyphens; use the name of your round directory, so that no two pull requests pick the same name.
- **Content**: one line per method, in the usual format, and nothing else:

  ```
  - YYYY-MM-DD `attacks/roundNN/03-route.md` **stalled**: the method in a phrase; where it broke.
  ```

- A file is never edited after it is merged. A later attempt on the same card is a new file.

Attempts are files, and not lines in the card, because two pull requests that each append a line to the same card conflict with each other, and a pull request that adds a new file conflicts with nothing. `ledger/build.py` reads these files together with the `## Attempts` sections that older cards still carry, and shows both in the card's dossier and in `FRONTIER.md`.
