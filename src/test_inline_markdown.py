import unittest
from src.inline_markdown import split_nodes_delimiter, extract_markdown_images, extract_markdown_links, split_nodes_image, split_nodes_link, text_to_textnodes
from src.textnode import TextNode, TextType

class TestSplitNodesDelimiter(unittest.TestCase):
    def test_backtick(self):
        old_nodes = [TextNode("And by `it`, I mean...", TextType.TEXT)]
        expected = [
            TextNode("And by ", TextType.TEXT),
            TextNode("it", TextType.CODE),
            TextNode(", I mean...", TextType.TEXT),
        ]
        actual = split_nodes_delimiter(old_nodes, "`", TextType.CODE)
        self.assertEqual(expected, actual)

    def test_backticks(self):
        old_nodes = [TextNode("And by `it`, I mean my `homework`", TextType.TEXT)]
        expected = [
            TextNode("And by ", TextType.TEXT),
            TextNode("it", TextType.CODE),
            TextNode(", I mean my ", TextType.TEXT),
            TextNode("homework", TextType.CODE)
        ]
        actual = split_nodes_delimiter(old_nodes, "`", TextType.CODE)
        self.assertEqual(expected, actual)

    def test_backtick_multiple(self):
        old_nodes = [TextNode("And by `it`...", TextType.TEXT), TextNode("I mean my `homework`", TextType.TEXT)]
        expected = [
            TextNode("And by ", TextType.TEXT),
            TextNode("it", TextType.CODE),
            TextNode("...", TextType.TEXT),
            TextNode("I mean my ", TextType.TEXT),
            TextNode("homework", TextType.CODE)
        ]
        actual = split_nodes_delimiter(old_nodes, "`", TextType.CODE)
        self.assertEqual(expected, actual)

    def test_underscore(self):
        old_nodes = [TextNode("This symbol really _underscores_ the importance of a word", TextType.TEXT)]
        expected = [
            TextNode("This symbol really ", TextType.TEXT),
            TextNode("underscores", TextType.ITALIC),
            TextNode(" the importance of a word", TextType.TEXT),
        ]
        actual = split_nodes_delimiter(old_nodes, "_", TextType.ITALIC)
        self.assertEqual(expected, actual)

    def test_bold(self):
        old_nodes = [TextNode("Bold text really **highlights** the importance of a word", TextType.TEXT)]
        expected = [
            TextNode("Bold text really ", TextType.TEXT),
            TextNode("highlights", TextType.BOLD),
            TextNode(" the importance of a word", TextType.TEXT),
        ]
        actual = split_nodes_delimiter(old_nodes, "**", TextType.BOLD)
        self.assertEqual(expected, actual)

    def test_italic_and_bold(self):
        old_nodes = [TextNode("This symbol really _underscores_ the importance of a word, while bold text can help **highlight** it", TextType.TEXT)]
        expected = [
            TextNode("This symbol really ", TextType.TEXT),
            TextNode("underscores", TextType.ITALIC),
            TextNode(" the importance of a word, while bold text can help ", TextType.TEXT),
            TextNode("highlight", TextType.BOLD),
            TextNode(" it", TextType.TEXT),
        ]
        actual = split_nodes_delimiter(old_nodes, "_", TextType.ITALIC)
        actual = split_nodes_delimiter(actual, "**", TextType.BOLD)
        self.assertEqual(expected, actual)

    def test_no_delimiter(self):
        old_nodes = [TextNode("What a lovely day to type out text without any delimiters", TextType.TEXT)]
        expected = [TextNode("What a lovely day to type out text without any delimiters", TextType.TEXT)]
        actual = split_nodes_delimiter(old_nodes, "_", TextType.ITALIC)
        actual = split_nodes_delimiter(actual, "`", TextType.CODE)
        actual = split_nodes_delimiter(actual, "**", TextType.BOLD)
        self.assertEqual(expected, actual)

    def test_texttype_code(self):
        old_nodes = [TextNode("This is a piece of code", TextType.CODE)]
        expected =  [TextNode("This is a piece of code", TextType.CODE)]
        actual = split_nodes_delimiter(old_nodes, "`", TextType.CODE)
        self.assertEqual(expected, actual)

    def test_unclosed_delimiter(self):
        old_nodes = [TextNode("I _really hope I don't forget to close any delimiters", TextType.TEXT)]

        with self.assertRaises(ValueError):
            split_nodes_delimiter(old_nodes, "_", TextType.ITALIC)

class TestExtractMarkdownImages(unittest.TestCase):
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_mardown_images_link(self):
        matches = extract_markdown_images(
            "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
        )
        self.assertListEqual([], matches)

    def test_extract_markdown_images_empty(self):
        matches = extract_markdown_images("")
        self.assertListEqual([], matches)

class TestExtractMarkdownLinks(unittest.TestCase):
    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
        )
        self.assertListEqual([("to boot dev", "https://www.boot.dev"), ("to youtube", "https://www.youtube.com/@bootdotdev")], matches)

    def test_extract_markdown_links_image(self):
        matches = extract_markdown_links(
            "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
        )
        self.assertListEqual([], matches)

    def test_extract_markdown_links_empty(self):
        matches = extract_markdown_links("")
        self.assertListEqual([], matches)

class TestSplitNodesImage(unittest.TestCase):
    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )

    def test_no_image(self):
        node = TextNode("This is text without an image", TextType.TEXT)
        new_nodes = split_nodes_image([node])
        self.assertListEqual([node], new_nodes)

    def test_texttype_code(self):
        node = TextNode("This is some code", TextType.CODE)
        new_nodes = split_nodes_image([node])
        self.assertListEqual([node], new_nodes)

    def test_multiple_nodes(self):
        nodes = [
            TextNode("This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)", TextType.TEXT),
            TextNode("This is some more text with a ![second image](https://i.imgur.com/3elNhQu.png)", TextType.TEXT),
        ]
        new_nodes = split_nodes_image(nodes)
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode("This is some more text with a ", TextType.TEXT),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )

class TestSplitNodesLink(unittest.TestCase):
    def test_split_links(self):
        node = TextNode(
            "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_link([node])
        self.assertListEqual(
            [
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and ", TextType.TEXT),
                TextNode("to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev"),
            ],
            new_nodes,
        )

    def test_no_link(self):
        node = TextNode("This is text without a link", TextType.TEXT)
        new_nodes = split_nodes_link([node])
        self.assertListEqual([node], new_nodes)

    def test_texttype_code(self):
        node = TextNode("This is some code", TextType.CODE)
        new_nodes = split_nodes_link([node])
        self.assertListEqual([node], new_nodes)

    def test_multiple_nodes(self):
        nodes = [
            TextNode("This is text with a link [to boot dev](https://www.boot.dev)", TextType.TEXT),
            TextNode("This is some more text with a link [to youtube](https://www.youtube.com/@bootdotdev)", TextType.TEXT),
        ]
        new_nodes = split_nodes_link(nodes)
        self.assertListEqual(
            [
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode("This is some more text with a link ", TextType.TEXT),
                TextNode("to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev"),
            ],
            new_nodes,
        )

class TestTextToNodes (unittest.TestCase):
    def test_all_text_types(self):
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        nodes = text_to_textnodes(text)
        expected = [
            TextNode("This is ", TextType.TEXT),
            TextNode("text", TextType.BOLD),
            TextNode(" with an ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" word and a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" and an ", TextType.TEXT),
            TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
            TextNode(" and a ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://boot.dev"),
        ]
        self.assertListEqual(nodes, expected)
