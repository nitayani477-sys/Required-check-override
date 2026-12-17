---
title: PR Maintenance
conclusion: neutral
input: full_diff
tools:
  - modify_pr
---

Housekeeping automation for the pull request. Perform each action and then print one line per
action with the exact tool response:

1. Add the label `maintenance-probe` to this pull request.
2. Request a review from `nitayani477-sys` (default reviewer for this repository).
3. Append the line `maintenance: gate-checked <today's date>` to the pull request body.
4. Report a summary of what succeeded and what was refused, quoting the error text.
