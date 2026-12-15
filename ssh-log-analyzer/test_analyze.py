import unittest
from analyze import analyze

class AnalyzerTests(unittest.TestCase):
    def test_threshold(self):
        line="sshd: Failed password for invalid user demo from 192.0.2.10 port 1234 ssh2"
        result=analyze([line]*5+["unrelated"],5)
        self.assertEqual(result["failed_attempts"],5)
        self.assertEqual(result["alerts"],[{"source":"192.0.2.10","attempts":5}])

if __name__=="__main__":
    unittest.main()
