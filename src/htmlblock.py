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
    has_code = re.findall(r"\s*```(.*\r?\n)*```\s*", block)
    if len(has_code) > 0:
        return BlockType.CODE
    has_quote = re.findall(r"(\s*>\s+.*){1,}", block)
    if len(has_quote) > 0:
        return BlockType.QUOTE
    has_unordered = re.findall(r"(\s*-\s+.*\s*){1,}", block)
    if len(has_unordered) > 0:
        return BlockType.UNORDERED_LIST
    has_ordered = re.findall(r"(\s*\d+\.\s+.*\s*){1,}", block)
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
                node = get_heading_node(block)
                all_nodes.append(node)
            case BlockType.CODE:
                node = get_code_node(block)
                all_nodes.append(node)
            case BlockType.QUOTE:
                node = get_quote_node(block)
                all_nodes.append(node)
            case BlockType.UNORDERED_LIST:
                node = get_ul_node(block)
                all_nodes.append(node)
            case BlockType.ORDERED_LIST:
                node = get_ol_node(block)
                all_nodes.append(node)
            case BlockType.PARAGRAPH:
                node = get_paragraph_node(block)
                all_nodes.append(node)
            case _:
                raise NotImplementedError()
    return ParentNode(tag="div", children=all_nodes)


def get_heading_node(block: str) -> LeafNode:
    match = re.match(r"^\s*(#+)\s+(.*)\s*$", block)
    if match is None:
        print(block)
        raise ValueError("Did not found heading")
    num_heading = match.group(1)
    heading_text = match.group(2)
    return LeafNode(f"h{len(num_heading)}", heading_text)


def get_code_node(block: str) -> HTMLNode:
    match_body = re.match(r"^\s*```\r?\n((.*\r?\n)*)```\s*$", block)
    if match_body is None:
        raise ValueError("Code block has no body")
    body = match_body.group(1)
    return ParentNode("pre", children=[LeafNode("code", value=body)])


def get_quote_node(block: str) -> HTMLNode:
    matches = re.finditer(r"\s*> (.*)", block)
    body = ""
    for match in matches:
        text = match.group(1)
        if text is not None:
            print(text)
            body = body + text
    return LeafNode(tag="blockquote", value=body)


def get_ul_node(block: str) -> HTMLNode:
    matches = re.finditer(r"\s*- (.*)", block)
    nodes = list[HTMLNode]()
    for match in matches:
        text = match.group(1)
        if text is not None:
            text_nodes = text_to_textnodes(text)
            html_nodes = list(map(text_node_to_html_node, text_nodes))
            nodes.append(ParentNode(tag="li", children=html_nodes))
    return ParentNode(tag="ul", children=nodes)


def get_ol_node(block: str) -> HTMLNode:
    matches = re.finditer(r"\s*\d+\. (.*)", block)
    nodes = list[HTMLNode]()
    for match in matches:
        text = match.group(1)
        if text is not None:
            text_nodes = text_to_textnodes(text)
            html_nodes = list(map(text_node_to_html_node, text_nodes))
            nodes.append(ParentNode(tag="li", children=html_nodes))
    return ParentNode(tag="ol", children=nodes)


def get_paragraph_node(block: str) -> HTMLNode:
    in_block = block.replace("\n", " ").strip()
    text_nodes = text_to_textnodes(in_block)
    html_nodes = list(map(text_node_to_html_node, text_nodes))
    return ParentNode(tag="p", children=html_nodes)
