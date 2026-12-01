from fastapi import APIRouter, HTTPException, status
from app.schemas.chat import ChatRequest, ChatResponse
from openai import (
    APIConnectionError,
    APIError,APIStatusError,
    APITimeoutError,
    RateLimitError
    )
from app.core.config import settings
import logging
from app.api.dependencies import get_llm_service
from fastapi import Depends
from app.services.llm import LLMService
logger = logging.getLogger(__name__)


router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)

@router.post("", response_model=ChatResponse, responses={
    502: {"description": "Upstream AI provider error"},
    503: {"description": "AI service temporarily unavailable"},
    504: {"description": "AI service timed out"}
})
async def create_chat(request: ChatRequest, llm_service: LLMService = Depends(get_llm_service)) -> ChatResponse:
    """
    Accept a user message and return a mock response
    """
    try:
        reply = await llm_service.generate_response(request.message)

        return ChatResponse(
            reply=reply
        )
    except RateLimitError as exc:
        logger.warning(
            "OpenAI rate limit reached. Request ID: %s",
            getattr(exc, "request_id", None),
        )

        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="AI service is temporarily rate limited. Please try again later.",
        ) from exc

    except APITimeoutError as exc:
        logger.warning("OpenAI request timed out.")

        raise HTTPException(
            status_code=status.HTTP_504_GATEWAY_TIMEOUT,
            detail="AI service did not respond in time. Please try again.",
        ) from exc

    except APIConnectionError as exc:
        logger.warning("Could not connect to OpenAI.")

        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="AI service is temporarily unavailable. Please try again later.",
        ) from exc

    except APIStatusError as exc:
        logger.error(
            "OpenAI returned HTTP %s. Request ID: %s",
            exc.status_code,
            getattr(exc, "request_id", None),
        )

        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="The AI provider returned an error. Please try again later.",
        ) from exc

    except APIError as exc:
        logger.error(
            "Unexpected OpenAI SDK error: %s",
            type(exc).__name__,
        )

        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="An error occurred while communicating with the AI provider.",
        ) from exc

