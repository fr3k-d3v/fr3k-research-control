import unittest
from specops.delegation import propose_brief

class DelegationTests(unittest.TestCase):
    def setUp(self):
        self.task = dict(version=1, task_id="T1", spec_id="S1", dependencies=[],
                         requirements={"R1":"source"}, authority="OBSERVE", capability="source.read",
                         timeout_s=30, attempt_limit=2, idempotency_key="key1")
        self.roles = dict(orchestrator_id="orchestrator", advisor_id="advisor",
                          verifier_id="reviewer", catalog_sha256="a"*64)
        self.worker = dict(worker_id="worker", capabilities=["source.read"],
                           authority_modes=["OBSERVE"], available=True)
    def run_proposal(self, items=None):
        return propose_brief(self.task, [self.worker] if items is None else items, **self.roles)
    def test_no_authority(self):
        r = self.run_proposal()
        self.assertEqual(r["state"], "REVIEW_REQUIRED")
        for k in ("dispatch_authorized","promotion_authorized","catalog_authenticated"):
            self.assertIs(r[k], False)
        self.assertEqual(r["brief"]["requirements"], self.task["requirements"])
    def test_worker_verifier_separation(self):
        self.worker["worker_id"]="reviewer"
        self.assertEqual(self.run_proposal()["state"],"BLOCKED")
    def test_role_collision(self):
        self.roles["advisor_id"]="reviewer"
        with self.assertRaises(ValueError): self.run_proposal()
    def test_capability_missing(self):
        self.worker["capabilities"]=["other"]
        self.assertEqual(self.run_proposal()["state"],"BLOCKED")
    def test_exact_authority(self):
        self.task["authority"]="PHYSICAL"
        self.assertEqual(self.run_proposal()["state"],"BLOCKED")
    def test_unavailable(self):
        self.worker["available"]=False
        self.assertEqual(self.run_proposal()["state"],"BLOCKED")
    def test_deterministic(self):
        second=dict(self.worker,worker_id="another")
        self.assertEqual(self.run_proposal([self.worker,second]),self.run_proposal([second,self.worker]))
    def test_duplicate(self):
        with self.assertRaises(ValueError): self.run_proposal([self.worker,self.worker])
    def test_bad_catalog(self):
        self.roles["catalog_sha256"]="invalid"
        with self.assertRaises(ValueError): self.run_proposal()
    def test_unknown_fields(self):
        self.worker["token"]="invalid"
        with self.assertRaises(ValueError): self.run_proposal()
    def test_task_drift(self):
        a=self.run_proposal()["brief_sha256"]
        self.task["timeout_s"]=31
        self.assertNotEqual(a,self.run_proposal()["brief_sha256"])
    def test_boolean_availability(self):
        self.worker["available"]=1
        with self.assertRaises(ValueError): self.run_proposal()

if __name__ == "__main__":
    unittest.main()
