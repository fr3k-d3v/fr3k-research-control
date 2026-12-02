"""Local-first evidence ledger for approved public research snapshots.

No network, provider credentials, scheduler, or authority delegation. Ingestion
is explicit. Run "python evidence_store.py --self-test" for offline acceptance.
"""
import argparse
import hashlib
import json
import pathlib
import sqlite3
import tempfile
import unittest
from datetime import datetime, timezone
from urllib.parse import urlsplit, urlunsplit

MAX_BYTES = 2_000_000

def source_id(url, allow):
    p = urlsplit(url)
    if (p.scheme != "https" or p.hostname not in allow or p.username is not None
            or p.password is not None or p.port not in (None, 443)):
        raise ValueError("unapproved public source")
    return urlunsplit(("https", p.hostname, p.path or "/", p.query, ""))

class Store:
    def __init__(self, path):
        self.db = sqlite3.connect(path, timeout=10, isolation_level=None)
        self.db.execute("PRAGMA foreign_keys=ON")
        self.db.executescript("""
            CREATE TABLE IF NOT EXISTS blobs (
                digest TEXT PRIMARY KEY, raw BLOB NOT NULL
            );
            CREATE TABLE IF NOT EXISTS observations (
                seq INTEGER PRIMARY KEY, source TEXT NOT NULL,
                observed_at TEXT NOT NULL, digest TEXT NOT NULL REFERENCES blobs(digest),
                state TEXT NOT NULL CHECK(state IN ('BASELINE','UNCHANGED','CHANGED')),
                UNIQUE(source, observed_at)
            );
            CREATE INDEX IF NOT EXISTS source_seq ON observations(source,seq);
        """)

    def ingest(self, url, raw, timestamp, allow):
        source = source_id(url, allow)
        if not isinstance(raw, bytes) or len(raw) > MAX_BYTES:
            raise ValueError("invalid or oversized payload")
        t = datetime.fromisoformat(timestamp)
        if t.tzinfo is None:
            raise ValueError("timestamp needs timezone")
        t = t.astimezone(timezone.utc).isoformat(timespec="microseconds")
        digest = hashlib.sha256(raw).hexdigest()
        db = self.db
        db.execute("BEGIN IMMEDIATE")
        try:
            old = db.execute("SELECT observed_at,digest,state,seq FROM observations WHERE source=? ORDER BY seq DESC LIMIT 1",(source,)).fetchone()
            exact = db.execute("SELECT digest,state,seq FROM observations WHERE source=? AND observed_at=?",(source,t)).fetchone()
            if exact:
                if exact[0] != digest:
                    raise ValueError("conflicting observation identity")
                db.commit()
                return {"state":exact[1],"seq":exact[2],"digest":digest,"replay":True}
            if old and t < old[0]:
                raise ValueError("stale observation")
            state = "BASELINE" if old is None else ("UNCHANGED" if old[1] == digest else "CHANGED")
            db.execute("INSERT OR IGNORE INTO blobs(digest,raw) VALUES (?,?)",(digest,raw))
            cursor = db.execute("INSERT INTO observations(source,observed_at,digest,state) VALUES (?,?,?,?)",(source,t,digest,state))
            db.commit()
            return {"state":state,"seq":cursor.lastrowid,"digest":digest,"replay":False}
        except BaseException:
            db.rollback()
            raise

    def verify(self, digest):
        row = self.db.execute("SELECT raw FROM blobs WHERE digest=?",(digest,)).fetchone()
        return bool(row and hashlib.sha256(row[0]).hexdigest() == digest)

    def close(self):
        self.db.close()

class Tests(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.path = pathlib.Path(self.d.name)/"evidence.sqlite"
        self.s = Store(self.path)
        self.url = "https://example.org/page"
        self.allow = {"example.org"}
    def tearDown(self):
        self.s.close()
        self.d.cleanup()
    def put(self, raw=b"a", day=1, url=None):
        return self.s.ingest(url or self.url,raw,f"2026-12-{day:02d}T00:00:00+00:00",self.allow)
    def test_persistence_and_replay(self):
        a=self.put()
        self.s.close()
        self.s=Store(self.path)
        self.assertTrue(self.s.verify(a["digest"]))
        b=self.put()
        self.assertTrue(b["replay"])
        self.assertEqual(a["seq"],b["seq"])
    def test_transitions(self):
        self.assertEqual(self.put()["state"],"BASELINE")
        self.assertEqual(self.put(day=2)["state"],"UNCHANGED")
        self.assertEqual(self.put(b"b",3)["state"],"CHANGED")
        self.assertEqual(self.put(b"a",4)["state"],"CHANGED")
        self.assertEqual(self.s.db.execute("SELECT count(*) FROM blobs").fetchone()[0],2)
    def test_stale_and_conflict(self):
        self.put(day=2)
        with self.assertRaises(ValueError): self.put(day=1)
        with self.assertRaises(ValueError): self.put(b"b",2)
        self.assertEqual(self.s.db.execute("SELECT count(*) FROM observations").fetchone()[0],1)
    def test_url_and_budget(self):
        for url in ("http://example.org","https://example.org.evil.invalid","https://user@example.org","https://example.org:444"):
            with self.assertRaises(ValueError): self.put(url=url)
        with self.assertRaises(ValueError): self.put(b"a"*(MAX_BYTES+1))
    def test_integrity(self):
        a=self.put()
        self.s.db.execute("UPDATE blobs SET raw=? WHERE digest=?",(b"tampered",a["digest"]))
        self.assertFalse(self.s.verify(a["digest"]))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--self-test",action="store_true")
    p.add_argument("--db")
    p.add_argument("--source")
    p.add_argument("--allow-host",action="append",default=[])
    p.add_argument("--observed-at")
    p.add_argument("--input")
    args=p.parse_args()
    if args.self_test:
        return 0 if unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Tests)).wasSuccessful() else 1
    if not all((args.db,args.source,args.allow_host,args.observed_at,args.input)):
        p.error("db, source, allow-host, observed-at and input required")
    with open(args.input,"rb") as f:
        raw=f.read(MAX_BYTES+1)
    s=Store(args.db)
    try:
        print(json.dumps(s.ingest(args.source,raw,args.observed_at,set(args.allow_host))))
    finally:
        s.close()
    return 0

if __name__=="__main__":
    raise SystemExit(main())
