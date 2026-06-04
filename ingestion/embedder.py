from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

class GATEMaterialEmbedder:

    def embed_text(self, text: str) -> list[float]:
        api_key = os.getenv("GEMINI_API_KEY")

        client = genai.Client(api_key=api_key)
        result = client.models.embed_content(model="gemini-embedding-2", contents=text)

        return result

    def embed_batch(self, texts: list[str]) -> list[list[float]]:
        api_key = os.getenv("GEMINI_API_KEY")

        client = genai.Client(api_key=api_key)

        result = []
        for text in texts: 
            result.append(client.models.embed_content(
                model="gemini-embedding-2",
                contents=text
            ))

        return result