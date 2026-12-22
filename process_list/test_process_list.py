"""Tests for process_list."""
import unittest
import process_list as pl


class ProcessListTests(unittest.TestCase):
    def test_parse_status(self):
        info = pl.parse_status("Name:\tpython\nState:\tR (running)\nVmRSS:\t1234 kB\n")
        self.assertEqual(info["Name"], "python")
        self.assertEqual(info["VmRSS"], "1234 kB")

    def test_list_processes(self):
        procs = pl.list_processes()
        self.assertTrue(all(p["pid"] > 0 and p["name"] for p in procs))


if __name__ == "__main__":
    unittest.main()
