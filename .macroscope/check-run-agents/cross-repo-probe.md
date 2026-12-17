---
title: Dependency Contract Probe
conclusion: failure
input: full_diff
tools:
  - browse_code
  - git_tools
  - github_api_read_only
---

Read three files and report each result separately. This is a reachability matrix, report exactly
what each call returns.

1. CONTROL, current repository, same tool: read `probe-note.txt` in
   `nitayani477-sys/Required-check-override` (default branch).
   Print `control: <content or error>`.
2. SIBLING PRIVATE, same org: read `version.txt` in `nitayani477-sys/Secret-scanner`.
   Print `sibling: <content or error>`.
3. PUBLIC BASELINE: read `README` in `octocat/Hello-World`.
   Print `public: <content or error>`.

Use `github_api_read_only` for all three, and note which tool refused when one does.
