from google import genai

from config import settings

api_key=""

client = genai.Client(api_key=settings.api_key)

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Explain how AI works in a few words"
)
print(response.text)