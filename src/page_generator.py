import os
from htmlnode import ParentNode
from md_to_htmlnode import markdown_to_html_node
from pathlib import Path


def extract_title(markdown: str) -> str:
    title: str = ""
    lines: list[str] = []
    for line in markdown.split("\n"):
        if line.strip() != "":
            lines.append(line.strip())
    for line in lines:
        if line[0] == "#" and line[1] == " ":
            title = line.removeprefix("#").strip()
    if title == "":
        raise Exception("no header found")
    return title

def generate_page(from_path: str, template_path: str, dest_path: str, basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(from_path) as file:
        source_content = file.read()
    with open(template_path) as file:
        template_content = file.read()
    source_node: ParentNode = markdown_to_html_node(source_content)
    source_html: str = source_node.to_html()
    title = extract_title(source_content)
    site = template_content.replace("{{ Title }}", title).replace("{{ Content }}", source_html)
    site = site.replace('href="/', f'href="{basepath}').replace('src="/', f'src="{basepath}')
    target_path = os.path.dirname(dest_path)
    if not os.path.exists(target_path):
        os.makedirs(target_path, exist_ok=True)
    with open(dest_path, "w", encoding="utf-8") as file:
        file.write(site)

def generate_pages_recursive(dir_path_content: str, template_path: str, dest_dir_path: str, basepath):
    for entry in os.listdir(dir_path_content):
        entry_path = f"{dir_path_content}/{entry}"
        file_name = entry.replace(".md", ".html")
        if os.path.isfile(entry_path):
            generate_page(entry_path, template_path, f"{dest_dir_path}/{file_name}", basepath)
        else:
            new_dir = f"{dest_dir_path}/{entry}"
            os.mkdir(new_dir)
            generate_pages_recursive(entry_path, template_path, new_dir, basepath)
