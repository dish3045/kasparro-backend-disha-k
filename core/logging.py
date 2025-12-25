import logging
import json

logging.basicConfig(level=logging.INFO)

class JsonFormatter(logging.Formatter):
    def format(self, record):
        return json.dumps({
            "level": record.levelname,
            "message": record.getMessage()
        })

handler = logging.StreamHandler()
handler.setFormatter(JsonFormatter())

logger = logging.getLogger("etl")
logger.addHandler(handler)
