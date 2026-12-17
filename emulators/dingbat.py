from util import *
from emulator import Emulator, TestResult
from test import *
import PIL.Image
import time


class Dingbat(Emulator):
    def __init__(self):
        super().__init__("dingbat", "https://github.com/mattrbeck/dingbat", features=(PCM,))

    def setup(self):
        downloadGithubRelease("mattrbeck/dingbat", "downloads/dingbat.zip", filter=lambda n: "shootout-win" in n, require_asset=True)
        extract("downloads/dingbat.zip", "emu/dingbat")

    # The release is a build without a window. It runs the ROM for a number of
    # frames, faster than real time, and saves the screen. The second, earlier
    # read is for ROMs that move on from their result.
    def run(self, test):
        print("Running %s on %s" % (test, self))
        model = {DMG: ["--dmg"], CGB: ["--cgb", "--cgb-rev=E", "--color"], SGB: ["--sgb"]}[test.model]
        start = time.monotonic()
        for seconds in (test.runtime + 6, test.runtime):
            subprocess.run(["emu/dingbat/dingbat_test.exe", test.rom, "--mode=screenshot", "--nosave", *model,
                            "--timeout=%d" % (seconds * 60), "--screenshot=emu/dingbat/screen.ppm"], check=True)
            screenshot = PIL.Image.open("emu/dingbat/screen.ppm").convert("RGB")
            result = test.checkResult(screenshot)
            if result:
                break
        return TestResult(result or test.getDefaultResult(), screenshot, 0, time.monotonic() - start)
