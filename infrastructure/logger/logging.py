import logging

logging.basicConfig(
    filename="/var/log/fastapi_app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
