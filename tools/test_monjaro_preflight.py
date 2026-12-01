import subprocess
import unittest
from monjaro_preflight import probe, select_device

class PreflightTests(unittest.TestCase):
    def test_multiple_devices_requires_selection(self):
        listing = "List of devices attached\na\tdevice\nb\tdevice"
        with self.assertRaises(ValueError):
            select_device(listing)
        self.assertEqual(select_device(listing, "b"), "b")

    def test_unauthorized_target_rejected(self):
        with self.assertRaises(ValueError):
            select_device("a\tunauthorized", "a")

    def test_exact_package_and_feature_matching(self):
        def fake(args):
            if args == ["devices"]:
                return "List of devices attached\nprivate-serial\tdevice"
            cmd = args[3:]
            if cmd == ["pm", "list", "features"]:
                return "feature:android.hardware.wifi.direct\nfeature:android.hardware.bluetooth"
            if cmd == ["pm", "list", "packages"]:
                return "package:com.shihab.diplay.hudtest\npackage:com.lllhys.geeplay"
            if cmd[0] == "getprop":
                return "28" if cmd[1].endswith(".sdk") else ""
            return "1"
        result = probe(fake)
        self.assertTrue(result["features"]["android.hardware.wifi.direct"])
        self.assertFalse(result["features"]["android.hardware.wifi"])
        self.assertFalse(result["packages"]["com.shihab.diplay"])
        self.assertTrue(result["packages"]["com.lllhys.geeplay"])
        self.assertNotIn("private-serial", repr(result))

    def test_failed_queries_are_unknown_not_false(self):
        def fake(args):
            if args == ["devices"]:
                return "a\tdevice"
            raise subprocess.TimeoutExpired("adb", 10)
        result = probe(fake)
        self.assertIsNone(result["features"]["android.hardware.wifi.direct"])
        self.assertIsNone(result["packages"]["com.shihab.diplay"])
        self.assertIsNone(result["properties"]["ro.build.version.sdk"])

if __name__ == "__main__":
    unittest.main()
