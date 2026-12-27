from machine import Pin, PWM

from config import SPEAKER

DEFAULT_STATE = True
DEFAULT_DUTY_CYCLE = 32768
DEFAULT_FREQUENCY = 500


class Sound:
    state = DEFAULT_STATE


    def __init__(self):
        self.buzzer = PWM(Pin(SPEAKER))
        self.is_active = False
        self.stop()


    def tone(self, freq=DEFAULT_FREQUENCY, duty_u16=DEFAULT_DUTY_CYCLE):
        if not self.state:
            return

        self.buzzer.freq(freq)
        self.buzzer.duty_u16(duty_u16)
        self.is_active = True


    def stop(self):
        self.buzzer.duty_u16(0)
        self.is_active = False


    def set_state(self, state):
        self.state = state
