import logging, os, json, sys

def setup_logging():
    """Configures JSON logs for production / simple for dev"""
    handler = logging.StreamHandler(sys.stdout)
    env = os.getenv("ENV", "local")

    if env == "production":
        fmt = json.dumps({
            "level": "%(levelname)s",
            "name": "%(name)s",
            "msg": "%(message)s"
        })
        logging.basicConfig(level=logging.INFO, format=fmt, handlers=[handler])
    else:
        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
            handlers=[handler],
        )