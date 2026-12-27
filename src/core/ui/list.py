from assets.menu_sprites import ARROW_RIGHT
from core import Display


class List:
    x = 8
    start_y = 14
    gap = 2
    items_per_page = 5

    header_text: str

    list_items: list
    list_count: int

    page_count: int
    current_page: int
    current_row: int
    current_index: int


    def __init__(self, header_text: str, items: list):
        self.set_header_text(header_text)
        self.set_items(items)
        self.reset()


    def render(self, display: Display):
        display.center_text(self.header_text, 0, -27, True)

        display.left_text(str(self.current_index + 1), 1, color=0)

        start = self.current_page * self.items_per_page
        end = self.current_page * self.items_per_page + self.items_per_page

        for i, item in enumerate(self.list_items[start:end]):
            y = self.start_y + i * (8 + self.gap)

            if i == self.current_row:
                ARROW_RIGHT.draw(display, 0, y)
            display.text(item, self.x, y)


    def set_header_text(self, header_text: str):
        self.header_text = header_text


    def set_items(self, items: list):
        self.list_items = items
        self.list_count = len(self.list_items)
        self.page_count = self.list_count // self.items_per_page


    def scroll(self, i: int):
        if not self.list_count:
            return

        self.current_index = (self.current_index + i) % self.list_count
        self.current_page = self.current_index // self.items_per_page
        self.current_row = self.current_index % self.items_per_page


    def get_current_index(self):
        return self.current_index


    def reset(self):
        self.current_index = 0
        self.current_page = 0
        self.current_row = 0
