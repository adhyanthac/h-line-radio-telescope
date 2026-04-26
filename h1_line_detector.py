#!/usr/bin/env python3

from PyQt5 import Qt
from gnuradio import qtgui
from gnuradio import blocks
from gnuradio.fft import window
from gnuradio import gr
import sys
import osmosdr

class h1_detector(gr.top_block, Qt.QWidget):
    def __init__(self):
        gr.top_block.__init__(self, "H1")
        Qt.QWidget.__init__(self)
        
        self.top_layout = Qt.QVBoxLayout()
        self.setLayout(self.top_layout)

        # RTL-SDR Source
        self.src = osmosdr.source(args="rtl=0")
        self.src.set_sample_rate(2400000)
        self.src.set_center_freq(1420400000, 0)
        self.src.set_gain(30, 0)
        
        # Try with RECTANGULAR window instead
        self.sink = qtgui.freq_sink_c(
            1024,
            window.WIN_RECTANGULAR,  # Changed from BLACKMAN_HARRIS
            1420400000,
            2400000,
            'Spectrum',
            1
        )
        
        self.top_layout.addWidget(self.sink.qwidget())
        self.connect(self.src, self.sink)

    def closeEvent(self, event):
        self.stop()
        self.wait()
        event.accept()

def main():
    app = Qt.QApplication(sys.argv)
    tb = h1_detector()
    tb.start()
    tb.show()
    app.exec_()

if __name__ == '__main__':
    main()