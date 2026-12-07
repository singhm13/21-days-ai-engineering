import json
import unittest
from unittest.mock import patch, MagicMock
from shared.llm_client import ask


class TestClient(unittest.TestCase):
    def test_offline_never_calls_network(self):
        with patch("shared.llm_client.urlopen") as network:
            answer, tokens = ask("teacher", "question", offline=True)
            self.assertIn("OFFLINE FIXTURE", answer)
            self.assertIsNone(tokens)
            network.assert_not_called()

    def test_missing_key(self):
        with patch("shared.llm_client.config", return_value=("", "test")):
            with self.assertRaisesRegex(RuntimeError, "Missing API key"):
                ask("teacher", "question")

    def test_mock_live_request(self):
        response = MagicMock()
        response.__enter__.return_value = response
        response.read.return_value = json.dumps({"choices": [{"message": {"content": "Hello"}}], "usage": {"total_tokens": 18}})
        with patch("shared.llm_client.config", return_value=("fake-test-key", "test-model")), patch("shared.llm_client.urlopen", return_value=response) as network:
            answer, tokens = ask("teacher", "question")
            self.assertEqual((answer, tokens), ("Hello", 18))
            payload = json.loads(network.call_args.args[0].data)
            self.assertEqual(payload["messages"][1]["content"], "question")


if __name__ == "__main__":
    unittest.main()
