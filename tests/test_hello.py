import unittest

from hello import greet


class TestGreet(unittest.TestCase):
    def test_default_greeting(self):
        self.assertEqual(greet(), "Hello, world!")

    def test_named_greeting(self):
        self.assertEqual(greet("Mason"), "Hello, Mason!")

    def test_strips_whitespace(self):
        self.assertEqual(greet("  Ada  "), "Hello, Ada!")

    def test_rejects_empty_name(self):
        with self.assertRaises(ValueError):
            greet("   ")


if __name__ == "__main__":
    unittest.main()
