import unittest

from web.app import render_compliance_dashboard


class TestClaraVeilWebUi(unittest.TestCase):
    def test_status_healthy_and_action_required(self) -> None:
        ok_html = render_compliance_dashboard(0, 2, 10, 0)
        self.assertIn("HEALTHY", ok_html)
        warn_html = render_compliance_dashboard(1, 2, 10, 0)
        self.assertIn("ACTION REQUIRED", warn_html)
        with self.assertRaises(ValueError):
            render_compliance_dashboard(-1, 0, 0, 0)


if __name__ == "__main__":
    unittest.main()
