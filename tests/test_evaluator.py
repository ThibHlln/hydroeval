import unittest
import doctest

import numpy as np

import hydroeval


class TestEvaluator(unittest.TestCase):
    def test_pbias_unsigned_flows(self):
        obs = np.array([1, 2, 3], dtype=np.uint8)
        sim = np.array([[2, 0], [3, 1], [4, 2]], dtype=np.uint8)
        result = hydroeval.evaluator(hydroeval.pbias, sim, obs)
        np.testing.assert_allclose(result, [-50., 50.])

    def test_zero_epsilon(self):
        sim = np.array([1., 2., 3.])
        obs = sim + 1
        for name, func in [('log', np.log), ('inv', np.reciprocal)]:
            with self.subTest(transform=name):
                result = hydroeval.evaluator(
                    hydroeval.rmse, sim, obs, transform=name, epsilon=0.
                )
                expected = np.sqrt(np.mean((func(sim) - func(obs)) ** 2))
                np.testing.assert_allclose(result, [expected])


if __name__ == '__main__':
    test_loader = unittest.TestLoader()
    test_suite = unittest.TestSuite()

    test_suite.addTests(test_loader.loadTestsFromTestCase(TestEvaluator))
    test_suite.addTests(doctest.DocTestSuite(hydroeval.hydroeval))

    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(test_suite)
