# Agent Skills Collection

**Six practical, original agent workflows with clear stopping rules.** Instead of thousands of unreviewed prompts, start with a small collection that defines inputs, evidence, steps, outputs and failure handling. Each directory follows the basic [Agent Skills format](https://agentskills.io/), with a `SKILL.md` entrypoint and a personal MIT license.

| Skill | Use it for |
|---|---|
| [repo-launcher](skills/repo-launcher/SKILL.md) | Build, validate and publish GitHub repositories |
| [evidence-audit](skills/evidence-audit/SKILL.md) | Audit citations and claims |
| [debug-to-test](skills/debug-to-test/SKILL.md) | Turn a bug into a regression test |
| [zero-budget-planner](skills/zero-budget-planner/SKILL.md) | Select affordable AI workflows without hidden mandatory fees |
| [benchmark-audit](skills/benchmark-audit/SKILL.md) | Compare model evaluations without false equivalence |
| [release-readiness](skills/release-readiness/SKILL.md) | Verify a project before publishing |

## Install one skill

```sh
python pack.py
python pack.py evidence-audit --out dist/evidence-audit/skill.zip
```

Import the resulting ZIP into a compatible client's skill uploader, or copy the selected directory into the client-specific skills location. Follow your client's current instructions. One skill per ZIP. The packer refuses existing output files and symlinks. Review instructions before enabling them. Agent behavior and client import compatibility have not been independently evaluated; automated tests verify structural packaging, not task performance. The repo-launcher cannot grant itself credentials or GitHub permissions.

## Validate

```sh
python -m unittest discover -s tests -v
```

The validator is intentionally limited to the simple two-field frontmatter used here, not a general YAML parser or an official specification validator. Contribute focused workflows with real task examples and explicit failure handling. MIT license for original content.
