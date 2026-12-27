import json

from core import file_exists, Sound, Display

SETTINGS_FILE_PATH = "settings.json"


class Settings:

    def __init__(self, sound: Sound, display: Display):
        self.sound = sound
        self.display = display

        try:
            with open(SETTINGS_FILE_PATH) as f:
                stored = json.load(f)
            self.sound.set_state(stored["sound"])
            self.display.set_brightness(stored["brightness"])
        except (OSError, ValueError, KeyError):
            self.write()


    def write(self):
        settings_items = {
            "sound": self.sound.state,
            "brightness": self.display.brightness_level
        }
        with open(SETTINGS_FILE_PATH, "w") as f:
            json.dump(settings_items, f)


    def toggle_sound(self):
        self.sound.set_state(not self.sound.state)
        self.write()

        return self.sound.state


    def toggle_brightness(self):
        level = (self.display.brightness_level + 1) % 11
        self.display.set_brightness(level)
        self.write()

        return self.display.brightness_level
