from openai import AsyncOpenAI

from app.core.config import settings


class LLMService:
    def __init__(self)->None:
        if settings.openai_api_key is None:
            raise RuntimeError(
                "OPENAI_API_KEY is missing. "
                "Add it to your local .env file"
            )

        self.client = AsyncOpenAI(
            api_key=settings.openai_api_key.get_secret_value()
        )

    async def generate_response(self, message: str) -> str:
        """
        Send a user message to OpenAI and return generated text.
        """

        response = await self.client.responses.create(
            model=settings.openai_model,
            instructions=(
                "You are a knowledgeable AI assistant. "
                "Answer accurately and concisely. "
                "Use clear language and acknowledge uncertainty "
                "when appropriate."
            ),
            input=message,
        )

        return response.output_text

    async def close(self)->None:
        """Close the underlying OpenAI client"""
        await self.client.close()





# if settings.openai_api_key is None:
#     raise RuntimeError(
#         "OPEN_AI is missing."
#         "Add it to your local .env file"
#     )


# client = AsyncOpenAI(
#     api_key=settings.openai_api_key.get_secret_value()
# )


# async def generate_response(message: str) -> str:
#     """
#     Send a user message to OpenAI and return the generated text.
#     """

#     response = await client.responses.create(
#         model=settings.openai_model,
#         instructions=(
#             "You are a knowledgeable AI assistant. "
#             "Answer accurately and concisely. "
#             "Use clear language and acknowledge uncertainty "
#             "when appropriate."
#         ),
#         input=message,
#     )

#     return response.output_text