import time

import board
import adafruit_husb238

TARGET_VOLTAGE = 5
TARGET_CURRENT = 5.0
POLL_INTERVAL = 1.0


def negotiate_5v_5a() -> bool:
    #Wait for a source, request 5 V, and return whether 5 A was negotiated
    i2c = board.I2C()
    pd = adafruit_husb238.Adafruit_HUSB238(i2c)

    print("Waiting for a USB-C PD source...")

    while True:
        try:
            if not pd.attached:
                time.sleep(POLL_INTERVAL)
                continue

            available = pd.available_voltages
            if TARGET_VOLTAGE not in available:
                print("5 V is not advertised by this source; waiting for reconnect...")
                time.sleep(POLL_INTERVAL)
                continue

            pd.voltage = TARGET_VOLTAGE
            voltage = pd.voltage
            current = pd.current

            print(f"Negotiated: {voltage} V / {current} A")

            if voltage == TARGET_VOLTAGE and current >= TARGET_CURRENT:
                print("5 V / 5 A contract active.")
                return True

            print(
                f"Source did not provide 5 A; it negotiated "
                f"{voltage} V / {current} A."
            )
            return False

        except (OSError, RuntimeError) as error:
            print(f"HUSB238 communication error: {error}")
            time.sleep(POLL_INTERVAL)


def main() -> None:
    #Keep the standalone script running and renegotiate after reconnects.
    while True:
        negotiate_5v_5a()

        i2c = board.I2C()
        pd = adafruit_husb238.Adafruit_HUSB238(i2c)
        while pd.attached:
            time.sleep(POLL_INTERVAL)


if __name__ == "__main__":
    main()
