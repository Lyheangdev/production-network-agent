import socket
from typing import Any

import psutil


class NetworkMonitor:
    @staticmethod
    def get_interfaces() -> list[dict[str, Any]]:
        addresses = psutil.net_if_addrs()
        statistics = psutil.net_if_stats()

        interfaces = []

        for name, stats in statistics.items():
            if name not in addresses:
                continue

            name_lower = name.lower()

            # Ignore loopback adapters.
            if "loopback" in name_lower:
                continue

            ip_address = None
            mac_address = None

            for address in addresses[name]:
                if address.family == socket.AF_INET:
                    if not address.address.startswith("127."):
                        ip_address = address.address

                elif address.family == psutil.AF_LINK:
                    mac_address = address.address

            # Classify network interface.
            if any(
                keyword in name_lower
                for keyword in ("wi-fi", "wifi", "wireless", "wlan")
            ):
                connection_type = "wifi"

            elif any(keyword in name_lower for keyword in ("ethernet", "eth", "lan")):
                connection_type = "ethernet"

            else:
                connection_type = "unknown"

            interfaces.append(
                {
                    "name": name,
                    "type": connection_type,
                    "is_up": stats.isup,
                    "connected": bool(stats.isup and ip_address),
                    "ip_address": ip_address,
                    "mac_address": mac_address,
                    "speed_mbps": stats.speed,
                }
            )

        return interfaces

    @classmethod
    def collect(cls) -> dict[str, Any]:
        
        interfaces = cls.get_interfaces()

        active_interfaces = [
            interface for interface in interfaces if interface["connected"]
        ]

        return {
            "hostname": socket.gethostname(),
            "connected": bool(active_interfaces),
            "interfaces": interfaces,
        }
