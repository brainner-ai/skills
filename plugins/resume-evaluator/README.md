# Resume Evaluator

Evaluate a folder of PDF resumes against job criteria and generate an interactive HTML comparison report.

## What it does

1. Accepts either a raw **job description** (from which it extracts criteria) or a **manually listed set of requirements**.
2. Confirms the criteria with you before running.
3. Reads each PDF resume and evaluates every requirement as **Met**, **Partial**, or **Not met** with a written analysis.
4. Uses web search only as a fallback when the resume lacks information needed to evaluate a specific requirement.
5. Generates a self-contained `resume-report.html` that opens in your browser — a table with color-coded cells and click-to-expand analysis per candidate per requirement.

## Requirements

- Claude Code or Claude.ai Projects (any Agent-Skills-compatible client)
- Python 3 (stdlib only — no packages to install)
- PDF resumes readable by Claude's `Read` tool

## Usage

Claude detects when you're asking to evaluate resumes and loads the skill automatically:

```
Evaluate the resumes in ./candidates for a Senior Backend Engineer role.
The job description is: [paste JD here]
```

```
Screen the PDFs in ~/Downloads/applicants against these criteria:
- 5+ years of Node.js experience (required)
- PostgreSQL or MySQL (required)
- AWS experience (nice to have)
```

Or invoke directly:

```
/resume-evaluator
```

## Workflow

```
User invokes skill
  │
  ├─ Provide job description → Claude extracts criteria
  └─ List criteria directly  → Claude normalizes them
                │
        Confirm criteria with user
                │
        Read PDFs from folder
                │
        Evaluate each resume (Met / Partial / Not met per requirement)
                │
        [Optional] Web search fallback for missing info
                │
        Write .resume-eval/evaluations.json
                │
        Generate resume-report.html and open in browser
```

## Output

The generated `resume-report.html` is a self-contained file with:

- **Color-coded cells**: green (Met), yellow (Partial), red (Not met).
- **Click to expand**: clicking any cell opens a popover with the full requirement text and Claude's analysis.
- **Requirement badges**: each column shows a `required` / `preferred` / `neutral` badge.
- **Sorted** by mandatory requirements met (descending) by default.

## Criteria types

| Type | Meaning | Example signal words |
|---|---|---|
| `mandatory` | Must-have; hard filter | "required", "must have", "minimum X years" |
| `preferred` | Nice-to-have | "preferred", "nice to have", "a plus", "ideally" |
| `neutral` | Soft skills; not strictly verifiable from resume | communication, leadership, "passion for X" |

## Evaluation rubric

- **Met**: Skill or credential is present and any time threshold is fully satisfied.
- **Partial**: Skill present but below time threshold, time is unverifiable, or only part of a compound requirement is met.
- **Not met**: Not mentioned, or clearly contradicted.

For complete rules and worked examples see [`skills/resume-evaluator/references/evaluation-rubric.md`](skills/resume-evaluator/references/evaluation-rubric.md).

## License

MIT
