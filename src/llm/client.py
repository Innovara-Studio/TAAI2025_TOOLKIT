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

    # 如果 JSON 解析失敗，嘗試解析文字格式
    parts = [p.strip() for p in content.split("\n---\n") if p.strip()]
    out = []
    tones = ["保守", "中性", "積極"]
    
    # 確保至少有 3 個建議
    for i in range(3):
        if i < len(parts):
            out.append({"tone": tones[i], "risk_level": "low" if i == 0 else "mid" if i == 1 else "high", "reply": parts[i]})
        else:
            # 如果沒有足夠的建議，複製第一個並調整
            base_reply = parts[0] if parts else content[:500]
            if i == 1:  # 中性
                out.append({"tone": "中性", "risk_level": "mid", "reply": base_reply.replace("保守", "中性").replace("謹慎", "平衡")})
            elif i == 2:  # 積極
                out.append({"tone": "積極", "risk_level": "high", "reply": base_reply.replace("保守", "積極").replace("謹慎", "主動")})
            else:  # 保守
                out.append({"tone": "保守", "risk_level": "low", "reply": base_reply})
    
    if not out:
        out = [{"tone": "中性", "risk_level": "low", "reply": content[:500]}]
    return out
