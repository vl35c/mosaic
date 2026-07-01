class TextItem:
    def __init__(self, line=None, text=None, **kwargs):
        self.line = line
        self.__text = text
        self.kwargs = kwargs
        self.is_input = False

    @property
    def text(self):
        return self.__text.format(*self.kwargs.values())

    def set_is_input(self, val: bool):
        """Set whether line is an input"""
        self.is_input = val

    def update_value(self, key, value):
        self.kwargs[key] = value

