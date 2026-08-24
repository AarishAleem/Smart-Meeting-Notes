import json
import re
import ollama

DEFAULT_MODEL = "llama3.2:3b"

def summarize_transcript(transcript_text, model=DEFAULT_MODEL):
    prompt = f"""
You are a meeting-notes assistant. Extract only information explicitly supported
by the transcript. Do not invent people, decisions, deadlines, or tasks.

Return ONLY valid JSON:
{{
  "overview": "one or two sentence overview",
  "decisions": ["actual decision 1"],
  "action_items": [
    {{"task": "actual task", "owner": "person name or unspecified"}}
  ],
  "key_points": ["important discussion point"]
}}

If a category has no evidence, return an empty array.

TRANSCRIPT:
{transcript_text}
"""

    response = ollama.chat(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        options={"temperature": 0, "num_ctx": 8192}
    )
    return parse_summary_json(response["message"]["content"])

def parse_summary_json(raw_output):
    cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw_output.strip())
    try:
        data = json.loads(cleaned)
        return {
            "overview": data.get("overview", ""),
            "decisions": data.get("decisions", []),
            "action_items": data.get("action_items", []),
            "key_points": data.get("key_points", [])
        }
    except (json.JSONDecodeError, TypeError):
        return {
            "overview": "",
            "decisions": [],
            "action_items": [],
            "key_points": [],
            "raw_output": cleaned
        }
