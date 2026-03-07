"""Export a note to a local HTML file with title, content, and tags."""

import html
from pathlib import Path


def _escaped_with_br(text: str) -> str:
    """Escape HTML and convert newlines to <br>."""
    if not text:
        return ""
    return html.escape(text).replace("\n", "<br>\n")


def note_to_html(note: dict) -> str:
    """Build an HTML document from a note dict (Title, Content, Tags, Reason, Modifications)."""
    title = html.escape(note.get("Title", ""))
    tags_raw = note.get("Tags", "")
    tags_display = html.escape(tags_raw)

    content_raw = note.get("Content", "")
    content_html = _escaped_with_br(content_raw)

    reason = _escaped_with_br(note.get("Reason", ""))
    modifications = _escaped_with_br(note.get("Modifications", ""))

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <style>
    body {{
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
      line-height: 1.6;
      max-width: 720px;
      margin: 0 auto;
      padding: 2rem 1.5rem;
      color: #1a1a1a;
      background: #fafafa;
    }}
    h1 {{
      font-size: 1.5rem;
      font-weight: 600;
      margin-bottom: 0.5rem;
      color: #111;
    }}
    .tags {{
      font-size: 0.875rem;
      color: #666;
      margin-bottom: 1.5rem;
    }}
    .tags span {{
      margin-right: 0.5rem;
    }}
    .content, .meta {{
      background: #fff;
      padding: 1.5rem;
      border-radius: 8px;
      box-shadow: 0 1px 3px rgba(0,0,0,0.06);
    }}
    .content {{
      margin-bottom: 1rem;
    }}
    .content br, .meta br {{
      display: block;
      content: "";
      margin-top: 0.25em;
    }}
    .meta {{
      font-size: 0.875rem;
      color: #555;
      border-left: 3px solid #ddd;
    }}
    .meta h2 {{
      font-size: 0.9rem;
      font-weight: 600;
      margin: 0 0 0.5rem 0;
      color: #333;
    }}
    .meta p {{
      margin: 0 0 1rem 0;
    }}
    .meta p:last-child {{
      margin-bottom: 0;
    }}
  </style>
</head>
<body>
  <article>
    <h1>{title}</h1>
    <div class="tags"><span>{tags_display}</span></div>
    <div class="content">{content_html}</div>
    <div class="meta">
      <h2>Reason</h2>
      <p>{reason or "—"}</p>
      <h2>Modifications</h2>
      <p>{modifications or "—"}</p>
    </div>
  </article>
</body>
</html>
"""


def save_note_as_html(note: dict, path: str | Path) -> Path:
    """Write the note to an HTML file. Creates parent dirs if needed. Returns path."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(note_to_html(note), encoding="utf-8")
    return path
