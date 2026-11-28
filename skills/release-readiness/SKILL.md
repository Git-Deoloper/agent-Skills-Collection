---
name: release-readiness
description: Audit an original software project before publishing. Use for repository launches, packaging, release notes, CI checks and deployment readiness.
---

# Release readiness

1. Confirm the intended owner, branch, visibility, release scope and rights to publish. Inspect the current repository state before edits.
2. Check quickstart from a fresh checkout, build/test commands, dependency lockfiles, license, copyright, contribution instructions, ignore rules and documentation accuracy.
3. Review staged paths and content for secrets, personal data, artifacts and third-party licenses. Preserve existing attribution. A filename scan alone is not enough.
4. Run actual build and test commands. Record observed output, failures and skipped checks. Verify CI against the exact commit and verify any live URL separately.
5. Return a pass/fail/unknown checklist, blocking defects, commit or artifact links and specific remaining manual actions. Do not treat a successful upload as a successful deployment.

Example: a static web app has a passing unit test but no live site. Mark deployment unverified until the real site responds with the intended application.
