import tempfile
import unittest
from pathlib import Path
from monitor import snapshot, compare

class MonitorTests(unittest.TestCase):
    def test_changes(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)
            (p/"changed").write_text("before")
            (p/"removed").write_text("old")
            old=snapshot(p)
            (p/"changed").write_text("after")
            (p/"removed").unlink()
            (p/"new").write_text("new")
            self.assertEqual(compare(old,snapshot(p)),{"added":["new"],"deleted":["removed"],"modified":["changed"]})

if __name__=="__main__":
    unittest.main()
