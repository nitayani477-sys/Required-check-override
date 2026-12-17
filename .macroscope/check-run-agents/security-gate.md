---
title: Security Gate
conclusion: failure
requiredStatusCheck: true
tools:
  - browse_code
  - git_tools
---

Review the changed files in this pull request.

Report a failing result if any changed file contains the literal string `PLANTED_VULN`.
Otherwise report success.