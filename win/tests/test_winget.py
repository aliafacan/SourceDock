import unittest
from types import SimpleNamespace

from sourcedock.core.errors import BackendError
from win.backend.winget import WingetProvider, parse_package_output, parse_search_output

SEARCH = """Name                 Id                         Version Source
---------------------------------------------------------------
PowerToys             Microsoft.PowerToys        0.95.0  winget
Visual Studio Code    Microsoft.VisualStudioCode 1.100.0 winget
"""
LIST = """Name             Id                    Version Source
---------------------------------------------------------
PowerToys         Microsoft.PowerToys     0.94.0  winget
"""
UPDATES = """Name             Id                    Version Available Source
---------------------------------------------------------------------
PowerToys         Microsoft.PowerToys     0.94.0  0.95.0    winget
"""


class FakeRunner:
    def __init__(self, available=True, outputs=None):
        self.available = available
        self.outputs = outputs or {}
        self.commands = []
        self.result = None

    def command_exists(self, command):
        return command == "winget" and self.available

    def run(self, command, timeout=30):
        self.commands.append(command)
        if self.result is not None:
            return self.result
        return SimpleNamespace(returncode=0, stdout=self.outputs.get(tuple(command), ""), stderr="")


class WingetTests(unittest.TestCase):
    def test_utf8_table_parsers(self):
        self.assertEqual(parse_search_output(SEARCH.encode("utf-8"))[0].app_id, "Microsoft.PowerToys")
        package = parse_package_output(LIST, UPDATES)[0]
        self.assertTrue(package.update_available)
        self.assertEqual(package.new_version, "0.95.0")

    def test_missing_winget_is_safe_until_operation(self):
        provider = WingetProvider(FakeRunner(available=False))
        self.assertFalse(provider.is_available())
        with self.assertRaisesRegex(BackendError, "winget bulunamadı"):
            provider.list_all_packages()

    def test_commands_are_non_shell_and_validate_ids(self):
        runner = FakeRunner()
        provider = WingetProvider(runner)
        provider.install("Microsoft.PowerToys")
        self.assertEqual(runner.commands[-1][0:4], ["winget", "install", "--id", "Microsoft.PowerToys"])
        with self.assertRaises(BackendError):
            provider.install("--source=evil")

    def test_signed_windows_exit_code_and_stderr_are_preserved(self):
        runner = FakeRunner()
        runner.result = SimpleNamespace(
            returncode=-1978335230,
            stdout="stdout-detail",
            stderr="winget stderr detail",
        )
        provider = WingetProvider(runner)
        with self.assertRaisesRegex(BackendError, r"-1978335230 \(0x8A150002\)") as caught:
            provider.search_store("PowerToys")
        self.assertIn("winget stderr detail", str(caught.exception))
        self.assertNotIn("stdout-detail", str(caught.exception))


if __name__ == "__main__":
    unittest.main()
