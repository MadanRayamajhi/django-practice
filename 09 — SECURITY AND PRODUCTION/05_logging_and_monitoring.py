
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)

logger = logging.getLogger("django_practice")


def process_request(request_id: str):
    logger.info("Processing request_id=%s", request_id)

    try:
        result = 100 / 2
        logger.info("Request completed successfully")
        return result
    except Exception:
        # Keep diagnostic details in logs, not in the user response.
        logger.exception("Request processing failed")
        raise


if __name__ == "__main__":
    print(process_request("request-001"))
