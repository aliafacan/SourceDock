"""Focused regressions for the 2.1.0 release contract."""

import unittest
from unittest.mock import MagicMock, patch

from sourcedock.backend.snap import SnapProvider
from sourcedock.preferences import AppPreferences


class TestRelease210(unittest.TestCase):
    def test_snap_dates_use_local_change_journal_not_snap_file_times(self):
        runner = MagicMock()
        runner.run.return_value = MagicMock(
            returncode=0,
            stdout=(
                "ID Status Spawn Ready Summary\n"
                "12 Done 2026-12-03 21:15:00 +0300 2026-12-03 21:16:00 +0300 Refresh 'spotify' snap\n"
                "13 Done 2026-12-05 08:00:00 +0300 2026-12-05 08:01:00 +0300 Refresh 'wordcraft' snap\n"
                "14 Done 2026-12-04 08:00:00 +0300 2026-12-04 08:01:00 +0300 Install 'wordcraft' snap\n"
            ),
        )
        provider = SnapProvider(runner, MagicMock())
        dates = provider._snap_change_dates({"spotify", "wordcraft"})
        self.assertEqual(dates["spotify"]["refresh"], "2026-12-03")
        self.assertEqual(dates["wordcraft"]["refresh"], "2026-12-05")
        self.assertEqual(dates["wordcraft"]["install"], "2026-12-04")
        self.assertEqual(provider._get_snap_size_and_dates("spotify", dates["spotify"])[1:], ("", "2026-12-03"))

    def test_snap_dates_accept_localized_snapd_summaries(self):
        runner = MagicMock()
        runner.run.return_value = MagicMock(
            returncode=0,
            stdout=(
                "ID Status Spawn Ready Summary\n"
                "21 Done 2026-12-05T14:55:00+03:00 2026-12-05T14:55:09+03:00 "
                '"wordcraft" snap\'ini yükle.\n'
            ),
        )
        dates = SnapProvider(runner, MagicMock())._snap_change_dates({"wordcraft"})
        self.assertEqual(dates, {"wordcraft": {"install": "2026-12-05"}})

    def test_snapd_local_api_supplies_current_revision_dates_in_one_request(self):
        runner = MagicMock()
        provider = SnapProvider(runner, MagicMock())
        connection = MagicMock()
        response = MagicMock(status=200)
        response.read.return_value = (
            b'{"result":[{"name":"spotify","install-date":"2026-12-03T21:15:40+03:00"},'
            b'{"name":"wordcraft","install-date":"2026-12-05T14:55:06+03:00"}]}'
        )
        connection.getresponse.return_value = response
        fake_socket = MagicMock()
        with patch("sourcedock.backend.snap.http.client.HTTPConnection", return_value=connection), patch(
            "sourcedock.backend.snap.socket.socket", return_value=fake_socket
        ):
            dates = provider._snapd_local_dates({"spotify", "wordcraft"})
        connection.request.assert_called_once_with("GET", "/v2/snaps")
        self.assertEqual(dates["spotify"]["refresh"], "2026-12-03")
        self.assertEqual(dates["wordcraft"]["install"], "2026-12-05")

    def test_new_preferences_default_to_empty_column_widths(self):
        preferences = AppPreferences("tr", "dark")
        self.assertIsNone(preferences.installed_column_widths)


if __name__ == "__main__":
    unittest.main()
