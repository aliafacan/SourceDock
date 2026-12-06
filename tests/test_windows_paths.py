"""Verify that platform storage cannot leak into the installation directory."""

import os
from pathlib import Path
import unittest
from unittest.mock import patch

from sourcedock.core.paths import config_directory, cache_directory


class WindowsPathsTests(unittest.TestCase):
    def test_windows_unicode_roaming_and_local_are_separate(self):
        with patch('sourcedock.core.paths.sys.platform', 'win32'), patch.dict(
            os.environ, {'APPDATA': 'C:/Users/Çağrı/App Data/Roaming',
                         'LOCALAPPDATA': 'C:/Users/Çağrı/App Data/Local'}
        ):
            self.assertEqual(config_directory(), Path('C:/Users/Çağrı/App Data/Roaming/SourceDock'))
            self.assertEqual(cache_directory(), Path('C:/Users/Çağrı/App Data/Local/SourceDock/cache'))

    def test_linux_keeps_historical_settings_and_xdg_cache(self):
        with patch('sourcedock.core.paths.sys.platform', 'linux'), patch.dict(
            os.environ, {'XDG_CACHE_HOME': '/tmp/source-cache'}
        ):
            self.assertEqual(config_directory(), Path.home() / '.config/sourcedock')
            self.assertEqual(cache_directory(), Path('/tmp/source-cache/sourcedock'))
