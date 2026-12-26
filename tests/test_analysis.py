import unittest
from analyze import ROOT, load, relative_change
class TestAnalysis(unittest.TestCase):
    def test_reported_values(self):
        data = load(ROOT/'data/strain_bandgap.csv')
        self.assertEqual(len(data), 7)
        self.assertEqual(dict(data)[0], 1.2465)
        self.assertAlmostEqual(relative_change(data, 3), -34.44, places=1)
        self.assertTrue(all(b[1] < a[1] for a,b in zip(data,data[1:])))
