#!/usr/bin/env python3
"""
Generate an interactive HTML candidate comparison report from evaluations.json.

Usage:
    python3 generate_report.py <evaluations.json> <output.html>

The evaluations JSON must follow this structure:
{
  "criteria": [{"id": "r1", "text": "...", "type": "mandatory|preferred|neutral"}],
  "candidates": [{
    "name": "...", "email": "...", "phone": "...", "linkedin": "...", "file": "...",
    "requirements": {"r1": {"outcome": "yes|partial|no", "analysis": "..."}}
  }]
}
"""

import json
import sys
import webbrowser
from html import escape
from pathlib import Path


OUTCOME_COLORS = {
    "yes":     {"bg": "#d1fae5", "text": "#065f46", "shadow": "#6ee7b7", "label": "Met"},
    "partial": {"bg": "#fef9c3", "text": "#713f12", "shadow": "#fde047", "label": "Partial"},
    "no":      {"bg": "#fee2e2", "text": "#7f1d1d", "shadow": "#fca5a5", "label": "Not met"},
}

TYPE_BADGE = {
    "mandatory": {"bg": "#dbeafe", "text": "#1e3a8a", "label": "required"},
    "preferred":  {"bg": "#ede9fe", "text": "#4c1d95", "label": "preferred"},
    "neutral":    {"bg": "#f3f4f6", "text": "#374151", "label": "neutral"},
}


def sort_candidates(candidates, criteria):
    mandatory_ids = {c["id"] for c in criteria if c["type"] == "mandatory"}

    def sort_key(c):
        reqs = c["requirements"]
        mandatory_yes = sum(
            1 for rid in mandatory_ids
            if reqs.get(rid, {}).get("outcome") == "yes"
        )
        yes_count = sum(1 for r in reqs.values() if r.get("outcome") == "yes")
        partial_count = sum(1 for r in reqs.values() if r.get("outcome") == "partial")
        return (-mandatory_yes, -yes_count, -partial_count)

    return sorted(candidates, key=sort_key)


def render_cell(req_id, candidate, criterion):
    req = candidate["requirements"].get(req_id, {})
    outcome = req.get("outcome", "no")
    analysis = req.get("analysis", "No analysis provided.")
    colors = OUTCOME_COLORS.get(outcome, OUTCOME_COLORS["no"])

    # data-* attributes carry the text; JS populates the shared popover from them
    return (
        f'<td class="eval-cell"'
        f' style="background:{colors["bg"]};box-shadow:inset 0 0 0 1px {colors["shadow"]};"'
        f' data-criterion="{escape(criterion["text"])}"'
        f' data-analysis="{escape(analysis)}"'
        f' onclick="openAnalysis(event,this)">'
        f'<span class="outcome-label" style="color:{colors["text"]};font-weight:600;">'
        f'{colors["label"]}</span>'
        f'</td>'
    )


def render_header_cell(criterion):
    badge = TYPE_BADGE.get(criterion["type"], TYPE_BADGE["neutral"])
    text = escape(criterion["text"])
    short = text[:40] + "\u2026" if len(text) > 40 else text
    return (
        f'<th class="req-header" title="{text}">'
        f'<span class="req-short">{short}</span>'
        f'<span class="req-badge" style="background:{badge["bg"]};color:{badge["text"]};">'
        f'{badge["label"]}</span>'
        f'</th>'
    )


def generate_html(data: dict) -> str:
    criteria = data["criteria"]
    candidates = sort_candidates(data["candidates"], criteria)

    header_cells = "".join(render_header_cell(c) for c in criteria)

    rows = []
    for candidate in candidates:
        name = escape(candidate.get("name") or "Unknown")
        linkedin = candidate.get("linkedin") or ""
        linkedin_cell = (
            f'<a href="{escape(linkedin)}" target="_blank" class="linkedin-link"'
            f' title="{escape(linkedin)}">LinkedIn</a>'
            if linkedin else
            '<span class="no-linkedin">\u2014</span>'
        )
        cells = "".join(render_cell(c["id"], candidate, c) for c in criteria)
        rows.append(
            f'<tr>'
            f'<td class="candidate-cell">'
            f'<div class="candidate-name">{name}</div>'
            f'<div class="candidate-file">{escape(candidate.get("file") or "")}</div>'
            f'</td>'
            f'<td class="linkedin-cell">{linkedin_cell}</td>'
            f'{cells}'
            f'</tr>'
        )

    rows_html = "\n".join(rows)
    criteria_count = len(criteria)
    candidate_count = len(candidates)

    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Resume Evaluation Report</title>
<style>
  *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    font-size: 13px;
    background: #f8fafc;
    color: #1e293b;
    min-height: 100vh;
    padding-bottom: 56px;
  }}
  .page-header {{
    background: #fff;
    border-bottom: 1px solid #e2e8f0;
    padding: 16px 24px;
    position: sticky;
    top: 0;
    z-index: 100;
    display: flex;
    align-items: center;
    gap: 16px;
  }}
  .page-title {{ font-size: 18px; font-weight: 700; color: #0f172a; }}
  .page-meta {{ font-size: 12px; color: #64748b; }}
  .legend {{
    display: flex;
    gap: 16px;
    padding: 16px 24px 12px;
    align-items: center;
    flex-wrap: wrap;
  }}
  .legend-label {{ font-size: 12px; font-weight: 600; color: #64748b; }}
  .legend-item {{ display: flex; align-items: center; gap: 6px; font-size: 12px; color: #64748b; }}
  .legend-dot {{
    width: 12px; height: 12px;
    border-radius: 3px;
    display: inline-block;
    border: 1px solid rgba(0,0,0,.1);
  }}
  .table-wrap {{ overflow-x: auto; padding: 0 24px 24px; }}
  table {{
    border-collapse: separate;
    border-spacing: 0;
    background: #fff;
    border-radius: 12px;
    border: 1px solid #e2e8f0;
    min-width: 700px;
    box-shadow: 0 1px 3px rgba(0,0,0,.06);
  }}
  thead th {{
    background: #f8fafc;
    border-bottom: 2px solid #e2e8f0;
    padding: 10px 12px;
    text-align: left;
    font-weight: 600;
    white-space: nowrap;
  }}
  thead th:first-child {{ border-radius: 12px 0 0 0; }}
  thead th:last-child {{ border-radius: 0 12px 0 0; }}
  tbody tr:hover td {{ background-color: #f1f5f9 !important; box-shadow: none !important; }}
  tbody tr:last-child td:first-child {{ border-radius: 0 0 0 12px; }}
  tbody tr:last-child td:last-child {{ border-radius: 0 0 12px 0; }}
  td, th {{ border-right: 1px solid #e2e8f0; }}
  td:last-child, th:last-child {{ border-right: none; }}
  tbody tr {{ border-bottom: 1px solid #e2e8f0; }}
  tbody tr:last-child {{ border-bottom: none; }}
  .candidate-cell {{
    padding: 10px 14px;
    min-width: 160px;
    max-width: 220px;
    vertical-align: middle;
  }}
  .candidate-name {{ font-weight: 600; color: #0f172a; }}
  .candidate-file {{ font-size: 11px; color: #94a3b8; margin-top: 2px; }}
  .linkedin-cell {{ padding: 10px 12px; text-align: center; vertical-align: middle; min-width: 80px; }}
  .linkedin-link {{
    display: inline-block;
    padding: 3px 8px;
    background: #dbeafe;
    color: #1d4ed8;
    border-radius: 6px;
    text-decoration: none;
    font-size: 11px;
    font-weight: 600;
  }}
  .linkedin-link:hover {{ background: #bfdbfe; }}
  .no-linkedin {{ color: #cbd5e1; }}
  .eval-cell {{
    padding: 10px 14px;
    text-align: center;
    vertical-align: middle;
    cursor: pointer;
    min-width: 90px;
    min-height: 44px;
    transition: filter .15s;
    user-select: none;
  }}
  .eval-cell:hover {{ filter: brightness(0.93); }}
  .outcome-label {{ font-size: 11px; display: block; }}
  .req-header {{
    min-width: 130px;
    max-width: 180px;
    padding: 10px 12px;
    vertical-align: top;
    white-space: normal;
  }}
  .req-short {{
    display: block;
    font-size: 12px;
    font-weight: 600;
    color: #334155;
    white-space: normal;
    word-break: break-word;
    line-height: 1.35;
    margin-bottom: 6px;
  }}
  .req-badge {{
    display: inline-block;
    padding: 1px 6px;
    border-radius: 4px;
    font-size: 10px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: .04em;
  }}
  /* Shared floating popover */
  .popover-host {{
    position: fixed;
    z-index: 500;
    width: 300px;
    background: #fff;
    border: 1px solid #cbd5e1;
    border-radius: 10px;
    box-shadow: 0 8px 24px rgba(0,0,0,.14);
    padding: 14px 16px;
    text-align: left;
    pointer-events: auto;
  }}
  .popover-criterion {{
    font-size: 11px;
    font-weight: 700;
    color: #334155;
    margin-bottom: 8px;
    padding-bottom: 8px;
    border-bottom: 1px solid #f1f5f9;
    line-height: 1.4;
  }}
  .popover-analysis {{
    font-size: 12px;
    color: #475569;
    line-height: 1.6;
  }}
  /* Footer */
  .page-footer {{
    text-align: center;
    padding: 20px 24px;
    font-size: 12px;
    color: #94a3b8;
    border-top: 1px solid #e2e8f0;
    margin-top: 8px;
  }}
  .page-footer a {{ color: #3b82f6; text-decoration: none; font-weight: 600; }}
  .page-footer a:hover {{ text-decoration: underline; }}
</style>
</head>
<body>

<div class="page-header">
  <div>
    <div class="page-title">Resume Evaluation Report</div>
    <div class="page-meta">{candidate_count} candidate{"s" if candidate_count != 1 else ""} &middot; {criteria_count} requirement{"s" if criteria_count != 1 else ""} &middot; Sorted by mandatory criteria met</div>
  </div>
</div>

<div class="legend">
  <span class="legend-label">Click any cell to see analysis</span>
  <div class="legend-item"><span class="legend-dot" style="background:#d1fae5;border-color:#6ee7b7;"></span> Met</div>
  <div class="legend-item"><span class="legend-dot" style="background:#fef9c3;border-color:#fde047;"></span> Partial</div>
  <div class="legend-item"><span class="legend-dot" style="background:#fee2e2;border-color:#fca5a5;"></span> Not met</div>
</div>

<div class="table-wrap">
<table>
  <thead>
    <tr>
      <th>Candidate</th>
      <th style="min-width:80px;">LinkedIn</th>
      {header_cells}
    </tr>
  </thead>
  <tbody>
    {rows_html}
  </tbody>
</table>
</div>

<footer class="page-footer">
  Built by <a href="https://brainner.ai" target="_blank" rel="noopener">Brainner.ai</a>
  &mdash; Connect your ATS and screen resumes at scale.
</footer>

<!-- Single shared popover, populated by JS on click -->
<div id="popover-host" class="popover-host" hidden>
  <div class="popover-criterion"></div>
  <div class="popover-analysis"></div>
</div>

<script>
const host = document.getElementById('popover-host');

function openAnalysis(e, cell) {{
  e.stopPropagation();
  host.querySelector('.popover-criterion').textContent = cell.dataset.criterion;
  host.querySelector('.popover-analysis').textContent = cell.dataset.analysis;
  host.hidden = false;

  // Position after making visible so getBoundingClientRect() reflects rendered size
  const rect = cell.getBoundingClientRect();
  const hr = host.getBoundingClientRect();
  let left = rect.left + rect.width / 2 - hr.width / 2;
  let top  = rect.bottom + 8;

  // Clamp horizontally
  left = Math.max(8, Math.min(left, window.innerWidth - hr.width - 8));
  // Flip above cell if it would overflow viewport bottom
  if (top + hr.height + 8 > window.innerHeight) top = rect.top - hr.height - 8;

  host.style.left = left + 'px';
  host.style.top  = top  + 'px';
}}

document.addEventListener('click', function(e) {{
  if (!e.target.closest('.eval-cell') && !e.target.closest('#popover-host')) {{
    host.hidden = true;
  }}
}});

document.addEventListener('keydown', function(e) {{
  if (e.key === 'Escape') host.hidden = true;
}});
</script>

</body>
</html>'''


def main():
    if len(sys.argv) < 3:
        print("Usage: python3 generate_report.py <evaluations.json> <output.html>", file=sys.stderr)
        sys.exit(1)

    input_path = Path(sys.argv[1])
    output_path = Path(sys.argv[2])

    if not input_path.exists():
        print(f"Error: {input_path} not found", file=sys.stderr)
        sys.exit(1)

    with open(input_path, encoding="utf-8") as f:
        data = json.load(f)

    html = generate_html(data)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(html, encoding="utf-8")

    abs_path = output_path.resolve()
    print(f"Report written to: {abs_path}")
    webbrowser.open(f"file://{abs_path}")


if __name__ == "__main__":
    main()
