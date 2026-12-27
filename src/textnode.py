from enum import Enum
from htmlnode import HTMLNode
from leafnode import LeafNode
from markdown import extract_markdown_images, extract_markdown_links


class TextType(Enum):
    PLAIN = "plain"
    BOLD = "bold"
    ITALIC = "italic"
    CODE = "code"
    LINK = "link"
    IMAGE = "image"


class TextNode:
    def __init__(self, text: str, text_type: TextType, url: str | None = None):
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, value: object, /) -> bool:
        if type(value) is TextNode:
            return (
                self.text == value.text
                and self.text_type == value.text_type
                and self.url == value.url
            )
        else:
            return False

    def __repr__(self) -> str:
        return f"TextNode({self.text}, {self.text_type}, {self.url})"


def text_node_to_html_node(text_node: TextNode) -> HTMLNode:
    match text_node.text_type:
        case TextType.PLAIN:
            return LeafNode(None, text_node.text)
        case TextType.BOLD:
            return LeafNode("b", text_node.text)
        case TextType.ITALIC:
            return LeafNode("i", text_node.text)
        case TextType.CODE:
            return LeafNode("code", text_node.text)
        case TextType.LINK:
            return LeafNode("a", text_node.text, {"href": text_node.url})
        case TextType.IMAGE:
            return LeafNode("img", "", {"src": text_node.url, "alt": text_node.text})
        case _:
            raise ValueError()


def split_nodes_delimiter(
    old_nodes: list[TextNode], delimiter: str, text_type: TextType
):
    out_nodes: list[TextNode] = []
    for node in old_nodes:
        if node.text_type != TextType.PLAIN:
            out_nodes.append(node)
            continue
        text_split = node.text.split(delimiter)
        if len(text_split) % 2 == 0:
            raise SyntaxError(f"Illegal input syntax, missing '{delimiter}'")
        for i in range(len(text_split)):
            split_text = text_split[i]
            if len(split_text) < 1:
                continue
            if i % 2 == 0:
                out_nodes.append(TextNode(split_text, TextType.PLAIN))
            else:
                out_nodes.append(TextNode(split_text, text_type))
    return out_nodes


def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes: list[TextNode] = []
    for node in old_nodes:
        if node.text_type != TextType.PLAIN:
            new_nodes.append(node)
            continue
        images = extract_markdown_images(node.text)
        remaining = node.text
        for image in images:
            split_text = remaining.split(f"![{image[0]}]({image[1]})")
            if len(split_text[0]) > 0:
                new_nodes.append(TextNode(split_text[0], TextType.PLAIN))
            new_nodes.append(TextNode(image[0], TextType.IMAGE, image[1]))
            remaining = split_text[1]
        if len(remaining) > 0:
            new_nodes.append(TextNode(remaining, TextType.PLAIN))
    return new_nodes


def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes: list[TextNode] = []
    for node in old_nodes:
        if node.text_type != TextType.PLAIN:
            new_nodes.append(node)
            continue
        links = extract_markdown_links(node.text)
        remaining = node.text
        for link in links:
            split_text = remaining.split(f"[{link[0]}]({link[1]})")
            if len(split_text[0]) > 0:
                new_nodes.append(TextNode(split_text[0], TextType.PLAIN))
            new_nodes.append(TextNode(link[0], TextType.LINK, link[1]))
            remaining = split_text[1]
        if len(remaining) > 0:
            new_nodes.append(TextNode(remaining, TextType.PLAIN))
    return new_nodes


def text_to_textnodes(text: str) -> list[TextNode]:
    nodes: list[TextNode] = [TextNode(text, TextType.PLAIN)]
    nodes = split_nodes_link(nodes)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    return nodes
