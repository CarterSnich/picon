class ListUi:

    def __init__(self, header_text: str | None, list_items: list[str]):
        self.current_index = 0
        self.header_text = header_text
        self.list_items = list_items


    def render(self):
        pass


    def scroll(self, i: int):
        pass
