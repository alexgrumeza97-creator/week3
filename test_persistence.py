import unittest
from unittest.mock import patch

from persistence import SaveManager


class TestSaveManager(unittest.TestCase):

    @patch("builtins.print")
    def test_save_user(self, mock_print):

        manager = SaveManager()

        manager.save_user("alice", "alice@example.com")

        mock_print.assert_called_once_with(
            "Saving alice with alice@example.com to REAL_DATABASE_CONNECTION"
        )


if __name__ == "__main__":
    unittest.main()