"""Tests for disk_usage_report."""
import unittest
import disk_usage_report as du


class DiskUsageTests(unittest.TestCase):
    def test_format_bytes(self):
        self.assertEqual(du.format_bytes(512), "512 B")
        self.assertEqual(du.format_bytes(2048), "2.0 KB")

    def test_report_current_dir(self):
        r = du.report(".")
        self.assertGreater(r["total"], 0)
        self.assertGreaterEqual(r["percent"], 0)


if __name__ == "__main__":
    unittest.main()
