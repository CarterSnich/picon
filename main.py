import os
from time import sleep_ms, ticks_ms, sleep

import gc
from sys import print_exception

from assets.boot_logo import BOOT_LOGO
from assets.menu_sprites import GAMES_OR_TOOLS, ARROW_RIGHT
from core import Sound, Display, unload_module
from core.input import Input, Key
from core.helper.utils import get_percentage


class Picon:

    def __init__(self, apps, display, input, sound):
        self.display = display
        self.input = input
        self.sound = sound

        self.apps = apps

        self.is_main_menu = True
        self.main_menu_selection = "games"

        # item selection
        self.sub_items = []
        self.sub_items_count = 0
        self.current_index = 0
        self.split_start_index = 0
        self.split_end_index = 0
        self.current_row = 0

        self.current_ms = 0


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

                self.sub_items = apps[self.main_menu_selection]
                self.sub_items_count = len(self.sub_items)

                self.current_index = 0
                self.current_row = 0
                self.split_start_index = 0
                self.split_end_index = self.sub_items_count

        else:
            if self.input.is_pressed(Key.A) and len(self.sub_items):
                try:
                    item = self.sub_items[self.current_index]
                    path = f"/apps/{item[0]}"
                    __import__(path).Main(self.display, self.input, self.sound).run()
                    unload_module(path)
                except BaseException as e:
                    print_exception(e)
                    self.modal("Failed to open")
                self.sound.stop()
                self.input.restore_debounce()
                sleep_ms(200)
            elif self.input.is_pressed(Key.B):
                self.is_main_menu = True
            elif self.input.is_pressed(Key.UP):
                self.scroll(-1)
            elif self.input.is_pressed(Key.DOWN):
                self.scroll(1)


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

            for i, item in enumerate(self.sub_items[self.split_start_index:self.split_end_index]):
                y = i * 8
                if self.current_row == i:
                    self.display.blit(ARROW_RIGHT.framebuffer, 0, y)
                self.display.text(item[1], 8, y)

        self.display.show()


    def run(self):
        while True:
            self.update_ms()
            self.inputs()
            self.render()


    def update_ms(self):
        self.current_ms = ticks_ms()


    def scroll(self, i):
        if i == -1 and self.current_index == 0 and self.current_row == 0:
            self.current_index = self.sub_items_count - 1
            self.current_row = 7 if self.sub_items_count >= 8 else self.current_index
            self.split_start_index = self.sub_items_count - 8 if self.sub_items_count >= 8 else 0
            self.split_end_index = self.sub_items_count
        elif (i == 1 and self.current_index == self.sub_items_count - 1
              and self.current_row == (7 if self.sub_items_count >= 8 else self.sub_items_count - 1)):
            self.current_index = 0
            self.current_row = 0
            self.split_start_index = 0
            self.split_end_index = 8 if self.sub_items_count >= 8 else self.sub_items_count
        else:
            self.current_index += i

            if (self.current_row == 0 and self.split_start_index - 1 == self.current_index
                    or self.current_row == 7 and self.split_end_index == self.current_index):
                self.set_split_range(i)
            else:
                self.current_row = self.current_index - self.split_start_index


    def set_split_range(self, i):
        self.split_start_index += i
        self.split_end_index += i


    def get_selection_index(self):
        return self.split_start_index + self.current_index


    def modal(self, text):
        self.display.center_text(text, True)
        self.display.show()
        sleep_ms(3000)


if __name__ == '__main__':
    display = Display()
    input = Input()
    sound = Sound()

    BOOT_LOGO.draw(display, 52, 10)
    display.show()
    sleep(1)

    apps_dirs = os.listdir("/apps")
    apps = {
        "games": [],
        "tools": []
    }
    process_count = len(apps_dirs) + len(apps.keys())

    # Loading bar
    display.rect(12, 52, 104, 8, 1)
    display.show()

    i = 1
    for name in apps_dirs:
        module_path = f"/apps/{name}"
        module = __import__(module_path)

        app_name = module.__NAME__
        app_category = module.__CATEGORY__

        apps[app_category].append((name, app_name))
        unload_module(module_path)

        percentage = get_percentage(i, process_count)
        display.rect(14, 54, percentage, 4, 1, 1)
        display.show()

        i += 1

    for category in apps:
        apps[category].sort(key=lambda app: app[1].lower())

        percentage = get_percentage(i, process_count)
        display.fill_rect(14, 54, percentage, 4, 1)
        display.show()

        i += 1

    del apps_dirs, process_count, i, name, module_path, module
    del app_name, app_category, category, percentage
    gc.collect()

    sleep_ms(500)

    Picon(apps, display, input, sound).run()
