"""Pipeline: generate draft notes and review to select one for publication."""

import json
import re
from pathlib import Path

import aisuite as ai

from .prompts import RUBRIC_PROMPT, SYSTEM_PROMPT, get_user_prompt


def generate_notes(
    client: ai.Client,
    model: str,
    num_notes: int,
) -> list[dict]:
    """Generate N draft notes via the LLM. Returns list of dicts with Title, Content, Tags."""
    user_prompt = get_user_prompt(num_notes=num_notes)
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_prompt},
    ]

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0.7,
    )

    content = response.choices[0].message.content

    match = re.search(r"<response>\s*(\[[\s\S]*?\])\s*</response>", content)
    if not match:
        raise ValueError("No JSON found inside <response> tags")

    json_str = match.group(1)
    data = json.loads(json_str)
    return data


def review_notes(
    client: ai.Client,
    notes: list[dict],
    model: str,
) -> dict:
    """Select one note from drafts using the rubric. Returns dict with Title, Content, Tags, Reason, Modifications."""
    user_prompt = f"""
You are given {len(notes)} draft notes for xiaohongshu, which are content related to quant trading to help entry users build systematic trading knowledge.
Your task is to select ONLY one of the notes for the final publication based on the rubrics:
{RUBRIC_PROMPT}

DRAFTS:
{notes}

Response requirement:
1. Select one original content that matches the cloest to the rubrics.
2. You should make some modifications if a. the knowledge shared is incorrect or b. the content is not clear enough.
3. Return the response in a python dictionary with 5 fields:
   {{
     "Title": "The title of the note",
     "Content": "the content of the note",
     "Tags": "tags",
     "Reason": "a short reason selecting the note",
     "Modifications": "briefly discuss the modifications you have made"
   }}
3. The response should be wrapped in <response></response>.

Example:
<response>
{{
  "Title": "什么是alpha?",
  "Content": "alpha代表策略在市场上的edge, ...",
  "Tags": "#交易 #量化",
  "Reason": "it clearly explains the experience and user concerns",
  "Modifications": "corrected typos and clarified assumptions"
}}
</response>
"""
    system_prompt = """
You are a proficient content creator on xiaohongshu and meanwhile a proficient quant trader, your task is to help the user create
useful and catchy content based on his/her requirements.
"""
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ]

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0.3,
    )

    content = response.choices[0].message.content

    match = re.search(r"<response>\s*(\{[\s\S]*?\})\s*</response>", content)
    if not match:
        raise ValueError("No JSON found inside <response> tags")

    json_str = match.group(1)
    data = json.loads(json_str)
    return data


def run_pipeline(
    num_notes: int = 3,
    model: str = "openai:gpt-5.2",
) -> dict:
    """
    Run the full pipeline: generate num_notes drafts, then select one for publication.
    Returns the single selected note (dict with Title, Content, Tags, Reason, Modifications).
    """
    client = ai.Client()

    print("Generating content ...")
    notes = generate_notes(client, model=model, num_notes=num_notes)

    # Save drafts to JSON for debugging (overwrite each run)
    _debug_path = Path(__file__).resolve().parent.parent / "output" / "drafts.json"
    _debug_path.parent.mkdir(parents=True, exist_ok=True)
    _debug_path.write_text(json.dumps(notes, ensure_ascii=False, indent=2), encoding="utf-8")

    print("Content generated, running review ...")
    selected = review_notes(client, notes=notes, model=model)

    return selected
