import httpx
from typing import List, Dict
from src.config import Settings

PROMPT_PATH = "src/prompts/reply_prompt.txt"


def _build_prompt(text: str) -> str:
    with open(PROMPT_PATH, "r", encoding="utf-8") as f:
        base = f.read()
    return base.replace("{{INPUT}}", text[:4000])


def generate_replies(text: str, settings: Settings) -> List[Dict]:
    prompt = _build_prompt(text)

    headers = {
        "Authorization": f"Bearer {settings.OPENAI_API_KEY}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": settings.OPENAI_MODEL,
        "messages": [
            {"role": "system", "content": "你是台灣職場溝通教練，產出保守/中性/積極三案建議，以繁體中文台灣用語，避免陸用語。"},
            {"role": "user", "content": prompt},
        ],
        "temperature": 0.3,
    }

    url = settings.OPENAI_BASE_URL.rstrip("/") + "/chat/completions"
    with httpx.Client(timeout=60) as client:
        resp = client.post(url, headers=headers, json=payload)
        resp.raise_for_status()
        content = resp.json()["choices"][0]["message"]["content"]

    try:
        import json
        data = json.loads(content)
        if isinstance(data, dict) and "suggestions" in data:
            return data["suggestions"]
    except Exception:
        pass

    parts = [p.strip() for p in content.split("\\n---\\n") if p.strip()]
    out = []
    tones = ["保守", "中性", "積極"]
    for i, p in enumerate(parts[:3]):
        out.append({"tone": tones[i], "risk_level": "low", "reply": p})
    if not out:
        out = [{"tone": "中性", "risk_level": "low", "reply": content[:500]}]
    return out
