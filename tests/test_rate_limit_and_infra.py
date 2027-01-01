import pathlib
import unittest

from tools.rate_limit import check_sliding_window, validate_runtime_secrets


class FakeRedisSortedSet:
    def __init__(self) -> None:
        self.data: dict[str, dict[str, float]] = {}
        self.ttls: dict[str, int] = {}

    def zremrangebyscore(self, name: str, min_score: float | str, max_score: float | str) -> int:
        bucket = self.data.setdefault(name, {})
        hi = float(max_score)
        to_del = [k for k, v in bucket.items() if v <= hi]
        for k in to_del:
            del bucket[k]
        return len(to_del)

    def zcard(self, name: str) -> int:
        return len(self.data.get(name, {}))

    def zadd(self, name: str, mapping: dict[str, float]) -> int:
        bucket = self.data.setdefault(name, {})
        bucket.update(mapping)
        return len(mapping)

    def expire(self, name: str, time_seconds: int) -> bool:
        self.ttls[name] = time_seconds
        return True


class TestRateLimitAndInfra(unittest.TestCase):
    def test_sliding_window_blocks_and_expires(self) -> None:
        fake = FakeRedisSortedSet()
        r1 = check_sliding_window(fake, "tenant-a", limit=2, window_seconds=10, now=100.0)
        r2 = check_sliding_window(fake, "tenant-a", limit=2, window_seconds=10, now=101.0)
        r3 = check_sliding_window(fake, "tenant-a", limit=2, window_seconds=10, now=102.0)
        r4 = check_sliding_window(fake, "tenant-a", limit=2, window_seconds=10, now=111.0)
        self.assertTrue(r1.allowed)
        self.assertEqual(r1.remaining, 1)
        self.assertTrue(r2.allowed)
        self.assertEqual(r2.remaining, 0)
        self.assertFalse(r3.allowed)
        self.assertEqual(r3.retry_after_seconds, 10)
        self.assertTrue(r4.allowed)

    def test_invalid_inputs_rejected(self) -> None:
        fake = FakeRedisSortedSet()
        with self.assertRaises(ValueError):
            check_sliding_window(fake, "", limit=2, window_seconds=10)
        with self.assertRaises(ValueError):
            check_sliding_window(fake, "t", limit=0, window_seconds=10)
        with self.assertRaises(ValueError):
            check_sliding_window(fake, "t", limit=2, window_seconds=0)

    def test_runtime_secret_fails_closed(self) -> None:
        with self.assertRaises(RuntimeError):
            validate_runtime_secrets(None)
        with self.assertRaises(RuntimeError):
            validate_runtime_secrets("short")
        validate_runtime_secrets("x" * 32)

    def test_infra_artifacts_present_and_hardened(self) -> None:
        root = pathlib.Path(__file__).resolve().parent.parent
        sql = (root / "migrations" / "001_gdpr_consent_and_audit.sql").read_text(encoding="utf-8")
        self.assertIn("consent_records", sql)
        self.assertIn("dsr_requests", sql)
        self.assertIn("audit_logs", sql)
        self.assertIn("sla_days IN (30, 60)", sql)

        env_lines = [
            ln.strip()
            for ln in (root / ".env.example").read_text(encoding="utf-8").splitlines()
            if ln.strip() and not ln.strip().startswith("#")
        ]
        for ln in env_lines:
            key, val = ln.split("=", 1)
            if any(tok in key for tok in ("SECRET", "PASSWORD", "URL", "ORIGINS", "EMAIL")):
                self.assertEqual(val, "", f"{key} must be empty in .env.example")

        dockerfile = (root / "Dockerfile").read_text(encoding="utf-8")
        self.assertIn("USER appuser", dockerfile)
        self.assertTrue((root / "loadtest" / "k6_smoke.js").exists())


if __name__ == "__main__":
    unittest.main()
