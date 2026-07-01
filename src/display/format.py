from src.display.text_item import TextItem


class Format:
    def __init__(self):
        self.items = {}

    def add_static_item(self, item: TextItem):
        """Add item without changing text"""
        id: str = item.__class__.__name__ + str(len(self.items.values()))
        self.add_dynamic_item(id, item)

    def add_static_input(self, item: TextItem):
        """Add item without changing text
           Also returns an input (blocking)"""
        item.set_is_input(True)
        self.add_static_item(item)


    def add_dynamic_item(self, id: str, item: TextItem):
        """Add item with changing text (id required)"""
        self.items[id] = item

    def add_dynamic_input(self, id: str, item: TextItem):
        item.set_is_input(True)
        self.add_dynamic_item(id, item)

    def add_list(self, l):
        for item in l.text_items():
            self.add_static_item(item)

    def sort_lines(self):
        """Returns a list of lines sorted by line number"""
        sorted_keys = sorted(
            filter(lambda i: self.items[i].line is not None, self.items), 
            key=lambda i: self.items[i].line, 
        )
        return [self.items[key] for key in sorted_keys]

    def draw(self, return_inputs=True) -> list[str]:
        """Sort and draw lines"""
        """Returns a list of the inputs"""
        sorted_items = self.sort_lines()

        inputs = []
        
        last_line = 0
        for item in sorted_items:
            if item.line != last_line + 1:
                print('\n' * (item.line - last_line - 1), end="")  # end="" to make math more obvious

            if not item.is_input or return_inputs == False: 
                print(item.text)
            else:
                inputs.append(input(item.text).lower())

            last_line = item.line
        
        if return_inputs:
            return inputs

    def redraw(self, *keys: list[str]):
        sorted_items = self.sort_lines()
        max_line = sorted_items[-1].line

        for key in keys:
            item = self.items[key]
            lines_up = max_line - item.line + 1

            print(f"\x1b[{lines_up}A\x1b[2K{item.text}\x1b[{lines_up - 1}B")

    def reinput(self):
        """Takes new input for all inputs"""
        sorted_items = self.sort_lines()
        max_line = sorted_items[-1].line

        inputs = []

        for item in sorted_items:
            if not item.is_input:
                continue

            lines_up = max_line - item.line + 1

            # replace input line
            inputs.append(input(f"\x1b[{lines_up}A\x1b[2K{item.text}").lower())

        return inputs

