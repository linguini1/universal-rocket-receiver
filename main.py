import osmosdr
import signal
import time

from gnuradio import gr
from gnuradio.lora_sdr import lora_sdr_lora_rx


class LoRaReceiver(gr.top_block):
    """
    Top block for running the GNU Radio scheduler and receiving LoRa data.
    """

    def __init__(self, source, lora_receiver) -> None:
        super().__init__(self.__class__.__name__, catch_exceptions=True)
        self.source = source
        self.receiver = lora_receiver

        self.connect((self.source, 0), (self.receiver, 0))


def main() -> None:

    lora_frequency = 902000000
    bandwidth = 125000
    sample_frequency = 1000000

    # SDR source

    source = osmosdr.source(args=f"numchan=1 ")
    source.set_sample_rate(sample_frequency)
    source.set_center_freq(lora_frequency, 0)
    source.set_freq_corr(0, 0)
    source.set_dc_offset_mode(0, 0)
    source.set_iq_balance_mode(0, 0)
    source.set_gain_mode(False, 0)
    source.set_gain(30, 0)
    source.set_if_gain(20, 0)
    source.set_bb_gain(20, 0)
    source.set_antenna("", 0)
    source.set_bandwidth(bandwidth, 0)

    # LoRa receiver decoder

    lora_receiver = lora_sdr_lora_rx(
        bw=bandwidth,
        cr=1,
        has_crc=True,
        impl_head=False,
        pay_len=255,
        samp_rate=sample_frequency,
        sf=7,
        sync_word=[0x12],
        soft_decoding=True,
        ldro_mode=2,
        print_rx=[True, True],
    )

    # Top block
    tb = LoRaReceiver(source, lora_receiver)

    # Handle program being killed properly
    def __sig_handler(sig=None, frame=None):
        tb.stop()
        tb.wait()

    signal.signal(signal.SIGINT, __sig_handler)
    signal.signal(signal.SIGTERM, __sig_handler)

    # Start!
    tb.start()
    tb.wait()


if __name__ == "__main__":
    main()
