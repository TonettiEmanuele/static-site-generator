import unittest
from htmlblock import (
    BlockType,
    markdown_to_blocks,
    block_to_block_type,
    markdown_to_html_node,
)


class TestHTML(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_block_to_block_type_paragraph(self):
        block = "asdasd"
        type = block_to_block_type(block)
        self.assertEqual(type, BlockType.PARAGRAPH)

    def test_block_to_block_type_heading_1(self):
        block = "# heading 1"
        type = block_to_block_type(block)
        self.assertEqual(type, BlockType.HEADING)

    def test_block_to_block_type_heading_2(self):
        block = "## heading 2"
        type = block_to_block_type(block)
        self.assertEqual(type, BlockType.HEADING)

    def test_block_to_block_type_heading_3(self):
        block = "### heading 33"
        type = block_to_block_type(block)
        self.assertEqual(type, BlockType.HEADING)

    def test_block_to_block_type_heading_4(self):
        block = "#### heading 4"
        type = block_to_block_type(block)
        self.assertEqual(type, BlockType.HEADING)

    def test_block_to_block_type_heading_5(self):
        block = "##### heading 5"
        type = block_to_block_type(block)
        self.assertEqual(type, BlockType.HEADING)

    def test_block_to_block_type_heading_6(self):
        block = "###### heading 6"
        type = block_to_block_type(block)
        self.assertEqual(type, BlockType.HEADING)

    def test_block_to_block_type_code(self):
        block = "``` asd ```"
        type = block_to_block_type(block)
        self.assertEqual(type, BlockType.CODE)

    def test_block_to_block_type_quote(self):
        block = "> asd asd"
        type = block_to_block_type(block)
        self.assertEqual(type, BlockType.QUOTE)

    def test_block_to_block_type_ulist(self):
        block = "- list"
        type = block_to_block_type(block)
        self.assertEqual(type, BlockType.UNORDERED_LIST)

    def test_block_to_block_type_olist(self):
        block = "3. CODElist"
        type = block_to_block_type(block)
        self.assertEqual(type, BlockType.ORDERED_LIST)

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )
