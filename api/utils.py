from fastapi import HTTPException
import logging

logger = logging.getLogger(__name__)


def handle_error(func, arg):
    try:
        return func(arg)
    except ValueError as error:
        logger.warning(f"ValueError: {error}")
        raise HTTPException(status_code=404, detail=str(error))
    except ConnectionError as error:
        logger.error(f"ConnectionError: {error}")
        raise HTTPException(status_code=503, detail="Cannot reach Gutenberg.")
    except TimeoutError as error:
        logger.error(f"TimeoutError: {error}")
        raise HTTPException(status_code=504, detail="Gutenberg timed out.")
    except Exception as error:
        logger.error(f"Unexpected error: {error}")
        raise HTTPException(status_code=500, detail="Internal server error.")
