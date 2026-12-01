from openai import AsyncOpenAI

from app.core.config import settings

if settings.openai_api_key is None:
    raise RuntimeError(
        "API key is missing"
        "Add api key to .env file"
    )

client = AsyncOpenAI(
    api_key=settings.openai_api_key.get_secret_value()
)

async def getResponse(topic:str) -> str:
    """Send the topic to OpenAI to get explanation on the topic"""

    response = await client.responses.create(
        model = settings.openai_model,
        instructions=(
                "You are a knowledgeable AI assistant. "
                "Explain the provided topic in a professional manner with examples, facts and accurate details. "
                "Use clear language and acknowledge uncertainty "
                "when appropriate."
                "Explain in brief if possible"
            ),
        input=topic

    )

    return response.output_text