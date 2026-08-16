from htmlnode import HTMLNode, LeafNode, ParentNode
from blocks import markdown_to_blocks, BlockType, block_to_block_type
from inline_markdown import text_to_textnodes
from textnode import TextNode, TextType, text_node_to_html_node

def markdown_to_html_node(markdown:str) -> ParentNode:
    blocks = markdown_to_blocks(markdown)
    block_nodes = []
    for block in blocks:
        block_type = block_to_block_type(block)
        if block_type == BlockType.QUOTE:
            node = quote_to_node(block)
        elif block_type == BlockType.UL:
            node = ul_to_node(block)
        elif block_type == BlockType.OL:
            node = ol_to_node(block)
        elif block_type == BlockType.CODE:
            node = code_to_node(block)
        elif block_type == BlockType.HEADING:
            node = heading_to_node(block)
        elif block_type == BlockType.PARAGRAPH:
            node = paragraph_to_node(block)
        block_nodes.append(node)
    return ParentNode(tag="div", children=block_nodes)


def text_to_children(text: str) -> list[LeafNode]:
    text_nodes:list[TextNode] = text_to_textnodes(text)
    html_nodes = []
    for node in text_nodes:
        html_nodes.append(text_node_to_html_node(node))
    return html_nodes


def quote_to_node(text: str) -> ParentNode:
    lines_list = text.split(">")
    clean_list = []
    for line in lines_list:
        line = line.replace("\n", "")
        if line.strip() != "":
            clean_list.append(line.strip())
    clean_text = " ".join(clean_list)
    node  = ParentNode(tag="blockquote", children=text_to_children(clean_text))
    return node

def ul_to_node(text: str) -> ParentNode:
    items_list = text.split("\n")
    list_children = []
    clean_list = []
    for item in items_list:
        item = item.removeprefix("-")
        if item.strip() != "":
            clean_list.append(item.strip())
    for item in clean_list:
        node = ParentNode(tag="li", children=text_to_children(item))
        list_children.append(node)
    node = ParentNode(tag="ul", children=list_children)
    return node

def ol_to_node(text:str) -> ParentNode:
    items_list = text.split("\n")
    list_children = []
    clean_list = []
    for item in items_list:
        if item.strip() != "":
            stindex = item.find(". ") + 2
            clean_list.append(item[stindex:])
    for item in clean_list:
        node = ParentNode(tag="li", children=text_to_children(item))
        list_children.append(node)
    node = ParentNode(tag="ol", children=list_children)
    return node

def code_to_node(text:str) -> ParentNode:
    text = text.removeprefix("```")
    text = text.removesuffix("```")
    code_split = text.split("\n")
    code_clean = []
    for line in code_split:
        line = line.strip()
        if line != "":
            code_clean.append(line)
    text = "\n".join(code_clean) + "\n"

    node = text_node_to_html_node(TextNode(text, TextType.CODE))
    return ParentNode(tag="pre", children=[node])

def heading_to_node(text: str) -> ParentNode:
    count = 0
    prefix = ""
    for char in text:
        if char == "#":
            count += 1
            prefix += "#"
        else:
            break
    htag = f"h{count}"
    prefix += " "
    text = text.removeprefix(prefix).strip()
    node = ParentNode(tag=htag, children=(text_to_children(text)))
    return node

def paragraph_to_node(text: str) -> ParentNode:
    lines = text.split("\n")
    lines_clean = []
    for line in lines:
        if line.strip != "":
            lines_clean.append(line.strip())
    text = " ".join(lines_clean)
    node = ParentNode(tag="p", children=(text_to_children(text)))
    return node
