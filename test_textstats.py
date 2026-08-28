import unittest

import textstats


class TestCountLines(unittest.TestCase):
    def test_single_line(self):
        self.assertEqual(textstats.count_lines("hello"), 1)

    def test_multiple_lines(self):
        self.assertEqual(textstats.count_lines("a\nb\nc"), 3)


class TestCountWords(unittest.TestCase):
    def test_simple_sentence(self):
        self.assertEqual(textstats.count_words("the quick brown fox"), 4)

    def test_collapses_extra_whitespace(self):
        self.assertEqual(textstats.count_words("a   b\t\tc"), 3)


class TestCountChars(unittest.TestCase):
    def test_with_whitespace(self):
        self.assertEqual(textstats.count_chars("a b"), 3)

    def test_without_whitespace(self):
        self.assertEqual(textstats.count_chars("a b", include_whitespace=False), 2)


class TestSummarize(unittest.TestCase):
    def test_returns_all_keys(self):
        result = textstats.summarize("hello world")
        self.assertEqual(
            sorted(result), ["chars", "chars_no_spaces", "lines", "words"]
        )


if __name__ == "__main__":
    unittest.main()
