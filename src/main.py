from generator import generate_pages_recursive
from transfer import transfer
from pathlib import Path


SOURCE = Path("static")
TARGET = Path("public")


def main():
    transfer(SOURCE, TARGET)
    generate_pages_recursive("content", "template.html", "public")

main()
