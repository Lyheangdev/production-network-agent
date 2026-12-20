
import os
import sys
from pathlib import Path

from dotenv import load_dotenv

if getattr(sys, "frozen", False):
    BASE_DIR = Path(sys.executable).resolve().parent
else:
    BASE_DIR = Path(__file__).resolve().parent.parent

ENV_FILE = BASE_DIR / ".env"

load_dotenv(dotenv_path=ENV_FILE, override=False)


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
