import openai
from .config import Config

class LLMClient:
    def __init__(self, temperature=0.1):
        self.client = openai.OpenAI(api_key=Config.OPENAI_API_KEY)
        self.temperature = temperature

    def chat(self, messages):
        resp = self.client.chat.completions.create(
            model=Config.OPENAI_MODEL,
            messages=messages,
            temperature=self.temperature
        )
        return resp.choices[0].message.content
