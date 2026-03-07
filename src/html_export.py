"""Export a note to a local HTML file with title, content, and tags."""

import html
from pathlib import Path


def note_to_html(note: dict) -> str:
    """Build an HTML document from a note dict (Title, Content, Tags)."""
    title = html.escape(note.get("Title", ""))
    tags_raw = note.get("Tags", "")
    # Tags may be "#量化 #交易" or "#量化#交易" – show as inline tag list
    tags_display = html.escape(tags_raw)

    content_raw = note.get("Content", "")
    # Preserve newlines and escape HTML
    content_escaped = html.escape(content_raw)
    content_html = content_escaped.replace("\n", "<br>\n")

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
    .content {{
      background: #fff;
      padding: 1.5rem;
      border-radius: 8px;
      box-shadow: 0 1px 3px rgba(0,0,0,0.06);
    }}
    .content br {{
      display: block;
      content: "";
      margin-top: 0.25em;
    }}
  </style>
</head>
<body>
  <article>
    <h1>{title}</h1>
    <div class="tags"><span>{tags_display}</span></div>
    <div class="content">{content_html}</div>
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
