import gc
from time import sleep_ms, ticks_ms

from sys import print_exception

from assets.menu_sprites import GAMES_OR_TOOLS
from core import unload_module, Input, Display, Sound
from core.input import Key
from core.settings import Settings
from core.ui.list import List


class Picon:

    def __init__(self, apps: dict, display: Display, input: Input, sound: Sound, settings: Settings):
        self.display = display
        self.input = input
        self.sound = sound
        self.settings = settings

        self.apps = apps

        self.is_main_menu = True
        self.main_menu_selection = "games"

        self.current_ms = 0

        self.list_ui = List("", [])


    def inputs(self):
        if not self.input.is_ready(self.current_ms):
            return

        if self.is_main_menu:
            if self.input.is_pressed(Key.UP):
                self.main_menu_selection = "games"
            elif self.input.is_pressed(Key.DOWN):
                self.main_menu_selection = "tools"
            elif self.input.is_pressed(Key.A):
                self.is_main_menu = False
                self.list_ui.set_header_text(self.main_menu_selection.upper())
                self.list_ui.set_items([item[1] for item in self.apps[self.main_menu_selection]])
                self.list_ui.reset()
        else:
            if self.input.is_pressed(Key.A):
                index = self.list_ui.get_current_index()
                module = self.apps[self.main_menu_selection][index]
                self.run_app(module[0])
            elif self.input.is_pressed(Key.B):
                self.is_main_menu = True
            elif self.input.is_pressed(Key.UP):
                self.list_ui.scroll(-1)
            elif self.input.is_pressed(Key.DOWN):
                self.list_ui.scroll(1)


    def render(self):
        self.display.fill(0)

        if self.is_main_menu:
            self.display.blit(GAMES_OR_TOOLS.framebuffer, 0, 0)
            if self.main_menu_selection == "games":
                self.display.invert(False)
            else:
                self.display.invert(True)
        else:
            self.display.invert(False)
            self.list_ui.render(self.display)

        self.display.show()


    def run(self):
        while True:
            self.current_ms = ticks_ms()
            self.inputs()
            self.render()


    def modal(self, text):
        self.display.center_text(text, True)
        self.display.show()
        sleep_ms(3000)


    def run_app(self, module: str):
        try:
            path = f"/apps/{module}"

            if module == "Settings":
                __import__(path).Main(self.display, self.input, self.sound, self.settings).run()
            else:
                __import__(path).Main(self.display, self.input, self.sound).run()

            unload_module(path)
            gc.collect()
        except BaseException as e:
            print_exception(e)
            self.modal("Failed to open")
