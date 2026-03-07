# xhs-agent

Agent to generate xiaohongshu (小红书) quant trading content: generates N draft notes, then selects 1 for publication using a quality rubric.

## Setup

```bash
pip install -r requirements.txt
```

Ensure `.env` exists with your API keys (e.g. for aisuite/OpenAI).

## Run

From the project root:

```bash
# Generate 3 drafts, get 1 selected note (default)
make run

# Generate 5 drafts, get 1 selected note
make run N=5

# Or with Python directly
python run.py --num-notes 5
python run.py -n 5 --json   # output as JSON
```

The pipeline always returns **1** response (the single note chosen by the reviewer). The `N` argument controls how many draft notes are generated before selection.
