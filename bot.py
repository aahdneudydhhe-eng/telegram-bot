"""A minimal Telegram bot that replies «سلام» to /start."""

import json
import logging
import os
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

LOG = logging.getLogger(__name__)


class TelegramBot:
    def __init__(self, token: str) -> None:
        self.api_url = f"https://api.telegram.org/bot{token}"

    def call(self, method: str, **params):
        body = urlencode(params).encode()
        request = Request(f"{self.api_url}/{method}", data=body)
        with urlopen(request, timeout=65) as response:
            result = json.load(response)
        if not result.get("ok"):
            raise RuntimeError(result.get("description", "Telegram API error"))
        return result["result"]

    def handle_update(self, update: dict) -> None:
        message = update.get("message") or {}
        text = message.get("text", "").split("@", 1)[0].strip()
        chat_id = message.get("chat", {}).get("id")
        command = text.split(maxsplit=1)[0] if text else ""
        if chat_id is not None and command == "/start":
            self.call("sendMessage", chat_id=chat_id, text="سلام")

    def run(self) -> None:
        offset = 0
        LOG.info("Bot started")
        while True:
            try:
                updates = self.call("getUpdates", offset=offset, timeout=50)
                for update in updates:
                    offset = update["update_id"] + 1
                    self.handle_update(update)
            except (HTTPError, URLError, TimeoutError, RuntimeError) as error:
                LOG.warning("Telegram request failed: %s", error)
                time.sleep(5)
            except Exception:
                LOG.exception("Unexpected error")
                time.sleep(5)


def main() -> None:
    logging.basicConfig(
        level=os.getenv("LOG_LEVEL", "INFO"),
        format="%(asctime)s %(levelname)s %(message)s",
    )
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        raise SystemExit("TELEGRAM_BOT_TOKEN environment variable is required")
    TelegramBot(token).run()


if __name__ == "__main__":
    main()
