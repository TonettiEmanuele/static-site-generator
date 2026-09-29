import unittest
from textnode import (
    TextNode,
    TextType,
    text_node_to_html_node,
    split_nodes_delimiter,
    split_nodes_image,
    split_nodes_link,
    text_to_textnodes,
)


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_not_eq_text(self):
        node = TextNode("This is a text noooode", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertNotEqual(node, node2)

    def test_not_eq_textType(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.PLAIN)
        self.assertNotEqual(node, node2)

    def test_not_eq_url(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD, "url")
        self.assertNotEqual(node, node2)

    def test_text(self):
        node = TextNode("Text", TextType.PLAIN)
        self.assertEqual(node.text, "Text")

    def test_textType(self):
        node = TextNode("Text", TextType.BOLD)
        self.assertEqual(node.text_type, TextType.BOLD)

    def test_link_none(self):
        node = TextNode("Text", TextType.PLAIN)
        self.assertEqual(node.url, None)

    def test_link_value(self):
        node = TextNode("Text", TextType.LINK, "link")
        self.assertEqual(node.url, "link")

    # test_leaf_node_conversion

    def test_leaf_node_conversion_plain(self):
        node = TextNode("Text", TextType.PLAIN)
        leaf_node = text_node_to_html_node(node)
        self.assertEqual(leaf_node.tag, None)
        self.assertEqual(leaf_node.value, "Text")

    def test_leaf_node_conversion_bold(self):
        node = TextNode("Text", TextType.BOLD)
        leaf_node = text_node_to_html_node(node)
        self.assertEqual(leaf_node.tag, "b")
        self.assertEqual(leaf_node.value, "Text")

    def test_leaf_node_conversion_italic(self):
        node = TextNode("Text", TextType.ITALIC)
        leaf_node = text_node_to_html_node(node)
        self.assertEqual(leaf_node.tag, "i")
        self.assertEqual(leaf_node.value, "Text")

    def test_leaf_node_conversion_code(self):
        node = TextNode("Text", TextType.CODE)
        leaf_node = text_node_to_html_node(node)
        self.assertEqual(leaf_node.tag, "code")
        self.assertEqual(leaf_node.value, "Text")

    def test_leaf_node_conversion_link(self):
        node = TextNode("Text", TextType.LINK, "http://google.it")
        leaf_node = text_node_to_html_node(node)
        self.assertEqual(leaf_node.tag, "a")
        self.assertEqual(leaf_node.value, "Text")
        self.assertEqual(leaf_node.props, {"href": "http://google.it"})

    def test_leaf_node_conversion_image(self):
        node = TextNode("Text", TextType.IMAGE, "https://google.it/img")
        leaf_node = text_node_to_html_node(node)
        self.assertEqual(leaf_node.tag, "img")
        self.assertEqual(
            leaf_node.props, {"src": "https://google.it/img", "alt": "Text"}
        )

    # Test split_nodes_delimiter

    def test_split_nodes_delimiter_plain(self):
        nodes = [
            TextNode("Text with no delimiters", TextType.PLAIN),
        ]
        new_nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
        self.assertEqual(new_nodes, nodes)

    def test_split_nodes_delimiter_empty(self):
        nodes = [
            TextNode("", TextType.PLAIN),
        ]
        new_nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
        self.assertEqual(new_nodes, [])

    def test_split_nodes_delimiter_raise(self):
        nodes = [
            TextNode("After **this", TextType.PLAIN),
        ]
        with self.assertRaises(SyntaxError):
            _ = split_nodes_delimiter(nodes, "**", TextType.BOLD)

    def test_split_nodes_delimiter_correct(self):
        nodes = [
            TextNode("After **this** and", TextType.PLAIN),
        ]
        new_nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
        self.assertEqual(
            new_nodes,
            [
                TextNode("After ", TextType.PLAIN),
                TextNode("this", TextType.BOLD),
                TextNode(" and", TextType.PLAIN),
            ],
        )

    def test_split_nodes_image_empty(self):
        nodes = [TextNode("This node has no links", TextType.PLAIN)]
        split_nodes = split_nodes_image(nodes)
        self.assertEqual(nodes, split_nodes)

    def test_split_nodes_image_single(self):
        nodes = [
            TextNode(
                "This node has ![one](https://google.com/img) image", TextType.PLAIN
            )
        ]
        split_nodes = split_nodes_image(nodes)
        self.assertEqual(
            split_nodes,
            [
                TextNode("This node has ", TextType.PLAIN),
                TextNode("one", TextType.IMAGE, "https://google.com/img"),
                TextNode(" image", TextType.PLAIN),
            ],
        )

    def test_split_nodes_image_multiple(self):
        nodes = [
            TextNode(
                "This node has ![one](https://google.com/img) and ![one more](https://example.com/img) image",
                TextType.PLAIN,
            )
        ]
        split_nodes = split_nodes_image(nodes)
        self.assertEqual(
            split_nodes,
            [
                TextNode("This node has ", TextType.PLAIN),
                TextNode("one", TextType.IMAGE, "https://google.com/img"),
                TextNode(" and ", TextType.PLAIN),
                TextNode("one more", TextType.IMAGE, "https://example.com/img"),
                TextNode(" image", TextType.PLAIN),
            ],
        )

    def test_split_nodes_link_empty(self):
        nodes = [TextNode("This node has no links", TextType.PLAIN)]
        split_nodes = split_nodes_link(nodes)
        self.assertEqual(nodes, split_nodes)

    def test_split_nodes_link_single(self):
        nodes = [
            TextNode("This node has [one](https://google.com) link", TextType.PLAIN)
        ]
        split_nodes = split_nodes_link(nodes)
        self.assertEqual(
            split_nodes,
            [
                TextNode("This node has ", TextType.PLAIN),
                TextNode("one", TextType.LINK, "https://google.com"),
                TextNode(" link", TextType.PLAIN),
            ],
        )

    def test_split_nodes_link_multiple(self):
        nodes = [
            TextNode(
                "This node has [one](https://google.com) and [one more](https://example.com) link",
                TextType.PLAIN,
            )
        ]
        split_nodes = split_nodes_link(nodes)
        self.assertEqual(
            split_nodes,
            [
                TextNode("This node has ", TextType.PLAIN),
                TextNode("one", TextType.LINK, "https://google.com"),
                TextNode(" and ", TextType.PLAIN),
                TextNode("one more", TextType.LINK, "https://example.com"),
                TextNode(" link", TextType.PLAIN),
            ],
        )

    def test_text_to_textnodes(self):
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        split_nodes = text_to_textnodes(text)
        self.assertEqual(
            split_nodes,
            [
                TextNode("This is ", TextType.PLAIN),
                TextNode("text", TextType.BOLD),
                TextNode(" with an ", TextType.PLAIN),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word and a ", TextType.PLAIN),
                TextNode("code block", TextType.CODE),
                TextNode(" and an ", TextType.PLAIN),
                TextNode(
                    "obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"
                ),
                TextNode(" and a ", TextType.PLAIN),
                TextNode("link", TextType.LINK, "https://boot.dev"),
            ],
        )


if __name__ == "__main__":
    unittest.main()
