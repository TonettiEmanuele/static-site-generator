import unittest
from htmlpage import extract_title


class TestHtmlPage(unittest.TestCase):
    def test_extract_title(self):
        str = """
# title

Pasdasdasdasddasdasdasd
"""
        title = extract_title(str)
        self.assertEqual(title, "title")
