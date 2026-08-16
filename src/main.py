import sys
from page_generator import generate_pages_recursive
from transfer import transfer
from pathlib import Path


basepath: str = "/"
basepath = sys.argv[1]
SOURCE = Path("static")
TARGET = Path("docs")


def main():
    transfer(SOURCE, TARGET)
    generate_pages_recursive("content", "template.html", "docs", basepath)

main()
