from __future__ import annotations
from argument_mapping.schemas import ArgumentGraph
from argument_mapping.schemas import ArgumentGraph, ArgumentNode, ArgumentEdge

def extract_json_block(text: str) -> str:
    """
    Extract the first JSON object found in a string.
    """
    start = text.find("{")
    end = text.rfind("}")
    if start == -1 or end == -1 or end <= start:
        raise ValueError("No JSON object found in LLM output")
    return text[start:end + 1]

def extract_arguments_llm(
    text: str,
    llm_backend,
    max_retries: int = 2
) -> ArgumentGraph:

    base_prompt = f"""
You are a system that extracts argument graphs from policy text.

Return ONLY valid JSON.
Do NOT include explanations, markdown, or extra text.

The JSON MUST follow this schema exactly:
{{
  "nodes": [
    {{
      "id": "N1",
      "text": "...",
      "type": "claim|premise|conclusion",
      "speaker": "..."
    }}
  ],
  "edges": [
    {{
      "source": "N1",
      "target": "N2",
      "relation": "supports|attacks"
    }}
  ]
}}

TEXT:
{text}
"""

    prompt = base_prompt

    for attempt in range(max_retries + 1):
        raw_output = llm_backend(prompt)

        try:
            json_text = extract_json_block(raw_output)
            data = json.loads(json_text)
            return ArgumentGraph(**data)

        except Exception:
            prompt = base_prompt + "\nREMEMBER: OUTPUT JSON ONLY."

    raise RuntimeError(
        f"LLM failed to produce valid JSON after {max_retries + 1} attempts"
    )
