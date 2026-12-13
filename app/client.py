
import asyncio
import logging

import httpx

from app.models import Post


BASE_URL = "https://jsonplaceholder.typicode.com"

logger = logging.getLogger(__name__)


async def fetch_post_once(client, post_id):
    """
    Performs a single API request and validates the response.
    Exceptions are allowed to propagate to the caller.
    """

    url = f"{BASE_URL}/posts/{post_id}"

    response = await client.get(url)
    response.raise_for_status()

    post_data = response.json()

    return Post.model_validate(post_data)


async def fetch_post(client, post_id, max_retries=3):
    """
    Fetches a post with retries and exponential backoff.
    """

    for attempt in range(max_retries):

        try:
            post = await fetch_post_once(client, post_id)

            logger.info("Successfully fetched post %s", post_id)

            return post

        except httpx.HTTPStatusError as error:

            status_code = error.response.status_code

            # Retry only server errors (500-599)
            if not 500 <= status_code <= 599:
                logger.error(
                    "HTTP error for post %s: %s",
                    post_id,
                    status_code
                )
                return None

            logger.warning(
                "Server error for post %s. Attempt %s/%s",
                post_id,
                attempt + 1,
                max_retries
            )

        except (httpx.TimeoutException, httpx.RequestError) as error:

            logger.warning(
                "Request failed for post %s. Attempt %s/%s: %s",
                post_id,
                attempt + 1,
                max_retries,
                error
            )

        except Exception:
            logger.exception(
                "Unexpected error while fetching post %s",
                post_id
            )
            return None

        # Stop if no attempts remain
        if attempt == max_retries - 1:
            logger.error(
                "Failed to fetch post %s after %s attempts",
                post_id,
                max_retries
            )
            return None

        # Exponential backoff: 1, 2, 4 seconds
        delay = 2 ** attempt

        logger.info(
            "Retrying post %s in %s seconds",
            post_id,
            delay
        )

        await asyncio.sleep(delay)

    return None


async def fetch_multiple_posts(post_ids):

    async with httpx.AsyncClient(timeout=10.0) as client:

        tasks = [
            fetch_post(client, post_id)
            for post_id in post_ids
        ]

        results = await asyncio.gather(*tasks)

        valid_posts = [
            post for post in results
            if post is not None
        ]

        return valid_posts

