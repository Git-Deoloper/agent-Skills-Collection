---
name: repo-launcher
description: Create and launch useful GitHub repositories from a project idea or existing source. Use for requests to create a new repo, scaffold an original open-source project, publish tested files, improve repository discoverability, or recover from a repository-creation or publication blocker. Research real developer demand before selecting new concepts; use the connected GitHub account when authorized, fall back to an authenticated GitHub CLI or a user-owned browser, and verify the resulting repository, branch, files, CI, and live demo rather than claiming unverified success. Support free tooling and explicit personal copyright attribution.
---

# Repository Launcher

## 1. Decide what to build
- Resolve the requested owner, slug, visibility, and scope from the user and prior context. Default to private if visibility is not established. For this user's original personal projects, use `Git-Deoloper` as the copyright holder; do not replace existing third-party notices, imply a transfer of rights, or publish employer-owned material without authorization. Prefer the MIT license for original code if the user has authorized open-source licensing.
- For a popularity-driven request, check current competing repositories, developer pain points, community discussions, and credible source dates. Prefer one differentiated working tool over multiple empty repositories. Record the one-sentence value proposition, the intended audience, and a concrete demo. Do not guarantee stars, sales, or rankings.
- For a specified concept, build the smallest useful complete version. Keep setup free where practical, document costs and limitations, and avoid fabricated features, usage numbers, endorsements, or benchmark results.

## 2. Create or locate the target
- Discover the connected GitHub account and available actions. Confirm the exact repository name, visibility, permissions, default branch, and current content before making any writes.
- If the repository does not exist, prefer an authorized connector action that actually creates repositories. Otherwise use `gh` only in a terminal where the user has already authenticated to the intended GitHub account. Never ask for tokens/passwords in chat, copy connector credentials, or bypass permissions. The bundled script previews a creation command and only executes with `--apply`, checks the authenticated personal owner, and initializes a README for subsequent connector writes.
- Run `python scripts/launch.py create OWNER/NAME --visibility public --description '...'` from this skill folder to preview a command. Use `--visibility private` for private work. With authorization and authenticated `gh`, append `--apply`. See https://cli.github.com/manual/gh_repo_create. A failed creation may have created a remote: inspect it before retrying.
- If no creation capability is available, provide https://github.com/new, exact name, owner, visibility, and request a starter README. Continue locally: build/test/package files rather than claiming publication. Do not overwrite an unrelated existing repository or suggest sharing credentials. A skill cannot grant missing tool permissions.

## 3. Build and validate
- Include runnable source, a README with a quickstart and concrete example, appropriate `.gitignore`, authorized LICENSE, meaningful tests, contribution instructions and CI. Include a demo or screenshot when it adds real value. Add security and privacy limitations where relevant.
- Inspect source and staged files for secrets, private data, generated dependency folders, unsupported claims, and accidental license violations. Run `python scripts/launch.py check PROJECT_DIR` for a limited readiness check; this is NOT a security scanner or substitute for tests, reviewing staged files, or checking dependencies.
- Execute actual tests/build commands in an isolated workspace. Report results and skipped checks separately. Do not execute untrusted repository code with connected credentials.

## 4. Publish without destroying existing work
- Re-read the branch head and target contents immediately before writing. For an initialized connector repository, upload the intended files using blobs/tree/commit on the current head (or a branch + pull request when modifying existing work); use an expected-head lease and never force-push. Initialize an empty repo through an available supported operation; if impossible ask for a README commit. Preserve user files and third-party notices. Upload binary assets through supported binary/blob actions only. For an authenticated local CLI, inspect staged files and use a normal non-force push to the confirmed remote; avoid pushing arbitrary existing history or all refs.
- Verify default branch, exact file paths and content/SHAs, commit URL and CI run results. Distinguish not started, running, failed and passed. If CI fails, diagnose logs, fix, and re-verify within the current session where possible. Do not assume a successful local test means CI passed.

## 5. Launch and report
- Set accurate description, discoverability topics, homepage and free static hosting if supported and authorized. Verify the site URL returns the expected application; do not claim deployment from a workflow alone. If settings actions are missing, give the exact manual steps and link.
- Prepare a truthful launch post and targeted distribution plan; respect community rules, avoid mass posting, fake engagement, star exchanges and unsolicited spam. Draft rather than post externally unless authorized. Check current requirements before recommending a channel.
- Finish with linked repositories/commits, test results, actual deployment status, any unverified facts, and the specific remaining blocker. For work not published, deliver a verified source archive. Do not promise future/background work without a real scheduled action.
