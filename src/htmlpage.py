import re
import os
import shutil
from htmlblock import markdown_to_html_node


def deploy(source: str, destination: str):
    if not os.path.exists(source):
        raise ValueError("Source is not a valid path")
    if os.path.exists(destination):
        if os.path.isdir(destination):
            shutil.rmtree(destination)
            os.mkdir(destination)
        else:
            os.remove(destination)
            os.mkdir(destination)
    else:
        os.mkdir(destination)
    files = os.listdir(source)
    for file in files:
        file_path = os.path.join(source, file)
        dest_path = os.path.join(destination, file)
        if os.path.isfile(file_path):
            shutil.copy(file_path, dest_path)
        else:
            os.mkdir(dest_path)
            deploy(source=file_path, destination=dest_path)


def extract_title(markdown: str) -> str:
    first_block = markdown.split("\n\n", maxsplit=1)
    if len(first_block) <= 1:
        raise ValueError("No page title found")
    line = first_block[0].strip()
    matches = re.match(r"^# (.*)$", line)
    if matches is None:
        raise ValueError("No page title found")
    else:
        title = matches.group(1)
        if title is None:
            raise ValueError("No page title found")
        else:
            return title


def generate_page(from_path: str, template_path: str, dest_path: str):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    if not os.path.exists(from_path) or not os.path.isfile(from_path):
        raise ValueError("Source path must be a file.")
    from_content = file_read(from_path)
    template_content = file_read(template_path)
    html_node = markdown_to_html_node(from_content)
    html = html_node.to_html()
    title = extract_title(from_content)
    template_title = template_content.replace("{{ Title }}", title)
    template_full = template_title.replace("{{ Content }}", html)
    file_write(dest_path, template_full)


def generate_pages_recursive(content_dir_path, template_path, dest_dir_path):
    print(
        f"Generating page from {content_dir_path} to {dest_dir_path} using template {template_path}"
    )
    if not os.path.exists(content_dir_path) or os.path.isfile(content_dir_path):
        raise ValueError("Content path must be a directory.")
    if not os.path.exists(template_path):
        raise ValueError("Template path must be a file.")
    if not os.path.exists(dest_dir_path) or os.path.isfile(dest_dir_path):
        raise ValueError("Destination path must be a directory.")
    files = os.listdir(content_dir_path)
    template_content = file_read(template_path)
    for file in files:
        content_path = os.path.join(content_dir_path, file)
        if os.path.isdir(content_path):
            dest_path = os.path.join(dest_dir_path, file)
            os.mkdir(dest_path)
            generate_pages_recursive(content_path, template_path, dest_path)
        elif file == "index.md":
            dest_path = os.path.join(dest_dir_path, "index.html")
            md_content = file_read(content_path)
            html_node = markdown_to_html_node(md_content)
            html = html_node.to_html()
            title = extract_title(md_content)
            template_title = template_content.replace("{{ Title }}", title)
            template_full = template_title.replace("{{ Content }}", html)
            file_write(dest_path, template_full)


def file_read(path: str) -> str:
    with open(path, "r") as fd:
        return fd.read()


def file_write(path: str, content: str):
    with open(path, "w") as fd:
        fd.write(content)
