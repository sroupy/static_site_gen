from enum import Enum

def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = markdown.split("\n\n")
    new_md = []
    for block in blocks:
        block = block.strip()
        if block != "" and block != "\n":
            new_md.append(block)
    return new_md

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UL = "unordered_list"
    OL = "ordered_list"

def block_to_block_type(markdown: str) -> BlockType:
    if markdown[0] == "#":
        count = 1
        start = "#"
        if len(markdown) >= 1:
            for char in markdown[1:]:
                if char == "#":
                    count += 1
                    start += char
                else:
                    break
            if len(markdown) > count:
                if count <= 6 and markdown[count] == " ":
                    return BlockType.HEADING

    elif markdown.startswith("```\n") and markdown.endswith("```"):
        return BlockType.CODE

    elif "\n" in markdown:
        lines = markdown.split("\n")

        quote = False
        for line in lines:
            if line.startswith(">"):
                quote = True
            else:
                quote = False
                break
        if quote:
            return BlockType.QUOTE

        ul = False
        for line in lines:
            if line.startswith("- "):
                ul = True
            else:
                ul = False
                break
        if ul:
            return BlockType.UL

        ol = False
        counter = 1
        for line in lines:
            if "." in line:
                sections = line.split(".", 1)
                if int(sections[0]) == counter and sections[1] != "" and sections[1][0] == " ":
                    ol = True
                    counter += 1
                else:
                    ol = False
                    break
            else:
                break
        if ol:
            return BlockType.OL

    return BlockType.PARAGRAPH
