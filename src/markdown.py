import re


def extract_markdown_links(text: str) -> list[tuple[str, str]]:
    results: list[tuple[str, str]] = []
    matches = re.findall(r"(?<!!)\[([^\[\]]+)\]\(([^\(\)]+)\)", text)
    for match in matches:
        if len(match) == 2:
            results.append((match[0], match[1]))
    return results


def extract_markdown_images(text: str) -> list[tuple[str, str]]:
    results: list[tuple[str, str]] = []
    matches = re.findall(r"!\[([^\[\]]+)\]\(([^\(\)]+)\)", text)
    for match in matches:
        if len(match) == 2:
            results.append((match[0], match[1]))
    return results
