"""Tests for env_config_loader."""
import unittest
import env_config_loader as ec


class EnvLoaderTests(unittest.TestCase):
    def test_parse_and_interpolate(self):
        cfg = ec.parse_env("# comment\nHOST=localhost\nPORT=8080\nURL=http://${HOST}:${PORT}\n",
                           environ={})
        self.assertEqual(cfg["URL"], "http://localhost:8080")
        self.assertEqual(ec.get_typed(cfg, "PORT", int), 8080)
        self.assertEqual(ec.get_typed(cfg, "MISSING", int, 42), 42)

    def test_quoted_values(self):
        cfg = ec.parse_env("MSG='hello world' # note\n", environ={})
        self.assertEqual(cfg["MSG"], "hello world")


if __name__ == "__main__":
    unittest.main()
