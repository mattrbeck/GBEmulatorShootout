from util import *
from emulator import Emulator, TestResult
from test import PCM


class Dingbat(Emulator):
    def __init__(self):
        super().__init__("dingbat", "https://github.com/mattrbeck/dingbat", features=(PCM,))

    def setup(self):
        downloadGithubRelease("mattrbeck/dingbat", "downloads/dingbat.zip", filter=lambda n: "shootout-win" in n, require_asset=True)
        extract("downloads/dingbat.zip", "emu/dingbat")

    # It has no window: it runs the ROM and prints the screen.
    def run(self, test):
        screen = subprocess.check_output(["emu/dingbat/dingbat_shootout.exe", test.rom, test.model, str(test.runtime)])
        screenshot = PIL.Image.open(io.BytesIO(screen))
        return TestResult(test.checkResult(screenshot) or test.getDefaultResult(), screenshot, 0, 0)
