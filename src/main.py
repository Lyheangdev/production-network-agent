import logging
import signal

from src.agent import NetworkAgent


def main():

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
    )

    agent = NetworkAgent()

    signal.signal(
        signal.SIGINT,
        lambda *_: agent.stop(),
    )

    if hasattr(signal, "SIGTERM"):
        signal.signal(
            signal.SIGTERM,
            lambda *_: agent.stop(),
        )

    agent.run()


if __name__ == "__main__":
    main()
