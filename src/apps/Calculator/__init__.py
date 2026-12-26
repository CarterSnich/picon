__NAME__ = "Calculator"
__CATEGORY__ = "tools"

from core import PiconApp
from core.input import Key


class Main(PiconApp):

    def __init__(self, display, input, sound):
        super().__init__(display, input, sound)


    def inputs(self):
        if self.input.is_pressed(Key.B):
            self.quit()


    def update(self):
        pass


    def render(self):
        pass


if __name__ == '__main__':
    from core import Display, Input, Sound

    Main(Display(), Input(), Sound()).run()
