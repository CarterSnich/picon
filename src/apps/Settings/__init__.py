__NAME__ = "Settings"
__CATEGORY__ = "tools"

from core import PiconApp
from core.input import Key
from core.settings import Settings
from core.ui.list import List

import gc, os, sys, machine, ubinascii


def flash_info():
    fs = os.statvfs("/")
    return f"{fs[0] * fs[3] // 1024}/{fs[0] * fs[2] // 1024} KB"


def chip_temp(offset=10):
    volts = machine.ADC(4).read_u16() * 3.3 / 65535
    temp = 27 - (volts - 0.706) / 0.001721 + offset
    return f"{temp:.1f} C"


def free_ram():
    gc.collect()
    return f"{gc.mem_free() // 1024} KB"


def used_ram():
    gc.collect()
    return f"{gc.mem_alloc() // 1024} KB"


RESET_CAUSES = {
    machine.PWRON_RESET: "Power on",
    machine.WDT_RESET: "Watchdog/reboot",
}


def reset_cause():
    return RESET_CAUSES.get(machine.reset_cause(), "Unknown")


class Main(PiconApp):

    def __init__(self, display, input, sound, settings: Settings):
        super().__init__(display, input, sound)
        self.settings = settings

        self.callbacks = [
            self.settings.toggle_sound,
            self.settings.toggle_brightness
        ]

        self.sys_info_items = [
            ("MicroPython", lambda: os.uname().release),
            ("Build", lambda: os.uname().version),
            ("Python", lambda: sys.version),
            ("Board", lambda: os.uname().machine),
            ("Platform", lambda: sys.platform),
            ("CPU", lambda: f"{machine.freq() // 1_000_000} MHz"),
            ("RAM free", free_ram),
            ("RAM used", used_ram),
            ("Flash free", flash_info),
            ("Chip temp", lambda: chip_temp()),
            ("Unique ID", lambda: ubinascii.hexlify(machine.unique_id()).decode()),
            ("Reset cause", reset_cause),
        ]

        self.list_ui = List("SETTINGS", [])
        self.is_sys_info = False
        self.current_sys_info = None


    def inputs(self):
        if self.input.is_pressed(Key.A):
            index = self.list_ui.get_current_index()
            if self.is_sys_info:
                k, v = self.sys_info_items[index]
                self.current_sys_info = k, v()
            else:
                if index == 2:
                    self.is_sys_info = True
                    self.list_ui.reset()
                else:
                    callback = self.callbacks[index]
                    callback()
        elif self.input.is_pressed(Key.UP):
            self.list_ui.scroll(-1)
        elif self.input.is_pressed(Key.DOWN):
            self.list_ui.scroll(1)
        elif self.input.is_pressed(Key.B):
            if self.is_sys_info:
                if self.current_sys_info:
                    self.current_sys_info = None
                else:
                    self.is_sys_info = False
                    self.list_ui.current_index = 2
                    self.list_ui.current_row = 2
                    self.list_ui.current_page = 0
            else:
                self.quit()


    def update(self):
        if self.is_sys_info:
            self.list_ui.set_items([item[0] for item in self.sys_info_items])
        else:
            self.list_ui.set_items([
                f"Sound {"on" if self.sound.state else "off"}",
                f"Brightness {self.display.brightness_level + 1}",
                f"System Info"
            ])


    def render(self):
        if self.is_sys_info and self.current_sys_info:
            k, v = self.current_sys_info
            self.display.text(f"{k}:", 0, 0)
            self.display.text_wrap(v, y=9)
        else:
            if self.is_sys_info:
                self.list_ui.set_header_text("SYSTEM INFO")
            else:
                self.list_ui.set_header_text("SETTTINGS")

            self.list_ui.render(self.display)
