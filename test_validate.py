import json,unittest
from pathlib import Path
from validate import permits,validate
class Tests(unittest.TestCase):
    def setUp(self): self.plan=json.loads(Path("config/topology.json").read_text())
    def test_expected_flows(self): self.assertEqual(validate(self.plan),[])
    def test_default_deny(self): self.assertFalse(permits([],"10.1.1.1","10.2.2.2","tcp",443))
    def test_order(self):
        rule=dict(action="deny",source="0.0.0.0/0",destination="0.0.0.0/0",protocol="any")
        self.plan["acl"].insert(0,rule)
        self.assertEqual(len(validate(self.plan)),3)
    def test_overlap(self):
        self.plan["segments"]["conflict"]="10.60.10.128/25"
        self.assertEqual(len(validate(self.plan)),1)
if __name__=="__main__":unittest.main()
