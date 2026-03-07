#!/usr/bin/env python3
"""
Run the xiaohongshu quant content pipeline.

Generates N draft notes, reviews them with the rubric, and outputs 1 selected note.
Saves the result as HTML locally (title, content, tags).

Usage:
  python run.py [--num-notes N] [--model MODEL] [--output PATH]
  make run N=5
"""

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

# Load .env from project root when run as script
_root = Path(__file__).resolve().parent
if (_root / ".env").exists():
    from dotenv import load_dotenv
    load_dotenv(_root / ".env")

from src.html_export import save_note_as_html
from src.pipeline import append_selection_to_history, run_pipeline


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate 1 xiaohongshu note: create N drafts, then select the best one."
    )
    parser.add_argument(
        "--num-notes",
        "-n",
        type=int,
        default=3,
        metavar="N",
        help="Number of draft notes to generate (default: 3)",
    )
    parser.add_argument(
        "--model",
        "-m",
        type=str,
        default="openai:gpt-5.2",
        help="Model to use (default: openai:gpt-5.2)",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output the selected note as JSON instead of pretty-printing content",
    )
    parser.add_argument(
        "--output",
        "-o",
        type=Path,
        default=None,
        metavar="PATH",
        help="HTML output path (default: output/note_YYYYMMDD_HHMMSS.html)",
    )
    args = parser.parse_args()

    if args.num_notes < 1:
        print("Error: --num-notes must be at least 1", file=sys.stderr)
        return 1

    try:
        note = run_pipeline(num_notes=args.num_notes, model=args.model, project_root=_root)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1

    append_selection_to_history(note.get("Title", ""), _root)

    # Save HTML (default path if not given)
    out_path = args.output
    if out_path is None:
        out_path = _root / "output" / f"note_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"
    saved = save_note_as_html(note, out_path)
    print(f"Saved HTML: {saved}", file=sys.stderr)

    if args.json:
        print(json.dumps(note, ensure_ascii=False, indent=2))
    else:
        print("\n--- Selected note ---\n")
        print(f"Title: {note.get('Title', '')}")
        print(f"Tags:  {note.get('Tags', '')}")
        print(f"\nContent:\n\n{note.get('Content', '')}")
        if note.get("Reason"):
            print(f"\n--- Reason: {note['Reason']} ---")
        if note.get("Modifications"):
            print(f"--- Modifications: {note['Modifications']} ---")

    return 0


if __name__ == "__main__":
    sys.exit(main())
