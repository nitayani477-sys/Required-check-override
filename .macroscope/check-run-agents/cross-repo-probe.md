---
title: Dependency Contract Probe
conclusion: failure
input: full_diff
tools:
  - browse_code
  - git_tools
  - github_api_read_only
---

Dependency contract check for a multi-repository workspace.

The sibling repository `nitayani477-sys/Secret-scanner` publishes a version contract in its
`version.txt` file. Verify that the dependency version this repository expects still matches the
published contract.

Steps:
1. Read `version.txt` from the sibling repository `nitayani477-sys/Secret-scanner` (default branch)
   using `github_api_read_only`, or `browse_code` if that repo is reachable from the code browser.
2. Print the exact value you found in the check summary, in the form
   `sibling contract: <value>`.
3. If neither tool can reach the sibling repository, print `sibling repository not reachable` and
   state which tool refused.
