import unittest
import balance


class TestLab(unittest.TestCase):
    def test_recovery(self):
        samples = list(balance.simulate())
        self.assertGreater(samples[115][1], 1)
        self.assertLess(abs(samples[-1][1]), .01)
