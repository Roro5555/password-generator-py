import string
import unittest

import generator


class GeneratorTests(unittest.TestCase):
    def test_length(self):
        self.assertEqual(len(generator.generate(24)), 24)

    def test_has_every_character_type(self):
        for _ in range(50):
            pw = generator.generate(12)
            self.assertTrue(any(c in string.ascii_lowercase for c in pw))
            self.assertTrue(any(c in string.ascii_uppercase for c in pw))
            self.assertTrue(any(c in string.digits for c in pw))
            self.assertTrue(any(c in generator.SYMBOLS for c in pw))

    def test_no_symbols(self):
        for _ in range(50):
            self.assertTrue(generator.generate(12, symbols=False).isalnum())

    def test_too_short(self):
        with self.assertRaises(ValueError):
            generator.generate(3)

    def test_passwords_differ(self):
        self.assertNotEqual(generator.generate(32), generator.generate(32))


if __name__ == "__main__":
    unittest.main()
