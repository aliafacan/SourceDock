import unittest
from types import SimpleNamespace
from unittest.mock import patch

from win.backend.runner import WindowsCommandRunner


class WindowsRunnerTests(unittest.TestCase):
    @patch("win.backend.runner.subprocess.run")
    def test_preserves_utf8_streams_and_disables_shell(self, run):
        run.return_value = SimpleNamespace(returncode=-1978335230, stdout="çıktı", stderr="hata")

        result = WindowsCommandRunner().run(["winget", "list"], timeout=12)

        self.assertEqual(result.returncode, -1978335230)
        self.assertEqual(result.stderr, "hata")
        run.assert_called_once_with(
            ["winget", "list"], capture_output=True, text=True, encoding="utf-8",
            errors="replace", timeout=12, check=False, shell=False,
        )


if __name__ == "__main__":
    unittest.main()
