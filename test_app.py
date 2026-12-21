import unittest
import app


class TestCases(unittest.TestCase):
    def test_case_1(self):
        self.assertTrue(app.active(1,1,7,[]))

    def test_case_2(self):
        self.assertTrue(not app.active(7,1,7,[]))

    def test_case_3(self):
        self.assertTrue(not app.active(4,1,7,[(3,5)]*2))

    def test_case_4(self):
        self.assertTrue(app.active(5,1,7,[(3,5)]))

    def test_rejection(self):
        with self.assertRaises(ValueError):
            app.active(1,1,1,[])
