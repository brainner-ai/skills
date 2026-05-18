# Evaluation Rubric

Use this rubric when evaluating each requirement in Step 3 of the skill. Produce an `outcome` of `"yes"`, `"partial"`, or `"no"` plus a short `analysis` for every criterion.

## Outcome definitions

### yes
The candidate clearly meets the requirement in full, including any quantitative thresholds.

Assign `yes` when:
- The skill, qualification, or credential is explicitly present **and**
- Any associated time or experience requirement is fully met (e.g., "7 years of backend experience" requires at least 7 years verifiable from the resume's experience section).

### partial
The candidate shows some evidence of the requirement but falls short of the full criteria.

Assign `partial` when:
- The candidate demonstrates relevant skills but the experience duration is less than required, **or**
- The skill is mentioned without a specified duration (cannot confirm it meets a time threshold), **or**
- The candidate meets part of a compound requirement (e.g., knows MySQL but not the required NoSQL component), **or**
- Related or adjacent experience exists that is not an exact match.

### no
The candidate clearly does not meet the requirement.

Assign `no` when:
- The required skill, technology, credential, or experience is not mentioned anywhere in the resume, **or**
- There is explicit contradiction (e.g., the role requires a CS degree and the candidate has an unrelated field with no equivalent practical experience credited by the JD).

## Calculating years of experience

- Use **only the experience section** of the resume (work history, not skills lists or summaries).
- Use the **month and year** of each role when available. Count months precisely.
- If only years are provided (e.g., "2019–2022"), treat the duration as full years (3 years).
- If end date is "present" or "current", use the current month and year.
- If the same skill appears across multiple non-overlapping roles, sum the durations.
- If dates are missing entirely for a role that seems relevant, do **not** count that time — mark `partial` instead of `yes`.

## Compound requirements

When a single requirement contains multiple sub-conditions (e.g., "MySQL, AuroraSQL, or AWS RDS for at least 2 years"):
- Evaluate each sub-condition separately.
- If all sub-conditions are met → `yes`.
- If some are met but not all → `partial`.
- If none are met → `no`.

## Soft skills and neutral criteria

Neutral criteria (communication, leadership, critical thinking, etc.) cannot be strictly verified. Look for proxy evidence:
- Team lead / management titles → evidence of leadership.
- Cross-functional project descriptions → evidence of collaboration.
- Published work, patents, or open-source contributions → evidence of initiative.

If proxy evidence exists, assign `partial`. If strong, repeated evidence exists, assign `yes`. If nothing relevant appears, assign `no`.

## Analysis guidelines

- Keep the analysis to 1–3 sentences.
- Cite specific evidence: role title, company name, technologies named, dates/years.
- Be factual — do not speculate beyond what is written.
- When assigning `partial` or `no`, briefly state what is missing.

## Worked examples

### Example 1 — Experience threshold not met → partial

**Requirement**: At least 7 years of experience in backend development.  
**Resume evidence**: Software Engineer at Acme (Jan 2020 – present, ~5 years); Junior Developer at Beta (Jun 2018 – Dec 2019, ~1.5 years). Total: ~6.5 years.  
**Analysis**: The candidate has approximately 6.5 years of backend experience across two roles, which falls short of the 7-year requirement.  
**Outcome**: `partial`

---

### Example 2 — Skill present, duration unverifiable → partial

**Requirement**: Familiarity with relational databases (MySQL, AuroraSQL, AWS RDS) for at least 2 years.  
**Resume evidence**: Skills section lists "MySQL, PostgreSQL". No work history entry mentions databases or duration.  
**Analysis**: MySQL is listed in the skills section but no work history corroborates duration of use. Cannot confirm the 2-year threshold.  
**Outcome**: `partial`

---

### Example 3 — Adjacent experience, requirement met by intent → yes

**Requirement**: You deeply appreciate the intricacies of back-end development and its vital role in a product's success.  
**Resume evidence**: 4 years as a full-stack engineer with Node.js and Express.js; led architecture decisions for two backend services; blog posts on API design.  
**Analysis**: The candidate has sustained backend engineering experience and has written publicly about API design, demonstrating deep engagement with the discipline.  
**Outcome**: `yes`

---

### Example 4 — Technology not mentioned → no

**Requirement**: Familiarity with TypeORM.  
**Resume evidence**: No mention of TypeORM anywhere in the resume.  
**Analysis**: TypeORM is not mentioned anywhere in the resume.  
**Outcome**: `no`

---

### Example 5 — Wrong technology family → no

**Requirement**: Experience working with NoSQL databases.  
**Resume evidence**: Resume lists MySQL and PostgreSQL only.  
**Analysis**: The candidate has experience with relational databases (MySQL, PostgreSQL) but no NoSQL databases are mentioned.  
**Outcome**: `no`

---

### Example 6 — Related degree field → yes

**Requirement**: Bachelor's degree in Computer Science, Software Engineering, a related technical field, or equivalent practical experience.  
**Resume evidence**: B.Eng. in Industrial Engineering from Instituto Tecnológico de Buenos Aires.  
**Analysis**: Industrial Engineering from a technical university is a related technical field as specified by the requirement.  
**Outcome**: `yes`
