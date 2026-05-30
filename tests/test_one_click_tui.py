from __future__ import annotations

import sys
import unittest
from pathlib import Path
from unittest.mock import patch


REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

from one_click_tui import App  # noqa: E402


class PackageInstalledTest(unittest.TestCase):
    def test_missing_package_returns_false_instead_of_raising(self) -> None:
        app = App(execute=True, oem_command="set-gpu-preemption")
        app.adb_serial = "device-1"

        with patch.object(app, "capture_run_no_fail", return_value=(1, "")):
            self.assertFalse(app.is_package_installed("me.weishu.kernelsu"))

    def test_installed_package_returns_true(self) -> None:
        app = App(execute=True, oem_command="set-gpu-preemption")
        app.adb_serial = "device-1"

        output = "package:/data/app/~~abc/me.weishu.kernelsu/base.apk"
        with patch.object(app, "capture_run_no_fail", return_value=(0, output)):
            self.assertTrue(app.is_package_installed("me.weishu.kernelsu"))


if __name__ == "__main__":
    unittest.main()
