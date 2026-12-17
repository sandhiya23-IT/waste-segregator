# gpio_mock.py

class GPIO:
    BCM = "BCM"
    OUT = "OUT"
    HIGH = True
    LOW = False

    @staticmethod
    def setmode(mode):
        print(f"[GPIO MOCK] setmode: {mode}")

    @staticmethod
    def setwarnings(flag):
        print(f"[GPIO MOCK] setwarnings({flag})")

    @staticmethod
    def setup(pin, mode):
        print(f"[GPIO MOCK] setup: pin={pin}, mode={mode}")

    @staticmethod
    def output(pin, state):
        print(f"[GPIO MOCK] output: pin={pin}, state={'HIGH' if state else 'LOW'}")

    @staticmethod
    def cleanup():
        print("[GPIO MOCK] cleanup called")

    class PWM:
        def __init__(self, pin, freq):
            self.pin = pin
            self.freq = freq
            print(f"[PWM MOCK] init on pin {pin} with freq {freq}")

        def start(self, duty_cycle):
            print(f"[PWM MOCK] start on pin {self.pin}: duty_cycle={duty_cycle}")

        def ChangeDutyCycle(self, duty_cycle):
            print(f"[PWM MOCK] ChangeDutyCycle on pin {self.pin}: duty_cycle={duty_cycle}")

        def stop(self):
            print(f"[PWM MOCK] stop on pin {self.pin}")

