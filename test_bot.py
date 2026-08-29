import unittest
from unittest.mock import Mock

from bot import TelegramBot


class TelegramBotTest(unittest.TestCase):
    def setUp(self):
        self.bot = TelegramBot("test-token")
        self.bot.call = Mock()

    def test_start_replies_in_persian(self):
        self.bot.handle_update(
            {"message": {"text": "/start", "chat": {"id": 123}}}
        )
        self.bot.call.assert_called_once_with(
            "sendMessage", chat_id=123, text="سلام"
        )

    def test_other_messages_are_ignored(self):
        self.bot.handle_update(
            {"message": {"text": "hello", "chat": {"id": 123}}}
        )
        self.bot.call.assert_not_called()


if __name__ == "__main__":
    unittest.main()
