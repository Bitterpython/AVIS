import time
import RPi.GPIO as GPIO


class Water:
    def __init__(self, relay_pin=17, active_state=GPIO.HIGH, duration=1):
        self.relay_pin = relay_pin
        self.active_state = active_state
        self.inactive_state = GPIO.LOW if active_state == GPIO.HIGH else GPIO.HIGH
        self.duration = duration

        GPIO.setmode(GPIO.BCM)
        GPIO.setup(self.relay_pin, GPIO.OUT, initial=self.inactive_state)

    def shoot(self, seconds=None):
        """Activate the relay for the given time in seconds."""
        if seconds is None:
            seconds = self.duration

        GPIO.output(self.relay_pin, self.active_state)
        time.sleep(seconds)
        GPIO.output(self.relay_pin, self.inactive_state)

    def cleanup(self):
        GPIO.output(self.relay_pin, self.inactive_state)
        GPIO.cleanup(self.relay_pin)


if __name__ == "__main__":
    valve = Water(relay_pin=17, active_state=GPIO.HIGH, duration=3)
    try:
        valve.shoot(100)
    finally:
        valve.cleanup()