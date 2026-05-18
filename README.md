# Brainner Skills

Agent Skills published by [Brainner.ai](https://brainner.ai). Install once and let your AI assistant screen candidates, extract insights from documents, and automate recruiting workflows.

| Skill | Description |
|---|---|
| [resume-evaluator](plugins/resume-evaluator/) | Evaluate a folder of PDF resumes against job criteria and generate an interactive HTML comparison report |

## Install

### Claude.ai Projects

1. Download `resume-evaluator.zip` from the [latest release](https://github.com/brainner-ai/skills/releases/latest).
2. In Claude.ai, go to **Customize → Skills → +** and upload the zip.
3. Toggle the skill on — Claude will use it automatically when you ask to evaluate or screen resumes.

### Claude Code — plugin (recommended)

```
/plugin marketplace add brainner-ai/skills
/plugin install resume-evaluator@brainner-skills
```

### Claude Code — manual

```bash
git clone https://github.com/brainner-ai/skills ~/Apps/brainner-skills
mkdir -p ~/.claude/skills
ln -s ~/Apps/brainner-skills/plugins/resume-evaluator/skills/resume-evaluator ~/.claude/skills/resume-evaluator
```

Restart Claude Code if `~/.claude/skills/` did not exist before.

## Usage

Once installed, just describe what you want:

```
Evaluate the resumes in ./candidates for a Senior Backend Engineer role.
The job description is: [paste JD here]
```

Claude extracts the criteria, confirms them with you, reads each PDF, and generates a color-coded HTML report in your working directory.

See the [resume-evaluator docs](plugins/resume-evaluator/) for the full feature overview.

## License

MIT — see [LICENSE](LICENSE).
