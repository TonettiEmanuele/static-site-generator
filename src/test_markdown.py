import unittest
from markdown import extract_markdown_links, extract_markdown_images


class TestMarkdown(unittest.TestCase):
    def test_extract_markdown_links_empty(self):
        text = ""
        result = extract_markdown_links(text)
        self.assertEqual(result, [])

    def test_extract_markdown_links_no_matches(self):
        text = "Text without links"
        result = extract_markdown_links(text)
        self.assertEqual(result, [])

    def test_extract_markdown_links_match(self):
        text = "Text with one [link](https://google.it) only"
        result = extract_markdown_links(text)
        self.assertEqual(result, [("link", "https://google.it")])

    def test_extract_markdown_links_multi_matches(self):
        text = "Text with a [link](https://google.it) and [another](https://github.com)"
        result = extract_markdown_links(text)
        self.assertEqual(
            result, [("link", "https://google.it"), ("another", "https://github.com")]
        )

    def test_extract_markdown_images_empty(self):
        text = ""
        result = extract_markdown_images(text)
        self.assertEqual(result, [])

    def test_extract_markdown_images_no_matches(self):
        text = "Text without links"
        result = extract_markdown_images(text)
        self.assertEqual(result, [])

    def test_extract_markdown_images_match(self):
        text = "Text with one [image](https://google.it/img) only"
        result = extract_markdown_links(text)
        self.assertEqual(result, [("image", "https://google.it/img")])

    def test_extract_markdown_images_multi_matches(self):
        text = "Text with an [image](https://google.it/img) and [another](https://github.com/img)"
        result = extract_markdown_links(text)
        self.assertEqual(
            result,
            [("image", "https://google.it/img"), ("another", "https://github.com/img")],
        )
