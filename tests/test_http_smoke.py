import os
import shutil
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import http_smoke
from scripts.http_smoke import (CASES, HOST, base_url, check, curl_command, curl_name,
                                encode, run, start_server, urllib_call)


class HttpSmokeTests(unittest.TestCase):
    def test_fixed_cases(self):
        self.assertEqual([(c[0], c[1], c[2]) for c in CASES],
                         [("GET", "/health", 200), ("HEAD", "/health", 200),
                          ("GET", "/missing", 404)])

    def test_curl_binary_per_platform(self):
        # Windows PowerShell 5.1 aliases curl to Invoke-WebRequest.
        self.assertEqual(curl_name("win32"), "curl.exe")
        self.assertEqual(curl_name("linux"), "curl")
        self.assertEqual(curl_name("darwin"), "curl")

    def test_curl_command_bypasses_proxy_and_bounds_time(self):
        command = curl_command("curl", "http://127.0.0.1:1", CASES[0], Path("body"))
        self.assertIn("--noproxy", command)
        self.assertEqual(command[command.index("--noproxy") + 1], "*")
        self.assertIn("--max-time", command)
        self.assertEqual(command[-1], "http://127.0.0.1:1/health")
        head = curl_command("curl", "http://127.0.0.1:1", CASES[1], Path("body"))
        self.assertIn("--head", head)
        self.assertNotIn("--request", head)

    def test_server_binds_loopback_and_answers_fixed_cases(self):
        server, thread = start_server()
        try:
            url = base_url(server)
            self.assertTrue(url.startswith("http://" + HOST + ":"))
            for case in CASES:
                with self.subTest(case=case[:2]):
                    self.assertEqual(check(case, *urllib_call(url, case)), [])
        finally:
            server.shutdown()
            server.server_close()
            thread.join(10)

    def test_check_reports_each_mismatch(self):
        case = CASES[0]
        self.assertEqual(check(case, 200, "application/json; charset=utf-8", encode({"status": "ok"})), [])
        problems = check(case, 500, "text/html", b"{}")
        self.assertEqual(len(problems), 3)
        self.assertEqual(check(CASES[1], 200, "application/json", b"x"), ["unexpected body for HEAD"])

    def test_missing_curl_fails_when_required(self):
        with patch.object(http_smoke.shutil, "which", return_value=None), \
             patch("builtins.print"):
            with self.assertRaisesRegex(RuntimeError, "not found but required"):
                run(require_curl=True)

    def test_missing_curl_is_reported_unverified(self):
        with patch.object(http_smoke.shutil, "which", return_value=None), \
             patch("builtins.print") as output:
            self.assertEqual(run(require_curl=False), 0)
        lines = [call.args[0] if len(call.args) == 1 else " ".join(map(str, call.args))
                 for call in output.call_args_list]
        self.assertTrue(any("unverified" in line for line in lines))
        self.assertIn("HTTP smoke: 3 cases, 0 failures.", lines)

    @unittest.skipUnless(shutil.which(curl_name()) or os.environ.get("HTTP_SMOKE_REQUIRE_CURL") == "1",
                         "curl not installed on this machine")
    def test_full_smoke_with_curl(self):
        with patch("builtins.print"):
            self.assertEqual(run(require_curl=True), 0)


if __name__ == "__main__":
    unittest.main()
