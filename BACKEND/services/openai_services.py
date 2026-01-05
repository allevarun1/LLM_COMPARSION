from openai import AsyncOpenAI
from config import OPENAI_API_KEY

async def call_openai(prompt: str) -> str:
    if not OPENAI_API_KEY:
        return "❌ OpenAI API key not configured"

    client = AsyncOpenAI(api_key=OPENAI_API_KEY)

    response = await client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content
