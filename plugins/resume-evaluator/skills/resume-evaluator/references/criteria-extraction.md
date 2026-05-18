# Criteria Extraction Rules

Use these rules in Step 2 (Mode A) when the user provides a raw job description and you need to extract a structured list of evaluation criteria.

## Goal

Extract the requirements from the job description that can be used as go/no-go filters when analyzing candidate resumes. Each requirement must be:

- **Unambiguous**: clear enough that two reviewers would reach the same conclusion when reading a resume.
- **Precise**: specific about technology, credential, duration, or skill level.
- **To the point**: a single, self-contained requirement — do not bundle multiple conditions into one unless they are inseparable.

## Taxonomy

Assign each requirement one of three types:

| Type | When to use |
|---|---|
| `mandatory` | A hard requirement the candidate must have. Usually signaled by words like "must", "required", "minimum X years", or listed under "Requirements". |
| `preferred` | Nice-to-have. Signaled by "preferred", "nice to have", "bonus", "ideally", or listed under "Nice to have / Preferred". |
| `neutral` | Soft skills, cultural fit items, or traits that are not strictly verifiable from a resume (e.g., "strong communicator", "self-motivated", "passion for learning"). |

When signal words are absent, use judgment based on context:
- Core technical skills described without hedging → `mandatory`.
- Technical skills described with "familiarity with" or "exposure to" → `preferred`.
- Interpersonal, attitude, or culture-fit items → `neutral`.

## Extraction rules

1. **Do not invent requirements** not present in the job description.
2. **Do not omit requirements** that appear in the description, even if they seem obvious.
3. **Quote verbatim or minimally normalize** the requirement text. Do not paraphrase to the point of changing meaning.
4. **Separate compound requirements** when they involve clearly distinct skills (e.g., "React and Redux" can stay together if both are required for the same task, but "Python experience and a degree in Computer Science" should be two separate criteria).
5. **Preserve quantitative thresholds** exactly as written (e.g., "5+ years", "at least 3 years", "minimum 2 years").
6. **Merge overlapping items**: if the same requirement appears in multiple sections (e.g., mentioned in the intro and in the requirements list), include it only once. Prefer the phrasing from the explicit requirements section.

## Output format

Return a numbered list for user confirmation in SKILL.md Step 2. Internally, each criterion object is:

```json
{
  "id": "r1",
  "text": "<requirement text>",
  "type": "mandatory" | "preferred" | "neutral"
}
```

## Worked example

**Job description excerpt**:
> We're looking for a backend engineer with 5+ years of Node.js experience. You must have worked with relational databases (MySQL or PostgreSQL). Familiarity with Redis is a plus. The ideal candidate is a strong communicator who thrives in a remote team.

**Extracted criteria**:

| ID | Text | Type |
|---|---|---|
| r1 | 5+ years of Node.js experience | mandatory |
| r2 | Experience with relational databases (MySQL or PostgreSQL) | mandatory |
| r3 | Familiarity with Redis | preferred |
| r4 | Strong communicator who thrives in a remote team | neutral |

## Handling ambiguous type signals

- "Experience with X is a plus" → `preferred`
- "Knowledge of X is beneficial" → `preferred`
- "X experience required" → `mandatory`
- "X preferred" → `preferred`
- "Must have X" → `mandatory`
- "Exposure to X" → `preferred`
- "Demonstrated ability to X" (soft) → `neutral`
- "Proven track record of X" (verifiable, e.g., shipping products) → `mandatory` or `preferred` depending on context
