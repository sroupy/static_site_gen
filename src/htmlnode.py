class HTMLNode:
    def __init__(self, tag: str|None = None, value: str|None =None, children: list|None =None, props: dict[str, str]|None =None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError

    def props_to_html(self):
        if self.props == None:
            return ""
        prop_str = ""
        for prop in self.props:
            prop_str += f' {prop}="{self.props[prop]}"'
        return prop_str

    def __repr__(self):
        return f"{self.tag}, {self.value}, {self.children}, {self.props}"

class LeafNode(HTMLNode):
    def __init__(self, tag: str|None, value: str, props: dict|None = None):
        super().__init__(tag, value, props=props)

    def to_html(self):
        if self.value == None:
            raise ValueError
        if self.tag == None:
            return self.value
        prop_tag = ""
        if self.props:
            for prop in self.props:
                prop_tag += f' {prop}="{self.props[prop]}"'
        return f"<{self.tag}{prop_tag}>{self.value}</{self.tag}>"

    def __repr__(self):
        return f"{self.tag}, {self.value}, {self.props}"

class ParentNode(HTMLNode):
    def __init__(self, tag: str, children: list, props: dict|None = None):
        super().__init__(tag, children = children, props = props)
        self.value = None
    def to_html(self):
        if self.tag == None:
            raise ValueError("No Tag")
        if self.children == []:
            raise ValueError("Class ParentNode must have children")
        tags_str = ""
        tags_str += f"<{self.tag}>"
        if self.value != None:
            tags_str += self.value
        for child in self.children:
            tags_str += child.to_html()
        tags_str += f"</{self.tag}>"
        return tags_str
