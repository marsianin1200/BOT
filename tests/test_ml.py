import unittest

from titancode.ml import LinearRegression, LogisticRegression, KMeans


class TestLinearRegression(unittest.TestCase):
    def test_linear_regression_fit(self):
        # y = 2x + 1
        X = [[i] for i in range(10)]
        y = [2 * i + 1 for i in range(10)]
        model = LinearRegression(learning_rate=0.05, iterations=2000)
        model.fit(X, y)
        preds = model.predict([[10], [20]])
        self.assertAlmostEqual(preds[0], 21, delta=0.5)
        self.assertAlmostEqual(preds[1], 41, delta=1.0)


class TestLogisticRegression(unittest.TestCase):
    def test_logistic_regression(self):
        # OR function
        X = [[0, 0], [0, 1], [1, 0], [1, 1]]
        y = [0, 1, 1, 1]
        model = LogisticRegression(learning_rate=0.2, iterations=3000)
        model.fit(X, y)
        preds = model.predict(X)
        self.assertEqual(preds, y)


class TestKMeans(unittest.TestCase):
    def test_kmeans(self):
        X = [[0.0], [0.1], [0.2], [5.0], [5.1], [5.2]]
        model = KMeans(n_clusters=2, max_iter=100)
        model.fit(X)
        labels = model.predict(X)
        # Two clusters should exist; verify consistency
        first_cluster = labels[0]
        second_cluster = labels[-1]
        self.assertTrue(all(l == first_cluster for l in labels[:3]))
        self.assertTrue(all(l == second_cluster for l in labels[3:]))


if __name__ == "__main__":
    unittest.main()