import requests


class OllamaClient:
    def __init__(self, model: str = "llama3"):
        self.model = model
        self.url = "http://localhost:11434/api/generate"

    def extract_invoice_data(self, text: str) -> dict:
        prompt = f"""
Jesteś systemem do ekstrakcji danych z faktur.

Z tekstu faktury wyciągnij:
- kwotę do zapłaty
- datę wystawienia

Zwróć WYŁĄCZNIE poprawny JSON w formacie:
{{
  "amount_due": float | null,
  "issue_date": "YYYY-MM-DD" | null
}}

TEKST FAKTURY:
{text}
"""

        response = requests.post(
            self.url,
            json={
                "model": self.model,
                "prompt": prompt,
                "stream": False
            },
            timeout=60
        )

        response.raise_for_status()

        raw = response.json()["response"]

        return self._safe_parse_json(raw)

    def _safe_parse_json(self, text: str) -> dict:
        import json
        import re

        match = re.search(r"\{.*\}", text, re.DOTALL)
        if not match:
            return {"amount_due": None, "issue_date": None}

        try:
            return json.loads(match.group())
        except json.JSONDecodeError:
            return {"amount_due": None, "issue_date": None}
