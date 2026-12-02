import sys
import time

from rn2903 import RadioConfig, RN2903

MESSAGE: str = "VA3INI: Test message"


def main() -> None:

    config = RadioConfig(
        mod="lora",
        frequency=902000000,
        spread=7,
        prlen=6,
        bandwidth=125,
        sync=0x12,
    )

    radio = RN2903(sys.argv[1])

    if not radio.configure(config):
        print("Couldn't configure radio.")
        return

    while True:
        radio.transmit(MESSAGE.encode("ascii"))
        print(f"Transmitted [{time.time()}]: '{MESSAGE}'")
        time.sleep(0.5)


if __name__ == "__main__":
    main()
