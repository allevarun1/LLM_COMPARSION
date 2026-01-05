from anthropic import AsyncAnthropic
from config import CLAUDE_API_KEY

client = AsyncAnthropic(api_key=CLAUDE_API_KEY)

async def call_claude(prompt: str) -> str:
    response = await client.messages.create(
        model="claude-3-5-sonnet-20240620",
        max_tokens=500,
        messages=[{"role": "user", "content": prompt}]
    )
    return response.content[0].text
