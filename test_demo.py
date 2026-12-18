import unittest

import demo


class TestDemo(unittest.TestCase):
    def test_unsafe_overspends(self):
        self.assertEqual(demo.run(demo.unsafe), (2, -1))

    def test_lock_holds_limit(self):
        self.assertEqual(demo.run(demo.safe), (1, 0))


if __name__ == "__main__":
    unittest.main()
