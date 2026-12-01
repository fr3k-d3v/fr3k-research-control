"""FR3K Practicaly candidate adapter primitives (offline, standard library only).

Reference implementation, not a production authority or third-party integration.
Raw payload storage, authenticated leases and dispatch remain with Fleet.
"""
from dataclasses import dataclass
from datetime import datetime, timezone
from hashlib import sha256
from html.parser import HTMLParser
from urllib.parse import urlsplit, urlunsplit
import json
import unittest


def canonical_url(url, allowed_hosts):
    """Reject credentials, non-HTTPS, unlisted hosts and non-default ports.
    This is an identity check, not an SSRF-safe network client.
    """
    u = urlsplit(url)
    if (u.scheme != "https" or not u.hostname or u.hostname not in allowed_hosts
            or u.username is not None or u.password is not None or
            u.port not in (None, 443) or any(ord(c) < 32 for c in url)):
        raise ValueError("unapproved source")
    return urlunsplit(("https", u.hostname, u.path or "/", u.query, ""))


@dataclass(frozen=True)
class Evidence:
    source: str
    observed_at: str
    sha256: str
    size: int

    @property
    def identity(self):
        return sha256(json.dumps([self.source, self.sha256],
                      separators=(",", ":")).encode()).hexdigest()


def observe(url, raw, timestamp, allowed_hosts, max_bytes=2_000_000):
    if not isinstance(raw, bytes) or len(raw) > max_bytes:
        raise ValueError("payload rejected")
    instant = datetime.fromisoformat(timestamp)
    if instant.tzinfo is None:
        raise ValueError("timezone required")
    return Evidence(canonical_url(url, allowed_hosts),
                    instant.astimezone(timezone.utc).isoformat(),
                    sha256(raw).hexdigest(), len(raw))


def compare(previous, current):
    if current is None:
        return "UNKNOWN"
    if previous is None:
        return "BASELINE"
    if previous.source != current.source:
        raise ValueError("source mismatch")
    if datetime.fromisoformat(current.observed_at) < datetime.fromisoformat(previous.observed_at):
        raise ValueError("stale observation")
    return "UNCHANGED" if previous.sha256 == current.sha256 else "CHANGED"


def deduplicate(records):
    """Deduplicate same source/content, retaining earliest observed evidence."""
    unique = {}
    for record in sorted(records, key=lambda r: r.observed_at):
        unique.setdefault(record.identity, record)
    return list(unique.values())


@dataclass(frozen=True)
class LeaseView:
    """Inputs must already have been verified by the authoritative gateway."""
    job_id: str
    scope: str
    fence: int
    expires_at: int


def authorize_reference(job_id, scope, fence, now, lease, terminal_jobs,
                        auto_scopes=frozenset({"snapshot.compare", "design.audit"})):
    """Pure precheck only. No approval creation or dispatch authority.
    Non-AUTO work must be routed back to the authoritative approval system.
    """
    if not job_id or job_id in terminal_jobs or scope not in auto_scopes:
        return False
    return bool(lease and lease.job_id == job_id and lease.scope == scope
                and isinstance(fence, int) and not isinstance(fence, bool)
                and fence > 0 and lease.fence == fence and now < lease.expires_at)


class DesignAudit(HTMLParser):
    """Small deterministic static check; not a WCAG conformance scanner."""
    def __init__(self):
        super().__init__()
        self.issues = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "img" and "alt" not in a:
            self.issues.append("image_missing_alt")
        if tag == "a" and not a.get("href"):
            self.issues.append("anchor_missing_href")
        if tag == "html" and not a.get("lang"):
            self.issues.append("html_missing_lang")


class ReferenceTests(unittest.TestCase):
    hosts = {"example.org"}
    t = "2026-12-02T00:00:00+00:00"
    def snap(self, raw, t=None, url="https://example.org/page"):
        return observe(url, raw, t or self.t, self.hosts)
    def test_hash_and_fragment(self):
        a = self.snap(b"raw", url="https://example.org/page#fragment")
        self.assertEqual(a.source, "https://example.org/page")
        self.assertEqual(a.sha256, sha256(b"raw").hexdigest())
    def test_disallowed_source(self):
        for url in ("http://example.org", "https://example.org.evil.invalid",
                    "https://user@example.org", "https://example.org:444"):
            with self.subTest(url=url), self.assertRaises(ValueError):
                self.snap(b"x", url=url)
    def test_monitoring(self):
        a, b = self.snap(b"a"), self.snap(b"b")
        self.assertEqual(compare(None, a), "BASELINE")
        self.assertEqual(compare(a, a), "UNCHANGED")
        self.assertEqual(compare(a, b), "CHANGED")
        self.assertEqual(compare(a, None), "UNKNOWN")
    def test_stale_and_cross_source(self):
        a = self.snap(b"a")
        with self.assertRaises(ValueError):
            compare(a, self.snap(b"b", "2026-12-01T00:00:00+00:00"))
        with self.assertRaises(ValueError):
            compare(a, self.snap(b"b", url="https://example.org/other"))
    def test_dedup(self):
        self.assertEqual(len(deduplicate([self.snap(b"x"), self.snap(b"x"),
                                         self.snap(b"y")])), 2)
    def test_budget_and_timestamp(self):
        with self.assertRaises(ValueError):
            observe("https://example.org", b"xx", self.t, self.hosts, 1)
        with self.assertRaises(ValueError):
            self.snap(b"x", "2026-12-02T00:00:00")
    def test_lease(self):
        l = LeaseView("j", "snapshot.compare", 3, 100)
        check = authorize_reference
        self.assertTrue(check("j", "snapshot.compare", 3, 99, l, set()))
        self.assertFalse(check("j", "snapshot.compare", 3, 100, l, set()))
        self.assertFalse(check("j", "snapshot.compare", 2, 99, l, set()))
        self.assertFalse(check("j", "snapshot.compare", 3, 99, l, {"j"}))
        self.assertFalse(check("j", "hardware.write", 3, 99, l, set()))
        self.assertFalse(check("j", "snapshot.compare", 3, 99, None, set()))
    def test_design(self):
        audit = DesignAudit()
        audit.feed('<html><img src="x"><a>link</a></html>')
        self.assertEqual(audit.issues, ["html_missing_lang", "image_missing_alt", "anchor_missing_href"])
        clean = DesignAudit()
        clean.feed('<html lang="en"><img src="x" alt=""><a href="/">link</a></html>')
        self.assertEqual(clean.issues, [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
