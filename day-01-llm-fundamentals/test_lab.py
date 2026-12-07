import unittest
from lab import build_payload, validate_output, offline_response


class LabTests(unittest.TestCase):
    def test_roles_and_input(self):
        for case in ("baseline", "candidate"):
            payload = build_payload(case, "ticket", "model")
            self.assertEqual(payload["model"], "model")
            self.assertEqual([m["role"] for m in payload["messages"]], ["system", "user"])
            self.assertEqual(payload["messages"][1]["content"], "ticket")
            self.assertGreater(payload["max_completion_tokens"], 0)

    def test_valid_json(self):
        self.assertEqual(validate_output('{"category":"billing","reason":"Duplicate charge"}'), (True, "billing"))

    def test_rejects_wrong_schema(self):
        for output in ("hello", "[]", '{"category":"unknown","reason":"x"}',
                       '{"category":"billing","reason":""}', '{"category":"billing"}',
                       '{"category":"billing","reason":"x","extra":1}'):
            self.assertEqual(validate_output(output), (False, None))

    def test_offline_fixture_no_usage(self):
        response = offline_response({"response_format": {"type": "json_object"}}, "technical")
        self.assertNotIn("usage", response)
        self.assertEqual(validate_output(response["choices"][0]["message"]["content"]), (True, "technical"))


if __name__ == "__main__":
    unittest.main()
