import os

from dotenv import load_dotenv

load_dotenv()


class Settings:
    SERVER_URL = os.getenv(
        "SERVER_URL",
        "http://192.168.1.100:8000",
    )

    AGENT_TOKEN = os.getenv("AGENT_TOKEN", "")

    HEARTBEAT_INTERVAL = int(
        os.getenv("HEARTBEAT_INTERVAL", "15")
    )

    REQUEST_TIMEOUT = 5


settings = Settings()