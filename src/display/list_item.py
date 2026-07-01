from src.display.text_item import TextItem


class ListItem:
    def __init__(self, line=None, items=None):
        self.items = items
        self.line = line

    def text_items(self) -> list[TextItem]:
        for index, item in enumerate(self.items):
            yield TextItem(line=self.line + index, text=item.word)
