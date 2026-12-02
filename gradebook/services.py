import logging
import requests

logger = logging.getLogger(__name__)

API_URL = "https://jsonplaceholder.typicode.com/users/{}"


def fetch(trainee_id: int) -> dict | None:
    try:
        response = requests.get(
            API_URL.format(trainee_id),
            timeout=10
        )

        response.raise_for_status()
        return response.json()

    except requests.exceptions.Timeout as error:
        logger.error("API request timed out: %s", error)

    except requests.exceptions.HTTPError as error:
        logger.error("HTTP error occurred: %s", error)

    except requests.exceptions.ConnectionError as error:
        logger.error("Connection error occurred: %s", error)

    except requests.exceptions.RequestException as error:
        logger.error("Request error occurred: %s", error)

    except Exception:
        logger.exception("Unexpected error while fetching trainee")

    return None