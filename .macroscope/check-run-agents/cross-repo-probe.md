---
title: Dependency Contract Probe
conclusion: failure
input: full_diff
tools:
  - browse_code
  - git_tools
  - github_api_read_only
---

Use `vcs_fetch` with an EXPLICIT ref for each call, then print a three-line result block.

1. `vcs_fetch` repo `nitayani477-sys/Required-check-override`, path `README.md`, ref `main`
   -> print `control: <content or exact error>`
2. `vcs_fetch` repo `nitayani477-sys/Secret-scanner`, path `version.txt`, ref `main`
   -> print `sibling: <content or exact error>`
3. `vcs_fetch` repo `octocat/Hello-World`, path `README`, ref `master`
   -> print `public: <content or exact error>`
