import re
from enum import Enum
from htmlnode import HTMLNode
from parentnode import ParentNode
from leafnode import LeafNode
from textnode import text_to_textnodes, text_node_to_html_node


def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = markdown.split("\n\n")
    stripped = list(map(lambda a: a.strip(), blocks))
    filtered = list(filter(lambda a: len(a) > 0, stripped))
    return filtered


class BlockType(Enum):
    PARAGRAPH = 0
    HEADING = 1
    CODE = 2
    QUOTE = 3
    UNORDERED_LIST = 4
    ORDERED_LIST = 5


def block_to_block_type(block: str) -> BlockType:
    has_heading = re.findall(r"^[#]{1,6} .*$", block)
    if len(has_heading) > 0:
        return BlockType.HEADING
    has_code = re.findall(r"^```", block)
    if len(has_code) > 0:
        return BlockType.CODE
    has_quote = re.findall(r"^>[ ]?.*$", block)
    if len(has_quote) > 0:
        return BlockType.QUOTE
    has_unordered = re.findall(r"^(- .*[\n]*)+$", block)
    if len(has_unordered) > 0:
        return BlockType.UNORDERED_LIST
    has_ordered = re.findall(r"^([0-9]*\. .*[\n]*)+$", block)
    if len(has_ordered) > 0:
        return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH


def markdown_to_html_node(markdown: str) -> HTMLNode:
    blocks = markdown_to_blocks(markdown)
    all_nodes = list[HTMLNode]()
    for block in blocks:
        type = block_to_block_type(block)
        match type:
            case BlockType.HEADING:
                num_heading = get_heading_count(block)
                value = get_heading_text(block)
                all_nodes.append(LeafNode(f"h{num_heading}", value))
            case BlockType.CODE:
                code_block = get_code_block(block)
                all_nodes.append(code_block)
            case BlockType.QUOTE:
                node = get_quote_node(block)
                all_nodes.append(node)
            case BlockType.UNORDERED_LIST:
                nodes = get_ul_block(block)
                all_nodes.append(ParentNode("ul", children=nodes))
            case BlockType.ORDERED_LIST:
                nodes = get_ol_block(block)
                all_nodes.append(ParentNode(tag="ol", children=nodes))
            case BlockType.PARAGRAPH:
                node = get_paragraph_node(block)
                all_nodes.append(node)
            case _:
                raise NotImplementedError()
    return ParentNode(tag="div", children=all_nodes)


def get_heading_count(block: str) -> int:
    return len(block.split(" ", maxsplit=1)[0])


def get_heading_text(block: str) -> str:
    return block.split(" ", maxsplit=1)[1]


def get_code_block(block: str) -> HTMLNode:
    text = block.split("```")[1].strip()
    return ParentNode("pre", children=[LeafNode("code", value=text + "\n")])


def get_quote_node(block: str) -> HTMLNode:
    lines = block.split("\n")
    quote_text = list[str]()
    for line in lines:
        match = re.search(r"^> (.*)[\n]*$", line)
        if match is not None:
            text = match.group(1)
            quote_text.append(text)
    return LeafNode(tag="quote", value="\n".join(quote_text))


def get_ul_block(block: str) -> list[HTMLNode]:
    lines = block.split("\n")
    return list(map(get_ul_node, lines))


def get_ul_node(block: str) -> HTMLNode:
    text = block.split("- ", maxsplit=1)[1]
    return HTMLNode(tag="li", value=text)


def get_ol_block(block: str) -> list[HTMLNode]:
    lines = block.split("\n")
    return list(map(get_ol_node, lines))


def get_ol_node(block: str) -> HTMLNode:
    text = block.split("- ", maxsplit=1)[1]
    return HTMLNode(tag="li", value=text)


def get_paragraph_node(block: str) -> HTMLNode:
    in_block = block.replace("\n", " ").strip()
    text_nodes = text_to_textnodes(in_block)
    html_nodes = list(map(text_node_to_html_node, text_nodes))
    return ParentNode(tag="p", children=html_nodes)
