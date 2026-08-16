import re
from textnode import TextNode, TextType

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_list = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_list.append(node)
            continue

        delimited_list = node.text.split(delimiter)
        if len(delimited_list)%2 == 0:
            raise ValueError("Delimiter needs to be closed")

        delimited_list_clean = []
        for i in range(len(delimited_list)):
            if i%2 != 0:
                delimited_list_clean.append(TextNode(delimited_list[i], text_type))
            else:
                if delimited_list[i] != "":
                    delimited_list_clean.append(TextNode(delimited_list[i], TextType.TEXT))

        new_list.extend(delimited_list_clean)
    return new_list

def extract_markdown_images(text):
    matches = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches

def extract_markdown_links(text):
    matches = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_list = []
    for node in old_nodes:
        remaining_text = node.text
        if node.text_type != TextType.TEXT:
            new_list.append(node)
        else:
            for image in extract_markdown_images(remaining_text):
                image_alt = image[0]
                image_link = image[1]
                sections = remaining_text.split(f"![{image_alt}]({image_link})", 1)
                if sections[0] != "":
                    new_list.append(TextNode(sections[0], TextType.TEXT))
                new_list.append(TextNode(image_alt, TextType.IMAGE, image_link))
                remaining_text = sections[1]
            if remaining_text != "":
                new_list.append(TextNode(remaining_text, TextType.TEXT))
    return new_list

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_list = []
    for node in old_nodes:
        remaining_text = node.text
        if node.text_type != TextType.TEXT:
            new_list.append(node)
        else:
            for link in extract_markdown_links(remaining_text):
                link_text = link[0]
                link_url = link[1]
                sections = remaining_text.split(f"[{link_text}]({link_url})", 1)
                if sections[0] != "":
                    new_list.append(TextNode(sections[0], TextType.TEXT))
                new_list.append(TextNode(link_text, TextType.LINK, link_url))
                remaining_text = sections[1]
            if remaining_text != "":
                new_list.append(TextNode(remaining_text, TextType.TEXT))
    return new_list

def text_to_textnodes(text):
    processed_text = [TextNode(text, TextType.TEXT)]
    processed_text = split_nodes_delimiter(processed_text, "`", TextType.CODE)
    processed_text = split_nodes_delimiter(processed_text, "**", TextType.BOLD)
    processed_text = split_nodes_delimiter(processed_text, "_", TextType.ITALIC)
    processed_text = split_nodes_image(processed_text)
    processed_text = split_nodes_link(processed_text)
    return processed_text
