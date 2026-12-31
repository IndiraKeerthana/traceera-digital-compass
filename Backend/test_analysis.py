import json
import os
import unittest
from unittest.mock import patch

from fastapi import HTTPException

from main import analyze, run_sherlock


class AnalysisTests(unittest.TestCase):
    def test_reject_invalid_username_without_external_requests(self):
        with patch("main.run_sherlock") as sherlock, patch("main.check_common_platforms") as platforms, patch("main.check_github") as github:
            for username in ("", "../escape", "--help", "https://example.com", None, 10):
                with self.subTest(username=username):
                    with self.assertRaises(HTTPException) as error:
                        analyze({"username": username})
                    self.assertEqual(error.exception.status_code, 400)
            sherlock.assert_not_called()
            platforms.assert_not_called()
            github.assert_not_called()

    def test_valid_username_with_mocked_sources(self):
        with patch("main.run_sherlock", return_value=["Example"]), patch("main.check_common_platforms", return_value=[]), patch("main.check_github", return_value={"exists": False}):
            result = analyze({"username": "test_user"})
        self.assertEqual(result["username"], "test_user")
        self.assertEqual(result["risk_score"], 15)
        self.assertFalse(any(result["exposure"].values()))

    def test_sherlock_output_uses_temporary_file(self):
        written_paths = []

        def fake_run(args, **kwargs):
            self.assertEqual(args[-3], "test_user")
            output_path = args[-1]
            self.assertEqual(os.path.basename(output_path), "results.json")
            written_paths.append(output_path)
            with open(output_path, "w", encoding="utf-8") as handle:
                json.dump({"Example": {"status": "claimed"}, "Missing": {"status": "available"}}, handle)

        with patch("main.subprocess.run", side_effect=fake_run):
            self.assertEqual(run_sherlock("test_user"), ["Example"])
        self.assertEqual(len(written_paths), 1)
        self.assertFalse(os.path.exists(written_paths[0]))


if __name__ == "__main__":
    unittest.main()
