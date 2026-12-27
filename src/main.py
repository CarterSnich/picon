import gc
import os
from time import sleep_ms, sleep

from assets.boot_logo import BOOT_LOGO
from core import Sound, Display, unload_module
from core.helper.utils import get_percentage
from core.input import Input
from core.picon import Picon
from core.settings import Settings

display = Display()
input = Input()
sound = Sound()
settings = Settings(sound, display)
settings.initialize()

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
del app_name, app_category, category, percentage, BOOT_LOGO
gc.collect()

# load settings

sleep_ms(500)

Picon(apps, display, input, sound, settings).run()
