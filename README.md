# Universal Rocket Receiver

The Universal Rocket Receiver is a library and included program for receiving,
decoding and outputting radio packets from any* commercial rocket transmitter.
The goal is to allow anyone with a software defined radio and the right antenna
to receive packets.

The library is built on top of GNU Radio and some additional open source library
extensions for it. It has been written to be compatible with GNU radio flow
graphs in case users find some clever ways to do more inside GNU radio itself.

**Benefits:**

- Cost savings on receivers
- Listen to anyone's rocket flight at the launch site
- Build GNU Radio programs for rockets
- Transmitter data exposed in a Python API to do whatever you want!

\* In theory would work with any commercial rocket transmitter, but in practice
only those with packet parsing support implemented.

## Supported Transmitters

**None yet!**

TODO list in order of priority:

- [ ] [Featherweight GPS][fw-gps]
- [ ] [Eggfinder TX-LR/Mini-LR][eggtimer-lr]
- [ ] [Eggfinder TX/Mini][eggtimer-gps]
- [ ] [Altus Telemetrum][altus-telemetrum]
- [ ] [Fluctus][fluctus]
- [ ] [Reperix][reperix]

## Dependencies

This was written in Python 3.14, so 3.14 or greater will work. However, some
older versions will also likely be just fine.

- GNU Radio >= 3.10.12.0 (might work with older versions, this is what I tested)
- [gr-lora_sdr][gr-lora_sdr]
- [gr-osmosdr][gr-osmosdr]

## Testing

I have only tested this logic with my [RTL SDR
v4](https://www.rtl-sdr.com/wp-content/uploads/2024/01/pcb_v4_features_compressed_2.jpg)
receiver. Other receivers might work just fine, and this library can very likely
be extended to work with other receivers. I just have not tested with them and
can't confirm all the setup logic for the SDR will be compatible with
everything.

So far, I have not tested with _any_ commercial transmitters. As I get my hands
on more, more parsers will be implemented. I am getting the core logic working
using my own setup:

- RTL SDRv4 receiver
- A 915MHz RN2903 I transmit from over USB during testing
- I also have my [Pygmy flight computer][pygmy] that I can parse packets from as
  a test

The `transmit.py` and `rn2903.py` files in `test_progs/` are sample programs I
am using for desk testing.


[gr-lora_sdr]: https://github.com/tapparelj/gr-lora_sdr
[gr-osmosdr]: https://github.com/osmocom/gr-osmosdr
[pygmy]: https://github.com/linguini1/pygmy

[fw-gps]: https://www.featherweightaltimeters.com/store/p22/Featherweight_GPS_Tracker_%28upd%29.html
[fluctus]: https://silicdyne.net/fluctus/
[reperix]: https://silicdyne.net/reperix/
[eggtimer-lr]: https://eggtimerrocketry.com/home/eggtimer-lr/
[eggtimer-gps]: https://eggtimerrocketry.com/home/eggfinder-gps-tracking-system/
[altus-telemetrum]: https://altusmetrum.org/TeleMetrum/
