import unittest
from specops.panel import reconcile_panel

class PanelTests(unittest.TestCase):
    def setUp(self):
        self.sha = "a"*64
        self.a = dict(reviewer_id="a", artifact_sha256=self.sha,
                      findings=[dict(finding_id="defect", evidence_sha256="b"*64)])
        self.b = dict(reviewer_id="b", artifact_sha256=self.sha, findings=[])
    def review(self, items):
        return reconcile_panel(self.sha, "worker", ["a", "b"], items)
    def test_minority_finding_preserved(self):
        r = self.review([self.a,self.b])
        self.assertEqual(r["findings"][0]["finding_id"], "defect")
        self.assertFalse(r["promotion_authorized"])
    def test_missing(self):
        self.assertEqual(self.review([self.a])["state"], "INCOMPLETE")
    def test_order_invariant(self):
        self.assertEqual(self.review([self.a,self.b]), self.review([self.b,self.a]))
    def test_drift(self):
        self.b["artifact_sha256"] = "c"*64
        with self.assertRaises(ValueError): self.review([self.a,self.b])
    def test_duplicate(self):
        with self.assertRaises(ValueError): self.review([self.a,self.a])
    def test_no_findings_not_pass(self):
        self.a["findings"] = []
        r = self.review([self.a,self.b])
        self.assertEqual(r["state"], "REVIEW_REQUIRED")
        self.assertFalse(r["evidence_authenticated"])
    def test_self_review(self):
        with self.assertRaises(ValueError): reconcile_panel(self.sha,"a",["a","b"],[])
