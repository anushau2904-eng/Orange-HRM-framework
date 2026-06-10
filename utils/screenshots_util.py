from datetime import datetime
import os

class ScreenshotUtil():
    @staticmethod
    def capture(page, name):
        os.makedirs("screenshots", exist_ok=True)
        timestamp = datetime.now().strftime("%y%m%d_%H%M%S")
        page.screenshot(path=f"screenshots"/{name}/{timestamp}.png, full_page = True)
