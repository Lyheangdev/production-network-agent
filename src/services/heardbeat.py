from datetime import datetime, timezone

import httpx

from src.config import settings
from src.services.network_monitor import NetworkMonitor


class HeartbeatService:
    def __init__(self):
        self.client = httpx.Client(
            timeout=settings.REQUEST_TIMEOUT,
            headers={
                "Authorization": f"Bearer {settings.AGENT_TOKEN}",
                "Content-Type": "application/json",
            },
        )

    def send(self) -> bool:
        network = NetworkMonitor.collect()

        payload = {
            "hostname": network["hostname"],
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "network": network,
        }

        try:
            response = self.client.post(
                f"{settings.SERVER_URL}/network-report",
                json=payload,
            )

            response.raise_for_status()

            print(f"[SUCCESS] Heartbeat sent: {payload['hostname']}")
            return True

        except httpx.HTTPError as error:
            print(f"[ERROR] Heartbeat failed: {error}")
            return False

    def close(self):
        self.client.close()
