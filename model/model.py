from anthropic import Anthropic
from utils.config import get_api_key

def get_completion(prompt: str) -> str:
    """Get a completion from the Anthropic Claude model."""
    client = Anthropic(api_key=get_api_key())

    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=500,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    # Return text content from Claude's message
    return response.content[0].text
