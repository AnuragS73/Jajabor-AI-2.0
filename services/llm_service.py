import sys
from pathlib import Path

# Add project root to Python search path
sys.path.insert(
    0, str(Path(__file__).resolve().parents[1])
)

from config import setting

from langchain_groq import ChatGroq


def llm():

    api_key = setting("GROQ_API_KEY")
    model = setting("GENERATION_MODEL", "openai/gpt-oss-120b")

    if not api_key:
        raise ValueError("GROQ_API_KEY is not configured.")

    try:

        return ChatGroq(
            api_key=api_key,
            model=model,
            temperature=0,
            max_retries=2,
            timeout=30
        )

    except Exception as e:

        raise RuntimeError(
            f"LLM initialization failed: {type(e).__name__}"
        ) from e