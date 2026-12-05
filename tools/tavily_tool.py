import sys
from pathlib import Path

# Add project root to Python search path
sys.path.insert(
    0, str(Path(__file__).resolve().parents[1])
)

##from tools.http import fetch
from config import setting


def tavily(query):

    # Get environment variables
    api_key = setting("TAVILY_API_KEY")
    api_url = setting("TAVILY_API_URL")

    # Validate API configuration
    if not api_key:
        raise ValueError("TAVILY_API_KEY is not configured.")

    if not api_url:
        raise ValueError("TAVILY_API_URL is not configured.")

    # Validate user query
    if not isinstance(query, str) or not query.strip():
        raise ValueError("Search query cannot be empty.")

    # Define request parameters
    params = {
        "query": query.strip(),
        "max_results": 5,
        "search_depth": "basic"
    }

    # Define request headers
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    try:

        # Execute API request
        response = fetch(
            "tavily",
            api_url,
            params,
            headers=headers,
            method="POST",
            ttl=0
        )

        # Validate API response
        if not isinstance(response, dict):
            raise ValueError("Invalid Tavily API response.")

        results = response.get("results")

        # Validate results
        if not isinstance(results, list):
            raise ValueError("Invalid Tavily results structure.")

        return results

    except Exception as e:

        raise RuntimeError(
            f"Tavily API execution failed: {type(e).__name__}"
        ) from e