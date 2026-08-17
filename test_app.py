import unittest
from app import Service
class ServiceTests(unittest.TestCase):
    def test_lifecycle_and_duplicate_protection(self):
        s=Service(2); self.assertTrue(s.create("r1","owner",3)); self.assertFalse(s.create("r1","owner",3)); self.assertTrue(s.close("r1")); self.assertFalse(s.close("r1")); self.assertTrue(s.reopen("r1")); self.assertEqual(s.records["r1"].status,"OPEN")
    def test_validation_and_capacity(self):
        s=Service(1); self.assertFalse(s.create("","owner")); self.assertFalse(s.create("r1","",1)); self.assertTrue(s.create("r1","owner")); self.assertFalse(s.create("r2","owner"))
if __name__=="__main__": unittest.main()
