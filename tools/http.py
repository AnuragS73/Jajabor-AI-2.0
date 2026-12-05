import sys
import time
import requests

from pathlib import Path

# Add project root to Python search path
PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


from config import enabled

from database.repositories.cache_repository import (
    cache_get,
    cache_put,
    key_for
)


def fetch(
    provider,
    url,
    params,
    headers=None,
    method="GET",
    ttl=0,
    secret_params=None
):

    # Validate HTTP method
    method = method.upper()

    if method not in ("GET", "POST"):
        raise ValueError(f"Unsupported HTTP method: {method}")

    if not url:
        raise ValueError(f"{provider}: API URL is missing.")

    # Generate cache key
    key = key_for(provider, method, url, params)

    # Check whether caching is enabled
    cache = (
        ttl > 0
        and enabled("ENABLE_CACHE", "false")
        and enabled("ALLOW_PROVIDER_STORAGE", "false")
    )

    # Retrieve cached response
    if cache:

        hit = cache_get(key)

        if hit is not None:
            return hit

    # Prepare HTTP request configuration
    kwargs = {
        "headers": headers,
        "timeout": 25
    }

    request_params = {
        **params,
        **(secret_params or {})
    }

    if method == "POST":
        kwargs["json"] = request_params

    else:
        kwargs["params"] = request_params

    # Maximum number of attempts
    max_attempts = 3

    for attempt in range(max_attempts):

        try:

            # Execute HTTP request
            response = requests.request(
                method,
                url,
                **kwargs
            )

            # Retry temporary HTTP errors
            if response.status_code in (
                408, 429, 500, 502, 503, 504
            ):

                if attempt < max_attempts - 1:

                    delay = 2 ** attempt

                    print(
                        f"{provider}: HTTP {response.status_code}. "
                        f"Retrying after {delay} seconds."
                    )

                    time.sleep(delay)

                    continue

            # Validate HTTP response
            response.raise_for_status()

            # Convert response into JSON
            data = response.json()

            # Check provider-specific errors
            if isinstance(data, dict) and data.get("error"):

                raise ValueError(
                    f"{provider}: Provider returned an error."
                )

            # Store response in PostgreSQL cache
            if cache:
                cache_put(key, data, ttl)

            return data

        except (
            requests.exceptions.Timeout,
            requests.exceptions.ConnectionError
        ) as e:

            print(
                f"{provider}: {type(e).__name__}. "
                f"Attempt {attempt + 1}/{max_attempts}"
            )

            if attempt == max_attempts - 1:
                raise

            delay = 2 ** attempt

            print(f"Retrying after {delay} seconds.")

            time.sleep(delay)

        except requests.exceptions.HTTPError as e:

            status = (
                e.response.status_code
                if e.response is not None
                else "Unknown"
            )

            print(f"{provider}: HTTP error {status}")

            raise

        except Exception as e:

            print(
                f"{provider}: Execution failed. "
                f"Error type: {type(e).__name__}"
            )

            raise

    raise RuntimeError(f"{provider}: Provider unavailable.")