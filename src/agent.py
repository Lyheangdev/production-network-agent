import logging
import time

from src.config import settings
from src.services.heardbeat import HeartbeatService

logger = logging.getLogger("network-agent")


class NetworkAgent:
    def __init__(self):
        self.heartbeat = HeartbeatService()
        self.running = True

    def stop(self):
        self.running = False

    def run(self):

        logger.info("Network Agent started")

        try:
            while self.running:
                started_at = time.monotonic()

                try:
                    self.heartbeat.send()

                except Exception:
                    logger.exception("Unexpected heartbeat error")

                elapsed = time.monotonic() - started_at

                sleep_time = max(
                    0,
                    settings.HEARTBEAT_INTERVAL - elapsed,
                )

                time.sleep(sleep_time)

        finally:
            self.heartbeat.close()
            logger.info("Network Agent stopped")
